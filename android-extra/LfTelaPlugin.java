package com.lafouch.app;

// A SUA TELA AO VIVO (esboço aprovado pelo dono 13/12 15:25/16:16: work/esbocos/tela-ao-vivo/ESBOCO.md) — a porta do app.
// Copiado para android/app/src/main/java/com/lafouch/app/ pelo tools/patch-android-impressora.py (o lugar dos plugins do app).
// Só o LaFouch Teste chama (src/nucleo/teste-ao-vivo.js): comeca() mostra a janela do Android ("Começar a gravar ou transmitir?" —
// a permissão do dono a cada vez, regra do sistema) e liga o LfTelaServico; renova() diz que o Argus ainda olha; video() devolve os
// últimos 20 s em MP4 (base64); para() desliga; estado() diz se está gravando.

import android.app.Activity;
import android.content.Context;
import android.content.Intent;
import android.media.projection.MediaProjectionManager;
import android.os.Build;
import android.util.Base64;

import androidx.activity.result.ActivityResult;

import com.getcapacitor.JSObject;
import com.getcapacitor.Plugin;
import com.getcapacitor.PluginCall;
import com.getcapacitor.PluginMethod;
import com.getcapacitor.annotation.ActivityCallback;
import com.getcapacitor.annotation.CapacitorPlugin;

import java.io.File;
import java.io.FileInputStream;

@CapacitorPlugin(name = "LfTela")
public class LfTelaPlugin extends Plugin {

    private static final long TETO = 8L * 1024 * 1024;   // o vídeo sobe até 8 MB (a regra do Storage de teste)

    @PluginMethod
    public void comeca(PluginCall call) {
        if (LfTelaServico.vivo != null) { LfTelaServico.vivo.renova(); JSObject r = new JSObject(); r.put("vendo", true); call.resolve(r); return; }
        MediaProjectionManager mpm = (MediaProjectionManager) getContext().getSystemService(Context.MEDIA_PROJECTION_SERVICE);
        startActivityForResult(call, mpm.createScreenCaptureIntent(), "aoPermitir");
    }

    @ActivityCallback
    private void aoPermitir(PluginCall call, ActivityResult r) {
        if (call == null) return;
        if (r.getResultCode() != Activity.RESULT_OK || r.getData() == null) { call.reject("o senhor não permitiu"); return; }
        Intent i = new Intent(getContext(), LfTelaServico.class);
        i.putExtra("codigo", r.getResultCode()); i.putExtra("dados", r.getData());
        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.O) getContext().startForegroundService(i); else getContext().startService(i);
        JSObject o = new JSObject(); o.put("vendo", true); call.resolve(o);
    }

    @PluginMethod
    public void renova(PluginCall call) {
        LfTelaServico s = LfTelaServico.vivo; if (s != null) s.renova();
        JSObject o = new JSObject(); o.put("vendo", s != null); call.resolve(o);
    }

    @PluginMethod
    public void estado(PluginCall call) { JSObject o = new JSObject(); o.put("vendo", LfTelaServico.vivo != null); call.resolve(o); }

    @PluginMethod
    public void para(PluginCall call) {
        LfTelaServico s = LfTelaServico.vivo; if (s != null) s.para();
        JSObject o = new JSObject(); o.put("vendo", false); call.resolve(o);
    }

    @PluginMethod
    public void video(PluginCall call) {
        LfTelaServico s = LfTelaServico.vivo;
        if (s == null) { call.reject("a tela não está sendo vista"); return; }
        new Thread(() -> {
            try {
                File f = s.mp4();
                if (f == null) { call.reject("o vídeo ainda não começou"); return; }
                if (f.length() > TETO) { call.reject("o vídeo passou de 8 MB"); return; }
                byte[] b = new byte[(int) f.length()];
                try (FileInputStream in = new FileInputStream(f)) { int n = 0; while (n < b.length) { int r = in.read(b, n, b.length - n); if (r < 0) break; n += r; } }
                JSObject o = new JSObject(); o.put("mp4", Base64.encodeToString(b, Base64.NO_WRAP)); call.resolve(o);
            } catch (Exception e) {
                call.reject("vídeo: " + e.getMessage());
            }
        }).start();
    }
}
