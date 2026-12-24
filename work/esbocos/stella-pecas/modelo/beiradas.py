"""AS BEIRADAS DA CABECA DELA: a linha da mandibula, lida das 120 fotos da cabeca, e onde o cabelo comeca no alto, lido das 192 do cabelo, que ja temos (dono 24/12 00:37: nenhuma foto nova). O que esta acima dela gira inteiro com a cabeca; o que esta abaixo e o pescoco, que so dobra e nunca estica.
   python3 beiradas.py   -> acrescenta 'queixo' (120 x 43 colunas de HW) e 'alto' (192 x 51 colunas de CW), em alturas na regua da cabeca, em oficina/cabelo.json. Rodar depois de cabelo_dados.py"""
import cv2, json, numpy as np, pathlib
O = pathlib.Path(__file__).resolve().parent / 'oficina'; d = json.load(open(O / 'cabelo.json')); QN = 43; W, H = 260, 384; S = d['HH'] / H; T0 = d['T0']; F = [cv2.imread(str(O / f'cabeca-{i}.webp'), -1) for i in (0, 1)]
def foto(n): s = F[n // 60]; m = n % 60; return s[m // 10 * H:(m // 10 + 1) * H, m % 10 * W:(m % 10 + 1) * W].astype(np.float32)
def linha(q):   # o traco escuro com pele clara em cima e sombra do pescoco (ou nada) embaixo
    a = q[..., 3] / 255; b = q[..., :3]; L = b @ np.float32([.11, .59, .3]); claro = (L > 205) & (a > .8); baixo = ((a > .8) & (b[..., 2] - b[..., 1] > 34) & (L > 150) & (L < 205)) | (a < .4); traco = (L < 150) & (a > .4); o = np.full(W, np.nan)
    for x in range(W):
        for y in range(int((478 + T0) / S), int((366 + T0) / S), -1):
            if traco[y, x] and L[y, x] <= L[y - 1:y + 2, x].min() + 1e-3 and claro[y - 9:y - 3, x].mean() > .6 and baixo[y + 4:y + 9, x].mean() > .6: o[x] = y * S - T0; break
    return o
X = np.linspace(0, W - 1, QN); R = []
for n in range(120):
    o = linha(foto(n)); k = np.flatnonzero(o == o); R.append(np.full(QN, 392.) if len(k) < 12 else np.interp(X, k, cv2.GaussianBlur(o[k].astype(np.float32)[None], (0, 0), 1.2)[0], left=min(o[k[0]], 392), right=min(o[k[-1]], 392)))
R = np.array(R); R = (np.roll(R, 1, 0) + 2 * R + np.roll(R, -1, 0)) / 4; CB = [cv2.imread(str(O / f'cabelo-{i:02d}.webp'), -1)[..., 3] for i in range(12)]; w, h = CB[0].shape[1] // 4, CB[0].shape[0] // 4; A = []
for n in range(192): m = n % 16; q = CB[n // 16][m // 4 * h:(m // 4 + 1) * h, m % 4 * w:(m % 4 + 1) * w] > 128; y = np.where(q.any(0), q.argmax(0) * d['CH'] / h - T0, 150.); A.append(np.interp(np.linspace(0, w - 1, 51), np.arange(w), y).clip(0, 150))
d['alto'] = [round(float(v)) for v in np.ravel(A)]
d['queixo'] = [round(float(v), 1) for v in R.ravel()]; json.dump(d, open(O / 'cabelo.json', 'w'), separators=(',', ':')); print(R[0].round().astype(int)[::4], R[45].round().astype(int)[::4], R[70].round().astype(int)[::6])
