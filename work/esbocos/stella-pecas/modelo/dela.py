"""O ESQUELETO DENTRO DA STELLA (dono 23/12 11:15: "voce coloca a stella dentro do esqueleto, e nao o esqueleto dentro da stella" · 11:21: "FAZER o esqueleto dela inteiro com hitbox perfeita").
Os 8 lados pintados (lados.npz) sao 8 fotos do MESMO corpo parado. Daqui saem, no espaco, as juntas no meio de cada parte e a hitbox: fatias deitadas (centro, meia largura, meia fundura) que precisam caber nos 8 contornos ao mesmo tempo. Nada vem de gravacao nem de boneco pronto.
Eixos dela: x = para a esquerda dela, y = para cima, z = para a frente; em metros dela, com o chao em 0.   python3 dela.py -> dela.npz e a prova nos 8 lados"""
import sys, pathlib, cv2, numpy as np
A = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(A.parents[2] / 'stella/ferramentas/gesto')); f32 = np.float32
LADOS = ['frente', 'frente34', 'esquerda', 'costas34', 'costas', 'costas34d', 'direita', 'direita34']; M = 920 / 1.45; CHAO = 955.   # pontos do desenho por metro dela
lab = lambda c: cv2.cvtColor(c.astype(f32) / 255, cv2.COLOR_BGR2LAB)
def tons(v):   # o que e cada ponto do desenho, pela cor: saia, blusa, cabelo, pele, meia
    a = v[..., 3] > 128; L = lab(v[..., :3]); L = cv2.GaussianBlur(L, (0, 0), 1.2); y = np.arange(v.shape[0])[:, None]; saia = a & (L[..., 0] < 46) & (L[..., 2] < 2) & (y > 425) & (y < 675); abre = lambda m, k=5: cv2.morphologyEx(m.astype(np.uint8), cv2.MORPH_CLOSE, np.ones((k, k), np.uint8)) > 0
    saia = abre(saia, 13) & a; perna = a & (y > 640) & ~saia; quente = a & (y > 200) & (y < 640) & ~saia; creme = quente & (L[..., 2] > 5.5) & (L[..., 0] > 60) & (L[..., 1] < 9); return dict(tudo=a, saia=saia, perna=perna, braco=abre(creme, 7) & a, L=L)
corre = lambda l: [(s[0], s[-1]) for s in np.split(np.where(l)[0], np.where(np.diff(np.where(l)[0]) > 1)[0] + 1) if len(s) > 3]
def fita(x, y, s):   # uma curva macia por pontos que podem faltar
    from scipy.ndimage import gaussian_filter1d as g; ok = ~np.isnan(y); return g(np.interp(x, x[ok], y[ok]), s, mode='nearest')
class Oito:
    def __init__(s):
        import ossos as O; s.V = dict(np.load(A / 'lados.npz')); s.t = {k: tons(v) for k, v in s.V.items()}; s.P = {}
        for k, v in s.V.items(): q = v[..., 3:] / 255.; i = np.uint8(v[..., :3] * q + 200 * (1 - q)); ys, xs = np.where(v[..., 3] > 128); s.P[k] = O.le(i, (xs.min(), ys.min(), xs.max(), ys.max()))
        s.acha_vistas()
    def acha_vistas(s):   # de que angulo cada desenho foi pintado, onde fica o meio dela nele e o quanto se olha de cima: o que faz as 12 juntas serem as mesmas nos 8
        from scipy.optimize import least_squares; ids = [5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16]; w = np.stack([s.P[k][ids] for k in LADOS]); nom = np.radians(np.arange(8) * 45.)
        def monta(q): X, Y, Z = q[:6], q[6:12], q[12:18]; J = np.zeros((12, 3)); J[0::2] = np.c_[X, Y, Z]; J[1::2] = np.c_[-X, Y, Z]; return J, q[18:26], q[26:34], q[34:42], q[42]
        def erro(q):
            J, an, cx, cy, e = monta(q); r = []
            for k in range(8): u = J[:, 0] * np.cos(an[k]) - J[:, 2] * np.sin(an[k]); w_ = J[:, 0] * np.sin(an[k]) + J[:, 2] * np.cos(an[k]); r += [(u + cx[k] - w[k, :, 0]) * w[k, :, 2], (J[:, 1] + w_ * e + cy[k] - w[k, :, 1]) * w[k, :, 2]]
            return np.concatenate(r + [(an - nom) * 40, cy * .6, [e * 60]])
        q0 = np.r_[np.array([73, 90, 125, 48, 36, 32.]), w[0, 0::2, 1], np.zeros(6), nom, np.full(8, 300.), np.zeros(8), .1]; r = least_squares(erro, q0, loss='soft_l1', f_scale=4.); s.J0, s.an, s.cx, s.cy, s.e = monta(r.x); s.ids = ids; print('angulos', np.round(np.degrees(s.an)), 'olha de cima %.0f graus' % np.degrees(np.arcsin(s.e)), 'erro medio das juntas %.1f pontos' % np.abs(erro(r.x)[:192]).mean())
    def ve(s, k, P):   # um ponto dela (metros) no desenho k
        P = np.asarray(P, float); x, y, z = P[..., 0] * M, CHAO - P[..., 1] * M, P[..., 2] * M; c, n = np.cos(s.an[k]), np.sin(s.an[k]); return np.stack([x * c - z * n + s.cx[k], y + (x * n + z * c) * s.e + s.cy[k]], -1)
    def fatias(s, linhas, medidas, nivel=2.5):   # medidas(k, linha) -> [(lado +1/-1 dela, centro, meia largura)]: de todas as vistas sai uma fatia so por altura
        o = np.full((len(linhas), 4), np.nan)
        for i, y in enumerate(linhas):
            C_, D_, H, h2 = [], [], [], []; z0 = o[i - 1, 1] if i and not np.isnan(o[i - 1, 1]) else 0.; x0 = o[i - 1, 0] if i and not np.isnan(o[i - 1, 0]) else 0.
            for k in range(8):
                c, n = np.cos(s.an[k]), np.sin(s.an[k])
                for lado, vx in (((1, 1), (-1, -1)) if medidas.par else ((0, 0),)):
                    r = medidas(k, int(round(y + s.cy[k] + (vx * x0 * n + z0 * c) * s.e)), lado)
                    if r: u, h, peso = r; C_.append([vx * c * peso, -n * peso]); D_.append((u - s.cx[k]) * peso); H.append([c * c * peso, n * n * peso]); h2.append(h * h * peso)
            if len(D_) < 3: continue
            C_, D_ = np.array(C_), np.array(D_)
            if not medidas.par: C_ = np.c_[C_[:, 0] * 0, C_[:, 1]]
            q = np.linalg.lstsq(np.r_[C_, [[0, .05]]], np.r_[D_, 0], rcond=None)[0]; ab = np.linalg.lstsq(np.r_[np.array(H), [[.15, -.15]]], np.r_[h2, 0], rcond=None)[0]; o[i] = [*q, *np.sqrt(np.maximum(ab, 4.))]
        return np.stack([fita(linhas, c, nivel) for c in o.T], 1)
def perna(s):
    def m(k, y, lado):
        if k in (2, 6): return None   # de perfil uma perna tapa a outra
        r = corre(s.t[LADOS[k]]['perna'][min(y, 999)])
        if len(r) != 2: return None
        esq = np.cos(s.an[k]) > 0; a, b = r[1] if (lado > 0) == esq else r[0]; return (a + b) / 2, (b - a + 1) / 2, 1.
    m.par = True; return m
def saia(s):
    def m(k, y, lado): r = np.where(s.t[LADOS[k]]['saia'][y])[0]; return ((r[0] + r[-1]) / 2, (r[-1] - r[0] + 1) / 2, 1.) if len(r) > 60 else None
    m.par = False; return m
def cabeca(s):
    def m(k, y, lado): r = np.where(s.t[LADOS[k]]['tudo'][y])[0]; return ((r[0] + r[-1]) / 2, (r[-1] - r[0] + 1) / 2, 1.) if len(r) > 8 else None
    m.par = False; return m
MANGA = np.array([(0, .044), (.2, .048), (.5, .047), (.56, .046), (.7, .048), (.86, .052), (.95, .036), (1., .033)])   # meia grossura da manga do ombro (0) ao pulso (1), medida nas folhas de partes dela
def braco(s, y0, y1):
    def m(k, y, lado):
        if k in (2, 6) or not 412 < y < 640: return None   # mais em cima o cabelo tapa o braco: ali ele e uma reta do ombro ate aqui
        t = s.t[LADOS[k]]; r = np.where((t['tudo'] & ~t['saia'])[y])[0]
        if len(r) < 20: return None
        esq = (lado > 0) == (np.cos(s.an[k]) > 0); sa = np.where(t['saia'][y])[0]
        if y > 540 and len(sa) and (r[-1] < sa[-1] + 13 if esq else r[0] > sa[0] - 13): return None   # aqui a mao ja acabou: isso e a saia
        h = np.interp((y - y0) / (y1 - y0), *MANGA.T) * M if y < y1 else 18.; fora = r[-1] if esq else r[0]; return fora - h if esq else fora + h, h, 1.
    m.par = True; return m
def monta(s):   # -> juntas (m dela) e a pilha de fatias de cada parte: [altura, x, z, meia largura, meia fundura]
    J = dict(zip(('ombro', 'cotovelo', 'pulso', 'quadril', 'joelho', 'torno'), s.J0[::2])); yo, yc, yp, yq, yj, yt = (J[k][1] for k in ('ombro', 'cotovelo', 'pulso', 'quadril', 'joelho', 'torno')); F = {}
    lin = np.arange(664, 962, 3.); PE = np.c_[lin, s.fatias(lin, perna(s))]; sobe = np.arange(yq, 664, 6.); w = ((sobe - yq) / (664 - yq))[:, None]; F['coxa'] = np.r_[np.c_[sobe, (1 - w) * [J['quadril'][0], J['quadril'][2], 44., 46.] + w * PE[0, 1:]], PE[lin <= yj]]; F['canela'] = PE[(lin > yj) & (lin <= yt + 6)]
    barra = int(np.median([np.where(s.t[n]['saia'].sum(1) > 90)[0][-1] for n in LADOS])); sl = np.arange(446, barra - 3, 4.); F['saia'] = np.c_[sl, s.fatias(sl, saia(s))]; cl = np.arange(44, 232, 4.); F['cabeca'] = np.c_[cl, s.fatias(cl, cabeca(s))]
    med = braco(s, yo, yp); fim = max(y for y in range(540, 612) if sum(med(k, y, l) is not None for k in (0, 1, 3, 4, 5, 7) for l in (1, -1)) >= 6); bl = np.arange(yo - 6, fim, 4.); B = np.c_[bl, s.fatias(bl, braco(s, yo, yp))]; alto = bl < 420; j = np.argmin(alto); OM = np.array([J['ombro'][0] - 5, J['ombro'][2]]); w = np.clip((bl[alto] - yo) / (bl[j] - yo), 0, 1)[:, None]; B[alto, 1:3] = OM * (1 - w) + B[j, 1:3] * w; B[:, 3] = B[:, 4] = np.where(bl < yp, np.interp((bl - yo) / (yp - yo), *MANGA.T) * M, 0); mao = bl >= yp; tm = np.clip((bl - yp) / (fim - yp), 0, 1); B[mao, 3] = np.interp(tm[mao], [0, .35, .75, 1], [15, 17, 16, 8]); B[mao, 4] = np.interp(tm[mao], [0, .35, .75, 1], [16, 21, 19, 9]); F['braco'], F['antebraco'], F['mao'] = B[bl <= yc], B[(bl > yc) & (bl <= yp + 4)], B[bl > yp + 4]
    # o tronco: de frente, entre os dois bracos; de perfil, do peito as costas
    tl = np.arange(yo - 14, 450, 4.); T = np.full((len(tl), 5), np.nan); T[:, 0] = tl; T[:, 1] = 0
    for i, y in enumerate(tl):
        L = s.t['frente']['L'][int(y)][:, 0]; b = np.interp(y, B[:, 0], B[:, 1]) - np.interp(y, B[:, 0], B[:, 3]); r = []
        if y > yo + 34: T[i, 3] = np.interp(y, [yo + 34, 390, 446], [66, 64, F['saia'][0, 3] - 2])   # encosta no braco, em cima, e no cos da saia, embaixo
        r = []
        for k, g in ((2, -1), (6, 1)):   # a frente do peito nos dois perfis; as costas so onde nem cabelo nem braco tapam
            q = np.where(s.t[LADOS[k]]['braco'][int(y)])[0]
            if len(q) > 20: r.append(g * ((q[0] if k == 2 else q[-1]) - s.cx[k]))
        fr = np.mean(r) if r else np.nan; at = []
        if y > 412:
            for k, g in ((2, -1), (6, 1)): q = np.where(s.t[LADOS[k]]['tudo'][int(y)])[0]; at.append(g * ((q[-1] if k == 2 else q[0]) - s.cx[k]))
        T[i, 2], T[i, 4] = fr, np.mean(at) if at else np.nan
    fr, at = fita(tl, T[:, 2], 3), fita(tl, T[:, 4], 3); at = np.minimum(at, np.interp(tl, [yo, 420], [F['cabeca'][-1, 2] - 18, at[-8]])); T[:, 2], T[:, 4] = (fr + at) / 2, (fr - at) / 2; T[:, 3] = fita(tl, T[:, 3], 2); cima = tl < yo + 34; T[cima, 3] = np.interp(tl[cima], [yo - 14, yo, yo + 34], [30, J['ombro'][0] - 4, T[~cima, 3][0]]); T[:, 4] *= np.interp(tl, [yo - 14, yo + 20], [.55, 1]); F['tronco'] = T
    # o cabelo comprido: atras das costas, ate onde o perfil alcanca
    hl = np.arange(232, 404, 4.); H = np.zeros((len(hl), 5)); H[:, 0] = hl
    for i, y in enumerate(hl):
        tz = [g * ((np.where(s.t[LADOS[k]]['tudo'][int(y)])[0][-1 if k == 2 else 0]) - s.cx[k]) for k, g in ((2, -1), (6, 1))]; q = np.where(s.t['costas']['tudo'][int(y)] & ~s.t['costas']['braco'][int(y)])[0]; la = min((q[-1] - q[0]) / 2, 112) if len(q) > 9 else np.nan; cost = np.interp(y, T[:, 0], T[:, 2] - T[:, 4], left=F['cabeca'][-1, 2] - 20); tr = np.mean(tz); H[i, 2:] = (cost + 6 + tr) / 2, la, max((cost + 6 - tr) / 2, 6)
    for c in (2, 3, 4): H[:, c] = fita(hl, H[:, c], 2)
    F['cabelo'] = H
    # o pe: fatias em pe, do calcanhar a ponta: [z, x, topo, meia largura]
    zs = []
    for k, g in ((2, -1), (6, 1)): q = np.where(s.t[LADOS[k]]['perna'][int(CHAO - 9 + s.cy[k])])[0]; e = sorted([g * (q[0] - s.cx[k]), g * (q[-1] - s.cx[k])]); zs.append(e)
    a, b = np.mean(zs, 0); z = np.linspace(a, b, 16); t = np.linspace(0, 1, 16); F['pe'] = np.c_[z, np.interp(t, [0, 1], [J['torno'][0] - 1, J['torno'][0] - 7]), np.interp(t, [0, .3, .55, .85, 1], [36, 60, 44, 26, 12]), np.interp(t, [0, .12, .5, .8, 1], [13, 23, 25, 27, 14])]
    # as juntas ficam no MEIO da carne dela, na altura que o leitor achou nos 8 lados
    p3 = lambda S_, y: np.array([np.interp(y, S_[:, 0], S_[:, c]) for c in (1, 2)]); W = {}; m = lambda x, y, z: np.array([x, CHAO - y, z]) / M; C_ = np.r_[F['braco'], F['antebraco'], F['mao']]; Lg = np.r_[F['coxa'], F['canela']]
    for n, S_, y in (('cotovelo', C_, yc), ('pulso', C_, yp + 6), ('ponta', C_, fim - 4.), ('quadril', Lg, yq), ('joelho', Lg, yj + 8), ('torno', Lg, yt)): x, z_ = p3(S_, y); W[n + 'E'], W[n + 'D'] = m(x, y, z_), m(-x, y, z_)
    x = OM[0]; W['ombroE'], W['ombroD'] = m(x, yo + 10, C_[0, 2]), m(-x, yo + 10, C_[0, 2])
    for g, n in ((1, 'E'), (-1, 'D')): W['bola' + n] = np.array([g * (J['torno'][0] - 5), 14., a + (b - a) * .72]) / M; W['dedos' + n] = np.array([g * (J['torno'][0] - 7), 10., b - 6]) / M
    zt = lambda y: np.interp(y, T[:, 0], T[:, 2]); cab = F['cabeca']
    for n, y in (('bacia', 498.), ('lombar', 452.), ('cintura', 408.), ('peito', 326.), ('pescoco', yo - 18)): W[n] = m(0, y, zt(min(y, 446)))
    W['cabeca'] = m(0, 196., np.interp(196, cab[:, 0], cab[:, 2]) * .5 + W['pescoco'][2] * M * .5); W['topo'] = m(0, 44., cab[2, 2]); return W, F
def lapida(s, R, voltas=30):   # as fatias se ajustam sozinhas aos 8 contornos: o que passa do desenho volta para dentro; onde sobra desenho sem hitbox, o ponto da beirada cresce ate ele. Os dois lados do corpo sao sempre iguais
    dt = lambda m: cv2.distanceTransform(m.astype(np.uint8), cv2.DIST_L2, 5); T = [s.t[n]['tudo'] for n in LADOS]; corpo = [cv2.morphologyEx(t.astype(np.uint8), cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (15, 15))) > 0 for t in T]; sai = [cv2.GaussianBlur(dt(~t) - dt(t), (0, 0), 1) for t in T]; base = {n: a.copy() for n, a in R.items()}; pega = lambda M_, q: cv2.remap(M_.astype(f32), f32(q[..., 0]), f32(q[..., 1]), cv2.INTER_LINEAR, borderValue=60)
    def meio(n, a): return a.mean(1, keepdims=True)
    for v in range(voltas):
        S_ = [sombra(s, k, R) for k in range(8)]; perto = [dt(m) for m in S_]
        for n, a in R.items():
            c = meio(n, base[n]); d = a - c; L = np.linalg.norm(d, axis=2, keepdims=True).clip(1e-6); u = d / L; passo = np.zeros(a.shape[:2])
            for k in range(8):
                q = s.ve(k, a); du = (s.ve(k, a + u * .01) - q) / (.01 * M); g = np.linalg.norm(du, axis=2); f = pega(sai[k], q)   # quanto este ponto esta fora do desenho
                volta = np.where((f > .5) & (g > .35), -f / g.clip(.35), 0); borda = (pega(perto[k], q) < 2.5) & (f < -1.5) & (g > .7) & (pega(corpo[k], q + du / g[..., None].clip(.1) * 3) > .5); cresce = np.where(borda, np.minimum(-f, 6) * .5, 0); passo = np.where(volta < passo.clip(None, 0), volta, np.where(passo < 0, passo, np.maximum(passo, cresce)))
            lim = np.linalg.norm(base[n] - c, axis=2); novo = np.clip(L[..., 0] + passo / M * .6, lim * .55, lim * 1.0 + .035); novo = (novo + np.roll(novo, 1, 1) + np.roll(novo, -1, 1)) / 3 * .5 + novo * .5
            if len(novo) > 2: novo[1:-1] = novo[1:-1] * .7 + (novo[:-2] + novo[2:]) * .15
            R[n] = c + u * novo[..., None]
        for n in [x for x in R if x[-1] == 'E']: e, d = R[n], R[n[:-1] + 'D'] * [-1, 1, 1]; m = (e + d) / 2; R[n], R[n[:-1] + 'D'] = m, m * [-1, 1, 1]
        for n in [x for x in R if x[-1] != 'E' and x[-1] != 'D']: g = R[n]; esp = np.roll(g[:, ::-1], 14 + 1, 1) * [-1, 1, 1]; R[n] = (g + esp) / 2
    return R
PARES = ('braco', 'antebraco', 'mao', 'coxa', 'canela', 'pe'); LIGA = [('bacia', 'lombar'), ('lombar', 'cintura'), ('cintura', 'peito'), ('peito', 'pescoco'), ('pescoco', 'cabeca'), ('cabeca', 'topo')] + [(a + l if a not in ('peito', 'bacia') else a, b + l) for l in 'ED' for a, b in (('peito', 'ombro'), ('ombro', 'cotovelo'), ('cotovelo', 'pulso'), ('pulso', 'ponta'), ('bacia', 'quadril'), ('quadril', 'joelho'), ('joelho', 'torno'), ('torno', 'bola'), ('bola', 'dedos'))]
def aneis(F):   # cada fatia como um anel de pontos no espaco (metros dela)
    g = np.linspace(0, 2 * np.pi, 28, endpoint=False); o = {}
    for n, S_ in F.items():
        for l, sg in ((('E', 1), ('D', -1)) if n in PARES else (('', 1),)):
            if n == 'pe': o[n + l] = np.stack([np.stack([sg * (x + w * np.cos(g)), h / 2 + h / 2 * np.sin(g), np.full(28, z)], 1) for z, x, h, w in S_]) / M
            else: o[n + l] = np.stack([np.stack([sg * (x + a * np.cos(g)) if sg else 0, np.full(28, CHAO - y), z + b * np.sin(g)], 1) for y, x, z, a, b in S_]) / M
    return o
def sombra(s, k, R, so=None):   # a hitbox vista no desenho k
    m = np.zeros((1000, 600), np.uint8)
    for n, a in R.items():
        if so and n not in so: continue
        q = s.ve(k, a)
        for i in range(len(q) - 1): cv2.fillConvexPoly(m, cv2.convexHull(f32(np.r_[q[i], q[i + 1]])).astype(np.int32), 255, cv2.LINE_AA)
    return m > 128
if __name__ == '__main__':
    s = Oito(); W, F = monta(s); R = lapida(s, aneis(F))
    for n in ('peE', 'peD'): y = R[n][:, :, 1]; y -= y.min(1, keepdims=True) * (1 - (y / .09).clip(0, 1)); y[:] = (y - .010).clip(0)   # a sola e plana e toca o chao
    np.savez(A / 'dela.npz', **{'j.' + k: v for k, v in W.items()}, **{'h.' + k: v for k, v in R.items()}); o = []; CORES = dict(cabeca=(230, 200, 120), cabelo=(200, 130, 255), tronco=(120, 230, 255), saia=(255, 150, 60), braco=(90, 220, 120), antebraco=(120, 240, 90), mao=(90, 170, 255), coxa=(90, 220, 120), canela=(120, 240, 90), pe=(90, 170, 255))
    print({k: np.round(v * 100).astype(int).tolist() for k, v in W.items()}); d = lambda a, b: round(float(np.linalg.norm(W[a] - W[b])) * 100, 1); print('ossos (cm): braco %s antebraco %s mao %s coxa %s canela %s pe %s ombros %s' % (d('ombroE', 'cotoveloE'), d('cotoveloE', 'pulsoE'), d('pulsoE', 'pontaE'), d('quadrilE', 'joelhoE'), d('joelhoE', 'tornoE'), d('tornoE', 'dedosE'), d('ombroE', 'ombroD')))
    for k, n in enumerate(LADOS):
        v = s.V[n]; q = v[..., 3:] / 255.; i = np.uint8(v[..., :3] * q + 207 * (1 - q)); x = (i * .55 + 90).astype(np.uint8); T = s.t[n]['tudo']; H = sombra(s, k, R); fora, falta = H & ~T, T & ~H; dt = lambda m: cv2.distanceTransform((~m).astype(np.uint8), cv2.DIST_L2, 5) / M * 100; grosso = cv2.morphologyEx(T.astype(np.uint8), cv2.MORPH_OPEN, np.ones((13, 13))) > 0; print('%-10s igual %.1f%% · sobra no pior ponto %.1f cm · falta no pior ponto %.1f cm (corpo, sem os fios)' % (n, (H & T).sum() / (H | T).sum() * 100, (dt(T) * fora).max(), (dt(H) * (falta & grosso)).max()))
        for p in R: m = sombra(s, k, R, [p]).astype(np.uint8); c, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE); cor = CORES[p.rstrip('ED') if p.rstrip('ED') in CORES else p]; x[m > 0] = (x[m > 0] * .78 + np.array(cor) * .22).astype(np.uint8); cv2.drawContours(x, c, -1, cor, 2, cv2.LINE_AA)
        for a, b in LIGA: cv2.line(x, *[tuple(int(z) for z in s.ve(k, W[j])) for j in (a, b)], (255, 255, 255), 3, cv2.LINE_AA)
        for p in W.values(): c = tuple(int(z) for z in s.ve(k, p)); cv2.circle(x, c, 7, (20, 50, 90), -1, cv2.LINE_AA); cv2.circle(x, c, 5, (60, 200, 255), -1, cv2.LINE_AA)
        o.append(np.hstack([i[15:985, 80:520], x[15:985, 80:520]]))
    cv2.imwrite('/tmp/d8.png', np.vstack([np.hstack(o[:4]), np.hstack(o[4:])]))
