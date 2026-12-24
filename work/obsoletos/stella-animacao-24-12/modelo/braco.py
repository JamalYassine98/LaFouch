"""O BRACO COM LIGAMENTOS (dono 22/12 23:50: "parece que e uma boneca de pano, em vez de uma articulacao estruturada de um ser humano" · "basta aumentar os pontos e colocar ligamentos").
bracos.png (Flow, de graca) = a mesma manga com o cotovelo dobrado em seis graus. Os ossos sao retos e de medida fixa; o cotovelo e uma dobradica com limite; a manga TROCA para a dobra pintada mais perto e so acerta os poucos graus que faltam, bem na junta.
   python3 braco.py     -> braco.npz"""
import cv2, numpy as np, pathlib, math
from ossos_modelo import sm, f32
A = pathlib.Path(__file__).parent; ESC = .42
JUNTAS = [((198, 370), (222, 850), (254, 1262)), ((566, 370), (592, 858), (738, 1190)), ((930, 370), (957, 848), (1264, 1030)), ((1375, 370), (1397, 832), (1738, 838)), ((1875, 370), (1907, 820), (2190, 636)), ((2361, 370), (2390, 812), (2603, 568))]; JUNTAS = [tuple(np.array(p, float) for p in j) for j in JUNTAS]   # ombro, cotovelo, boca da manga
FOLHO = [[(100, 850), (400, 850), (1, 0)], [(588, 808), (650, 812), (678, 838), (690, 838), (1, -.6)], [(935, 820), (985, 782), (1046, 792), (1062, 790), (1, -1)], [(1375, 800), (1415, 766), (1450, 745), (1486, 742), (1500, 738), (.7, -1)], [(1878, 800), (1905, 752), (1945, 697), (1980, 690), (1996, 680), (.5, -1)], [(2340, 795), (2362, 733), (2420, 688), (2447, 650), (2464, 606), (2474, 592), (.7, -1)]]   # por onde o antebraco se separa do braco: a linha da dobra e, no fim, a direcao do vao
CIMA, BAIXO = 470 * ESC, 372 * ESC   # as medidas dos dois ossos dela
def dobra(a, b): return math.degrees(math.atan2(a[0] * b[1] - a[1] * b[0], a @ b))   # quanto o osso de baixo vira em relacao ao de cima, na tela (com lado)
GRAUS = [abs(dobra(e - o, p - e)) for o, e, p in JUNTAS]
def limite(cima, baixo, menor=4., maior=145.):   # o ligamento do cotovelo, no quarto: nunca estica para tras nem passa do fim
    u, v = cima / np.linalg.norm(cima), baixo / np.linalg.norm(baixo); g = math.degrees(math.acos(np.clip(u @ v, -1, 1))); n = np.clip(g, menor, maior); lado = v - (v @ u) * u; L = np.linalg.norm(lado)
    return v if abs(n - g) < 1e-6 or L < 1e-6 else math.cos(math.radians(n)) * u + math.sin(math.radians(n)) * lado / L
def qual(g, antes=None):   # a dobra pintada mais perto; so troca quando passou bem da metade, para nao ficar indo e voltando
    d = [abs(abs(g) - x) for x in GRAUS]; n = int(np.argmin(d)); return antes if antes is not None and d[antes] < d[n] + 4 else n
def manga(p, n, S, C, P, tam, ante=False):   # p = pontos da folha; S, C, P = ombro, cotovelo e pulso na tela
    o, e, b = JUNTAS[n]; esp = dobra(C - S, P - C) > 0; p = p.astype(float); m = lambda q: np.stack([2 * o[0] - q[..., 0], q[..., 1]], -1) if esp else np.array(q, float); p, o, e, b = m(p), m(o), m(e), m(b)   # dobra para o outro lado = a mesma folha no espelho
    def osso(a0, a1, z0, z1):
        r, s = a1 - a0, z1 - z0; c = np.hypot(*s) / (np.hypot(*r) * ESC * tam); u, v = r / np.hypot(*r), s / max(np.hypot(*s), 1e-6); d = p - a0; return z0 + ESC * tam * (np.outer(d @ u * c, v) + np.outer(d @ [-u[1], u[0]], [-v[1], v[0]]))
    bis = (e - o) / np.hypot(*(e - o)) + (b - e) / np.hypot(*(b - e)); bis /= np.hypot(*bis); x = (p - e) @ bis; per = np.array([-bis[1], bis[0]]); per = per if per @ (o - e) > 0 else -per; den = sm(5, 75, (p - e) @ per); w = sm(-34, 34, x); w = (np.maximum(w, den) if ante else w * (1 - den) + (x > 0) * den)[:, None]   # por fora do cotovelo o pano dobra macio; por dentro cada osso leva o seu lado inteiro, sem a malha dobrar por cima dela mesma
    return osso(o, e, S, C) * (1 - w) + osso(e, b, C, P) * w
if __name__ == '__main__':
    import partes as T
    o = {}; print('dobras pintadas', [round(g) for g in GRAUS])
    for n, (x, y, c, a) in enumerate(T.recorta(cv2.imread(str(A / 'bracos.png')), 6)): G = np.zeros((1530, 2720, 4), np.uint8); h, w = a.shape; G[y:y + h, x:x + w] = np.dstack([c, a * 255]).clip(0, 255).astype(np.uint8)[:1530 - y, :2720 - x]; o[f'manga{n}'] = G; m = np.zeros((1530, 2720), np.uint8); cv2.fillPoly(m, [np.int32(([(-3000, FOLHO[n][0][1])] + list(FOLHO[n][:-1]) + [np.array(FOLHO[n][-2]) + 3000 * np.array(FOLHO[n][-1]), (9000, -3000), (9000, 6000), (-3000, 6000)]))], 255, cv2.LINE_AA); A_ = G.copy(); A_[..., 3] = A_[..., 3] * (m / 255.); o[f'ante{n}'] = A_   # ante = o antebraco com o contorno que o desenho ja traz na dobra; vai por cima da mao e do braco
    np.savez_compressed(A / 'braco.npz', **o)
