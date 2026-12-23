"""A FISICA POR CIMA DA ANIMACAO (dono 22/12 22:16: "Deve ter uma logica para aplicar fisica na animacao"). Um lugar so, em medidas do quarto (x, z no chao).
1 PE NO CHAO  o pe que pisa fica preso no ponto ate levantar; quem anda e o corpo          (Passos)
2 COLISAO     nenhum pe entra no lugar de um movel; se entraria, vai para o ponto livre mais perto   (livre, desvia)
3 FORCA       o que e empurrado anda pela 2a lei de Newton e para pelo atrito; quem empurra leva a reacao   (desliza, Levantar)
4 PESO        o corpo fica em cima do pe que apoia                                         (Passos.apoio)
Os lugares dos moveis vem de corpos.py; o que se mexe (a cadeira) entra com o lugar dela naquele instante."""
import sys, pathlib, numpy as np, cv2
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
from corpos import CORPOS
from pontas import chao
RAIO = .034   # meio pe
FIXOS = {n: np.float32([chao(x + 2, y + 1)[[0, 2]] for x, y in c[3]]) for n, c in CORPOS.items() if c[3] and n != 'cadeira'}
liso = lambda t: np.clip(t, 0, 1) ** 2 * (3 - 2 * np.clip(t, 0, 1))
def folga(P, soltos={}):   # quanto falta para encostar no movel mais perto (negativo = esta dentro), e qual e ele
    return min((-cv2.pointPolygonTest(np.float32(o) * 1000, (float(P[0]) * 1000, float(P[1]) * 1000), True) / 1000 - RAIO, n) for n, o in {**FIXOS, **soltos}.items())
def desvia(P, soltos={}):   # o ponto livre mais perto
    P = np.array(P, float)
    if folga(P, soltos)[0] >= 0: return P
    return min((np.linalg.norm(d), *(P + d)) for r in np.arange(.005, .3, .005) for a in np.linspace(0, 2 * np.pi, 48, False) for d in (r * np.array([np.cos(a), np.sin(a)]),) if folga(P + d, soltos)[0] >= 0)[1:]
class Passos:
    """passos = [(pe 'e'/'d', quando levanta, quando pousa, onde pousa)], na ordem. Antes e depois de cada passo o pe NAO se mexe."""
    def __init__(s, e, d, passos, soltos=lambda t: {}):
        s.de = {'e': np.array(desvia(e, soltos(0))), 'd': np.array(desvia(d, soltos(0)))}; s.passos = [(q, a, b, np.array(desvia(P, soltos(b)))) for q, a, b, P in passos]
    def pe(s, q, t):   # (x, altura, z) do pe neste instante
        P = s.de[q]
        for n, a, b, F in s.passos:
            if n != q or t < a: continue
            if t >= b: P = F; continue
            u = (t - a) / (b - a); return np.array([*(P * (1 - liso(u)) + F * liso(u)), .035 * np.sin(np.pi * u)])[[0, 2, 1]]
        return np.array([P[0], 0, P[1]])
    def apoio(s, t):   # o peso: em cima do pe que pisa; com os dois no chao, entre eles
        w = {'e': 1., 'd': 1.}
        for n, a, b, _ in s.passos: w[n] = min(w[n], float(1 - liso((t - a + .05) / .1) * liso((b + .05 - t) / .1)))
        p = (s.pe('e', t) * w['e'] + s.pe('d', t) * w['d']) / max(w['e'] + w['d'], 1e-6); p[1] = 0; return p
# ---- FORCA, PESO E ATRITO (dono 22/12 22:26: "sabe FISICA: a materia fisica de aula?"). Metros, quilos, segundos, newtons.
METRO = .518 / 1.45   # ela tem 1,45 m; no quarto isso mede 0,518
G = 9.81; TAPETE = (.45, .35)   # atrito da cadeira no tapete: para sair do lugar, e ja andando
def desliza(massa, forca, apoio, T, atrito=TAPETE, dt=1 / 960):
    """2a lei de Newton com atrito: a = (F - atrito) / massa. forca(t) em N; apoio(t) = quantos kg pesam sobre o chao; massa(t) = quantos kg andam.
    Parado so sai se a forca vence o atrito parado; andando, o atrito freia ate parar. Devolve posicao (m) e velocidade em cada instante."""
    x = v = 0.; X, V = [], []
    for t in np.arange(0, T, dt):
        F, N = forca(t), apoio(t) * G
        if v == 0 and abs(F) <= atrito[0] * N: a = 0.
        else:
            s = np.sign(v) if v else np.sign(F); a = (F - s * atrito[1] * N) / massa(t); n = v + a * dt; v = 0. if v and np.sign(n) != np.sign(v) else n
        x += v * dt; X.append(x); V.append(v)
    return np.array(X), np.array(V)
def pulso(t, a, b): u = np.clip((t - a) / (b - a), 0, 1); return float(np.sin(np.pi * u) ** 2)   # o musculo: cresce, chega ao maximo e solta
def quanta_forca(mede, alvo, lo=0., hi=900.):   # a forca que ela precisa fazer para a coisa parar exatamente no alvo
    for _ in range(40): m = (lo + hi) / 2; lo, hi = (m, hi) if mede(m) < alvo else (lo, m)
    return (lo + hi) / 2
def menor_esforco(t, a, b): u = np.clip((t - a) / (b - a), 0, 1); return u ** 3 * (10 - 15 * u + 6 * u * u)   # como o corpo de verdade vai de um ponto a outro: arranca macio e freia macio
class Levantar:
    """Levantar da cadeira, na ordem em que as leis deixam: empurra a mesa -> a reacao leva ela E a cadeira para tras -> poe o peso em cima dos pes -> sobe -> as pernas empurram a cadeira ja vazia."""
    ELA, CADEIRA, DT = 38., 4.5, 1 / 960
    def __init__(s, vao, solta):   # vao = quanto a cadeira precisa abrir para as pernas passarem (m); solta = quanto ela ainda corre vazia (m)
        s.t = dict(empurra=(.25, .95), inclina=(.90, 1.45), sobe=(1.35, 2.15), pernas=(1.75, 1.95)); T = 3.2; s.T = T
        dela = lambda t: s.ELA * (1 - menor_esforco(t, 1.30, 1.60)); peso = lambda t: s.CADEIRA + dela(t) * .82   # sentada, os pes ja levam 18% do peso dela
        junto = lambda F: desliza(lambda t: s.CADEIRA + dela(t), lambda t: F * pulso(t, *s.t['empurra']), peso, T)
        s.F1 = quanta_forca(lambda F: junto(F)[0][int(1.3 / s.DT)], vao); s.x1 = junto(s.F1)[0]
        todo = lambda F: desliza(lambda t: s.CADEIRA + dela(t), lambda t: s.F1 * pulso(t, *s.t['empurra']) + F * pulso(t, *s.t['pernas']), peso, T)
        s.F2 = quanta_forca(lambda F: todo(F)[0][-1], vao + solta, 0, 300); s.cadeira, s.v = todo(s.F2); s.peso_na_cadeira = np.array([dela(t) for t in np.arange(0, T, s.DT)])
    def em(s, t): return float(np.interp(t, np.arange(0, s.T, s.DT), s.cadeira)) * METRO   # a cadeira, nas medidas do quarto
    def quadril(s, t): return s.x1[min(int(t / s.DT), len(s.x1) - 1)] * METRO   # sentada, ela vai junto com a cadeira
def prova(nome, pes, soltos):   # confere quadro a quadro: pe preso e nada dentro de nada
    pior = min((*folga(P[[0, 2]], soltos(k)), k) for k, ps in enumerate(pes) for P in ps); anda = max([float(np.linalg.norm(b[q] - a[q])) for a, b in zip(pes, pes[1:]) for q in range(len(a)) if a[q][1] == 0 and b[q][1] == 0] or [0]); print(nome, '| menor folga', round(pior[0], 3), 'com', pior[1], 'no quadro', pior[2], '| pe preso escorrega', round(anda, 4)); return pior[0] >= -1e-3 and anda < 1e-3
