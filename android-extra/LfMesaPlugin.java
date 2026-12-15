package com.lafouch.app;
// A MESA ABERTA EM SEGUNDO PLANO (dono 15/12 15:15 e 17:14) — a porta do app para o LfMesaServico.
// Copiado para android/app/src/main/java/com/lafouch/app/ pelo tools/patch-android-impressora.py (o lugar dos plugins do app).
// Só o LaFouch Teste chama (src/nucleo/teste-ao-vivo.js, tvServico): liga() quando a mesa abre ou o app volta com ela aberta;
// desliga() quando ela acaba ("Parar o teste", mesa fechada, terminada); estado() diz se o serviço vive.

import android.content.Intent;
import android.os.Build;
import com.getcapacitor.JSObject;
import com.getcapacitor.Plugin;
import com.getcapacitor.PluginCall;
import com.getcapacitor.PluginMethod;
import com.getcapacitor.annotation.CapacitorPlugin;

@CapacitorPlugin(name = "LfMesa")
public class LfMesaPlugin extends Plugin {
    private void responde(PluginCall call) { JSObject o = new JSObject(); o.put("ligada", LfMesaServico.vivo != null); call.resolve(o); }

    @PluginMethod
    public void liga(PluginCall call) {
        try {
            Intent i = new Intent(getContext(), LfMesaServico.class);
            if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.O) getContext().startForegroundService(i); else getContext().startService(i);
            JSObject o = new JSObject(); o.put("ligada", true); call.resolve(o);
        } catch (Exception e) { call.reject("a mesa em segundo plano não ligou: " + e.getMessage()); }
    }

    @PluginMethod
    public void desliga(PluginCall call) {
        getContext().stopService(new Intent(getContext(), LfMesaServico.class));
        JSObject o = new JSObject(); o.put("ligada", false); call.resolve(o);
    }

    @PluginMethod
    public void estado(PluginCall call) { responde(call); }
}
