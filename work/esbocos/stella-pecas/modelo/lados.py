"""O CORPO INTEIRO EM 8 LADOS (o plano, etapa 1): cada lado e uma foto dela; aqui so se recorta, tira a luz do quarto e poe no mesmo tamanho e no mesmo chao. Nada e desenhado.
O lado direito e o esquerdo dela virado, SEM a lua (ela mora do lado esquerdo): conferido com as fotos de verdade do lado direito (`janela` 98 e 228); o cabelo do lugar da lua vem dessas fotos.
   python3 lados.py  -> lados.npz (cada lado: BGRA, 1000 de altura, pes no 960, centro no 300)"""
import cv2, numpy as np, pathlib
A = pathlib.Path(__file__).parent; D = A.parent / 'desenhos'; f32 = np.float32; AL, PE, LARG, ALTA = 1000, 960, 600, 920
LADOS = ['frente', 'frente34', 'esquerda', 'costas34', 'costas', 'costas34d', 'direita', 'direita34']   # girando sempre para o mesmo lado, 45 graus cada; `costas` e pintura propria do Flow (em-pe/costas.png); a montada com as pernas da frente saiu (dono 23/12 11:16)
DE = dict(costas34d=('janela', 228), direita=('janela', 98))   # as fotos de verdade do lado direito
lab = lambda i: cv2.cvtColor(i.astype(f32) / 255, cv2.COLOR_BGR2LAB); bgr = lambda i: (cv2.cvtColor(i.astype(f32), cv2.COLOR_LAB2BGR) * 255).clip(0, 255)
def verde(n):   # os da folha: tira o verde
    i = cv2.imread(str(D / 'em-pe' / f'{n}.png'), cv2.IMREAD_UNCHANGED); c = i[..., :3].astype(f32)
    if i.shape[2] == 4 and i[..., 3].min() < 10:   # ja veio recortada: falta tirar o verde que ficou no traco
        a = i[..., 3].astype(f32) / 255; perto = cv2.dilate((a < .5).astype(np.uint8), np.ones((9, 9), np.uint8)) > 0; g = c[..., 1]; c[..., 1] = np.where(perto, np.minimum(g, c[..., 0] * .5 + c[..., 2] * .5), np.minimum(g, np.maximum(c[..., 0], c[..., 2]) + 3)); return fios(n, c, np.clip((a - .15) / .8, 0, 1))
    e = c[..., 1] - np.maximum(c[..., 0], c[..., 2]); a = 1 - np.clip((e - 6) / 200, 0, 1); a = np.clip((a - .06) / .94, 0, 1); V = np.median(c[:20].reshape(-1, 3), 0)
    c = np.where(a[..., None] > .02, (c - V * (1 - a[..., None])) / np.maximum(a, .25)[..., None], c).clip(0, 255); perto = cv2.dilate((a < .5).astype(np.uint8), np.ones((9, 9), np.uint8)) > 0; g = c[..., 1]; teto = np.where(perto, (c[..., 0] + c[..., 2]) / 2, np.maximum(c[..., 0], c[..., 2]) + 4); c[..., 1] = np.minimum(g, teto); return c, a
NA_FOLHA = dict(costas34=0, esquerda=1, frente34=2, frente=3, direita34=4)   # a ordem delas na folha.png
def fios(n, c, a):   # os fios soltos do cabelo que o recorte antigo comeu: voltam da folha pintada
    f = cv2.imread(str(D / 'em-pe' / 'folha.png')).astype(f32); e = f[..., 1] - np.maximum(f[..., 0], f[..., 2]); fa = np.clip(1 - (e - 40) / 130, 0, 1); k, l, s, _ = cv2.connectedComponentsWithStats((e < 60).astype(np.uint8)); q = sorted([v for v in s[1:] if v[4] > 50000], key=lambda v: v[0])[NA_FOLHA[n]]; x, y, w, h = q[:4]
    ys, xs = np.where(a > .5); X, Y = xs.min(), ys.min(); sx, sy = (xs.max() - X + 1) / w, (ys.max() - Y + 1) / h; M = f32([[sx, 0, X - sx * x], [0, sy, Y - sy * y]]); fc = f.copy(); fc[..., 1] = np.minimum(fc[..., 1], (fc[..., 0] + fc[..., 2]) / 2)
    tam = (a.shape[1], a.shape[0]); fc, fa = cv2.warpAffine(fc, M, tam, flags=cv2.INTER_CUBIC).clip(0, 255), cv2.warpAffine(fa, M, tam, flags=cv2.INTER_CUBIC).clip(0, 1); z = np.zeros(a.shape, bool); z[Y + int(.13 * h * sy):Y + int(.36 * h * sy), max(X - 4, 0):X + int(w * sx) + 4] = True; z &= fa > a + .12; return np.where(z[..., None], fc, c), np.where(z, fa, a)
def cinza(n):   # pintada no fundo cinza liso (as costas)
    from partes import recorta; i = cv2.imread(str(D / 'em-pe' / f'{n}.png')); K = 1.6; (x, y, c, a), = recorta(cv2.resize(i, None, fx=K, fy=K, interpolation=cv2.INTER_CUBIC), 1); return c, a
def filme(v, k):
    c = cv2.VideoCapture(str(D / 'cenas' / f'{v}.mp4')); c.set(cv2.CAP_PROP_POS_FRAMES, k); _, i = c.read(); m = np.load(A.parent / 'isola' / f'silhueta-{v}.npz')['s'][k].astype(f32) / 255
    if m.shape != i.shape[:2]: m = cv2.resize(m, i.shape[1::-1])
    return i.astype(f32), m
def limpa(c, a):   # so ela; a beirada pega a cor de dentro (sem resto do fundo)
    n, l, s, _ = cv2.connectedComponentsWithStats((a > .5).astype(np.uint8)); g = cv2.dilate((l == 1 + s[1:, 4].argmax()).astype(np.uint8), np.ones((5, 5), np.uint8)); return c, a * g
def encaixa(c, a, escala2):   # mesma altura (cabeca ao calcanhar) e mesmo chao
    ys, xs = np.where(a > .5); y0, y1 = ys.min(), ys.max(); s = ALTA / (y1 - y0); tr = (ys > y0 + .42 * (y1 - y0)) & (ys < y0 + .5 * (y1 - y0)); cx = xs[tr].mean(); M = np.array([[s, 0, LARG / 2 - s * cx], [0, s, PE - s * y1]]); fl = cv2.INTER_LANCZOS4
    p = cv2.warpAffine(np.dstack([c, a * 255]), M, (LARG, AL), flags=fl, borderMode=cv2.BORDER_CONSTANT).clip(0, 255); a = p[..., 3] / 255; c = p[..., :3]
    if escala2:   # vem do video: a beirada do recorte e mais dura; afina
        a = np.clip((cv2.GaussianBlur(a, (0, 0), 2.) - .60) / .30, 0, 1); esc = (c.max(2) < 70) & (np.arange(AL)[:, None] < 330) & (a > 0); n_, l_, s_, _ = cv2.connectedComponentsWithStats(cv2.morphologyEx(esc.astype(np.uint8), cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))); a = a * (1 - cv2.GaussianBlur(cv2.dilate((l_ > 0).astype(np.uint8), np.ones((5, 5), np.uint8)).astype(f32), (0, 0), 1))   # resto do quarto escuro entre as mechas
        a = a; dentro = cv2.erode((a > .9).astype(np.uint8), np.ones((3, 3), np.uint8)); w = dentro.astype(f32); u, q = c * w[..., None], w
        for r in (1.5, 3, 6): b, bw = cv2.GaussianBlur(u, (0, 0), r), cv2.GaussianBlur(q, (0, 0), r); z = (q < .01) & (bw > .002); u[z] = b[z] / bw[z][:, None]; q[z] = 1
        c = np.where(dentro[..., None] > 0, c, u)
    return c, a
FAIXAS = dict(cabelo=(60, 210, lambda L: (L[..., 0] > 60) & (np.abs(L[..., 1]) < 8)), rosa=(230, 360, lambda L: L[..., 1] > 13), blusa=(330, 420, lambda L: (L[..., 0] > 60) & (L[..., 1] < 11)), saia=(470, 590, lambda L: L[..., 0] < 45), pele=(660, 740, lambda L: (L[..., 0] > 60) & (L[..., 1] > 2)), meia=(810, 890, lambda L: L[..., 0] > 55))
def cores(c, a): 
    L = lab(c); r = []
    for y0, y1, q in FAIXAS.values(): m = np.zeros(a.shape, bool); m[y0:y1] = True; m &= (a > .98) & q(L); r.append(np.median(L[m], 0) if m.sum() > 60 else [np.nan] * 3)
    return np.array(r)
def tira_luz(c, a, ficha):   # leva as seis cores dela as da ficha; o resto acompanha
    v = cores(c, a); ok = ~np.isnan(v).any(1) & ~np.isnan(ficha).any(1); v, d = v[ok], (ficha - cores(c, a))[ok]; L = lab(c); W = np.stack([np.exp(-((L - p) ** 2).sum(2) / (2 * 14. ** 2)) for p in v], 2) + 1e-4; W /= W.sum(2, keepdims=True); g = np.log(np.clip(ficha[ok][:, 0], 1, 99.) / 100) / np.log(np.clip(v[:, 0], 1, 99.) / 100); o = L + W @ d; G = W @ g; o[..., 0] = 100 * (np.clip(L[..., 0], .1, 100) / 100) ** G; return bgr(o)   # o claro continua claro: a luz se tira por curva, nao somando
def vira_sem_lua(p, foto):   # p: o lado esquerdo; foto: o mesmo lado direito numa foto de verdade
    (c, a), (fc, fa) = p, foto; L = lab(c); m = ((L[..., 2] > 17) & (a > .8)).astype(np.uint8); m[:85] = 0; m[150:] = 0; n, l, s, _ = cv2.connectedComponentsWithStats(cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8))); m = np.isin(l, [k for k in range(1, n) if s[k, 4] > 250]).astype(np.uint8); m = cv2.dilate(m, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (27, 27)))
    c, a, m = c[:, ::-1].copy(), a[:, ::-1].copy(), m[:, ::-1].copy(); cz = lambda q: cv2.GaussianBlur(cv2.cvtColor(q.astype(f32), cv2.COLOR_BGR2GRAY), (0, 0), 2); ok = (cv2.erode((a > .9).astype(np.uint8), np.ones((9, 9), np.uint8)) * (1 - cv2.dilate(m, np.ones((9, 9), np.uint8))))[30:230]; M = np.eye(2, 3, dtype=f32)
    cc, M = cv2.findTransformECC(cz(c * a[..., None])[30:230], cz(fc * fa[..., None])[30:230], M, cv2.MOTION_AFFINE, (3, 200, 1e-6), ok, 5); M[:, 2] -= M[:, :2] @ [0, 30]; M[1, 2] += 30; f = cv2.warpAffine(fc, M, (LARG, AL), flags=cv2.INTER_CUBIC | cv2.WARP_INVERSE_MAP)
    anel = (cv2.dilate(m, np.ones((13, 13), np.uint8)) - m) > 0; anel &= a > .9; w = cv2.GaussianBlur(m.astype(f32), (0, 0), 14); baixo = lambda q: cv2.GaussianBlur(q * anel[..., None], (0, 0), 14) / (cv2.GaussianBlur(anel.astype(f32), (0, 0), 14) + 1e-4)[..., None]; f = f + baixo(c - f); W = cv2.GaussianBlur(cv2.erode(m, np.ones((5, 5), np.uint8)).astype(f32), (0, 0), 2)[..., None]; print('casou com a foto do lado direito: %.3f' % cc); return c * (1 - W) + f.clip(0, 255) * W, a
def nitido(c): return (c + .55 * (c - cv2.GaussianBlur(c, (0, 0), 1.5))).clip(0, 255)
if __name__ == '__main__':
    o = {}
    for n in LADOS:
        c, a = limpa(*(filme(*DE[n]) if n in DE else cinza(n) if n == 'costas' else verde(n))); o[n] = encaixa(c, a, n in DE)
    ficha = np.nanmean([cores(*o[n]) for n in o if n not in DE], 0); print(dict(zip(FAIXAS, ficha.round(1).tolist())))
    for n in DE:
        c, a = o[n]; an = np.nanmax(np.abs(cores(c, a) - ficha)); c = nitido(tira_luz(c, a, ficha)); o[n] = c, a; print(n, 'cor longe da ficha: antes %.1f, agora %.1f' % (an, np.nanmax(np.abs(cores(c, a) - ficha))))
    for d, e in (('direita', 'esquerda'), ('costas34d', 'costas34')): o[d] = vira_sem_lua(o[e], o[d])
    np.savez_compressed(A / 'lados.npz', **{n: np.dstack([c, a * 255]).clip(0, 255).astype(np.uint8) for n, (c, a) in o.items()})
