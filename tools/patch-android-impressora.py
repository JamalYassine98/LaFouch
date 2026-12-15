#!/usr/bin/env python3
"""Instala o plugin das impressoras térmicas (LfPrinter) no projeto Android gerado pelo `npx cap add android`.
- copia android-extra/LfPrinterPlugin.java para o pacote com.lafouch.app
- registra o plugin na MainActivity
- acrescenta as permissões de Bluetooth e rede no AndroidManifest
Uso: python3 tools/patch-android-impressora.py android"""
import os, re, shutil, sys

andr = sys.argv[1] if len(sys.argv) > 1 else 'android'
pkg = os.path.join(andr, 'app/src/main/java/com/lafouch/app')
os.makedirs(pkg, exist_ok=True)
shutil.copy('android-extra/LfPrinterPlugin.java', os.path.join(pkg, 'LfPrinterPlugin.java'))
shutil.copy('android-extra/LfSharePlugin.java', os.path.join(pkg, 'LfSharePlugin.java'))  # v427: compartilhar direto no app
shutil.copy('android-extra/LfInstallPlugin.java', os.path.join(pkg, 'LfInstallPlugin.java'))  # S334: instalar o APK novo de dentro do app
for f in ('LfBarsPlugin.java', 'LfFotoPlugin.java', 'LfOuvePlugin.java', 'LfTelaPlugin.java', 'LfTelaServico.java', 'LfMesaPlugin.java', 'LfMesaServico.java'):  # v464: barras do Android no tema (o LfNotif do PIX pelo Nubank saiu na v633) · v647: a foto da tela do Teste ao vivo · 14/12: a sua tela ao vivo (LfTela)
    shutil.copy('android-extra/' + f, os.path.join(pkg, f))

# MainActivity: registerPlugin antes do super.onCreate
ma = os.path.join(pkg, 'MainActivity.java')
s = open(ma).read()
if 'LfPrinterPlugin' not in s:
    if 'onCreate' in s:
        s = re.sub(r'(public void onCreate\([^)]*\)\s*\{)', r'\1\n        registerPlugin(LfPrinterPlugin.class);', s, count=1)
    else:
        s = re.sub(r'(public class MainActivity extends BridgeActivity\s*\{)',
                   r'\1\n    @Override\n    public void onCreate(android.os.Bundle savedInstanceState) {\n        registerPlugin(LfPrinterPlugin.class);\n        super.onCreate(savedInstanceState);\n    }\n', s, count=1)
    open(ma, 'w').write(s)
assert 'registerPlugin(LfPrinterPlugin.class)' in s, 'MainActivity sem o plugin'
if 'LfSharePlugin' not in s:
    s = s.replace('registerPlugin(LfPrinterPlugin.class);', 'registerPlugin(LfPrinterPlugin.class);\n        registerPlugin(LfSharePlugin.class);', 1)
    open(ma, 'w').write(s)
assert 'registerPlugin(LfSharePlugin.class)' in s, 'MainActivity sem o LfShare'
if 'LfBarsPlugin' not in s:
    s = s.replace('registerPlugin(LfSharePlugin.class);', 'registerPlugin(LfSharePlugin.class);\n        registerPlugin(LfBarsPlugin.class);', 1)
    open(ma, 'w').write(s)
assert 'registerPlugin(LfBarsPlugin.class)' in s, 'MainActivity sem o LfBars'
if 'LfInstallPlugin' not in s:
    s = s.replace('registerPlugin(LfBarsPlugin.class);', 'registerPlugin(LfBarsPlugin.class);\n        registerPlugin(LfInstallPlugin.class);', 1)
    open(ma, 'w').write(s)
assert 'registerPlugin(LfInstallPlugin.class)' in s, 'MainActivity sem o LfInstall'
if 'LfFotoPlugin' not in s:  # v647 (Fila 123): a foto da tela, só o LaFouch Teste chama
    s = s.replace('registerPlugin(LfInstallPlugin.class);', 'registerPlugin(LfInstallPlugin.class);\n        registerPlugin(LfFotoPlugin.class);', 1)
    open(ma, 'w').write(s)
assert 'registerPlugin(LfFotoPlugin.class)' in s, 'MainActivity sem o LfFoto'
if 'LfOuvePlugin' not in s:  # 10/12: o ouvido do modo conversa (o microfone do chat fechava o app)
    s = s.replace('registerPlugin(LfFotoPlugin.class);', 'registerPlugin(LfFotoPlugin.class);\n        registerPlugin(LfOuvePlugin.class);', 1)
    open(ma, 'w').write(s)
assert 'registerPlugin(LfOuvePlugin.class)' in s, 'MainActivity sem o LfOuve'
if 'LfTelaPlugin' not in s:  # 14/12 (aprovado 13/12 15:25/16:16): a sua tela ao vivo — o vídeo da tela pelo Android, só o LaFouch Teste chama
    s = s.replace('registerPlugin(LfOuvePlugin.class);', 'registerPlugin(LfOuvePlugin.class);\n        registerPlugin(LfTelaPlugin.class);', 1)
    open(ma, 'w').write(s)
assert 'registerPlugin(LfTelaPlugin.class)' in s, 'MainActivity sem o LfTela'
if 'LfMesaPlugin' not in s:  # 15/12 (dono 15:15 e 17:14): a mesa aberta em segundo plano — o serviço que mantém o app acordado, só o LaFouch Teste chama
    s = s.replace('registerPlugin(LfTelaPlugin.class);', 'registerPlugin(LfTelaPlugin.class);\n        registerPlugin(LfMesaPlugin.class);', 1)
    open(ma, 'w').write(s)
assert 'registerPlugin(LfMesaPlugin.class)' in s, 'MainActivity sem o LfMesa'

# Permissões
mf = os.path.join(andr, 'app/src/main/AndroidManifest.xml')
m = open(mf).read()
perms = [
    '<uses-permission android:name="android.permission.BLUETOOTH" android:maxSdkVersion="30" />',
    '<uses-permission android:name="android.permission.BLUETOOTH_ADMIN" android:maxSdkVersion="30" />',
    '<uses-permission android:name="android.permission.ACCESS_FINE_LOCATION" android:maxSdkVersion="30" />',
    '<uses-permission android:name="android.permission.BLUETOOTH_SCAN" android:usesPermissionFlags="neverForLocation" />',
    '<uses-permission android:name="android.permission.BLUETOOTH_CONNECT" />',
    '<uses-permission android:name="android.permission.ACCESS_NETWORK_STATE" />',
    '<uses-permission android:name="android.permission.ACCESS_WIFI_STATE" />',
    '<uses-permission android:name="android.permission.REQUEST_INSTALL_PACKAGES" />',  # S334: abrir o instalador com o APK novo
    '<uses-feature android:name="android.hardware.bluetooth" android:required="false" />',
    '<uses-permission android:name="android.permission.RECORD_AUDIO" />',  # 10/12: o microfone do modo conversa (LfOuve)
    '<uses-feature android:name="android.hardware.microphone" android:required="false" />',
    '<uses-permission android:name="android.permission.FOREGROUND_SERVICE" />',  # 14/12: a sua tela ao vivo (o serviço que grava, LfTelaServico)
    '<uses-permission android:name="android.permission.FOREGROUND_SERVICE_MEDIA_PROJECTION" />',  # o Android 14 exige o tipo do serviço
    '<uses-permission android:name="android.permission.FOREGROUND_SERVICE_SPECIAL_USE" />',  # 15/12: a mesa aberta em segundo plano (LfMesaServico)
    '<uses-permission android:name="android.permission.WAKE_LOCK" />',  # o processador acordado enquanto a mesa vive (a tela pode apagar)
]
add = [p for p in perms if re.search(r'android:name="([^"]+)"', p).group(1) not in m]
if add:
    m = m.replace('<application', '\n    '.join(add) + '\n    <application', 1)
    open(mf, 'w').write(m)
# 14/12: o serviço que grava a tela (o Android exige declarar, com o tipo mediaProjection)
if 'LfTelaServico' not in m:
    m = m.replace('</application>', '    <service android:name=".LfTelaServico" android:exported="false" android:foregroundServiceType="mediaProjection" />\n    </application>', 1)
    open(mf, 'w').write(m)
assert 'LfTelaServico' in m, 'manifesto sem o serviço da tela'
# 15/12: o serviço da mesa aberta em segundo plano (tipo "uso especial": o Android 14 pede o tipo e a frase do para quê)
if 'LfMesaServico' not in m:
    m = m.replace('</application>', '    <service android:name=".LfMesaServico" android:exported="false" android:foregroundServiceType="specialUse">\n'
                  '            <property android:name="android.app.PROPERTY_SPECIAL_USE_FGS_SUBTYPE" android:value="mesa de teste do laboratorio: o app segue cumprindo as ordens do teste com a tela em segundo plano" />\n'
                  '        </service>\n    </application>', 1)
    open(mf, 'w').write(m)
assert 'LfMesaServico' in m, 'manifesto sem o serviço da mesa'
# v427: o app pode ver se WhatsApp Business, WhatsApp e Instagram estão instalados (Android 11+)
if '<queries>' not in m:
    q = '<queries>\n        <package android:name="com.whatsapp.w4b" />\n        <package android:name="com.whatsapp" />\n        <package android:name="com.instagram.android" />\n        <intent>\n            <action android:name="android.speech.RecognitionService" />\n        </intent>\n    </queries>\n    '
    m = m.replace('<application', q + '<application', 1)
    open(mf, 'w').write(m)
print('LfPrinter, LfShare e LfBars instalados;', len(add), 'permissões novas')
