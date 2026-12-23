"""A FISICA POR CIMA DA ANIMACAO (dono 22/12 22:16: "Deve ter uma logica para aplicar fisica na animacao"). Um lugar so, em medidas do quarto (x, z no chao).
1 PE NO CHAO  o pe que pisa fica preso no ponto ate levantar; quem anda e o corpo          (Passos)
2 COLISAO     nenhum pe entra no lugar de um movel; se entraria, vai para o ponto livre mais perto   (livre, desvia)
3 EMPURRAO    o movel solto so anda quando o corpo encosta, o tanto que encosta, e o atrito o para    (Empurra)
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
def empurra(frente, corpo, atrito=.55):
    """frente = onde esta a beira do movel; corpo = ate onde o corpo dela chega, em cada quadro. O movel vai junto enquanto encosta e desliza um tico depois."""
    d, v, r = 0., 0., []
    for c in corpo:
        falta = c - (frente + d); n = max(falta, 0.); v = max(n, v * atrito if n == 0 else n); d += v; r.append(d)
    return np.array(r)
def prova(nome, pes, soltos):   # confere quadro a quadro: pe preso e nada dentro de nada
    pior = min((*folga(P[[0, 2]], soltos(k)), k) for k, ps in enumerate(pes) for P in ps); anda = max([float(np.linalg.norm(b[q] - a[q])) for a, b in zip(pes, pes[1:]) for q in range(len(a)) if a[q][1] == 0 and b[q][1] == 0] or [0]); print(nome, '| menor folga', round(pior[0], 3), 'com', pior[1], 'no quadro', pior[2], '| pe preso escorrega', round(anda, 4)); return pior[0] >= -1e-3 and anda < 1e-3
