# ARGUS · prova da completa mais rápida (A·B·C·D, aprovados pelo dono 02/12 15:56–16:02). Não roda a completa (horas): confere
# que a porta MANDA começar no começo o que corre em paralelo, que junta no lugar certo, que os temas vêm do app e que cada etapa
# anota os minutos. Cada caso é um "plantado": a regra quebrada tem de ser vista.
import os, sys, json, tempfile, ast
A = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path[:0] = [os.path.join(A, 'motor'), os.path.join(A, 'setor_app')]
P = open(os.path.join(A, 'setor_app', 'porta.py')).read()
ok = []
def caso(nome, cond): ok.append(bool(cond)); print(('ok    ' if cond else 'FALHA ') + nome)
pos = lambda t: P.find(t)
caso('A: o Android é disparado ANTES da fila dos olhos', 0 < pos("FUNDO['android'] = emulador.dispara") < pos("F = lambda itens: fila.roda("))
caso('A: no fim a porta só espera o Android (não dispara de novo)', P.count('emulador.dispara(') == 1 and "rid = FUNDO['android']; fim = emulador.espera(rid)" in P)
caso('B: a lógica (tests/run.py) começa antes da fila e é juntada depois dos olhos',
     0 < pos("FUNDO['logica'] = _fundo('logica'") < pos("F = lambda itens: fila.roda(") < pos("p, out = FUNDO['logica']"))
caso('B: o passeio do explorador corre em processo próprio (não no navegador dos olhos)', "X = _passeio_fim(*FUNDO['passeio'])" in P and 'explorador.explora(pw, profundidade=2, max_toques=400)\n' not in P)
caso('B: nenhum subprocess.run do tests/run.py sobrou (seria esperar a vez de novo)', "subprocess.run(['python3', 'tests/run.py']" not in P)
import porta
import rodada; RD = rodada.Rodada('prova-a7', 'rapida', pasta=tempfile.mkdtemp()); RD.etapa('x', 'ok'); RD.etapa('y', 'ok'); E = RD.E   # a etapa mora no motor (melhorias parte 1)
caso('D: cada etapa anota os minutos', all('min' in e and isinstance(e['min'], float) for e in E))
import modos
d1, d2 = tempfile.mkdtemp(), tempfile.mkdtemp()
for d, css in ((d1, 'html[data-tema="claro"]{--bg:#fff}'), (d2, ':root{color-scheme:dark}')):
    os.makedirs(os.path.join(d, 'www')); open(os.path.join(d, 'www', 'style.css'), 'w').write(css)
caso('C: app com o claro → claro e escuro', modos.temas_do_app(d1) == ['claro', 'escuro'])
caso('C: app só escuro → só escuro', modos.temas_do_app(d2) == ['escuro'])
caso('C: o comparador da porta só usa os temas do app', "for tm in pl['temas'] if tm in modos.TEMAS" in P)
# o passeio volta igual depois de passar por JSON (as chaves da cobertura são pares)
X = {'lugares': {'Início': {'caminho': [], 'nivel': 0}}, 'erros': [('Início', 'boom')], 'cobertura': {('f', 10): 2, ('g', 3): 0}, 'toques': 1, 'fila_restante': 0}
jp = os.path.join(tempfile.mkdtemp(), 'p.json'); Y = dict(X, cobertura=[[list(k), v] for k, v in X['cobertura'].items()]); json.dump(Y, open(jp, 'w'))
class P0:
    def wait(self): return 0
Z = porta._passeio_fim(P0(), jp + '.txt', jp)
caso('B: o passeio volta igual (cobertura com pares, erros como pares)', Z['cobertura'] == X['cobertura'] and Z['erros'] == X['erros'])
print('%d/%d' % (sum(ok), len(ok))); sys.exit(0 if all(ok) else 1)
