"""AS MAOS (dono 22/12 22:50: "ja fazer as articulacoes dos dedos das maos"). maos.png = o dorso; palmas.png = a palma; as duas do Flow, de graca.
Cada dedo e uma fila de tres juntas; dobrar para ca ou para la encurta o dedo na tela, abrir o leque gira ele na base.
   python3 maos.py      -> maos.npz (a palma inteira e, do braco pintado, a manga e a mao separadas)"""
import cv2, numpy as np, pathlib, math
from ossos_modelo import J, sm, giro, f32
A = pathlib.Path(__file__).parent
DEDOS = dict(indicador=[(383, 326), (371, 243), (361, 182), (352, 100)], medio=[(456, 322), (454, 222), (459, 154), (463, 68)], anelar=[(516, 334), (524, 252), (539, 187), (550, 108)], minimo=[(560, 376), (588, 311), (608, 271), (633, 204)], polegar=[(345, 470), (312, 428), (290, 372), (228, 316)]); DEDOS = {k: np.array(v, float) for k, v in DEDOS.items()}
PULSO = np.array([452., 598.]); ESC = 118 / 530   # do desenho grande para o tamanho da mao dela
def dono(p):   # de quem e cada ponto da palma: o dedo mais perto, so depois da base dele
    W = {}; d = {}
    for k, q in DEDOS.items():
        m = np.full(p.shape[:-1], 1e9)
        for a, b in zip(q[:-1], q[1:]): u = b - a; t = (((p - a) @ u) / (u @ u)).clip(0, 1.6 if b is q[-1] else 1); m = np.minimum(m, np.linalg.norm(p - (a + t[..., None] * u), axis=-1))
        d[k] = m
    for k, q in DEDOS.items(): perto = np.min([d[o] for o in d if o != k], 0); u = (q[1] - q[0]) / np.linalg.norm(q[1] - q[0]); W[k] = sm(-34, 14, (p - q[0]) @ u) * sm(-10, 6, perto - d[k])
    return W
def palma(p, onde, rumo, tam, a, W, lado=1.):
    """p = pontos do desenho · onde/rumo = o pulso e para onde a mao aponta (radianos, 0 = para cima) · a: por dedo (dobra 0..1, leque em graus) · lado: 1 = palma de frente, 0 = de perfil"""
    r = p.astype(float).copy()
    for k, q in DEDOS.items():
        do, le = a.get(k, (0., 0.)); w = W[k][..., None]; d = r.copy(); x = p.astype(float)
        for i in (2, 1, 0):   # da ponta para a base: cada junta encurta e inclina o que vem depois dela
            u = (q[i + 1] - q[i]) / np.linalg.norm(q[i + 1] - q[i]); al = (x - q[i]) @ u; c = math.cos(math.radians(do * (55, 62, 40)[i])); v_ = sm(-14, 10, al); x = x - (np.maximum(al, 0) * (1 - c) * v_)[..., None] * u
        x = giro(x, q[0], le); r = r + (x - p) * w
    d = (r - PULSO) * ESC * tam * [lado, 1]; c, s = math.cos(rumo), math.sin(rumo); return onde + np.stack([d[..., 0] * c - d[..., 1] * s, d[..., 0] * s + d[..., 1] * c], -1)
if __name__ == '__main__':
    import partes as T
    I = cv2.imread(str(A / 'palmas.png'))[:, :900]; I[:, 700:] = 205; I = I[:775]; Jm = I.astype(f32); d = np.abs(Jm - 205).max(2); n, l, s, c = cv2.connectedComponentsWithStats((d < 24).astype(np.uint8), connectivity=4); fundo = l == 1 + np.argmax(s[1:, 4]); n, l, s, c = cv2.connectedComponentsWithStats((~fundo).astype(np.uint8)); m = (l == 1 + np.argmax(s[1:, 4])).astype(f32); m = (cv2.GaussianBlur(m, (0, 0), 1.6) > .5).astype(np.uint8)
    miolo = cv2.erode(m, np.ones((3, 3), np.uint8), iterations=2); cor = cv2.inpaint(I, 1 - miolo, 3, cv2.INPAINT_TELEA).astype(f32); cor = np.where(miolo[..., None] > 0, Jm, np.minimum(cor, cv2.erode(cor, np.ones((5, 5))) * .9)); a = np.clip(cv2.GaussianBlur(m.astype(f32), (0, 0), 1.6) * 2.2 - .95, 0, 1); yy, xx = np.mgrid[:a.shape[0], :a.shape[1]].astype(f32); a = a * (1 - sm(596, 602, yy))   # sem o punho: a manga dela cobre
    G = np.load(A / 'frente34.npz'); o = dict(palmaD=np.dstack([cor, a * 255]).clip(0, 255).astype(np.uint8))
    for lado in 'D':   # a manga de um lado, a mao pintada do outro: a pele abaixo do punho
        q = G['braco' + lado].copy(); c_ = q[..., :3].astype(f32); u = (J['ponta' + lado] - J['pulso' + lado]); u /= np.linalg.norm(u); yy, xx = np.mgrid[:q.shape[0], :q.shape[1]].astype(f32); s_ = (xx - J['pulso' + lado][0]) * u[0] + (yy - J['pulso' + lado][1]) * u[1]; h = sm(4, 8, s_); mao = q.copy(); mao[..., 3] = (q[..., 3] * sm(-9, -5, s_)).astype(np.uint8); q[..., 3] = (q[..., 3] * (1 - h)).astype(np.uint8); o['manga' + lado] = q; o['mao' + lado] = mao
    np.savez_compressed(A / 'maos.npz', **o); print({k: v.shape for k, v in o.items()})
