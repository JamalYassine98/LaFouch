package com.lafouch.app;

// A SUA TELA AO VIVO (esboço aprovado pelo dono 13/12 15:25/16:16: work/esbocos/tela-ao-vivo/ESBOCO.md) — o serviço que grava.
// Copiado para android/app/src/main/java/com/lafouch/app/ pelo tools/patch-android-impressora.py (o lugar dos plugins do app).
// O Android exige um serviço em primeiro plano (o aviso na barra) enquanto a tela é gravada (MediaProjection, Android 14+:
// FOREGROUND_SERVICE_MEDIA_PROJECTION). Ele grava a tela inteira em vídeo pelo codificador do próprio celular (H.264, 30 quadros/s,
// leve na bateria) e guarda só os ÚLTIMOS 20 s num anel na memória; mp4() monta esses 20 s num arquivo quando o Argus pede.
// Para sozinho: o dono toca em PARAR, fecha o app, ou 10 min sem o Argus pedir de novo (renova()).

import android.app.Notification;
import android.app.NotificationChannel;
import android.app.NotificationManager;
import android.app.Service;
import android.content.Context;
import android.content.Intent;
import android.content.pm.ServiceInfo;
import android.hardware.display.DisplayManager;
import android.hardware.display.VirtualDisplay;
import android.media.MediaCodec;
import android.media.MediaCodecInfo;
import android.media.MediaFormat;
import android.media.MediaMuxer;
import android.media.projection.MediaProjection;
import android.media.projection.MediaProjectionManager;
import android.os.Build;
import android.os.Handler;
import android.os.IBinder;
import android.os.Looper;
import android.util.DisplayMetrics;
import android.view.Surface;
import android.view.WindowManager;

import java.io.File;
import java.nio.ByteBuffer;
import java.util.ArrayList;

public class LfTelaServico extends Service {

    static volatile LfTelaServico vivo = null;   // o plugin fala com o serviço que está gravando (um só)
    static final long ANEL_US = 20_000_000L;     // os últimos 20 s
    static final long SEM_PEDIDO_MS = 10 * 60 * 1000L;   // 10 min sem o Argus pedir de novo = para

    private MediaProjection mp;
    private VirtualDisplay vd;
    private MediaCodec cod;
    private MediaFormat formato;
    private Thread laco;
    private volatile boolean gravando;
    private volatile long ultimoPedido;
    private final ArrayList<Amostra> anel = new ArrayList<>();
    private final Handler relogio = new Handler(Looper.getMainLooper());

    static class Amostra {
        final long t; final int flags; final byte[] dados;
        Amostra(long t, int flags, byte[] dados) { this.t = t; this.flags = flags; this.dados = dados; }
        boolean chave() { return (flags & MediaCodec.BUFFER_FLAG_KEY_FRAME) != 0; }
    }

    @Override public IBinder onBind(Intent i) { return null; }

    @Override
    public int onStartCommand(Intent intent, int flags, int startId) {
        if (intent == null || gravando) return START_NOT_STICKY;
        primeiroPlano();
        try {
            MediaProjectionManager mpm = (MediaProjectionManager) getSystemService(Context.MEDIA_PROJECTION_SERVICE);
            mp = mpm.getMediaProjection(intent.getIntExtra("codigo", 0), (Intent) intent.getParcelableExtra("dados"));
            if (mp == null) { para(); return START_NOT_STICKY; }
            mp.registerCallback(new MediaProjection.Callback() { @Override public void onStop() { para(); } }, relogio);   // o Android parou (o dono no aviso): paramos junto
            DisplayMetrics dm = new DisplayMetrics();
            ((WindowManager) getSystemService(Context.WINDOW_SERVICE)).getDefaultDisplay().getRealMetrics(dm);
            float k = Math.min(1f, 720f / dm.widthPixels);   // até 720 de largura (nítido para ler a tela; leve)
            int w = Math.round(dm.widthPixels * k) / 2 * 2, h = Math.round(dm.heightPixels * k) / 2 * 2;
            MediaFormat f = MediaFormat.createVideoFormat(MediaFormat.MIMETYPE_VIDEO_AVC, w, h);
            f.setInteger(MediaFormat.KEY_COLOR_FORMAT, MediaCodecInfo.CodecCapabilities.COLOR_FormatSurface);
            f.setInteger(MediaFormat.KEY_BIT_RATE, 2_500_000);
            f.setInteger(MediaFormat.KEY_FRAME_RATE, 30);
            f.setInteger(MediaFormat.KEY_I_FRAME_INTERVAL, 1);   // um quadro-chave por segundo: o anel corta certinho
            cod = MediaCodec.createEncoderByType(MediaFormat.MIMETYPE_VIDEO_AVC);
            cod.configure(f, null, null, MediaCodec.CONFIGURE_FLAG_ENCODE);
            Surface sup = cod.createInputSurface();
            cod.start();
            vd = mp.createVirtualDisplay("LaFouchTela", w, h, dm.densityDpi, DisplayManager.VIRTUAL_DISPLAY_FLAG_AUTO_MIRROR, sup, null, null);
            gravando = true; ultimoPedido = System.currentTimeMillis(); vivo = this;
            laco = new Thread(this::esvazia, "lf-tela"); laco.start();
            relogio.postDelayed(this::confereSilencio, 30_000);
        } catch (Exception e) {
            para();
        }
        return START_NOT_STICKY;
    }

    private void primeiroPlano() {
        String canal = "lf_tela";
        NotificationManager nm = (NotificationManager) getSystemService(Context.NOTIFICATION_SERVICE);
        Notification.Builder b;
        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.O) {
            nm.createNotificationChannel(new NotificationChannel(canal, "Argus vendo a sua tela", NotificationManager.IMPORTANCE_LOW));
            b = new Notification.Builder(this, canal);
        } else b = new Notification.Builder(this);
        Notification n = b.setContentTitle("Argus vendo a sua tela").setContentText("Para pelo PARAR no topo do app.")
            .setSmallIcon(android.R.drawable.presence_video_online).setOngoing(true).build();
        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.Q) startForeground(7317, n, ServiceInfo.FOREGROUND_SERVICE_TYPE_MEDIA_PROJECTION);
        else startForeground(7317, n);
    }

    private void esvazia() {   // o codificador → o anel (só os últimos 20 s, cortados num quadro-chave)
        MediaCodec.BufferInfo bi = new MediaCodec.BufferInfo();
        while (gravando) {
            int i;
            try { i = cod.dequeueOutputBuffer(bi, 100_000); } catch (Exception e) { break; }
            if (i == MediaCodec.INFO_OUTPUT_FORMAT_CHANGED) { synchronized (anel) { formato = cod.getOutputFormat(); } continue; }
            if (i < 0) continue;
            ByteBuffer bb = cod.getOutputBuffer(i);
            if (bb != null && bi.size > 0 && (bi.flags & MediaCodec.BUFFER_FLAG_CODEC_CONFIG) == 0) {
                byte[] d = new byte[bi.size]; bb.position(bi.offset); bb.get(d);
                synchronized (anel) {
                    anel.add(new Amostra(bi.presentationTimeUs, bi.flags, d));
                    long corte = bi.presentationTimeUs - ANEL_US; int ultimaChave = -1;
                    for (int k = 0; k < anel.size() && anel.get(k).t <= corte; k++) if (anel.get(k).chave()) ultimaChave = k;
                    if (ultimaChave > 0) anel.subList(0, ultimaChave).clear();
                }
            }
            try { cod.releaseOutputBuffer(i, false); } catch (Exception e) { break; }
        }
    }

    /** os últimos 20 s num MP4 (o arquivo no cache do app) — null se ainda não há vídeo */
    File mp4() throws Exception {
        ArrayList<Amostra> c; MediaFormat f;
        synchronized (anel) { c = new ArrayList<>(anel); f = formato; }
        int ini = 0; while (ini < c.size() && !c.get(ini).chave()) ini++;
        if (f == null || ini >= c.size()) return null;
        File arq = new File(getCacheDir(), "lf-tela.mp4");
        MediaMuxer mx = new MediaMuxer(arq.getAbsolutePath(), MediaMuxer.OutputFormat.MUXER_OUTPUT_MPEG_4);
        int tr = mx.addTrack(f); mx.start();
        MediaCodec.BufferInfo bi = new MediaCodec.BufferInfo(); long t0 = c.get(ini).t;
        for (int k = ini; k < c.size(); k++) {
            Amostra a = c.get(k);
            bi.set(0, a.dados.length, a.t - t0, a.chave() ? MediaCodec.BUFFER_FLAG_KEY_FRAME : 0);
            mx.writeSampleData(tr, ByteBuffer.wrap(a.dados), bi);
        }
        mx.stop(); mx.release();
        return arq;
    }

    void renova() { ultimoPedido = System.currentTimeMillis(); }

    private void confereSilencio() {
        if (!gravando) return;
        if (System.currentTimeMillis() - ultimoPedido > SEM_PEDIDO_MS) { para(); return; }
        relogio.postDelayed(this::confereSilencio, 30_000);
    }

    synchronized void para() {
        gravando = false; vivo = null;
        try { if (vd != null) vd.release(); } catch (Exception e) { }
        try { if (cod != null) { cod.stop(); cod.release(); } } catch (Exception e) { }
        try { if (mp != null) mp.stop(); } catch (Exception e) { }
        vd = null; cod = null; mp = null;
        synchronized (anel) { anel.clear(); }
        try { stopForeground(true); } catch (Exception e) { }
        stopSelf();
    }

    @Override public void onDestroy() { if (gravando) para(); super.onDestroy(); }
    @Override public void onTaskRemoved(Intent i) { para(); super.onTaskRemoved(i); }   // o dono fechou o app: para
}
