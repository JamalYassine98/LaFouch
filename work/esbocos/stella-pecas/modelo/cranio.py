"""O CRANIO, A MANDIBULA E A BOCHECHA DELA, em volume (dono 24/12 00:53: "o segredo esta nas LEIS da fisica, e existem estudos artisticos"). Esculpido pelas 120 fotos em volta da cabeca: cada uma tira o que fica fora do rosto naquele lado (acima da linha da mandibula, beiradas.py). Nada e inventado e nada depende de foto nova.
   python3 cranio.py   -> cranio.npz: V (volume 0..1), passo e origem em pontos da cabeca (x lado esquerdo dela, y para baixo, z para a frente)"""
import cv2, json, numpy as np, pathlib
from scipy import ndimage as nd
A = pathlib.Path(__file__).resolve().parent; O = A / 'oficina'; d = json.load(open(O / 'cabelo.json')); W, H = 260, 384; S = d['HH'] / H; T0 = d['T0']; F = [cv2.imread(str(O / f'cabeca-{i}.webp'), -1) for i in (0, 1)]
# o angulo de cada foto da cabeca, pelo par com as do cabelo
q = {}
for a, p, e in zip(d['ang'], d['par'], d['des']): q.setdefault(p, []).append((a - e + 180) % 360 - 180)
k = np.array(sorted(q)); ang = np.interp(np.arange(120), k, np.unwrap(np.radians([np.mean(np.unwrap(np.radians(q[i]))) * 180 / np.pi for i in k]))); QN = 43; J = np.array(d['queixo']).reshape(120, QN)
# cada desenho anda um tico para os lados: a ponta do queixo diz quanto (ela gira a 114 pontos do eixo)
xq = np.linspace(-210, 210, QN); ve = J.max(1) > 445; w_ = np.clip(J - J.max(1, keepdims=True) + 6, 0, None); ponta = (w_ * xq).sum(1) / w_.sum(1); foge = nd.gaussian_filter1d(np.interp(np.arange(120), np.flatnonzero(ve), (ponta + 114 * np.sin(ang))[ve]), 2)
P = 3.; X = np.arange(-198, 199, P); Y = np.arange(-6, 478, P); xx, zz = np.meshgrid(X, X, indexing='ij'); FORA = 18; V = np.ones((FORA, len(Y), len(X), len(X)), np.float32)   # desenho nao e foto: os lados nao concordam ao milimetro. So sai o que FORA deles mandam tirar
for n in range(119):
    s = F[n // 60]; m = n % 60; a = s[m // 10 * H:(m // 10 + 1) * H, m % 10 * W:(m % 10 + 1) * W, 3].astype(np.float32) / 255; yq = np.interp(np.arange(W), np.linspace(0, W - 1, QN), J[n]) + 2; yy = np.arange(H)[:, None] * S - T0; a *= np.clip((yq[None] - yy) / S + .5, 0, 1) if np.cos(ang[n]) > -.35 else 1   # so o rosto: o pescoco nao entra. De costas o queixo esta ATRAS do pescoco: nao se ve, e o que nao se ve nao se tira
    u = ((xx * np.cos(ang[n]) - zz * np.sin(ang[n])) + foge[n]) / S + W / 2 - .5; l = (Y + T0) / S
    c = np.stack([cv2.remap(a, u.astype(np.float32), np.full_like(u, l[i], np.float32), cv2.INTER_LINEAR) for i in range(len(Y))])
    for f in range(FORA): c, V[f] = np.maximum(c, V[f]), np.minimum(c, V[f])   # guarda os mais severos, em ordem
V = V[-1]; V = (V + V[:, ::-1]) / 2   # o osso e igual dos dois lados
# a orelha e outra peca: sai o que e fino demais para ser osso
b = np.mgrid[-7:8, -7:8, -7:8]; bola = (b ** 2).sum(0) <= 50; osso = nd.distance_transform_edt(~nd.binary_erosion(V > .5, bola, border_value=1)) <= 7.1; V = np.minimum(V, nd.gaussian_filter(osso.astype(np.float32), .8)); V = nd.gaussian_filter(V, (2.2, 2.2, 2.2)); np.savez_compressed(A / 'cranio.npz', V=V.astype(np.float16), passo=P, x0=X[0], y0=Y[0])
if __name__ == '__main__':
    print('volume', V.shape, 'cheio %.2f' % (V > .5).mean())
    for y in (60, 150, 230, 300, 360, 400, 430, 450):
        i = int((y - Y[0]) / P); m = V[i] > .5; gx = np.flatnonzero(m.any(1)); gz = np.flatnonzero(m.any(0)); f = np.flatnonzero(J[:8].mean(0) >= y); print(y, 'largura', len(gx) * P, '(no desenho %.0f)' % (xq[f[-1]] - xq[f[0]]) if y > 385 and len(f) else '', 'fundo de %.0f a %.0f' % (X[gz[0]], X[gz[-1]]) if len(gz) else '-')
