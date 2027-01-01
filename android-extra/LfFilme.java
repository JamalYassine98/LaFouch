package com.lafouch.app;

// O FILME DA TELA AO VIVO (01/01/2027; circuito: visao.seuapp): recebe cada quadro da tela (LfFotoPlugin), e os entrega em pedaços, já
// comprimidos pelo próprio celular (H.264). Nenhum é pulado. Quem olha o que aconteceu neles é a visão (cerebro/visao.py), no PC e na nuvem.
//   UM PEDAÇO ACABA quando a tela para (nada novo por 150 ms: ele sai na hora), ou quando passa de 1 s com ela ainda andando.
//   O PEDAÇO COMEÇA PELO “ANTES”: a tela parada, e só depois a mudança; comprimidos juntos, a visão os compara sem ruído.
//   CADA PEDAÇO SE ABRE SOZINHO: começa por um quadro inteiro; quem chega no meio vê do pedaço em que chegou. Parada = nenhum pedaço.

import android.graphics.Bitmap;
import android.graphics.Canvas;
import android.media.MediaCodec;
import android.media.MediaCodecInfo;
import android.media.MediaFormat;
import android.os.Bundle;
import android.os.Handler;
import android.view.Surface;

import java.io.ByteArrayOutputStream;
import java.nio.ByteBuffer;
import java.util.ArrayList;
import java.util.List;

final class LfFilme extends MediaCodec.Callback {

    private static final int PAROU = 150, LONGO = 1000;            // ms
    private static final int TAXA = 8_000_000;                     // bits por segundo, no máximo, e só enquanto a tela anda

    interface Entrega { void pedaco(byte[] h264, List<Long> quando, boolean repete); }      // quando = o instante de cada quadro dele, em ms · repete = o primeiro é o último do pedaço de antes

    private final int l, a;
    private final Handler mao;                                     // a linha em que tudo isto corre
    private final Entrega entrega;
    private final MediaCodec maquina;
    private final Surface entrada;
    private final Runnable parou = this::acaba;
    private final ByteArrayOutputStream pedaco = new ByteArrayOutputStream(); private List<Long> horas = new ArrayList<>();
    private byte[] comeco = new byte[0];                           // como este celular comprime: vai na frente de cada pedaço
    private long abriu; private boolean fechado, repete, repetira;      // este pedaço, e o que vem

    LfFilme(int l, int a, Handler mao, Entrega entrega) throws java.io.IOException {
        this.l = l; this.a = a; this.mao = mao; this.entrega = entrega;
        MediaFormat f = MediaFormat.createVideoFormat(MediaFormat.MIMETYPE_VIDEO_AVC, l, a);
        f.setInteger(MediaFormat.KEY_COLOR_FORMAT, MediaCodecInfo.CodecCapabilities.COLOR_FormatSurface); f.setInteger(MediaFormat.KEY_BIT_RATE, TAXA); f.setInteger(MediaFormat.KEY_FRAME_RATE, 60);
        f.setInteger(MediaFormat.KEY_I_FRAME_INTERVAL, 3600); f.setInteger(MediaFormat.KEY_PRIORITY, 0); f.setLong(MediaFormat.KEY_REPEAT_PREVIOUS_FRAME_AFTER, 50_000);      // (repetir o último empurra para fora o que ainda está na máquina, e a tela parada fica nítida)
        maquina = MediaCodec.createEncoderByType(MediaFormat.MIMETYPE_VIDEO_AVC);
        try { maquina.setCallback(this, mao); maquina.configure(f, null, null, MediaCodec.CONFIGURE_FLAG_ENCODE); entrada = maquina.createInputSurface(); maquina.start(); }
        catch (RuntimeException e) { maquina.release(); throw e; }
    }

    /** UM QUADRO em que algo mudou, e o de antes dele (null: é o primeiro). Volta quando já foram copiados */
    void quadro(Bitmap b, Bitmap antes) {
        if (fechado) return;
        long agora = System.currentTimeMillis();
        if (abriu == 0 || agora - abriu > LONGO) { boolean parada = abriu == 0 && antes != null; repetira = parada; abriu = agora; Bundle p = new Bundle(); p.putInt(MediaCodec.PARAMETER_KEY_REQUEST_SYNC_FRAME, 0); maquina.setParameters(p); if (parada) poe(antes); }      // daqui começa outro: um quadro inteiro
        poe(b); mao.removeCallbacks(parou); mao.postDelayed(parou, PAROU);
    }

    private void poe(Bitmap b) { Canvas c = entrada.lockHardwareCanvas(); try { c.drawBitmap(b, 0, 0, null); } finally { entrada.unlockCanvasAndPost(c); } }

    private void acaba() { abriu = 0; sai(); }

    private void sai() {
        if (horas.isEmpty()) return;
        byte[] b = pedaco.toByteArray(); List<Long> h = horas; pedaco.reset(); horas = new ArrayList<>(); entrega.pedaco(b, h, repete);
    }

    @Override public void onOutputBufferAvailable(MediaCodec m, int i, MediaCodec.BufferInfo o) {
        if (fechado) return;
        ByteBuffer d = m.getOutputBuffer(i); byte[] b = new byte[o.size]; if (d != null) { d.position(o.offset); d.get(b, 0, o.size); } m.releaseOutputBuffer(i, false);
        if ((o.flags & MediaCodec.BUFFER_FLAG_CODEC_CONFIG) != 0) { comeco = b; return; }
        if ((o.flags & MediaCodec.BUFFER_FLAG_KEY_FRAME) != 0) { sai(); repete = repetira; repetira = false; pedaco.write(comeco, 0, comeco.length); }
        else if (horas.isEmpty()) return;                          // a tela parada, repetida depois que o pedaço já saiu
        pedaco.write(b, 0, b.length);
        long ha = System.nanoTime() / 1_000_000 - o.presentationTimeUs / 1000; horas.add(System.currentTimeMillis() - (ha >= 0 && ha < 5000 ? ha : 0));      // a hora em que o quadro entrou, e não a em que ficou pronto
    }
    @Override public void onInputBufferAvailable(MediaCodec m, int i) { }
    @Override public void onOutputFormatChanged(MediaCodec m, MediaFormat f) { }
    @Override public void onError(MediaCodec m, MediaCodec.CodecException e) { fechado = true; }

    void fecha() {
        if (!fechado) sai();
        fechado = true; mao.removeCallbacks(parou); try { maquina.stop(); } catch (IllegalStateException e) { /* já tinha caído */ } maquina.release(); entrada.release();
    }
}
