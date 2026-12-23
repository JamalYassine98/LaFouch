"""O CORPO INTEIRO EM 8 LADOS (o plano, etapa 1): cada lado e uma foto dela; aqui so se recorta, tira a luz do quarto e poe no mesmo tamanho e no mesmo chao. Nada e desenhado.
O lado direito e o esquerdo dela virado, SEM a lua (ela mora do lado esquerdo): conferido com as fotos de verdade do lado direito (`janela` 98 e 228); o cabelo do lugar da lua vem dessas fotos.
   python3 lados.py  -> lados.npz (cada lado: BGRA, 1000 de altura, pes no 960, centro no 300)"""
import cv2, numpy as np, pathlib
A = pathlib.Path(__file__).parent; D = A.parent / 'desenhos'; f32 = np.float32; AL, PE, LARG, ALTA = 1000, 960, 600, 920
LADOS = ['frente', 'frente34', 'esquerda', 'costas34', 'costas', 'costas34d', 'direita', 'direita34']   # girando sempre para o mesmo lado, 45 graus cada; `costas` se monta das partes dos outros (a da `volta` 118 nao serve: o cabelo ali e outro)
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
def costas_retas(pd, pf):   # as costas retas (dono 01:37: "Pega o cabelo dela tem partes disso tambem"): do meio para la e o `costas34`; do meio para ca, o outro lado dela; as pernas sao da `frente`
    jun = lambda p: np.dstack([p[0] * p[1][..., None], p[1]]).astype(f32); y, x = np.mgrid[:AL, :LARG].astype(f32); A34 = jun((pd[0][:, ::-1], pd[1][:, ::-1])); fr = jun(pf)   # o costas34 sem a lua
    B = A34[:, np.clip(2 * 300 - np.arange(LARG), 0, LARG - 1)]   # o lado de ca
    dentro = np.clip((x - 215) / 45, 0, 1); cab = np.clip((y - 90) / 60, 0, 1) * np.clip((400 - y) / 40, 0, 1) * (x < 330); B = cv2.remap(B, x + cab * dentro * 9 * np.sin(y / 47. + .6), y - cab * np.clip((y - 230) / 80, 0, 1) * dentro * 9 * np.sin(x / 21.), cv2.INTER_CUBIC)   # as mechas caem um pouco diferente
    a0, a1 = 270, 318; d = cv2.GaussianBlur(np.abs(A34 - B)[..., :3].sum(2), (0, 0), 1)[:, a0:a1]; C = d.copy(); n = a1 - a0   # a emenda passa por onde os dois ja sao iguais
    for k in range(1, AL): r = np.pad(C[k - 1], 1, constant_values=1e9); C[k] += np.minimum(np.minimum(r[:-2], r[2:]) + 2, r[1:-1])
    e = np.zeros(AL, int); e[-1] = C[-1].argmin()
    for k in range(AL - 2, -1, -1): l0 = max(0, e[k + 1] - 1); e[k] = l0 + C[k][l0:e[k + 1] + 2].argmin()
    w = np.clip((x - (a0 + e)[:, None]) / 5 + .5, 0, 1)[..., None]; cima = B * (1 - w) + A34 * w
    saia = (lab(cima[..., :3] / np.maximum(cima[..., 3:], .02))[..., 0] < 45) & (cima[..., 3] > .5); claro = ~saia; tres = claro & np.roll(claro, -1, 0) & np.roll(claro, -2, 0); tres[:594] = False; fim = tres.argmax(0); fim = np.clip(np.where(fim > 0, fim, 610), 590, 645); fim = np.round(np.median(np.stack([np.roll(fim, k) for k in range(-9, 10)]), 0)); fica = np.clip(fim[None] - .5 - y, 0, 1); cima = cima * np.where(y > 600, fica, 1)[..., None]   # acaba na barra da saia
    fr[596:650] = fr[650]; me = fr[..., 3] > .98; fund = cv2.erode(me.astype(np.uint8), np.ones((9, 9), np.uint8)) > 0; fe = np.dstack([cv2.morphologyEx(fr[..., k], cv2.MORPH_CLOSE, np.ones((15, 1), np.uint8)) for k in range(3)]); u = cv2.GaussianBlur((fund & (y > 862)).astype(f32), (0, 0), 1.5)[..., None]; fr[..., :3] = fr[..., :3] * (1 - u) + cv2.GaussianBlur(fe, (0, 0), 2) * u   # por tras da saia so ha perna; de costas a meia nao mostra a costura dos dedos
    o = fr * ((y > 600) & (x > 226) & (x < 374))[..., None]; o = o * (1 - cima[..., 3:].clip(0, 1)) + cima
    # a blusa e o cos: os do `costas34` inteiros (de um lado so faziam um bico no meio), na largura das costas retas; o joelho de tras tambem e o dele
    def poe(x0, x1, X0, X1, y0, y1, dy, m, borda):
        k = (x1 - x0) / (X1 - X0); q = cv2.remap(A34, x0 + (x - X0) * k, y + dy, cv2.INTER_CUBIC); w = np.clip((x - X0) / m, 0, 1) * np.clip((X1 - x) / m, 0, 1) * np.clip((y - y0) / borda, 0, 1) * np.clip((y1 - y) / borda, 0, 1); return q, w
    q, w = poe(252, 366, 233, 367, 338, 444, 0, 7, 3); L = lab(o[..., :3] / np.maximum(o[..., 3:], .02)); cab = ((L[..., 1] > 9) & (y < 385)).astype(np.uint8); cab = cv2.dilate(cv2.morphologyEx(cab, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8)), np.ones((5, 5), np.uint8)); Lq = lab(q[..., :3] / np.maximum(q[..., 3:], .02)); cq = cv2.dilate(((Lq[..., 1] > 9) & (y < 385)).astype(np.uint8), np.ones((5, 5), np.uint8)); w = w * (1 - cv2.GaussianBlur(np.maximum(cab, cq).astype(f32), (0, 0), 1.2)); o = o * (1 - w[..., None]) + q * w[..., None]
    for (x0, x1), (X0, X1) in (((253, 298), (243, 285)), ((323, 366), (315, 358))): q, w = poe(x0, x1, X0, X1, 676, 752, 0, 9, 18); o = o * (1 - w[..., None]) + q * w[..., None]
    a = o[..., 3].clip(0, 1); return (o[..., :3] / np.maximum(a, .02)[..., None]).clip(0, 255), a
if __name__ == '__main__':
    o = {}
    for n in LADOS:
        if n == 'costas': continue
        c, a = limpa(*(filme(*DE[n]) if n in DE else verde(n))); o[n] = encaixa(c, a, n in DE)
    ficha = np.nanmean([cores(*o[n]) for n in o if n not in DE], 0); print(dict(zip(FAIXAS, ficha.round(1).tolist())))
    for n in DE:
        c, a = o[n]; an = np.nanmax(np.abs(cores(c, a) - ficha)); c = nitido(tira_luz(c, a, ficha)); o[n] = c, a; print(n, 'cor longe da ficha: antes %.1f, agora %.1f' % (an, np.nanmax(np.abs(cores(c, a) - ficha))))
    for d, e in (('direita', 'esquerda'), ('costas34d', 'costas34')): o[d] = vira_sem_lua(o[e], o[d])
    o['costas'] = costas_retas(o['costas34d'], o['frente'])
    np.savez_compressed(A / 'lados.npz', **{n: np.dstack([c, a * 255]).clip(0, 255).astype(np.uint8) for n, (c, a) in o.items()})
