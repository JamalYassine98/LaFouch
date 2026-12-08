# PROVA · CONFERÊNCIA INTELIGENTE PARTE 1 (dono 06/12 20:22): o MAPA "tela → linhas de código e de CSS" do Argus.
# Usa o app de verdade (o commit de agora, montado como o Argus monta) e três retratos aprovados: Início, Câmbio e Ajustes.
import os, sys, json, tempfile
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
A = os.path.join(R, 'robos', 'argus')
for p in ('motor', 'setor_app'): sys.path.insert(0, os.path.join(A, p))
import mapa_telas, retrato, esboco, abrir
from playwright.sync_api import sync_playwright

ok_ = tot = 0
def ok(nome, cond):
    global ok_, tot
    tot += 1; ok_ += bool(cond); print(('ok   ' if cond else 'FALHA'), nome)

www = esboco.hoje(); F = mapa_telas.Fonte(www)
ok('os arquivos de src/ são achados dentro do app.js montado (%d)' % len(F.faixas), len(F.faixas) > 100)
pl = lambda i: json.load(open(os.path.join(retrato.P_APP, i + '.json')))
M = {}
with sync_playwright() as pw:
    for i in ('app-inicio', 'app-cambio-fx', 'app-ajustes'): M[i] = mapa_telas.da_tela(pw, pl(i), www)
L = {i: {(f, n) for f, ns in m['js'].items() for n in ns} for i, m in M.items()}
for i, m in M.items(): print('     %s: %d linhas de código em %d arquivos · %d linhas de CSS' % (i, len(L[i]), len(m['js']), len(m['css'])))
so = lambda i: L[i] - set().union(*[L[j] for j in L if j != i])
ok('cada tela tem linhas SÓ dela (Câmbio: %d · Ajustes: %d)' % (len(so('app-cambio-fx')), len(so('app-ajustes'))), so('app-cambio-fx') and so('app-ajustes'))
ok('o núcleo roda em todas (linhas em comum: %d)' % len(L['app-inicio'] & L['app-cambio-fx'] & L['app-ajustes']), len(L['app-inicio'] & L['app-cambio-fx'] & L['app-ajustes']) > 500)
f, n = sorted(so('app-cambio-fx'))[0]
ok('uma linha só do Câmbio aponta para um arquivo e linha de verdade (%s:%d)' % (f, n), os.path.exists(os.path.join(os.path.dirname(www), f)) and n >= 1)
ok('o CSS de cada tela vem junto', all(M[i]['css'] for i in M))
t = os.path.join(tempfile.mkdtemp(), 'm.json'); mapa_telas.grava('abc', M, t)
ok('o mapa grava e lê de volta com o commit', mapa_telas.le(t)['commit'] == 'abc' and mapa_telas.le(t)['telas']['app-ajustes']['css'] == M['app-ajustes']['css'])
src = open(os.path.join(A, 'setor_app', 'porta.py'), encoding='utf-8').read()
ok('a porta grava o mapa SÓ na completa e nunca dá FALHA por ele', "if completa and not inteligente:\n                import mapa_telas" in src and "'mapa das telas (conferência inteligente, parte 1)', 'ok' if" in src)
print('RESULTADO: %d/%d' % (ok_, tot)); sys.exit(0 if ok_ == tot else 1)
