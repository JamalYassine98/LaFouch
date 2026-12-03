#!/usr/bin/env python3
"""Canal de teste, fatia 3 (28/11, work/ideias/COMO-FAZER-CANAL-DE-TESTE.md, opção A): o MESMO projeto Android gera os DOIS apps.
  oficial = com.lafouch.app (como sempre)
  teste   = com.lafouch.app.teste — instala AO LADO do oficial (outro armazenamento), nome "LaFouch Teste", ícone com a marca T e
            abre o app no endereço interno https://lafouch-teste: é por ele que o src/nucleo/canal.js sabe que é o teste
            (o pacote do app é o mesmo nos dois).
O sabor do teste chama-se SABOR ("ensaio"): o Android Gradle proíbe sabor que comece com "test" (03/12, o APK do PC parou nisso).
Quem compila pergunta o nome aqui (um lugar só): `python3 tools/patch-android-canal.py --sabor` → assemble<Sabor>Debug e
app/build/outputs/apk/<sabor>/debug/app-<sabor>-debug.apk.
Roda DEPOIS do `npx cap sync android` (o sync reescreve a configuração do main; a do teste mora em src/<sabor>/ e fica).
Uso: python3 tools/patch-android-canal.py android"""
import json, os, re, sys

SABOR = 'ensaio'  # o sabor do LaFouch Teste (nunca começa com "test": o Gradle recusa)
if sys.argv[1:] == ['--sabor']: print(SABOR); sys.exit(0)
from PIL import Image, ImageDraw, ImageFont
A = sys.argv[1]
APP = os.path.join(A, 'app')
MAIN, TESTE = os.path.join(APP, 'src', 'main'), os.path.join(APP, 'src', SABOR)
NOME, ID, HOST = 'LaFouch Teste', 'com.lafouch.app.teste', 'lafouch-teste'
COR = (0x94, 0x3d, 0x6f, 255)  # cor oficial da marca (#943d6f)

# 1) dois sabores no build.gradle (um lugar só para os dois apps)
g = os.path.join(APP, 'build.gradle')
s = open(g).read()
if 'productFlavors' not in s:
    s = s.replace('android {', 'android {\n    flavorDimensions "canal"\n    productFlavors {\n        oficial { dimension "canal" }\n        ' + SABOR + ' { dimension "canal"; applicationIdSuffix ".teste" }\n    }', 1)
    open(g, 'w').write(s)

# 2) nome do app de teste (as mesmas chaves do strings.xml do main)
m = open(os.path.join(MAIN, 'res', 'values', 'strings.xml')).read()
troca = {'app_name': NOME, 'title_activity_main': NOME, 'package_name': ID, 'custom_url_scheme': ID}
itens = ''.join('    <string name="%s">%s</string>\n' % (k, v) for k, v in troca.items() if 'name="%s"' % k in m)
os.makedirs(os.path.join(TESTE, 'res', 'values'), exist_ok=True)
open(os.path.join(TESTE, 'res', 'values', 'strings.xml'), 'w').write('<?xml version="1.0" encoding="utf-8"?>\n<resources>\n' + itens + '</resources>\n')

# 3) configuração do Capacitor do teste: outro id e o endereço interno https://lafouch-teste
c = json.load(open(os.path.join(MAIN, 'assets', 'capacitor.config.json')))
c['appId'], c['appName'] = ID, NOME
c.setdefault('server', {})['hostname'] = HOST
os.makedirs(os.path.join(TESTE, 'assets'), exist_ok=True)
json.dump(c, open(os.path.join(TESTE, 'assets', 'capacitor.config.json'), 'w'), indent=2)

# 4) ícone com a marca T (círculo na cor da marca, T branco), para nunca confundir os dois apps
def fonte(px):
    for f in ('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', '/usr/share/fonts/dejavu/DejaVuSans-Bold.ttf'):
        if os.path.exists(f): return ImageFont.truetype(f, px)
    return ImageFont.load_default(size=px)
def marca(src, dst, adaptativo):
    im = Image.open(src).convert('RGBA'); w, h = im.size
    r = int(w * (0.17 if adaptativo else 0.22))           # no adaptativo fica dentro da área segura (66% do meio)
    cx, cy = (int(w * 0.68), int(h * 0.68)) if adaptativo else (w - r - 1, h - r - 1)
    d = ImageDraw.Draw(im)
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=COR, outline=(255, 255, 255, 255), width=max(1, r // 8))
    f = fonte(int(r * 1.3)); bb = d.textbbox((0, 0), 'T', font=f)
    d.text((cx - (bb[0] + bb[2]) / 2, cy - (bb[1] + bb[3]) / 2), 'T', font=f, fill=(255, 255, 255, 255))
    os.makedirs(os.path.dirname(dst), exist_ok=True); im.save(dst)
n = 0
for d in sorted(os.listdir(os.path.join(MAIN, 'res'))):
    if not d.startswith('mipmap-') or d.endswith('anydpi-v26'): continue
    for f in ('ic_launcher.png', 'ic_launcher_round.png', 'ic_launcher_foreground.png'):
        p = os.path.join(MAIN, 'res', d, f)
        if os.path.exists(p): marca(p, os.path.join(TESTE, 'res', d, f), f == 'ic_launcher_foreground.png'); n += 1
print('canal teste: sabor %s · sabores' % SABOR + ' no build.gradle · nome "%s" · id %s · endereço https://%s · %d ícones com a marca T' % (NOME, ID, HOST, n))
