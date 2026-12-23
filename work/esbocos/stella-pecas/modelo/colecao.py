"""A COLECAO DAS PARTES DELA (dono 23/12 11:53: "pegar MAIS partes, desta vez considerando a articulacao, e inclinacao de cada coisa").
De cada um dos 8 lados aprovados sai cada parte do corpo, no lugar dela, com o quanto dela esta a vista (o resto esta atras de outra parte e precisa ser pintado).
   python3 colecao.py  -> colecao.npz (rotulo.<lado>, vista.<lado>) """
import sys, pathlib, cv2, numpy as np, json
A = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(A)); import dela as DE; f32 = np.float32
PARTES = ['cabeca', 'tronco', 'bracoE', 'bracoD', 'antebracoE', 'antebracoD', 'maoE', 'maoD', 'saia', 'coxaE', 'coxaD', 'canelaE', 'canelaD', 'peE', 'peD']   # 1..15
def fundura(s, k, R):   # quem esta na frente em cada ponto do desenho k: a parte e a que distancia
    Z = np.full((1000, 600), -9e9, f32); Q = np.zeros((1000, 600), np.uint8); so = {}; c, n = np.cos(s.an[k]), np.sin(s.an[k])
    for p, a in R.items():
        i = PARTES.index('cabeca' if p == 'cabelo' else p) + 1; q = s.ve(k, a); w = a[..., 0] * n + a[..., 2] * c   # w = para perto de quem olha
        z = np.full((1000, 600), -9e9, f32); m = np.zeros((1000, 600), np.uint8)
        for j in range(len(q) - 1):
            for t in range(28):
                u = (t + 1) % 28; f = np.array([q[j, t], q[j, u], q[j + 1, u], q[j + 1, t]]); d = float(np.mean([w[j, t], w[j, u], w[j + 1, u], w[j + 1, t]])); b = np.zeros_like(m); x0, y0 = np.floor(f.min(0)).astype(int); x1, y1 = np.ceil(f.max(0)).astype(int) + 1
                if x0 < 0 or y0 < 0: continue
                b = np.zeros((y1 - y0 + 1, x1 - x0 + 1), np.uint8); cv2.fillConvexPoly(b, np.int32(np.round(f - [x0, y0])), 1); v = z[y0:y1 + 1, x0:x1 + 1]; b = b[:v.shape[0], :v.shape[1]]; v[(b > 0) & (v < d)] = d
        m = z > -1e9; so[i] = so.get(i, np.zeros_like(m)) | m; g = z > Z; Z[g] = z[g]; Q[g] = i
    return Q, so
def limpa(r):   # pedacinho solto de uma parte dentro de outra passa a ser da vizinha
    for i in range(1, 16):
        c, l, st, _ = cv2.connectedComponentsWithStats((r == i).astype(np.uint8), connectivity=4)
        if c < 3: continue
        for j in range(1, c):
            if st[j, 4] < .12 * st[1:, 4].max(): m = (l == j).astype(np.uint8); b = r[(cv2.dilate(m, np.ones((3, 3))) > 0) & (m == 0)]; b = b[(b > 0) & (b != i)]; r[l == j] = np.bincount(b).argmax() if len(b) else i
    return r
def rotula(s, k, R):   # as marcas saem da hitbox e da cor; a linha pintada decide a fronteira
    n = DE.LADOS[k]; v = s.V[n]; T = s.t[n]; a = v[..., 3] > 100; L = T['L']; Q, so = fundura(s, k, R); P = {p: i + 1 for i, p in enumerate(PARTES)}; y = np.arange(1000)[:, None]; q = v[..., 3:] / 255.; I = np.uint8(v[..., :3] * q + 207 * (1 - q))
    pele = (L[..., 1] > 6) & (L[..., 2] > 5) & (L[..., 0] > 60); creme = (L[..., 2] > 6) & (L[..., 1] < 6) & (L[..., 0] > 70); rosa = (L[..., 1] > 14) & (L[..., 2] < 8); prata = (np.abs(L[..., 1]) < 5) & (L[..., 2] < 6) & (y < 400)
    c_, l_ = cv2.connectedComponents(cv2.erode(((rosa | prata) & a & (y < 400)).astype(np.uint8), np.ones((3, 3)))); fio = np.isin(l_, [i for i in range(1, c_) if (rosa & (l_ == i)).sum() > .25 * (l_ == i).sum() or np.where(l_ == i)[0].min() < 285]) & (l_ > 0)   # cabelo de verdade: chega ate a cabeca ou e das pontas rosa (a sombra da blusa tem a mesma cor, mas fica solta)
    ok = np.zeros((1000, 600), bool); g = lambda *r: np.isin(Q, [P[x] for x in r])
    ok |= g('cabeca') & (y < 232); ok |= g('cabeca') & fio & (y >= 200); ok |= g('tronco', 'bracoE', 'bracoD', 'antebracoE', 'antebracoD') & creme; ok |= g('saia') & T['saia']; ok |= g('maoE', 'maoD') & pele; ok |= g('coxaE', 'coxaD', 'canelaE', 'canelaD', 'peE', 'peD') & (y > 645) & ~T['saia']
    mk = np.zeros((1000, 600), np.int32)
    for i in range(1, 16): e = cv2.erode(((Q == i) & ok & a).astype(np.uint8), np.ones((5, 5) if i < 7 or i > 8 else (3, 3), np.uint8)); mk[e > 0] = i
    mk[fio & (y > 150)] = 1; mk[cv2.erode(T['saia'].astype(np.uint8), np.ones((3, 3))) > 0] = P['saia']; mk[~(cv2.dilate(a.astype(np.uint8), np.ones((3, 3))) > 0)] = 99
    r = cv2.watershed(cv2.GaussianBlur(I, (0, 0), .8), mk.copy()); r[r == -1] = 0
    for _ in range(4): d = cv2.dilate(np.where(r == 99, 0, r).astype(np.uint8), np.ones((3, 3))); r = np.where(((r == 0) | (r == 99)) & a, d, r)
    r = np.where(a, r, 0); r[r == 99] = 0; r = limpa(r); vis = {p: round(float(((r == P[p]) & so[P[p]]).sum() / max(so[P[p]].sum(), 1)), 2) for p in PARTES}; return r.astype(np.uint8), vis
if __name__ == '__main__':
    s = DE.Oito(); d = np.load(A / 'dela.npz'); R = {k[2:]: d[k] for k in d.files if k[:2] == 'h.'}; o = {}; V = {}
    cores = np.uint8([[0, 0, 0]] + [cv2.cvtColor(np.uint8([[[i * 47 % 180, 200, 240]]]), cv2.COLOR_HSV2BGR)[0, 0] for i in range(15)]); t = []
    for k, n in enumerate(DE.LADOS):
        r, V[n] = rotula(s, k, R); o[n] = r; q = s.V[n][..., 3:] / 255.; I = s.V[n][..., :3] * q + 207 * (1 - q); t.append(np.uint8(I * .45 + cores[r] * .55)[10:990, 90:510])
    np.savez_compressed(A / 'colecao.npz', **{'r.' + k: v for k, v in o.items()}, vistas=json.dumps(V)); cv2.imwrite('/tmp/col.png', np.vstack([np.hstack(t[:4]), np.hstack(t[4:])]))
    print('%-11s' % '', *['%9s' % n for n in DE.LADOS]); [print('%-11s' % p, *['%8d%%' % (V[n][p] * 100) for n in DE.LADOS]) for p in PARTES]
