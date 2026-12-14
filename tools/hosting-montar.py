#!/usr/bin/env python3
"""Monta a pasta que o Firebase Hosting publica (.hosting/), um lugar só para os dois projetos.

Roda sozinho antes de todo `firebase deploy --only hosting` (o "predeploy" do firebase.json).
O projeto vem do próprio Firebase (GCLOUD_PROJECT): lafouch-2f6bd = oficial, lafouch-teste = teste.

O que vai para o ar:
  - o app inteiro (www/: index.html, version.json, app.js, style.css, sw.js, loja/ ...);
  - apk/LaFouch-<N>.apk (oficial) ou apk/LaFouch-Teste-<N>.apk (teste): SÓ o mais novo daquele canal,
    tirado da pasta dos APKs montados no PC (LF_APKS; padrão D:\\LaFouch\\LaFouch-apks — casa.pc_lafouch —, fora do projeto);
  - apk/ultimo.json: {"n", "arquivo", "tam", "sha256"} — o app lê este para saber se há APK novo;
  - o pacote do canal (www-<v>.zip + version.json com zip e soma; no teste também sessoes.json e os esboços):
    quem faz é o `node tools/canal.js hosting <canal> .hosting` da APP (um lugar só); sem o canal.js, vai o www puro.

De onde vem o app: LF_APP=<pasta do ramo da APP> (padrão: este projeto). O www/ e o tools/canal.js saem de lá;
o firebase.json e as travas saem sempre daqui. Ex.: LF_APP=D:/Dev/LaFouch-app-hosting firebase deploy --only hosting:app --project teste

Travas:
  - OFICIAL só com LF_HOSTING_OFICIAL=sim (o dono pediu "PUBLICAR", ou a automação aprovada).
  - O Hosting troca o site INTEIRO a cada publicação: se o ar já tem um APK e aqui não há nenhum,
    a publicação apagaria o APK do ar -> para (LF_SEM_APK=sim só se for isso mesmo que se quer).
"""
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import urllib.request

RAIZ = str(next(p for p in __import__('pathlib').Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()))
sys.path.insert(0, os.path.join(RAIZ, 'work', 'stella')); import casa  # as pastas do dono no PC (casa.pc_lafouch)
APP = os.path.abspath(os.environ.get('LF_APP') or RAIZ)
ORIGEM = os.path.join(APP, 'www')
DESTINO = os.path.join(RAIZ, '.hosting')
CANAIS = {
    'lafouch-2f6bd': {'canal': 'oficial', 'apk': re.compile(r'^LaFouch-(\d+)\.apk$')},
    'lafouch-teste': {'canal': 'teste', 'apk': re.compile(r'^LaFouch-Teste-(\d+)\.apk$')},
}


def para(msg):
    print('hosting-montar: PAROU — ' + msg, file=sys.stderr)
    sys.exit(1)


def apk_mais_novo(rx):
    pasta = os.environ.get('LF_APKS') or casa.pc_lafouch('LaFouch-apks')
    if not os.path.isdir(pasta):
        return None
    achados = []
    for nome in os.listdir(pasta):
        m = rx.match(nome)
        caminho = os.path.join(pasta, nome)
        if m and os.path.isfile(caminho) and os.path.getsize(caminho) > 1000000:
            achados.append((int(m.group(1)), nome, caminho))
    return max(achados) if achados else None


def ar_tem_apk(projeto):
    try:
        with urllib.request.urlopen('https://%s.web.app/apk/ultimo.json' % projeto, timeout=15) as r:
            return r.status == 200 and bool(json.loads(r.read().decode('utf-8')).get('arquivo'))
    except Exception:
        return False


def pacote(canal):
    canal_js = os.path.join(APP, 'tools', 'canal.js')
    if not os.path.isfile(canal_js):
        print('hosting-montar: sem tools/canal.js em %s (o www puro, sem zip/soma)' % APP)
        return
    r = subprocess.run(['node', canal_js, 'hosting', canal, DESTINO], cwd=APP)
    if r.returncode != 0:
        para('o canal.js não montou o pacote do %s (o app recusaria este version.json)' % canal)


def sha256(caminho):
    h = hashlib.sha256()
    with open(caminho, 'rb') as f:
        for bloco in iter(lambda: f.read(1 << 20), b''):
            h.update(bloco)
    return h.hexdigest()


def main():
    projeto = os.environ.get('GCLOUD_PROJECT', '')
    if projeto not in CANAIS:
        para('projeto desconhecido (%r); só lafouch-2f6bd ou lafouch-teste' % projeto)
    c = CANAIS[projeto]
    if c['canal'] == 'oficial' and os.environ.get('LF_HOSTING_OFICIAL') != 'sim':
        para('o OFICIAL só com LF_HOSTING_OFICIAL=sim (PUBLICAR do dono ou a automação aprovada)')
    if not os.path.isfile(os.path.join(ORIGEM, 'version.json')):
        para('www/version.json não existe')

    if os.path.isdir(DESTINO):
        shutil.rmtree(DESTINO)
    shutil.copytree(ORIGEM, DESTINO, ignore=shutil.ignore_patterns('.*', 'www-*.zip'))
    pacote(c['canal'])

    apk = apk_mais_novo(c['apk'])
    if apk:
        n, nome, caminho = apk
        os.makedirs(os.path.join(DESTINO, 'apk'))
        shutil.copy2(caminho, os.path.join(DESTINO, 'apk', nome))
        ultimo = {'n': n, 'arquivo': 'apk/' + nome, 'tam': os.path.getsize(caminho), 'sha256': sha256(caminho)}
        with open(os.path.join(DESTINO, 'apk', 'ultimo.json'), 'w', encoding='utf-8') as f:
            json.dump(ultimo, f)
        print('hosting-montar: %s · www + %s' % (c['canal'], nome))
    elif ar_tem_apk(projeto) and os.environ.get('LF_SEM_APK') != 'sim':
        para('o ar tem um APK e aqui não há nenhum: publicar agora apagaria o APK do ar (LF_SEM_APK=sim se for isso)')
    else:
        print('hosting-montar: %s · www (sem APK)' % c['canal'])


if __name__ == '__main__':
    main()
