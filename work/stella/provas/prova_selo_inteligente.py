# PROVA · CONFERÊNCIA INTELIGENTE · PARTE 3 — O SELO INTELIGENTE (liberada pelo dono 08/12).
# (a) o selo: só sobre o último selo COMPLETO; (b) no app de VERDADE (o mapa real de Início, Câmbio e Ajustes): um defeito plantado numa
# tela que o pedido não citou faz a inteligente escolher essa tela; no núcleo → a completa; CSS de uma tela só → só ela; (c) a porta:
# a inteligente confere as telas escolhidas com a força inteira da completa e nunca grava o mapa nem roda o app inteiro.
import os, sys, json, tempfile
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
A = os.path.join(R, 'robos', 'argus')
for p in ('motor', 'setor_app'): sys.path.insert(0, os.path.join(A, p))
import selo, escolha
ok_ = tot = 0
def ok(nome, cond, d=''):
    global ok_, tot
    tot += 1; ok_ += bool(cond); print(('ok   ' if cond else 'FALHA'), nome, ('· %s' % d) if d and not cond else '')
# (a) o selo, numa pasta de mentira e com commits de mentira
selo.D = tempfile.mkdtemp(); C = ['aaa']; selo.commit = lambda setor='app': C[0]; selo.sujo = lambda setor='app': False
base = {'falhas': 0, 'autoprova_ok': True, 'completa': True, 'resumo': 'x'}
ok('sem selo completo antes, a inteligente NÃO dá selo', selo.grava('app', dict(base, inteligente=True, sobre='aaa')) is None)
s = selo.grava('app', dict(base)); ok('a completa dá o selo e vira o chão (último completo = aaa)', s and selo.ultimo_completo() == 'aaa')
C[0] = 'bbb'
ok('a inteligente com o mapa de OUTRO commit não dá selo', selo.grava('app', dict(base, inteligente=True, sobre='zzz')) is None)
s = selo.grava('app', dict(base, inteligente=True, sobre='aaa', telas=['Câmbio', 'Início']))
ok('a inteligente sobre o último completo dá o selo INTELIGENTE do commit novo', s and s['tipo'] == 'inteligente' and s['commit'] == 'bbb' and s['sobre'] == 'aaa', s)
ok('o selo inteligente não vira chão (o chão continua o completo aaa)', selo.ultimo_completo() == 'aaa')
okp, m = selo.confere('app'); ok('o publicar aceita e diz que é inteligente, sobre qual completo e quais telas', okp and 'INTELIGENTE' in m and 'aaa' in m and 'Câmbio' in m, m)
ok('com uma falha, nada de selo (e o selo velho sai)', selo.grava('app', dict(base, falhas=1, inteligente=True, sobre='aaa')) is None and not selo.confere('app')[0])
# (b) o mapa de VERDADE
import mapa_telas, retrato, esboco
from playwright.sync_api import sync_playwright
www = esboco.hoje(); pl = lambda i: json.load(open(os.path.join(retrato.P_APP, i + '.json')))
M = {}
with sync_playwright() as pw:
    for i in ('app-inicio', 'app-cambio-fx', 'app-ajustes'): M[i] = dict(mapa_telas.da_tela(pw, pl(i), www), tela=pl(i)['tela'])
L = {i: {(f, n) for f, ns in m['js'].items() for n in ns} for i, m in M.items()}
NUC = L['app-inicio'] & L['app-cambio-fx'] & L['app-ajustes']   # o núcleo de verdade: roda em todas
_js = {}
for f_, n_ in NUC: _js.setdefault(f_, []).append(n_)
# o app tem ~35 telas: as outras 7 deste mapa só rodam o núcleo (como no app de verdade, cada uma teria também as dela)
MAPA = {'commit': 'aaa', 'telas': dict(M, **{'app-outra%d' % k: {'tela': 'Outra %d' % k, 'js': _js, 'css': []} for k in range(7)})}
so = lambda i: sorted(L[i] - set().union(*[L[j] for j in L if j != i]))
f, n = so('app-cambio-fx')[0]
r = escolha.pelo_pedido(['Ajustes'], MAPA, {f: [n]})
ok('defeito plantado numa linha que só o Câmbio roda, pedido "Ajustes": a inteligente ESCOLHE o Câmbio e avisa (%s:%d)' % (f, n),
   r['completa'] is None and 'Câmbio' in r['telas'] and r['alem'] == ['Câmbio'], r)
f2, n2 = sorted(NUC)[0]
r = escolha.pelo_pedido(['Ajustes'], MAPA, {f2: [n2]})
ok('defeito no NÚCLEO (roda em todas): vira a completa', bool(r['completa']), r)
c_so = sorted(set(M['app-cambio-fx']['css']) - set(M['app-inicio']['css']) - set(M['app-ajustes']['css']))
r = escolha.pelo_pedido(['Câmbio'], MAPA, {'www/style.css': c_so[:1]}) if c_so else {'completa': 'sem CSS só do Câmbio'}
ok('CSS que só o Câmbio usa: só o Câmbio (+ o Início)', r['completa'] is None and r['telas'] == ['Câmbio', 'Início'] and not r['alem'], r)
# (c) a porta
src = open(os.path.join(A, 'setor_app', 'porta.py'), encoding='utf-8').read()
ok('a inteligente usa a força inteira da completa nas telas escolhidas', "completa = modo in ('completa', 'inteligente')" in src and "so_telas, sobre = E['telas'], M['commit']" in src)
ok('a inteligente nunca grava o mapa nem roda o passeio e o Android (são do app inteiro)', src.count('if completa and not inteligente:') == 3 and "elif inteligente: RD.etapa('Android emulado', 'não rodou'" in src)
ok('o mapa de outro commit ou a escolha mandando = vira a completa de verdade', "E['completa'] = 'o mapa não é do último selo completo'" in src and "inteligente = False; modo = 'completa'" in src)
print('RESULTADO: %d/%d' % (ok_, tot)); sys.exit(0 if ok_ == tot else 1)
