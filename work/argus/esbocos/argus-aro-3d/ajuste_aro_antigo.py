"""Acha o aro antigo (do Flow) num quadro: os parâmetros da mesma régua (cx, cy, R, h, elev, inclinação) que põem
as duas faixas em cima dos pixels claros. Serve para apagar o aro antigo dos vídeos antigos."""
import math, numpy as np
from scipy import optimize, ndimage as nd

def curvas(p, n=720):
    cx, cy, R, h, el, inc = p
    th = np.linspace(0, 2 * np.pi, n, endpoint=False); e = math.radians(el); a = math.radians(inc)
    pts = []
    for Y in (h / 2, -h / 2):
        x = R * np.cos(th); y = -Y * math.cos(e) + R * np.sin(th) * math.sin(e)
        pts.append((cx + x * math.cos(a) - y * math.sin(a), cy + x * math.sin(a) + y * math.cos(a)))
    return pts

def nota(p, G, fora):
    s = 0.0
    for x, y in curvas(p):
        v = nd.map_coordinates(G, [y, x], order=1); f = nd.map_coordinates(fora, [y, x], order=0)
        s += (v * f).sum() / max(f.sum(), 1)
    return -s

def ajustar(G, fora, p0, passos=(2, 2, 3, 2, 0.5, 0.3)):
    """G = claridade suavizada; fora = 1 onde não é cabeça (só ali o aro é medido)."""
    r = optimize.minimize(nota, p0, args=(G, fora), method='Powell',
                          options={'xtol': 0.05, 'ftol': 1e-4, 'maxiter': 4000}); return r.x
