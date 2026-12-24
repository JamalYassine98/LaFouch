"""A forma do rosto: tira andar, girar e tamanho; o que sobra e deformacao (em % da largura do rosto)."""
import numpy as np, cv2, sys, importlib
from regioes import ROSTO_C
from vive import poses
PE = np.float32(ROSTO_C); from regioes import ela
_c = max(cv2.findContours(ela.astype(np.uint8), 0, 1)[0], key=len)[:, 0]; CR = _c[_c[:, 1] < 760][::12].astype(np.float32)   # o contorno do cranio
OL = {'cranio': CR, 'olho de la': np.float32([(262, 790), (300, 725), (342, 715), (390, 760), (380, 850), (330, 868), (280, 840)]), 'olho de ca': np.float32([(600, 780), (640, 715), (700, 700), (770, 745), (805, 785), (740, 850), (650, 865)])}
def sobra(p, q):
    a, b = p - p.mean(0), q - q.mean(0); A = np.stack([np.r_[a[:, 0], a[:, 1]], np.r_[-a[:, 1], a[:, 0]]], 1); y = np.r_[b[:, 0], b[:, 1]]; c = np.linalg.lstsq(A, y, rcond=None)[0]; return np.sqrt(((A @ c - y).reshape(2, -1) ** 2).sum(0)).max()
for nome in sys.argv[1:]:
    g = importlib.import_module(nome); r = {}
    for t, p, s in poses()[::6]:
        dx, dy = g.anda(*p, s)
        for k, P in {'contorno': PE, **OL}.items(): i = P.astype(int); r.setdefault(k, []).append((sobra(P, P + np.stack([dx[i[:, 1], i[:, 0]], dy[i[:, 1], i[:, 0]]], 1)) / 580 * 100, t))
    print(nome, {k: 'pior %.2f%% em %.1fs' % max(v) for k, v in r.items()})
