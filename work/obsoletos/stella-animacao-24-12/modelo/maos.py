"""AS MAOS (dono 22/12 22:50: "ja fazer as articulacoes dos dedos das maos"). gira.png = a mesma mao dando a volta em seis desenhos; maos.png = dorso, pinca, punho; palmas.png = palmas. Tudo do Flow, de graca.
O QUE GIRA TROCA DE DESENHO, nunca se espreme (dono 22/12 23:37).
Cada dedo e uma fila de tres juntas; dobrar para ca ou para la encurta o dedo na tela, abrir o leque gira ele na base.
   python3 maos.py      -> maos.npz (a volta da mao e, do braco pintado, a manga e a mao separadas)"""
import cv2, numpy as np, pathlib, math
from ossos_modelo import J, sm, giro, f32
A = pathlib.Path(__file__).parent
X6, Y6 = 1696, 340; DEDOS = dict(indicador=[(607, 352), (597, 250), (594, 180), (586, 82)], medio=[(685, 347), (686, 232), (688, 143), (692, 46)], anelar=[(752, 357), (760, 260), (768, 180), (776, 90)], minimo=[(812, 392), (832, 328), (846, 277), (864, 202)], polegar=[(585, 545), (540, 480), (520, 408), (465, 335)]); DEDOS = {k: np.array(v, float) + [X6, Y6] for k, v in DEDOS.items()}
ESC = 118 / 693; PULSOS = {2: (768, 1078), 3: (1172, 1078), 4: (1568, 1078), 5: (1921, 1078), 6: (2392, 1078), 'solta': (1055, 634)}; TAM = {'solta': 1.2}; PULSO = np.array(PULSOS[6], float)   # gira.png: a mesma mao dando a volta, do dorso (2) a palma (6) · solta = a palma relaxada, dedos curvos (palmas.png)
def dono(p):   # de quem e cada ponto da palma: o dedo mais perto, so depois da base dele
    W = {}; d = {}
    for k, q in DEDOS.items():
        m = np.full(p.shape[:-1], 1e9)
        for a, b in zip(q[:-1], q[1:]): u = b - a; t = (((p - a) @ u) / (u @ u)).clip(0, 1.6 if b is q[-1] else 1); m = np.minimum(m, np.linalg.norm(p - (a + t[..., None] * u), axis=-1))
        d[k] = m
    for k, q in DEDOS.items(): perto = np.min([d[o] for o in d if o != k], 0); u = (q[1] - q[0]) / np.linalg.norm(q[1] - q[0]); W[k] = sm(-44, 18, (p - q[0]) @ u) * sm(-13, 8, perto - d[k])
    return W
def palma(p, onde, rumo, tam, a, W):
    """p = pontos do desenho · onde/rumo = o pulso e para onde a mao aponta (radianos, 0 = para cima) · a: por dedo (dobra 0..1, leque em graus)"""
    r = p.astype(float).copy()
    for k, q in DEDOS.items():
        do, le = a.get(k, (0., 0.)); w = W[k][..., None]; d = r.copy(); x = p.astype(float)
        for i in (2, 1, 0):   # da ponta para a base: cada junta encurta e inclina o que vem depois dela
            u = (q[i + 1] - q[i]) / np.linalg.norm(q[i + 1] - q[i]); al = (x - q[i]) @ u; c = math.cos(math.radians(do * (55, 62, 40)[i])); v_ = sm(-18, 13, al); x = x - (np.maximum(al, 0) * (1 - c) * v_)[..., None] * u
        x = giro(x, q[0], le); r = r + (x - p) * w
    d = (r - PULSO) * ESC * tam; c, s = math.cos(rumo), math.sin(rumo); return onde + np.stack([d[..., 0] * c - d[..., 1] * s, d[..., 0] * s + d[..., 1] * c], -1)
def poe(p, n, onde, rumo, tam):   # um dos desenhos da volta, no pulso, apontando para onde a mao vai
    d = (p - np.array(PULSOS[n], float)) * ESC * tam * TAM.get(n, 1.); c, s = math.cos(rumo), math.sin(rumo); return onde + np.stack([d[..., 0] * c - d[..., 1] * s, d[..., 0] * s + d[..., 1] * c], -1)
if __name__ == '__main__':
    import partes as T
    o = {}
    for n, (x, y, c, a) in enumerate(T.recorta(cv2.imread(str(A / 'gira.png')), 6), 1):
        if n == 1: continue
        yy = np.mgrid[:a.shape[0], :a.shape[1]][0] + y; G_ = np.zeros((1300, 2720, 4), np.uint8); a = a * (1 - sm(1066, 1071, yy)); h, w = a.shape; G_[y:y + h, x:x + w] = np.dstack([c, a * 255]).clip(0, 255)[:1300 - y, :2720 - x]; o[f'gira{n}'] = G_
    x0, x1, y1 = 840, 1260, 760; x, y, c, a = T.recorta(cv2.imread(str(A / 'palmas.png'))[:y1, x0:x1], 1)[0]; yy = np.mgrid[:a.shape[0], :a.shape[1]][0] + y; a = a * (1 - sm(624, 629, yy)); G_ = np.zeros((1300, 2720, 4), np.uint8); h, w = a.shape; G_[y:y + h, x0 + x:x0 + x + w] = np.dstack([c, a * 255]).clip(0, 255); o['solta'] = G_
    G = np.load(A / 'frente34.npz'); q = G['bracoD'].copy(); u = J['pontaD'] - J['pulsoD']; u /= np.linalg.norm(u); yy, xx = np.mgrid[:q.shape[0], :q.shape[1]].astype(f32); s_ = (xx - J['pulsoD'][0]) * u[0] + (yy - J['pulsoD'][1]) * u[1]; q[..., 3] = (q[..., 3] * sm(3, 7, s_)).astype(np.uint8); o['maoD'] = q   # a mao pendurada, do braco pintado
    np.savez_compressed(A / 'maos.npz', **o); print({k: v.shape for k, v in o.items()})
