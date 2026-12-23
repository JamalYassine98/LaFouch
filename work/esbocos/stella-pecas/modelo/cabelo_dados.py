"""O CABELO POR MECHAS (dono 23/12 13:21: "a fisica do cabelo, que e diferente de pano"). Junta as pecas pintadas, alinhadas na mesma regua, para oficina/fios.js:
   16 cabecas (os 8 lados + os 8 do meio), o cabelo de tras inteiro nos 8 lados, a mecha solta do lado do rosto. Regua: pontos da cabeca (467 do alto ao queixo; 2480 = 1 m), x=0 no eixo, y=0 no alto.
   python3 cabelo_dados.py [previa.jpg]"""
import sys, json, pathlib, cv2, numpy as np
A = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(A)); from peca import solta, LADOS
F = A.parent / 'desenhos/partes/flow'; O = A / 'oficina'; CW, CH, T0 = 760, 910, 30; E = 1.22
def cobre(q): m = q[..., 3] > 128; return m
def faixa(q, a, b): x = np.where(cobre(q)[a:b].any(0))[0]; return x.min(), x.max()
def casa(q, x, y): M = np.float32([[1, 0, x], [0, 1, y]]); p = q.astype(np.float32); p[..., :3] *= p[..., 3:] / 255; p = cv2.warpAffine(p, M, (CW, CH), flags=cv2.INTER_LINEAR); return p   # cor ja multiplicada pela transparencia
def recorta(q): m = cobre(q); ys, xs = np.where(m); return q[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
def pecas():
    C = np.load(A / 'pecas/cabeca.npz'); a = [recorta(C[l]) for l in LADOS]; b = [recorta(p[2]) for p in solta(cv2.imread(str(F / 'rosto-meio.jpg')), 15000)]; alt = np.mean([q.shape[0] for q in a]); H = []
    for i in range(8):
        H.append(a[i]); q = b[i]; k = alt / q.shape[0]; H.append(cv2.resize(q, None, fx=k, fy=k, interpolation=cv2.INTER_AREA if k < 1 else cv2.INTER_CUBIC))
    T = [recorta(p[2]) for p in solta(cv2.imread(str(F / 'cabelo-tras.jpg')), 15000)]; T = [cv2.resize(q, None, fx=E, fy=E, interpolation=cv2.INTER_CUBIC) for q in T]
    L = [recorta(p[2]) for p in solta(cv2.imread(str(F / 'mecha.jpg')), 8000)]; return H, T, L
def alinha(H, T):   # o cranio e uma bola: o meio dele (na altura da testa) fica no eixo; o cabelo casa com o cranio na mesma altura
    X = [-(sum(faixa(q, 90, 200)) / 2) for q in H]; Y = []
    for i, q in enumerate(T):
        h = H[2 * i]; a0, a1 = [v + X[2 * i] for v in faixa(h, 90, 200)]; b0, b1 = faixa(q, 100, 210); l = LADOS[i]
        Y.append(a1 + 4 - b1 if l in ('esquerda', 'costas34') else a0 - 4 - b0 if l in ('direita', 'costas34d') else -(b0 + b1) / 2)
    s = lambda a: 28 * np.sin(np.radians(a)); return [x - s(22.5 * i) for i, x in enumerate(X)], [y - s(45 * i) for i, y in enumerate(Y)]   # quem gira e o pescoco: ele fica parado e o cranio anda em volta
if __name__ == '__main__':
    H, T, L = pecas(); X, Y = alinha(H, T); print('cabecas', [q.shape[:2] for q in H]); print('meio do pescoco', [int(sum(faixa(q, 520, 535)) / 2 + x) for q, x in zip(H, X)]); print('mechas', [q.shape[:2] for q in L])
    if len(sys.argv) > 1:
        o = []
        for i in range(16):
            b = np.full((CH, CW, 3), 205, np.float32); k = i // 2 if i % 2 == 0 else (i // 2 + (1 if i % 4 == 3 else 0)) % 8; h = casa(H[i], CW / 2 + X[i], T0); t = casa(T[k], CW / 2 + Y[k], T0 - 6)
            for p in ((h, t) if k in (3, 4, 5) else (t, h)): b = b * (1 - p[..., 3:] / 255) + p[..., :3]
            b = b.clip(0, 255).astype(np.uint8); cv2.putText(b, '%.1f h%d' % (i * 22.5, k), (10, 40), 0, 1, (0, 0, 200), 2); o.append(cv2.resize(b, None, fx=.6, fy=.6, interpolation=cv2.INTER_AREA))
        cv2.imwrite(sys.argv[1], np.vstack([np.hstack(o[j:j + 4]) for j in range(0, 16, 4)]))
    tira = lambda p: np.dstack([np.where(p[..., 3:] > 0, p[..., :3] * 255 / np.maximum(p[..., 3:], 1), p[..., :3]), p[..., 3]]).clip(0, 255).astype(np.uint8); grava = lambda n, c, col: cv2.imwrite(str(O / n), np.vstack([np.hstack(c[j:j + col]) for j in range(0, len(c), col)]), [cv2.IMWRITE_WEBP_QUALITY, 88])
    c = [casa(q, CW / 2 + Y[i], T0 - 6) for i, q in enumerate(T)]; y = np.arange(CH)[:, None, None] - T0
    for i in (0, 1, 2, 6, 7): c[i] = c[i] * np.clip((y - 90) / 110., 0, 1)   # em cima, de frente e de lado, quem aparece e a cabeca
    grava('cabelo.webp', [tira(p) for p in c], 4); HW, HH = 580, 640; grava('cabecas.webp', [tira(casa(q, CW / 2 + X[i], T0))[T0 - 10:T0 - 10 + HH, (CW - HW) // 2:(CW + HW) // 2] for i, q in enumerate(H)], 8)
    LW, LH, k = 220, 540, .8; m = []
    for q in L: q[..., 3] = cv2.GaussianBlur(cv2.erode(q[..., 3], np.ones((3, 3)), iterations=2), (0, 0), .8); q = cv2.resize(q, None, fx=k, fy=k, interpolation=cv2.INTER_AREA); a = q[..., 3] > 128; xs = np.where(a[int(190 * k):int(330 * k)].any(0))[0]; p = casa(q, LW / 2 - (xs.min() + xs.max()) / 2, 10)[:LH, :LW]; m.append(tira(p * np.clip((np.arange(LH)[:, None, None] - 245) / 80., 0, 1)))   # a raiz some dentro da mecha curta da cabeca
    grava('mecha.webp', m, 8); hs = list(range(150, 811, 20)); lar = lambda p, h: (lambda x: (x.min() - CW / 2, x.max() - CW / 2) if len(x) else (0, 0))(np.where(p[T0 + h - 8:T0 + h + 8, :, 3].max(0) > 128)[0])
    la = [(lar(c[4], h)[1] - lar(c[4], h)[0]) / 2 for h in hs]; tr = [lar(c[2], h)[1] for h in hs]; S = lambda v: [round(float(x), 1) for x in cv2.GaussianBlur(np.maximum.accumulate(np.float32(v))[None], (0, 0), 1.6)[0]]
    json.dump(dict(CW=CW, CH=CH, T0=T0, HW=HW, HH=HH, HT=10, LW=LW, LH=LH, hs=hs, lado=S(la), tras=S(tr)), open(O / 'cabelo.json', 'w')); print('lado', S(la)[::5], 'tras', S(tr)[::5]); print({n: (O / n).stat().st_size for n in ('cabelo.webp', 'cabecas.webp', 'mecha.webp')})
