#!/usr/bin/env python3
"""As versões do Android do projeto, num lugar só (APP 29/11, v642). Roda logo depois do `npx cap add android`, em TODO workflow
que cria o projeto Android (o APK de verdade, o Argus no Android e os testes no celular), para todos compilarem igual.
  compileSdk 35 — a atualização ao vivo (@capgo/capacitor-updater 6.53.0, fixo no package.json) usa androidx.work 2.10, que só
                  compila contra o Android 35 (o modelo do Capacitor 6 vem com 34). As versões 6.x que ainda compilam no 34
                  conferem o pacote por CRC32, e a atualização aprovada confere pela soma sha256 (tools/pacote.js).
  minSdk 23     — a mesma atualização traz androidx.savedstate 1.4, que pede no mínimo o Android 6.0 (o modelo vem com 22).
O targetSdk fica o do Capacitor. Uso: python3 tools/patch-android-sdk.py android"""
import os, re, sys

SDK = {'compileSdkVersion': 35, 'minSdkVersion': 23}
v = os.path.join(sys.argv[1] if len(sys.argv) > 1 else 'android', 'variables.gradle')
s = open(v).read()
for nome, n in SDK.items():
    s, k = re.subn(r'(\b%s\s*=\s*)\d+' % nome, r'\g<1>%d' % n, s)
    if k != 1: sys.exit('PAROU: %s não encontrado (uma vez) em %s' % (nome, v))
open(v, 'w').write(s)
print('android: ' + ' · '.join('%s %d' % kv for kv in SDK.items()))
