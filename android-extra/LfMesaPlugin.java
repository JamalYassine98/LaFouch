package com.lafouch.app;
// A MESA ABERTA EM SEGUNDO PLANO (dono 15/12 15:15 e 17:14) — a porta do app para o LfMesaServico.
// Copiado para android/app/src/main/java/com/lafouch/app/ pelo tools/patch-android-impressora.py (o lugar dos plugins do app).
// Só o LaFouch Teste chama (src/nucleo/teste-ao-vivo.js, tvServico): liga() quando a mesa abre ou o app volta com ela aberta;
// desliga() quando ela acaba ("Parar o teste", mesa fechada, terminada); estado() diz se o serviço vive.
// A PÁGINA ACORDADA (15/12 23:04, provado no celular do dono: o aviso "Mesa aberta" estava lá havia 20 min e nenhuma ordem voltou com o
// app fora da frente): o serviço mantém o APP vivo, mas quem cumpre as ordens é a PÁGINA (a ronda, os toques, a foto), e o Android
// trata a página escondida como parada (o motor dela perde a vez e os relógios param). Com a mesa aberta: (1) o motor da página fica
// IMPORTANTE mesmo escondido (setRendererPriorityPolicy) e (2) ao sair da frente (parou) a página é avisada de que continua visível
// (dispatchWindowVisibilityChanged) — o jeito conhecido dos apps de página que trabalham em segundo plano. Sem mesa, nada disso roda.

import android.content.Intent;
import android.os.Build;
import android.view.View;
import android.webkit.WebView;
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
            importante(true);
            JSObject o = new JSObject(); o.put("ligada", true); call.resolve(o);
        } catch (Exception e) { call.reject("a mesa em segundo plano não ligou: " + e.getMessage()); }
    }

    // o motor da página: importante mesmo escondido enquanto a mesa vive; sem mesa, volta ao normal do Android (pode ceder a vez)
    private void importante(final boolean sim) {
        if (Build.VERSION.SDK_INT < Build.VERSION_CODES.O) return;
        final WebView w = getBridge().getWebView();
        w.post(new Runnable() { public void run() {
            try { w.setRendererPriorityPolicy(WebView.RENDERER_PRIORITY_IMPORTANT, !sim); } catch (Exception e) { /* segue como estava */ }
        } });
    }

    // o app saiu da frente (outra tela, tela apagada) com a mesa aberta: a página continua "visível" para o motor dela
    @Override
    protected void handleOnStop() {
        super.handleOnStop();
        if (LfMesaServico.vivo == null) return;
        final WebView w = getBridge().getWebView();
        w.postDelayed(new Runnable() { public void run() {
            try { if (LfMesaServico.vivo != null) w.dispatchWindowVisibilityChanged(View.VISIBLE); } catch (Exception e) { /* segue */ }
        } }, 800);
    }

    @PluginMethod
    public void desliga(PluginCall call) {
        getContext().stopService(new Intent(getContext(), LfMesaServico.class));
        importante(false);
        JSObject o = new JSObject(); o.put("ligada", false); call.resolve(o);
    }

    @PluginMethod
    public void estado(PluginCall call) { responde(call); }
}
