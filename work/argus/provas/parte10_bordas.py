# ARGUS · prova da Parte 10 (dono 30/11 07:22–07:30): bordas
#  1 bordas inteiras: borda/contorno/anel com px quebrado é achado; canto (radius), letra e sombra com desfoque não são
#  2 base de 30/11: o que já existia só avisa; uma borda NOVA com meio pixel trava
#  3 Android: a borda é comparada em PONTOS do aparelho — 1 px (PC) × 1,33 px (celular) = igual; cor diferente ou 1 × 2 px = diferença
#  4 fora do Android a borda continua exata (1 × 1,33 = diferença)
import os, sys, json, tempfile
A = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(A, 'motor'))
import limpeza as bordas, compara
R = []
def ok(nome, cond, d=''): R.append((nome, bool(cond), d)); print(('ok    ' if cond else 'FALHA ') + nome + (' · ' + d if d else ''), flush=True)
q = bordas.bordas_quebradas('.a{border:1.5px solid red}.b{outline:1.5px solid;outline-offset:-1.5px}.c{box-shadow:0 0 0 .5px red}'
                     '.d{border-radius:2.5px;letter-spacing:1.5px;font-size:12.5px}.e{box-shadow:0 2px 3.5px #000}.f{border:1px solid}/* .g{border:1.5px} */')
ok('acha borda, contorno e anel quebrados', {s for s, _ in q} == {'.a', '.b', '.c'}, str(q))
ok('não acusa canto, letra, sombra com desfoque, borda inteira nem comentário', not [s for s, _ in q if s in ('.d', '.e', '.f', '.g')])
d = tempfile.mkdtemp(); f = os.path.join(d, 'style.css'); open(f, 'w').write('.chk{border:1.5px solid red}')
BB = os.path.join(d, 'base.json'); bordas.grava_base_bordas([f], base=BB)
n, k = bordas.confere_bordas([f], base=BB); ok('o que existia na base só avisa', not n and len(k) == 1)
open(f, 'w').write('.chk{border:1.5px solid red}.novo{border:2.5px solid blue}'); n, k = bordas.confere_bordas([f], base=BB)
ok('borda nova com meio pixel trava', len(n) == 1 and n[0][1] == '.novo', str(n))
pc = {'tipo': 'caixa', 'texto': '', 'caixa': [24, 770, 40, 40], 'cor': 'x', 'fundo': '', 'borda': '1px rgb(20, 128, 63) / 1px rgb(20, 128, 63)', 'raio': '50%', 'letra': None, 'fixo': False}
cel = dict(pc, borda='1.33333px rgb(20, 128, 63) / 1.33333px rgb(20, 128, 63)')
ok('fora do Android a borda é exata (1 × 1,33 = diferença)', any(x[1] == 'borda' for x in compara.compara([pc], [cel])))
compara.BORDA_PONTOS = 1.0
try:
    ok('Android: 1 px × 1,33 px = igual (pontos da tela)', not compara.compara([pc], [cel]))
    ok('Android: cor diferente continua diferença', any(x[1] == 'borda' for x in compara.compara([pc], [dict(cel, borda='1.33333px rgb(200, 0, 0) / 1.33333px rgb(200, 0, 0)')])))
    ok('Android: 1 × 2 px continua diferença', any(x[1] == 'borda' for x in compara.compara([pc], [dict(cel, borda='2px rgb(20, 128, 63) / 2px rgb(20, 128, 63)')])))
finally: compara.BORDA_PONTOS = 0.0
print('RESULTADO: %d/%d' % (sum(c for _, c, _ in R), len(R)))
sys.exit(0 if all(c for _, c, _ in R) else 1)
