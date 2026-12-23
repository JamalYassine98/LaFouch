"""OS JEITOS DE LEVANTAR DA CADEIRA (dono 23/12 08:39: "CADA acao precisa fazer sentido"; 08:41: "Ou ela gira da cadeira... Ou ela empurra a mesa... Ou ela pega a cadeira para empurrar pra tras").
Quem quer e o Intelecto; aqui o QUARTO responde quais jeitos cabem (as hitboxes) e cada jeito e uma fila de acoes: cada uma tem o seu motivo e so comeca quando a anterior acabou.
   python3 jeitos.py     -> o que cabe agora, e por que"""
import sys, pathlib, math, numpy as np
A = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(A.parent / 'isola'))
import fisica as F
E = .518 / 1.45                       # um metro dela, no quarto
ASSENTO = dict(x=(.606, .742), z=(-.823, -.69), alto=.135)   # a cadeira no lugar (medidas de isola/cadeira.py)
ELA = np.array([.685, -.755]); COXA = .34 * E; CORPO = .13 * E   # onde o quadril esta; do quadril ao joelho; meio corpo dela
MESA_Z = max(z for _, z in F.FIXOS['mesa'])
PES_MESA = F.FIXOS['mesa']   # debaixo do tampo (0,24 de altura) e vazio: sentada, so os quatro pes seguram as pernas dela
def perna_livre(rumo, ela=ELA, pes=PES_MESA):   # a coxa inteira e o pe, virados para la: quanto sobra ate o pe da mesa mais perto
    d = np.array([math.sin(rumo), math.cos(rumo)]); lado = np.array([d[1], -d[0]]); return min(np.linalg.norm(ela + lado * sg * .10 * E + d * COXA * k - p) for sg in (-1, 1) for k in (.5, .75, 1., 1.15) for p in pes) - (.055 + .02) * E
def livre(P, r, soltos={}): return F.folga(np.array(P), soltos)[0] + F.RAIO - r   # quanto sobra ate o movel mais perto
def cabe(quarto=None):   # o quarto como ESTA (isola/sala.py): a cadeira onde ela deixou leva o lugar dela junto. Cada jeito: (cabe?, quanto sobra em cm dela, por que)
    if quarto and quarto.e['cadeira']['para'] == 'a janela': return {'de frente': (True, 99., 'a cadeira ja olha para a janela: e so inclinar e subir')}
    c = quarto.e['cadeira'] if quarto else dict(x=0., z=0.); ela = ELA + [c['x'], c['z']]
    arco = min(perna_livre(a, ela, np.array(quarto.mesa()) if quarto else PES_MESA) for a in np.radians(np.arange(180, 89, -5)))   # os joelhos saindo de debaixo da mesa pela direita
    pe = min(livre((ASSENTO['x'][1] + c['x'] + d, ela[1]), CORPO, {'mesa': np.float32(quarto.mesa())} if quarto else {}) for d in np.arange(.02, .12, .01)); chao = -.51 - ASSENTO['z'][1] - c['z']   # atras da cadeira, ate a beirada do chao que se ve
    mz = max(z for _, z in quarto.mesa()) if quarto else MESA_Z; preso = max(mz - (ela[1] - COXA), 0)   # quanto da coxa esta debaixo da mesa
    return {'gira': (min(arco, pe) > 0, min(arco, pe) / E * 100, 'os joelhos passam ao lado do pe da mesa e ha chao livre a direita'), 'empurra': (chao > preso, (chao - preso) / E * 100, 'a cadeira recua o bastante para soltar as pernas'), 'puxa': (chao > preso * .6, (chao - preso * .6) / E * 100, 'a cadeira recua um pouco e ela sobe no vao')}
Q = E * .73                            # um metro da gravacao (gente grande), no quarto
S, T, JO = .603, .24 / Q + .055, .60   # quadril sentada, tampo da mesa, em cima dos joelhos
# cada acao: (motivo, quanto dura em segundos, x e z do quadril, altura, para onde o corpo olha, pes a frente do quadril, curva do tronco, maos (a frente, altura), cabeca: para baixo, para o lado)
def recua(d):   # empurra a mesa com as maos: a cadeira recua d (no quarto) com ela em cima
    return [('a mesa prende as pernas: firma as maos na beirada', .35, .685, -.755, S, 180, .34, 8, (.36, T), 2, -14),
            ('empurra a mesa: a cadeira recua com ela em cima, so o quanto precisa', .7, .685, -.755 + d, S, 180, .30, 4, (min(.36 + d / Q, .60), T), 2, -10)]
OLHA = [('escreve, sentada', .5, .685, -.755, S, 180, .36, 10, (.44, T), 14, 0),
        ('quer ver as estrelas: a cabeca vira primeiro, o corpo ainda na mesa', .55, .685, -.755, S, 176, .36, 5, (.42, T), -6, -48)]
def gira(d):
    z = -.755 + d
    return [('ha espaco ao lado: gira no assento, joelhos juntos', .45, .690, z, S, 138, .33, 5, (.30, JO), -4, -34),
            ('as pernas sairam: esta de frente para o caminho', .4, .698, z + .003, S, 98, .32, 6, (.28, JO), -4, -4),
            ('os pes estao longe do peso: puxa para debaixo do corpo', .3, .704, z + .003, S, 94, .20, 14, (.30, JO), 0, 0),
            ('o peso esta no assento: inclina ate passar para os pes', .4, .710, z + .003, S + .01, 92, .19, 40, (.34, JO), 0, 0),
            ('o peso esta nos pes: agora sobe, para a frente e para cima', .35, .742, z + .004, .77, 92, .08, 36, (.26, .74), 0, 0),
            ('estica, a cabeca por ultimo', .5, .778, z + .005, .925, 92, .0, 3, None, 0, 0)]
def anda(d): z = -.75 + d; return [('equilibra um instante', .25, .782, z, 92), ('sai para o lado da mesa', .75, .93, z + .004, 97), ('anda ate a janela', 1.0, 1.09, z * .5 - .81 * .5, 112), ('chega e freia', .8, 1.195, -.895, 106), ('para antes da estante', .5, 1.215, -.935, 90), ('olha as estrelas', 2.2, 1.215, -.935, 90)]
FOLGA = 6.   # quantos cm ela quer entre o joelho e o pe da mesa
def fila(quarto=None):   # o que ela faz, do jeito que o quarto esta: [(quadro em que a pose esta pronta, a acao)], quantas acoes tem pose marcada, e quanto a cadeira recuou
    import copy, sala; q = quarto or sala.Quarto(); d = 0.; antes = q.e['cadeira']['z']; q = copy.copy(q); q.e = copy.deepcopy(q.e)
    while cabe(q)['gira'][1] < FOLGA and d < .2: d += .005; q.e['cadeira']['z'] = antes + d   # recua so se precisar, e so o quanto precisa
    z0 = antes; desce = lambda L: [(a[0], a[1], a[2] + q.e['cadeira']['x'], a[3] + z0, *a[4:]) for a in L]; com = desce(OLHA + (recua(d) if d else []) + gira(d)); t = 0.; o = []
    for k, a in enumerate(com + anda(z0 + d)): t += a[1] if k else 0.; o.append((round(t * 30), a))
    return o, len(com), d
if __name__ == '__main__':
    for n, (s, d, pq) in cabe().items(): print(n, 'CABE' if s else 'nao cabe', '· sobra %.0f cm ·' % d, pq)
    print('coxa debaixo da mesa: %.0f cm' % ((MESA_Z - (ELA[1] - COXA)) / E * 100))
    o, n, d = fila(); print('a cadeira recua %.0f cm' % (d / E * 100)); [print('%5.1f s' % (q / 30), a[0]) for q, a in o]
