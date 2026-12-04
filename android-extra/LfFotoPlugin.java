package com.lafouch.app;

// FOTO DA TELA do próprio app (Fila 123, Teste ao vivo): o Claude pede "foto" na sala e o app manda o que está na tela.
// Copiado para android/app/src/main/java/com/lafouch/app/ pelo tools/patch-android-impressora.py (o lugar dos plugins do app).
// Só o LaFouch Teste chama (src/nucleo/teste-ao-vivo.js, CANAL.aoVivo); o oficial tem a classe mas nunca a usa.
// PixelCopy (Android 8+) copia a janela inteira, com o 3D da Stella (WebGL); antes do 8, o desenho da WebView.
// Devolve um JPEG em base64 com no máximo 1080 px de largura e menos de 400 KB (a regra do Storage de teste).

import android.graphics.Bitmap;
import android.graphics.Canvas;
import android.os.Build;
import android.os.Handler;
import android.os.Looper;
import android.util.Base64;
import android.view.PixelCopy;
import android.view.View;
import android.view.Window;

import com.getcapacitor.JSObject;
import com.getcapacitor.Plugin;
import com.getcapacitor.PluginCall;
import com.getcapacitor.PluginMethod;
import com.getcapacitor.annotation.CapacitorPlugin;

import java.io.ByteArrayOutputStream;

@CapacitorPlugin(name = "LfFoto")
public class LfFotoPlugin extends Plugin {

    private static final int LARGURA = 1080;
    private static final int TETO = 390 * 1024;

    @PluginMethod
    public void tela(PluginCall call) {
        getActivity().runOnUiThread(() -> {
            try {
                Window w = getActivity().getWindow();
                View v = w.getDecorView();
                int lw = v.getWidth(), lh = v.getHeight();
                if (lw < 1 || lh < 1) { call.reject("tela sem tamanho"); return; }
                Bitmap bm = Bitmap.createBitmap(lw, lh, Bitmap.Config.ARGB_8888);
                if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.O) {
                    PixelCopy.request(w, bm, r -> {
                        if (r == PixelCopy.SUCCESS) devolve(call, bm); else call.reject("a cópia da tela falhou (" + r + ")");
                    }, new Handler(Looper.getMainLooper()));
                } else {
                    v.draw(new Canvas(bm));
                    devolve(call, bm);
                }
            } catch (Exception e) {
                call.reject("foto: " + e.getMessage());
            }
        });
    }

    private void devolve(PluginCall call, Bitmap bm) {
        new Thread(() -> {
            try {
                Bitmap b = bm;
                if (b.getWidth() > LARGURA) {
                    int h = Math.round(b.getHeight() * (LARGURA / (float) b.getWidth()));
                    b = Bitmap.createScaledBitmap(bm, LARGURA, h, true);
                }
                byte[] jpg = null;
                for (int q = 80; q >= 30; q -= 10) {
                    ByteArrayOutputStream out = new ByteArrayOutputStream();
                    b.compress(Bitmap.CompressFormat.JPEG, q, out);
                    jpg = out.toByteArray();
                    if (jpg.length < TETO) break;
                }
                if (jpg == null || jpg.length >= TETO) { call.reject("a foto passou de 400 KB"); return; }
                JSObject r = new JSObject();
                r.put("jpg", Base64.encodeToString(jpg, Base64.NO_WRAP));
                r.put("largura", b.getWidth());
                r.put("altura", b.getHeight());
                call.resolve(r);
            } catch (Exception e) {
                call.reject("foto: " + e.getMessage());
            }
        }).start();
    }
}
