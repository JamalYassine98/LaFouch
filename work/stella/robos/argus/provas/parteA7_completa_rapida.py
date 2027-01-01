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
caso('o mapa do app vem antes dos olhos: é ele que diz as telas', 0 < pos("mapa.anda(www") < pos("['compara', pl['id'], tm]"))
caso('a tela que bateu só fica sabida depois de a conferência dela acabar, e sem nenhum defeito dito', 0 < pos("conferiu = True") < pos("mapa.bateu(M, pl)") and "if conferiu and not any(pl['tela'] in x for x in ditas)" in P)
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
print('%d/%d' % (sum(ok), len(ok))); sys.exit(0 if all(ok) else 1)
