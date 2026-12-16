#!/bin/bash
# ARGUS · setor App · roda NO GITHUB, dentro do Android emulado: tela do tamanho do celular do dono (Xiaomi 13T: 1221×2712, 3 pontos
# por pixel = 407×904), tema $1 (claro|escuro) e a letra 1× do app (font_scale 1,0; dono 01/12 21:01: as letras maiores são só do site).
T=$1; APK=android/app/build/outputs/apk/debug/app-debug.apk; OUT=argus_android; mkdir -p $OUT
A(){ timeout 90 adb "$@"; }
sleep 45; A wait-for-device; for i in $(seq 1 40); do [ "$(A shell getprop sys.boot_completed | tr -d '\r')" = 1 ] && break; sleep 5; done; sleep 15
# as animações do sistema ficam LIGADAS, como no celular do dono (desligadas, o WebView diz "reduzir movimento" e o app desenha outro jeito)
A shell wm size 1221x2712; A shell wm density 480
FUSO=$(python3 -c "import json;print(json.load(open('work/stella/robos/argus/aparelho_dono.json'))['fuso_android_emulado'])")   # o fuso da loja (aparelho_dono.json explica)
A shell setprop persist.sys.timezone $FUSO; A shell cmd alarm set-timezone $FUSO 2>/dev/null
for i in $(seq 1 12); do sleep 8; A shell pm list packages >/dev/null 2>&1 && A install -r $APK && break; done
A shell pm grant com.lafouch.app android.permission.POST_NOTIFICATIONS
# sem internet de fora, como no simulador (dono 30/11 08:30): o aparelho segue CONECTADO (sem a faixa "sem internet" do app), mas nenhum
# nome de fora se resolve: o DNS privado aponta para um nome que não existe — vale para o WebView E para os pedidos nativos do app (câmbio
# pelo CapacitorHttp). O proxy morto de 30/11 NÃO segurava os nativos (OBRA 01/12: a La Moneda respondeu no claro e no escuro).
A shell settings put global private_dns_mode hostname; A shell settings put global private_dns_specifier argus-sem-internet.invalid
A logcat -G 16M; A logcat -c   # o registro inteiro da rodada (a trava abaixo lê os pedidos que saíram)
if [ "$T" = escuro ]; then A shell cmd uimode night yes; else A shell cmd uimode night no; fi
for L in 1.0; do
  A shell settings put system font_scale $L
  A shell am force-stop com.lafouch.app; sleep 2
  for i in $(seq 1 12); do A shell am start -W -n com.lafouch.app/.MainActivity && break; sleep 8; done; sleep 12
  ARGUS_RETRATOS=$ARGUS_RETRATOS timeout $([ "$T$L" = escuro1.0 ] && echo 3600 || echo 1500) python3 work/stella/robos/argus/setor_app/no_emulador/coleta.py $OUT $T $L || echo "coleta $T $L falhou"
done
A shell settings put global private_dns_mode off; A shell wm size reset; A shell wm density reset
A logcat -d > $OUT/$T-logcat.txt
exit 0
