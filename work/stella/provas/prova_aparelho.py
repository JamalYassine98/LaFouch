# PROVA · o aparelho do Argus (maos/aparelho.py): baixa o pacote do Teste pela soma (recusa soma errada e caminho estranho), abre só
# o app do Teste, entra na mesa como ARGUS pela porta das sessões e pede a sincronização. As "nuvens" aqui são de mentira.
import hashlib, io, json, os, shutil, sys, zipfile, subprocess, time
L = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
sys.path.insert(0, L + '/work/stella/robos/argus/motor'); sys.path.insert(0, L + '/work/stella/robos/argus/maos'); sys.path.insert(0, L + '/work/kit')
import esboco
F = '/tmp/argus_paginas_falsas'; shutil.rmtree(F, ignore_errors=True); os.makedirs(F + '/teste')
os.environ['ARGUS_TESTE_URL'] = 'http://127.0.0.1:8874/teste/'; os.environ['ARGUS_APARELHO'] = '/tmp/argus_aparelho_prova'
shutil.rmtree('/tmp/argus_aparelho_prova', ignore_errors=True)
import aparelho
from playwright.sync_api import sync_playwright
BASE = open(L + '/work/esbocos/reuniao/base.txt').read().strip()
www = esboco.prepara('reuniao', BASE)
def zipa(pasta, extra=None):
    b = io.BytesIO()
    with zipfile.ZipFile(b, 'w') as z:
        for r, _, fs in os.walk(pasta):
            for f in fs: z.write(os.path.join(r, f), os.path.relpath(os.path.join(r, f), pasta))
        if extra: z.writestr(extra, 'x')
    return b.getvalue()
def publica(dados, soma=None, zip_url=None):
    open(F + '/teste/www-1.zip', 'wb').write(dados)
    json.dump({'v': '1', 'zip': zip_url or 'http://127.0.0.1:8874/teste/www-1.zip', 'soma': soma or hashlib.sha256(dados).hexdigest()}, open(F + '/teste/version.json', 'w'))
esboco.serve(F, 8874)
ok = 0; casos = []
def caso(n, c):
    global ok; ok += bool(c); casos.append(('ok    ' if c else 'FALHA ') + n)
def falha(f):
    try: f(); return ''
    except SystemExit as e: return str(e)
publica(zipa(www), soma='0' * 64); caso('soma errada: não abre', 'não bate' in falha(aparelho.baixa))
publica(zipa(www), zip_url='https://outro.site/www.zip'); caso('pacote de outro endereço: recusa', 'sem endereço' in falha(aparelho.baixa))
publica(zipa(www, extra='../fora.txt')); caso('zip com caminho para fora: recusa', 'caminho estranho' in falha(aparelho.baixa)); shutil.rmtree('/tmp/argus_aparelho_prova', ignore_errors=True)
publica(zipa(www)); pasta, v = aparelho.baixa(); caso('baixa e confere o pacote certo', os.path.exists(pasta + '/index.html'))
t = time.perf_counter(); pasta2, _ = aparelho.baixa(); caso('a mesma versão não baixa de novo (%.2f s)' % (time.perf_counter() - t), pasta2 == pasta and time.perf_counter() - t < 1)
PEDIDOS = []
with sync_playwright() as pw:
    A = aparelho.Aparelho(pw)
    def porta(r):
        PEDIDOS.append(json.loads(r.request.post_data or '{}')); r.fulfill(json={'ok': True, 'sala': '123456', 'sessao': 'ARGUS', 'vence': 1, 'uid': 'sala-123456-ARGUS', 'token': 'cracha-de-mentira'})
    A.ctx.route('**/salaEntra', porta)
    A.ctx.route('**/accounts:signInWithCustomToken*', lambda r: r.fulfill(json={'idToken': 'x', 'refreshToken': 'rt-argus', 'expiresIn': '3600'}))
    A.ctx.route('**/securetoken.googleapis.com/**', lambda r: r.fulfill(json={'id_token': 'x', 'refresh_token': 'rt-argus', 'expires_in': '3600'}))
    A.ctx.route('**/firestore.googleapis.com/**', lambda r: r.fulfill(status=404, body=''))
    A.abre(pasta); caso('abre o app do Teste no aparelho dele (faixa TESTE)', A.pg.evaluate("()=>document.getElementById('canalFaixa').textContent").startswith('TESTE'))
    caso('código estranho: não tenta entrar', 'estranho' in falha(lambda: A.entra("12'3")))
    r = A.entra('123456')
    caso('entra pela porta das sessões como ARGUS (%s)' % r, PEDIDOS == [{'codigo': '123456', 'sessao': 'ARGUS'}])
    caso('guarda só o crachá de equipe (nunca senha)', A.pg.evaluate("()=>!!__LF.S.nuvem.equipe") and 'senha' not in json.dumps(A.pg.evaluate("()=>__LF.S.nuvem")).lower())
    A.maos.ir('ajustes'); caso('as mãos mexem no aparelho dele', A.maos.onde() == 'ajustes')
    caso('a cerca segura o que o app tenta buscar fora (%d barrados)' % len(A.barrados), all('lafouch-teste' not in u for u in A.barrados))
    A.fecha()
print('\n'.join(casos)); print('%d/%d' % (ok, len(casos))); sys.exit(0 if ok == len(casos) else 1)
