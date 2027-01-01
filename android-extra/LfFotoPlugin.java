package com.lafouch.app;

// A TELA DO PRÓPRIO APP, para quem testa com o dono (o LaFouch Teste; circuito: visao.seuapp): a FOTO (tela) e o FILME (assiste).
// Copiado para android/app/src/main/java/com/lafouch/app/ pelo tools/patch-android-impressora.py (o lugar dos plugins do app).
// Quem chama: src/nucleo/teste-ao-vivo.js, só no Teste (CANAL.aoVivo); o oficial tem a classe, nunca a usa, e o FILME se recusa nele.
// O app copia a própria janela (PixelCopy, Android 8+), inteira, com o 3D da Stella (WebGL): não pede permissão, e nenhum outro app aparece.
//   tela({largura})  → {jpg, largura, altura}: a foto de agora, em base64, com menos de 400 KB (a regra do Storage de teste)
//   assiste({escala, topo, altura}) → a tela ao vivo: cada quadro em que algo mudou é copiado e vai para o filme (LfFilme.java). Parada = nada se gasta.
//                      evento 'pedaco' {h264, quando: [ms], repete}: a cada movimento que acaba, ou de segundo em segundo enquanto ela anda.
//                      escala 2 = meio tamanho do quadro; 0 = só conta os quadros
//   para()           → fecha o filme, e diz o que o celular aguentou: os quadros, os perdidos, e quanto custou copiar cada um

import android.content.Context;
import android.graphics.Bitmap;
import android.graphics.Canvas;
import android.graphics.Rect;
import android.os.BatteryManager;
import android.os.Build;
import android.os.Handler;
import android.os.HandlerThread;
import android.os.Looper;
import android.util.Base64;
import android.view.PixelCopy;
import android.view.View;
import android.view.ViewTreeObserver;
import android.view.Window;

import com.getcapacitor.JSObject;
import com.getcapacitor.Plugin;
import com.getcapacitor.PluginCall;
import com.getcapacitor.PluginMethod;
import com.getcapacitor.annotation.CapacitorPlugin;

import java.io.ByteArrayOutputStream;
import java.util.Arrays;
import java.util.concurrent.ConcurrentLinkedQueue;
import java.util.concurrent.atomic.AtomicInteger;

@CapacitorPlugin(name = "LfFoto")
public class LfFotoPlugin extends Plugin {

    private static final int LARGURA = 1080;
    private static final int TETO = 390 * 1024;

    // ── A FOTO ─────────────────────────────────────────────────────────────────────────────────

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
        final int largura = call.getInt("largura", LARGURA);
        new Thread(() -> {
            try {
                Bitmap b = bm;
                if (b.getWidth() > largura) {
                    int h = Math.round(b.getHeight() * (largura / (float) b.getWidth()));
                    b = Bitmap.createScaledBitmap(bm, largura, h, true);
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

    // ── O FILME ────────────────────────────────────────────────────────────────────────────────

    private Filme filme;                   // só na linha principal

    @PluginMethod
    public void assiste(PluginCall call) {
        if (!getContext().getPackageName().endsWith(".teste")) { call.reject("só o LaFouch Teste assiste à própria tela"); return; }
        if (Build.VERSION.SDK_INT < Build.VERSION_CODES.Q) { call.reject("este Android não avisa a cada quadro: precisa do 10"); return; }
        getActivity().runOnUiThread(() -> {
            try {
                if (filme != null) { filme.fecha(); filme.linha.quitSafely(); }
                filme = null; filme = new Filme(call.getInt("escala", 2), call.getFloat("topo", 0f), call.getFloat("altura", 0f));
                JSObject r = new JSObject(); r.put("largura", filme.l); r.put("altura", filme.a); call.resolve(r);
            } catch (Exception e) { call.reject("o filme não abriu: " + e.getMessage()); }
        });
    }

    @PluginMethod
    public void para(PluginCall call) {
        getActivity().runOnUiThread(() -> {
            if (filme == null) { call.resolve(new JSObject()); return; }
            Filme f = filme; filme = null; f.fecha(); f.mao.post(() -> { call.resolve(f.conta()); f.linha.quitSafely(); });   // (o último quadro ainda está sendo comparado)
        });
    }

    @Override protected void handleOnDestroy() { if (filme != null) { filme.fecha(); filme.linha.quitSafely(); filme = null; } }

    /** O FILME ABERTO: o Android avisa a cada quadro que o app entregou à tela (registerFrameCommitCallback, feito para isto); nesse instante ele é copiado, e comprimido noutra linha */
    private final class Filme implements ViewTreeObserver.OnDrawListener, Runnable {
        final int escala, l, a;
        final Rect area;                                          // a parte da janela que é a página, sem a faixa do teste
        final HandlerThread linha = new HandlerThread("lf-filme", android.os.Process.THREAD_PRIORITY_DISPLAY);
        final Handler mao;
        private LfFilme filme;
        private Bitmap ultimo;                                    // o mesmo quadro outra vez não é novidade
        private final View pagina = getBridge().getWebView();
        private final Window janela = getActivity().getWindow();
        private final ConcurrentLinkedQueue<Bitmap> livres = new ConcurrentLinkedQueue<>();
        private final AtomicInteger perdidos = new AtomicInteger();
        private final float[] copiou = new float[1200], filmou = new float[1200];      // ms de cada quadro, os últimos 1200
        private int desenhados, medidas; private volatile int vistos; private long corrente;
        private boolean fechado;

        Filme(int escala, float topo, float altura) throws java.io.IOException {
            this.escala = escala; float pontos = getContext().getResources().getDisplayMetrics().density; int[] onde = new int[2]; pagina.getLocationInWindow(onde);
            int y = onde[1] + Math.round(topo * pontos), fim = Math.min(janela.getDecorView().getHeight(), altura > 0 ? onde[1] + Math.round(altura * pontos) : onde[1] + pagina.getHeight()), e = Math.max(1, escala);
            l = pagina.getWidth() / e & ~1; a = (fim - y) / e & ~1; area = new Rect(onde[0], y, onde[0] + l * e, y + a * e);
            if (l < 1 || a < 1) throw new IllegalStateException("tela sem tamanho");
            linha.start(); mao = new Handler(linha.getLooper());
            if (escala > 0) { filme = new LfFilme(l, a, mao, (b, q, repete) -> { JSObject o = new JSObject(); o.put("h264", Base64.encodeToString(b, Base64.NO_WRAP)); o.put("quando", new org.json.JSONArray(q)); o.put("repete", repete); notifyListeners("pedaco", o); }); for (int i = 0; i < 4; i++) livres.add(Bitmap.createBitmap(l, a, Bitmap.Config.ARGB_8888)); }
            ViewTreeObserver o = pagina.getViewTreeObserver(); o.addOnDrawListener(this); o.registerFrameCommitCallback(this); pagina.invalidate();   // o primeiro quadro: a tela como está
        }

        /** a página vai se desenhar: pede o aviso do quadro SEGUINTE (o deste já foi pedido antes dele) */
        @Override public void onDraw() { desenhados++; if (!fechado) pagina.getViewTreeObserver().registerFrameCommitCallback(this); }

        /** o quadro foi entregue à tela: copia já, antes do próximo */
        @Override public void run() {
            if (fechado) return;
            if (vistos % 16 == 0) medeBateria();
            if (escala < 1) { vistos++; return; }
            final Bitmap b = livres.poll(); if (b == null) { perdidos.incrementAndGet(); return; }
            final long t0 = System.nanoTime();
            try {
                PixelCopy.request(janela, area, b, r -> {
                    long t1 = System.nanoTime(); if (r != PixelCopy.SUCCESS || filme == null) { livres.add(b); perdidos.incrementAndGet(); return; }
                    if (ultimo != null && b.sameAs(ultimo)) livres.add(b); else { filme.quadro(b, ultimo); if (ultimo != null) livres.add(ultimo); ultimo = b; }
                    copiou[vistos % copiou.length] = (t1 - t0) / 1e6f; filmou[vistos % filmou.length] = (System.nanoTime() - t1) / 1e6f; vistos++;
                }, mao);
            } catch (IllegalArgumentException e) { livres.add(b); perdidos.incrementAndGet(); }      // a janela saiu da frente
        }

        /** quanto a bateria entrega neste instante */
        private void medeBateria() { long c = ((BatteryManager) getContext().getSystemService(Context.BATTERY_SERVICE)).getLongProperty(BatteryManager.BATTERY_PROPERTY_CURRENT_NOW); if (c != Long.MIN_VALUE) { corrente += Math.abs(c) / 1000; medidas++; } }

        void fecha() { mao.post(() -> { if (filme != null) filme.fecha(); filme = null; }); fechado = true; ViewTreeObserver o = pagina.getViewTreeObserver(); o.removeOnDrawListener(this); o.unregisterFrameCommitCallback(this); }

        JSObject conta() {
            JSObject o = new JSObject(); o.put("escala", escala); o.put("largura", l); o.put("altura", a); o.put("desenhados", desenhados); o.put("vistos", vistos); o.put("perdidos", perdidos.get());
            o.put("copiou", meio(copiou)); o.put("copiou_pior", quase(copiou)); o.put("filmou", meio(filmou)); o.put("filmou_pior", quase(filmou)); if (medidas > 0) o.put("mA", corrente / medidas); return o;
        }
        private float[] ordem(float[] v) { float[] c = Arrays.copyOf(v, Math.min(vistos, v.length)); Arrays.sort(c); return c; }
        private double meio(float[] v) { float[] c = ordem(v); return c.length == 0 ? 0 : Math.round(c[c.length / 2] * 10) / 10.0; }            // a metade dos quadros custou isto, ou menos
        private double quase(float[] v) { float[] c = ordem(v); return c.length == 0 ? 0 : Math.round(c[(int) (c.length * 0.95)] * 10) / 10.0; }  // 95 em cada 100
    }
}
