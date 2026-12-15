package com.lafouch.app;
// A MESA ABERTA EM SEGUNDO PLANO (dono 15/12 15:15: "você tira a limitação de que se o app fica em segundo plano você continua na mesa,
// se eu quiser parar o teste tudo que eu preciso fazer é apertar o botão parar teste" · 17:14: "só a questão do segundo plano").
// Copiado para android/app/src/main/java/com/lafouch/app/ pelo tools/patch-android-impressora.py (o lugar dos plugins do app).
// Enquanto a mesa do teste vive, este serviço em primeiro plano (o aviso fixo "Mesa aberta") diz ao Android que o app está trabalhando
// com o dono sabendo: o sistema não congela o app quando ele sai da frente ou a tela apaga, e a página segue lendo as ordens da sala
// (a ronda de src/nucleo/teste-ao-vivo.js). O bloqueio parcial segura o processador acordado; a tela pode apagar. Não lê nem grava
// nada: só mantém o app vivo. Liga e desliga pelo LfMesaPlugin (a mesa abre → liga; "Parar o teste"/mesa fechada → desliga).
// Só o LaFouch Teste chama.

import android.app.Notification;
import android.app.NotificationChannel;
import android.app.NotificationManager;
import android.app.PendingIntent;
import android.app.Service;
import android.content.Context;
import android.content.Intent;
import android.content.pm.ServiceInfo;
import android.os.Build;
import android.os.IBinder;
import android.os.PowerManager;

public class LfMesaServico extends Service {
    static LfMesaServico vivo;
    private PowerManager.WakeLock acordado;

    @Override public IBinder onBind(Intent i) { return null; }

    @Override public int onStartCommand(Intent i, int flags, int id) {
        if (vivo == null) {
            vivo = this;
            String canal = "lf_mesa";
            NotificationManager nm = (NotificationManager) getSystemService(Context.NOTIFICATION_SERVICE);
            Notification.Builder b;
            if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.O) {
                nm.createNotificationChannel(new NotificationChannel(canal, "Mesa aberta", NotificationManager.IMPORTANCE_LOW));
                b = new Notification.Builder(this, canal);
            } else b = new Notification.Builder(this);
            Intent abre = getPackageManager().getLaunchIntentForPackage(getPackageName());   // tocar no aviso = voltar ao app
            PendingIntent pi = abre == null ? null : PendingIntent.getActivity(this, 0, abre, PendingIntent.FLAG_UPDATE_CURRENT | PendingIntent.FLAG_IMMUTABLE);
            Notification n = b.setContentTitle("Mesa aberta").setContentText("O teste segue com o app em segundo plano. Para acabar: Parar o teste.")
                .setSmallIcon(android.R.drawable.presence_online).setOngoing(true).setContentIntent(pi).build();
            if (Build.VERSION.SDK_INT >= 34) startForeground(7318, n, ServiceInfo.FOREGROUND_SERVICE_TYPE_SPECIAL_USE);
            else startForeground(7318, n);
            PowerManager pm = (PowerManager) getSystemService(Context.POWER_SERVICE);
            acordado = pm.newWakeLock(PowerManager.PARTIAL_WAKE_LOCK, "lafouch:mesa");
            acordado.setReferenceCounted(false); acordado.acquire();
        }
        return START_NOT_STICKY;   // se o sistema o derrubar, não volta sozinho sem a página: a mesa religa ao abrir o app (tvVolta)
    }

    @Override public void onDestroy() {
        if (acordado != null && acordado.isHeld()) acordado.release();
        if (vivo == this) vivo = null;
        super.onDestroy();
    }
}
