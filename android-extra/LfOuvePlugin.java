package com.lafouch.app;

// O OUVIDO do modo conversa no aplicativo (conserto 10/12/2026, dono: "apertar [o microfone] fecha o app").
// O reconhecimento de fala do navegador não existe dentro de aplicativo Android (WebView); aqui quem ouve é o próprio Android
// (android.speech.SpeechRecognizer), com a permissão do microfone pedida do jeito do Android.
// Copiado para android/app/src/main/java/com/lafouch/app/ pelo tools/patch-android-impressora.py (o lugar dos plugins do app).
// Quem chama: src/nucleo/conversa.js (cvOuvidoApp). O contrato:
//   disponivel() → {sim}            o aparelho tem reconhecimento de fala?
//   liga({lingua}) / desliga()      ouve sem parar até desligar (o Android fecha a cada frase: aqui reabre sozinho)
//   eventos: parcial {texto} · final {texto} · nivel {n: 0–1} · erro {motivo: permissao | parou}

import android.Manifest;
import android.content.Intent;
import android.os.Bundle;
import android.os.Handler;
import android.os.Looper;
import android.speech.RecognitionListener;
import android.speech.RecognizerIntent;
import android.speech.SpeechRecognizer;

import com.getcapacitor.JSObject;
import com.getcapacitor.PermissionState;
import com.getcapacitor.Plugin;
import com.getcapacitor.PluginCall;
import com.getcapacitor.PluginMethod;
import com.getcapacitor.annotation.CapacitorPlugin;
import com.getcapacitor.annotation.Permission;
import com.getcapacitor.annotation.PermissionCallback;

import java.util.ArrayList;

@CapacitorPlugin(name = "LfOuve", permissions = { @Permission(alias = "mic", strings = { Manifest.permission.RECORD_AUDIO }) })
public class LfOuvePlugin extends Plugin implements RecognitionListener {

    private static final int ERROS_SEGUIDOS = 5;   // tantos erros sem ouvir nada = para e avisa (não fica tentando para sempre)

    private final Handler mao = new Handler(Looper.getMainLooper());
    private SpeechRecognizer sr;
    private boolean ligado = false;
    private String lingua = "pt-BR";
    private int erros = 0;

    @PluginMethod
    public void disponivel(PluginCall call) {
        JSObject r = new JSObject();
        r.put("sim", SpeechRecognizer.isRecognitionAvailable(getContext()));
        call.resolve(r);
    }

    @PluginMethod
    public void liga(PluginCall call) {
        if (getPermissionState("mic") != PermissionState.GRANTED) {
            requestPermissionForAlias("mic", call, "micPronto");
            return;
        }
        comeca(call);
    }

    @PermissionCallback
    private void micPronto(PluginCall call) {
        if (getPermissionState("mic") == PermissionState.GRANTED) comeca(call);
        else call.reject("sem permissão para o microfone", "NEGADO");
    }

    private void comeca(PluginCall call) {
        final String l = call.getString("lingua", "pt-BR");
        mao.post(() -> {
            try {
                if (!SpeechRecognizer.isRecognitionAvailable(getContext())) { call.reject("este aparelho não tem reconhecimento de fala", "SEM_OUVIDO"); return; }
                lingua = l; ligado = true; erros = 0;
                escuta();
                call.resolve();
            } catch (Exception e) {
                ligado = false;
                call.reject("ouvir: " + e.getMessage());
            }
        });
    }

    @PluginMethod
    public void desliga(PluginCall call) {
        mao.post(() -> { solta(); call.resolve(); });
    }

    // só na linha principal (o SpeechRecognizer exige)
    private void escuta() {
        if (!ligado) return;
        if (sr == null) {
            sr = SpeechRecognizer.createSpeechRecognizer(getContext());
            sr.setRecognitionListener(this);
        }
        Intent i = new Intent(RecognizerIntent.ACTION_RECOGNIZE_SPEECH);
        i.putExtra(RecognizerIntent.EXTRA_LANGUAGE_MODEL, RecognizerIntent.LANGUAGE_MODEL_FREE_FORM);
        i.putExtra(RecognizerIntent.EXTRA_LANGUAGE, lingua);
        i.putExtra(RecognizerIntent.EXTRA_PARTIAL_RESULTS, true);
        i.putExtra(RecognizerIntent.EXTRA_MAX_RESULTS, 1);
        i.putExtra(RecognizerIntent.EXTRA_CALLING_PACKAGE, getContext().getPackageName());
        sr.startListening(i);
    }

    private void solta() {
        ligado = false;
        mao.removeCallbacksAndMessages(null);
        if (sr != null) {
            try { sr.cancel(); sr.destroy(); } catch (Exception e) { /* já estava solto */ }
            sr = null;
        }
    }

    private void avisa(String evento, String chave, Object valor) {
        JSObject o = new JSObject();
        o.put(chave, valor);
        notifyListeners(evento, o);
    }

    private String primeira(Bundle b) {
        ArrayList<String> L = b == null ? null : b.getStringArrayList(SpeechRecognizer.RESULTS_RECOGNITION);
        return L == null || L.isEmpty() || L.get(0) == null ? "" : L.get(0);
    }

    @Override
    protected void handleOnDestroy() { solta(); }

    // ---- o que o Android conta enquanto ouve ----
    @Override public void onReadyForSpeech(Bundle params) { }
    @Override public void onBeginningOfSpeech() { }
    @Override public void onBufferReceived(byte[] buffer) { }
    @Override public void onEndOfSpeech() { }
    @Override public void onEvent(int eventType, Bundle params) { }

    @Override
    public void onRmsChanged(float rmsdB) {   // o volume da voz (mais ou menos de −2 a 10 dB) → 0–1, para o globo da Stella
        if (!ligado) return;
        double n = Math.max(0, Math.min(1, (rmsdB + 2) / 12.0));
        avisa("nivel", "n", n);
    }

    @Override
    public void onPartialResults(Bundle partialResults) {
        if (!ligado) return;
        String t = primeira(partialResults);
        if (!t.isEmpty()) avisa("parcial", "texto", t);
    }

    @Override
    public void onResults(Bundle results) {
        if (!ligado) return;
        erros = 0;
        avisa("final", "texto", primeira(results));
        mao.post(this::escuta);   // o Android fecha a cada frase: reabre e continua ouvindo
    }

    @Override
    public void onError(int error) {
        if (!ligado) return;
        if (error == SpeechRecognizer.ERROR_INSUFFICIENT_PERMISSIONS) { solta(); avisa("erro", "motivo", "permissao"); return; }
        // silêncio ou "não entendi" não são defeito: continua ouvindo; o resto conta, e depois de vários seguidos para e avisa
        boolean silencio = error == SpeechRecognizer.ERROR_NO_MATCH || error == SpeechRecognizer.ERROR_SPEECH_TIMEOUT;
        if (!silencio && ++erros >= ERROS_SEGUIDOS) { solta(); avisa("erro", "motivo", "parou"); return; }
        if (sr != null) { try { sr.cancel(); } catch (Exception e) { /* segue */ } }
        mao.postDelayed(this::escuta, 400);
    }
}
