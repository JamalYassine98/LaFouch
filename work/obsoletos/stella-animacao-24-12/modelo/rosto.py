"""O ROSTO (dono 22/12 23:37: "POR ISSO temos os materiais de todas as partes"). rostos.png = a mesma cabeca oito vezes, do Flow, de graca; so os olhos e a boca mudam.
Daqui sai so o pedaco que mudou, posto por cima da cabeca do modelo: qualquer olho com qualquer boca.
   python3 rosto.py      -> rosto.npz"""
import cv2, numpy as np, pathlib
from ossos_modelo import f32
A = pathlib.Path(__file__).parent; NOMES = ['aberto', 'meio', 'fecha', 'feliz', 'a', 'o', 'e', 'espanto']; OLHO, BOCA = (640, 185, 850, 318), (690, 306, 800, 372)   # onde cada um mora na cabeca do modelo
if __name__ == '__main__':
    import partes as T
    G = np.load(A / 'frente34.npz')['cabeca']; base = G[..., :3].astype(f32); al = G[..., 3:].astype(f32) / 255; L = T.recorta(cv2.imread(str(A / 'rostos.png')), 8); L = sorted(L, key=lambda v: (v[1] > 600, v[0])); F = [None] * 8; alvo = base * al + 205 * (1 - al); x0, y0, x1, y1 = 640, 84, 895, 222
    cin = lambda q: cv2.cvtColor(q.astype(f32), cv2.COLOR_BGR2GRAY)
    for i, (x, y, c, a) in enumerate(L):   # poe cada cabeca exatamente em cima da nossa
        q = c * a[..., None] + 205 * (1 - a[..., None]); v_ = cv2.invertAffineTransform(np.float32([[.603, 0, 641 - 6 * .603], [0, .603, 81 - 6 * .603]])).astype(np.float64); v_[:, 2] += v_[:, :2] @ [x0, y0]
        _, m = cv2.findTransformECC(cin(alvo[y0:y1, x0:x1]), cin(cv2.GaussianBlur(q, (0, 0), .8)), v_.astype(f32), cv2.MOTION_AFFINE, (3, 300, 1e-7)); m = m.astype(np.float64); m[:, 2] -= m[:, :2] @ [x0, y0]   # pelo cabelo do alto, que e igual em todas
        F[i] = cv2.warpAffine(cv2.GaussianBlur(q, (0, 0), .6), m, (alvo.shape[1], alvo.shape[0]), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP, borderValue=(205, 205, 205)); print(NOMES[i], 'diferenca fora do rosto %.1f' % np.abs(cin(F[i]) - cin(alvo))[90:190, 680:880].mean())
    o = {}
    for i in range(1, 8):
        for nome, (a, b, c, d) in (('olho', OLHO), ('boca', BOCA)):
            if (nome == 'olho' and i in (4, 5, 6)) or (nome == 'boca' and i in (1, 2)): continue
            df = np.abs(F[i] - F[0]).max(2)[b:d, a:c]; m = cv2.dilate((cv2.GaussianBlur(df, (0, 0), 1.2) > 11).astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (9, 9))); m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (15, 15))); n, l, s, _ = cv2.connectedComponentsWithStats(m); m = np.isin(l, [k for k in range(1, n) if s[k, 4] > 260]).astype(f32); borda = np.zeros_like(m); borda[4:-4, 4:-4] = 1; m = cv2.GaussianBlur(m * borda, (0, 0), 2.); o[f'{nome}-{NOMES[i]}'] = np.dstack([F[i][b:d, a:c], m * 255]).clip(0, 255).astype(np.uint8)
    np.savez_compressed(A / 'rosto.npz', **o); print(list(o))
class Rosto:
    def __init__(s, cabeca): s.c, s.n, s.feitos = cabeca, np.load(A / 'rosto.npz'), {}
    def __call__(s, olho, boca):
        if (olho, boca) not in s.feitos:
            q = s.c.astype(f32).copy()
            for nome, v, (a, b, c, d) in (('olho', olho, OLHO), ('boca', boca, BOCA)):
                if f'{nome}-{v}' in s.n.files: p = s.n[f'{nome}-{v}'].astype(f32); w = p[..., 3:] / 255; q[b:d, a:c, :3] = q[b:d, a:c, :3] * (1 - w) + p[..., :3] * w
            s.feitos[olho, boca] = q.clip(0, 255).astype(np.uint8)
        return s.feitos[olho, boca]
