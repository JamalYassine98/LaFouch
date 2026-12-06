import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
# ARGUS · esboço montado numa CÓPIA do app (Parte 1; furo 1 do dono 24/11 15:50: "montagem igual").
# O esboço é uma mudança (patch) no código-fonte do app — src/ e www/style.css — aplicada numa cópia em /tmp, montada com o
# mesmo build.js. Assim o esboço é feito com as peças de família de verdade, do jeito que a APP vai fazer. O src/ real nunca muda.
# Guardado em esbocos/<id>/: mudanca.patch (pode faltar = a tela de hoje) e base.txt (o commit de onde a cópia nasceu).
import os, subprocess, shutil, socket, time, json
A = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); R = casa.raiz()
PARTES = ['src', 'www', 'lib', 'build.js', 'docs/novidades.json']
def pasta(id_): return os.path.join(casa.esbocos(), id_)
def prepara(id_, base=None):
    """Monta a cópia do app com a mudança do esboço e devolve a pasta www/ dela."""
    d = pasta(id_); os.makedirs(d, exist_ok=True)
    bf = os.path.join(d, 'base.txt')
    if base is None: base = open(bf).read().strip() if os.path.exists(bf) else subprocess.run(['git', '-C', R, 'rev-parse', 'HEAD'], capture_output=True, text=True).stdout.strip()
    open(bf, 'w').write(base + '\n')
    return _monta('/tmp/argus_esboco_' + id_, base, os.path.join(d, 'mudanca.patch'))
JS_DO_ARGUS = ('work/stella/robos/argus/motor/js', 'work/argus/motor/js')   # a casa da Stella (05/12) e o de antes dela [endereço de antes da casa]


def js_do_argus(base):
    """a pasta motor/js do Argus como o commit 'base' a tem: um commit de antes da casa da Stella (05/12) a tem no endereço velho,
    e o build.js dele a procura lá — a cópia leva a pasta no MESMO endereço do commit, nunca no de hoje. [] = o commit não tem."""
    tem = lambda p: subprocess.run(['git', '-C', R, 'cat-file', '-e', base + ':' + p], capture_output=True).returncode == 0
    # o build.js de depois da casa (05/12, a Mesa) pergunta o endereço à própria casa (work/stella/casa.py): a cópia leva a casa junto
    casa_ = ['work/stella/casa.py'] if tem('work/stella/casa.py') else []
    for p in JS_DO_ARGUS:
        if tem(p): return [p] + casa_
    return casa_

CASA = 'work/stella/casa.py'
def partes_de(base):
    """tudo que o build.js do commit 'base' lê: as PARTES, o Argus (motor/js) onde aquele commit o tem e, se o commit a tem, a casa
    da Stella — o build.js do ramo do teste pergunta à casa onde mora o Argus (05/12 22:1x: a cópia da v655 não montava sem ela)."""
    tem = subprocess.run(['git', '-C', R, 'cat-file', '-e', base + ':' + CASA], capture_output=True).returncode == 0
    return PARTES + js_do_argus(base) + ([CASA] if tem else [])


def _monta(c, base, patch=None):
    """A cópia do app num commit (com a mudança, se houver), montada com o mesmo build.js do app de verdade e do APK."""
    shutil.rmtree(c, ignore_errors=True); os.makedirs(c)
    # o build.js da v644 em diante embute o Argus (motor/js) no pacote do teste: a cópia leva essa pasta ONDE aquele commit a tem
    ar = subprocess.run(['git', '-C', R, 'archive', base] + partes_de(base), capture_output=True)
    if ar.returncode: raise SystemExit('git archive falhou: ' + ar.stderr.decode()[:200])
    subprocess.run(['tar', '-x', '-C', c], input=ar.stdout, check=True)
    if patch and os.path.exists(patch) and os.path.getsize(patch):
        r = subprocess.run(['patch', '-p1', '-s', '--no-backup-if-mismatch', '-i', patch], cwd=c, capture_output=True, text=True)
        if r.returncode: raise SystemExit('a mudança do esboço não entra na base %s: %s' % (base[:9], (r.stderr or r.stdout)[:300]))
    # os ARQUIVOS novos do esboço que não cabem num patch (imagens, bibliotecas): esbocos/<id>/arquivos/ espelha a raiz do projeto
    # (ex.: arquivos/www/img/stella/titan.jpg) e entra por cima da cópia — o mesmo que a implementadora vai acrescentar (02/12, Mesa)
    arq = os.path.join(os.path.dirname(patch), 'arquivos') if patch else None
    if arq and os.path.isdir(arq): shutil.copytree(arq, c, dirs_exist_ok=True)
    b = subprocess.run(['node', 'build.js'], cwd=c, capture_output=True, text=True)
    if b.returncode: raise SystemExit('o build da cópia falhou: ' + b.stderr[:300])
    carimba(os.path.join(c, 'www'), 'app', base, os.path.basename(os.path.dirname(patch)) if patch and os.path.exists(patch) and os.path.getsize(patch) else None)
    return os.path.join(c, 'www')
ORIGEM = 'argus_origem.json'
def carimba(pasta_servida, setor, commit, esboco=None):
    """A ORIGEM de uma cópia num lugar só (dono 30/11 11:38): quem monta a cópia anota de qual commit ela nasceu (e de qual esboço,
    se tem mudança). O Retrato lê esse carimbo da própria página que fotografou (motor/js/origem.js) — nunca de quem chamou."""
    json.dump({'setor': setor, 'commit': commit, 'esboco': esboco}, open(os.path.join(pasta_servida, ORIGEM), 'w'))
def hoje():
    """O app de HOJE montado do código (src/) do commit atual, como o APK e a publicação montam — não o www/ guardado, que pode
    estar com o número de versão de antes. Montado uma vez por commit."""
    # ARGUS_COMMIT = conferir/gravar o app de outro commit (ex.: o ramo da APP antes de publicar), sem trocar de ramo aqui
    base = subprocess.run(['git', '-C', R, 'rev-parse', os.environ.get('ARGUS_COMMIT') or 'HEAD'], capture_output=True, text=True).stdout.strip()
    c = '/tmp/argus_hoje_' + base[:12]
    return os.path.join(c, 'www') if os.path.exists(os.path.join(c, 'www', ORIGEM)) else _monta(c, base)   # sem carimbo = cópia de antes: monta de novo
def serve(www, porta, servidor=None):
    """Serve a pasta na porta (derruba quem estava nela) e só volta quando ela atende. servidor = outro programa de servir
    (o do site atende como o GitHub Pages: setor_site/servidor.py)."""
    s = socket.socket()
    if s.connect_ex(('127.0.0.1', porta)) == 0:
        s.close(); subprocess.run(['fuser', '-k', '%d/tcp' % porta], capture_output=True); time.sleep(0.5)
    subprocess.Popen((['python3', servidor] if servidor else ['python3', '-m', 'http.server']) + [str(porta)], cwd=www, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, start_new_session=True)
    for _ in range(100):   # espera o servidor atender (não um tempo fixo)
        s = socket.socket()
        if s.connect_ex(('127.0.0.1', porta)) == 0: s.close(); return porta
        s.close(); time.sleep(0.1)
    raise SystemExit('o servidor da cópia não subiu na porta %d' % porta)
