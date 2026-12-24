"""A PERNA E O PE DELA (dono 23/12 20:25: "Pode comecar as pernas e pes... pegue os pes que estavam bons e separe em pe direito e pe esquerdo").
   separa(): a folha do pe misturava os dois; cada desenho vai para o seu dono, e o irmao ganha o mesmo no espelho -> pecas/peD.npz e pecas/peE.npz.
   aneis(): a forma da perna em cada dobra do joelho, lida da folha das 7 dobras (joelho-dobra.jpg; reta: perna.png), como a manga. esculpe() e pe(): o corpo solido do pe, tirado da volta de 120 fotos (volta-pe.mp4). pinta(): a pele, a meia e o short.
   Grava oficina/perna.json e oficina/perna.webp, e as pernas paradas em saia.json (a hitbox de dentro da saia). Metros; perna ESQUERDA dela: x para fora, y para cima, z para a frente."""
import cv2, numpy as np, json, pathlib, base64, fast_simplification as FS
from scipy.ndimage import gaussian_filter1d as gs, gaussian_filter, map_coordinates
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
from skimage.measure import marching_cubes
A = pathlib.Path(__file__).resolve().parent; O = A / 'oficina'; LADOS = ['frente', 'frente34', 'esquerda', 'costas34', 'costas', 'costas34d', 'direita', 'direita34']
DONO = dict(frente='D', esquerda='D', costas34='D', direita34='D', frente34='E', costas34d='E', direita='E', costas='D')   # pelo dedao: e dele o lado de dentro. As costas servem aos dois
def separa():
    z = np.load(A / 'pecas/pe.npz'); r = dict(D={}, E={})
    for i, l in enumerate(LADOS): d = DONO[l]; r[d][l] = z[l]; r['DE'[d == 'D']][LADOS[-i % 8]] = z[l][:, ::-1]
    c = cv2.VideoCapture(str(A / '../desenhos/partes/flow/volta-pe.mp4')); F = [c.read()[1] for _ in range(120)]
    for l, i in (('esquerda', 39), ('costas34', 52), ('direita34', 108)):   # os lados que a folha nao tinha: da volta inteira
        q = F[i].astype(np.float32); g = q[..., 1] - np.maximum(q[..., 0], q[..., 2]); a = np.clip(1 - (g - 12) / 170, 0, 1); a[a < .06] = 0; x = q - np.float32([10, 240, 6]) * (1 - a[..., None]); x[..., 1] = np.minimum(x[..., 1], np.maximum(x[..., 0], x[..., 2]) + a * 3); x = x / np.maximum(a, .05)[..., None]; ys, xs = np.where(a > .3); x = np.dstack([x, a * 255]).clip(0, 255).astype(np.uint8)[ys.min() - 3:ys.max() + 4, xs.min() - 3:xs.max() + 4]
        r['E'][l] = x; r['D'][LADOS[-LADOS.index(l) % 8]] = x[:, ::-1]
    for p in 'DE': np.savez_compressed(A / f'pecas/pe{p}.npz', **{l: r[p][l] for l in LADOS if l in r[p]}); print('pe', p, [l for l in LADOS if l in r[p]])
    return r
QUADRIL, TORNO = np.array([.068, .711, -.004]), .065; COXA = .339; PX = .001   # as juntas dela (dela.npz) e o tamanho da folha: do joelho a barra da meia, 144 pontos = 14,5 cm no desenho aprovado
MARCO = [[(1531, 160), (1553, 352), (1583, 492), (1583, 622), (1655, 160), (1643, 345), (1660, 492), (1647, 622)], [(942, 160), (925, 345), (945, 492), (946, 622), (1060, 165), (1010, 352), (1024, 492), (1009, 622)], [(1622, 158), (1557, 345), (1580, 492), (1582, 622), (1727, 203), (1643, 360), (1658, 492), (1645, 622)], [(2307, 164), (2183, 345), (2202, 492), (2204, 622), (2390, 243), (2271, 360), (2281, 492), (2268, 622)],
    [(420, 882), (266, 1050), (285, 1195), (288, 1326), (482, 971), (352, 1062), (363, 1195), (350, 1326)], [(1062, 912), (887, 1048), (904, 1195), (906, 1326), (1112, 1010), (972, 1070), (983, 1195), (971, 1326)], [(1720, 944), (1521, 1047), (1537, 1195), (1540, 1326), (1738, 1055), (1606, 1074), (1616, 1195), (1604, 1326)]]   # vistos no desenho, por fora (joelho) e por dentro: alto, joelho, barra da meia, tornozelo
suave = lambda x, a, b: (lambda t: t * t * (3 - 2 * t))(np.clip((x - a) / (b - a), 0, 1))
def silhueta(q): f = (np.abs(cv2.GaussianBlur(q, (3, 3), 0).astype(int) - np.median(q[:40].reshape(-1, 3), 0)).max(2) < 14).astype(np.uint8); _, l = cv2.connectedComponents(f); return (l != np.bincount(l[f > 0]).argmax()).astype(np.uint8)
def aneis():
    reta, dob = cv2.imread(str(A / '../desenhos/partes/perna.png')), cv2.imread(str(A / '../desenhos/partes/flow/joelho-dobra.jpg')); C = [cv2.findContours(silhueta(q), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)[0] for q in (reta, dob)]; PARTE = [20, 14, 9]; n = sum(PARTE); N = len(MARCO); P = np.zeros((N, n, 2, 2))
    for d, M in enumerate(MARCO):
        M = np.array(M, float); c = max(C[d > 0], key=lambda c: cv2.pointPolygonTest(c, tuple((M[1] + M[5]) / 2), True))[:, 0].astype(float); c = gs(c, 2., axis=0, mode='wrap'); k = [int(np.linalg.norm(c - p, axis=1).argmin()) for p in M]; L = len(c)
        for lado in (0, 1):
            r = []
            for e in range(3):
                a, b = k[4 * lado + e], k[4 * lado + e + 1]; ida, vem = (b - a) % L, (a - b) % L; ix = (a + np.arange(ida + 1)) % L if ida < vem else (a - np.arange(vem + 1)) % L; p = c[ix]; s_ = np.r_[0, np.cumsum(np.linalg.norm(np.diff(p, axis=0), axis=1))]; t = np.linspace(0, 1, PARTE[e], endpoint=e == 2); r.append(np.stack([np.interp(t * s_[-1], s_, p[:, i]) for i in (0, 1)], 1))
            P[d, :, lado] = np.concatenate(r)
    # cada dobra com a coxa a prumo e o joelho no zero; o osso tem sempre a mesma medida. z cresce para TRAS aqui, porque o joelho fecha para tras (a manga fecha para a frente: a conta e a mesma)
    kj, kt = PARTE[0], n - 1; G = np.zeros_like(P); ang = []; base = None
    for d in range(N):
        K = P[d, kj].mean(0); u = P[d, 2].mean(0) - K; r = np.array([[-u[1], u[0]], [u[0], u[1]]]) / np.linalg.norm(u); g = (P[d] - K) @ r.T * PX; g[..., 1] *= -1; w = g[kt].mean(0); a = float(np.arctan2(w[0], w[1]))   # [z para tras, y para baixo]
        if d == 0: a0 = a; Lc, Lf, y0 = -g[2, :, 1].mean(), np.linalg.norm(w), g[..., 1].mean(1)
        a -= a0; ang.append(a); y = y0; pe = suave(y, -.05, .05); q = np.zeros_like(g); sc = Lc / -g[2, :, 1].mean(); sf = Lf / np.linalg.norm(w); uf = w / np.linalg.norm(w)
        for i in range(n):
            v = g[i].copy(); v[:, 1] *= 1 + (sc - 1) * (1 - pe[i]); v += (v @ uf)[:, None] * uf * (sf - 1) * pe[i]; t = pe[i] * a; q[i] = v @ np.array([[np.cos(t), np.sin(t)], [-np.sin(t), np.cos(t)]])
        G[d] = q
    m = silhueta(reta); larg = np.array([(lambda x: (x[-1] - x[0] + 1) * PX)(np.where(m[int(round(352 + v / PX)), 200:460])[0]) for v in np.clip(y0, -.19, .27)]); larg *= np.interp(y0, [-.14, -.05, .28], [.94, .87, .84]); larg = gs(larg, 1.)
    # a coxa segue ate o quadril (debaixo da saia)
    k = 5; topo = np.linspace(-COXA - .03, y0[0], k, endpoint=False); G = np.concatenate([np.stack([np.stack([g[0] + [[0, t - y0[0]]] for t in topo]) for g in G]), G], 1); y = np.r_[topo, y0]; larg = np.r_[np.linspace(larg[0] * 1.1, larg[0], k, endpoint=False), larg]
    print('joelho em graus', [round(np.degrees(a)) for a in ang], '| canela', round(Lf, 3), '| largura cm', (larg[::5] * 100).round(1)); G[..., 1] += COXA; alto = y + COXA; v = (alto - alto[0]) / (alto[-1] - alto[0])
    return dict(v=v, peso=suave(y, -.05, .05), ang=ang, larg=larg, cot=COXA, P=G), alto, y0
def esculpe():   # O PE ESQUERDO, ESCULPIDO NA VOLTA INTEIRA (dono 20:34: "O giro completo"): das 120 fotos do Flow, o corpo que cabe em todos os contornos; o angulo de cada foto se acerta sozinho contra o corpo
    c = cv2.VideoCapture(str(A / '../desenhos/partes/flow/volta-pe.mp4')); M = []
    while True:
        ok, f = c.read()
        if not ok: break
        g = f.astype(int); M.append(((g[..., 1] - np.maximum(g[..., 0], g[..., 2])) < 70)[400:960:2, 20:700:2])
    M = np.array(M); n = len(M); S, X0, Y0, INC, P_ = 1380, 165, 132.5, .12, .003; ax = [np.arange(-.066, .0661, P_), np.arange(-.135, .095, P_), np.arange(-.081, .175, P_)]; XYZ = np.meshgrid(*ax, indexing='ij'); D = [((cv2.distanceTransform(m.astype(np.uint8), 2, 3) - cv2.distanceTransform((~m).astype(np.uint8), 2, 3)) / S).astype(np.float32) for m in M]
    def tela(t, p): s, co = np.sin(np.radians(t)), np.cos(np.radians(t)); return X0 + S * (p[0] * co - p[2] * s), Y0 - S * p[1] + S * INC * (p[0] * s + p[2] * co)
    def corpo(th): L = []; [L.append(cv2.remap(D[i], u.reshape(len(u), -1).astype(np.float32), v.reshape(len(v), -1).astype(np.float32), 1, borderMode=0, borderValue=-.05).reshape(u.shape)) for i in range(0, n, 2) for u, v in [tela(th[i], XYZ)]]; return np.sort(np.stack(L), 0)[5]   # os piores votos nao contam: nas costas o Flow mostrou um pedaco da sola
    th = np.interp(np.arange(n), [0, 8, 20, 30, 43, 55, 69, 82, 96, 108, 120], [0, 4, 22, 45, 88, 125, 180, 222, 270, 315, 360]); reta = np.linspace(0, 360 * (n - 1) / n, n); nota = np.zeros(n)
    for _ in range(4):
        dentro = corpo(th) > .001; q = [a[dentro] for a in XYZ]; novo = th.copy()
        for i in range(n):
            melhor = (-1, 0); m = M[i].copy(); m[:20] = 0
            for d in np.arange(-9, 9.1, 1.5):
                u, v = [np.rint(k).astype(int) for k in tela(th[i] + d, q)]; ok = (u >= 0) & (u < m.shape[1]) & (v >= 0) & (v < m.shape[0]); r = np.zeros(m.shape, np.uint8); r[v[ok], u[ok]] = 1; r = cv2.dilate(r, np.ones((5, 5))); r[:20] = 0; melhor = max(melhor, ((r & m).sum() / (r | m).sum(), th[i] + d))
            nota[i], novo[i] = melhor
        th = gs(novo - reta, 1.5, mode='wrap') + reta
    print('pe esculpido: casa com as fotos', round(100 * nota.mean(), 1), '%, a pior', round(100 * nota.min(), 1), '%'); return ax, gaussian_filter(-corpo(th), 1.1)
def pe(m, alto):   # o pe como malha: zero no tornozelo; a canela em cima e a mesma da perna
    (X, Yv, Zv), V = esculpe(); fino = .84; ya = COXA + .307 - alto[::-1]; rz = ((m['P'][0, :, 1, 0] - m['P'][0, :, 0, 0]) / 2)[::-1]; cz = -m['P'][0, :, :, 0].mean(1)[::-1]; rx = (m['larg'] * .49)[::-1]; c0 = np.interp(.034, ya, cz)
    fundo = lambda z: Yv[(V[:, :, np.abs(Zv - z).argmin()] < 0).any(0)].min(); y1, y2 = fundo(-.010), fundo(.090); inc = np.arctan2(y1 - y2, .100); j = np.abs(Yv - .05).argmin(); w = Zv[(V[:, j] < 0).any(0)]; dz = w.max() - np.interp(.045, ya, rz) - (np.interp(.045, ya, cz) - c0) + .002; ti = np.tan(inc); chao = min(y1 + (-.010 - dz) * ti, y2 + (.090 - dz) * ti)   # no video a ponta cai uns graus: a sola volta ao chao e a canela continua a prumo
    def casco(p): x, y, z = p[..., 0] / fino, p[..., 1] + chao + TORNO, p[..., 2]; return map_coordinates(V, [(x - X[0]) / .003, (y - ti * z - Yv[0]) / .003, (z + dz - Zv[0]) / .003], order=1, mode='constant', cval=.03) * .92
    # os dedos (dono 23/12 22:20: "as pontas dos dedos dos pes"): as fotos da volta deixam a ponta lisa, porque o vao entre dois dedos tem 3 mm; aqui a meia assenta em cima dos cinco, como na folha aprovada, com o vao do dedao mais marcado
    def corpo_(p):
        x, y, z = p[..., 0], p[..., 1], p[..., 2]; Rx, Rz, C = np.interp(y, ya, rx) + .0003, np.interp(y, ya, rz) + .0003, np.interp(y, ya, cz) - c0; t = (np.sqrt((x / Rx) ** 2 + ((z - C) / Rz) ** 2) - 1) * np.minimum(Rx, Rz); q = casco(p); u = np.maximum(t, -.022 - y); h = np.maximum(.012 - np.abs(q - u), 0); q = np.minimum(q, u) - h * h / .048; k = suave(y, .006, .040); return q * (1 - k) + t * k   # a canela entra macia no peito do pe
    gx, gy, gz = np.arange(-.05, .0501, .001), np.arange(-.074, -.02, .002), np.arange(.05, .156, .001); g_ = corpo_(np.stack(np.meshgrid(gx, gy, gz, indexing='ij'), -1)) < 0; frente = np.where(g_.any((1, 2)), gz[len(gz) - 1 - g_.any(1)[:, ::-1].argmax(1)], 0); b_ = gx[frente > frente.max() - .030]; VAOS = [(b_[0] + (b_[-1] - b_[0]) * u, a, l) for u, a, l in ((.37, 1., .0030), (.555, .62, .0026), (.715, .60, .0025), (.86, .55, .0024))]; print('dedos: de', b_[0].round(3), 'a', b_[-1].round(3), 'vaos', [round(v[0], 4) for v in VAOS]); reto = np.polyfit(b_, frente[frente > frente.max() - .030], 2); beira = lambda x: np.polyval(reto, np.clip(x, b_[0], b_[-1])); frente = gs(np.where(frente > 0, frente, .05), 2.)
    def vao(p, quais, d0, d1):   # 0 a 1: quanto este ponto esta no vao entre dois dedos, de d0 a d1 da ponta para tras
        x, z = p[..., 0], p[..., 2]; d = np.interp(x, gx, frente) - z; return sum(a * np.exp(-((x - c - .10 * d) / l) ** 2) for c, a, l in quais) * (1 - suave(d, d0, d1))
    def forma(p):   # a meia cobre os dedos: o contorno ondula rente ao chao; na frente e em cima so o vao do dedao se marca
        baixo = 1 - suave(p[..., 1] + .072, .007, .019); return corpo_(p) + .0050 * baixo * vao(p, [(c, a, l * 1.35) for c, a, l in VAOS], .018, .034) + .0030 * (1 - baixo) * vao(p, VAOS[:1], .003, .016)
    lo, hi, P_ = np.array([-.056, -.076, -.056]), np.array([.056, .0671, .156]), .0023; ax = [np.arange(a, b, P_) for a, b in zip(lo, hi)]; v, f, _, _ = marching_cubes(forma(np.stack(np.meshgrid(*ax, indexing='ij'), -1)), 0, spacing=(P_,) * 3); v = v + lo; k = connected_components(coo_matrix((np.ones(len(f) * 2), (np.r_[f[:, 0], f[:, 1]], np.r_[f[:, 1], f[:, 2]])), shape=(len(v),) * 2), directed=False)[1]; f = f[k[f[:, 0]] == np.bincount(k).argmax()]
    v, f = FS.simplify(v.astype(np.float32) * 1000, f.astype(np.int32), target_count=4600, agg=6); v = v.astype(float) / 1000; e = .002
    for _ in range(3): n = np.stack([forma(v + e * u) - forma(v - e * u) for u in np.eye(3)], -1); n /= np.maximum(np.linalg.norm(n, axis=1, keepdims=True), 1e-9); v = v - n * np.clip(forma(v), -.002, .002)[:, None]
    viz = coo_matrix((np.ones(len(f) * 6), (np.r_[f[:, 0], f[:, 1], f[:, 2], f[:, 1], f[:, 2], f[:, 0]], np.r_[f[:, 1], f[:, 2], f[:, 0], f[:, 0], f[:, 1], f[:, 2]])), shape=(len(v),) * 2).tocsr()
    for _ in range(3): n = n * 2 + viz @ n / np.maximum(viz.sum(1).A1, 1)[:, None] * 2; n /= np.linalg.norm(n, axis=1, keepdims=True)   # a luz passa lisa de um ponto ao vizinho
    usa = np.unique(f); novo = np.full(len(v), -1); novo[usa] = np.arange(len(usa)); v, n, f = v[usa], n[usa], novo[f]
    if np.einsum('ij,ij->i', np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]), n[f[:, 0]]).mean() < 0: f = f[:, ::-1]
    ponta = v[:, 2].max(); can = suave(v[:, 1], -.004, .044) * (1 - suave(v[:, 2], .035, .06)); ded = suave(v[:, 2], ponta - .044, ponta - .030); w = np.stack([can, (1 - can) * (1 - ded), (1 - can) * ded], 1); cost = (v[:, 2] - (beira(v[:, 0]) * .6 + ponta * .4 - .0265) - .30 * (v[:, 1] + .052)) * 100; print('pe', len(v), 'pontos', len(f), 'triangulos, sola', v[:, 1].min().round(4), 'comprimento', np.ptp(v[:, 2]).round(3), 'largura', np.ptp(v[:, 0]).round(3), 'inclinado no video', round(np.degrees(inc), 1))
    b = lambda a, t: base64.b64encode(np.ascontiguousarray(a).astype(t).tobytes()).decode(); return dict(v=b((v * 2e5).round(), '<i2'), n=b((n * 127).round(), 'i1'), w=b((w * 255).round(), 'u1'), c=b((np.clip(cost, -3, 3) * 40).round(), 'i1'), d=b((np.clip(vao(v, VAOS[:1], .008, .022), 0, 1) * 255).round(), 'u1'), f=b(f, '<u2'), dobra=[round(float(ponta - .037), 4), round(-TORNO + .010, 4)])
def pinta(m, alto):   # as cores medidas na folha; o joelho corado e os quatro risquinhos no lugar certo em volta da perna
    H, W = 1200, 720; y = np.linspace(alto[0], alto[-1], H)[:, None] - COXA; u = np.arange(W)[None] / W; g = np.abs(u - .5) * 360; c = lambda *v: np.float32(v[::-1]); pele, meia = c(253, 234, 220), c(249, 248, 244); T = np.tile(pele, (H, W, 1)); mis = lambda T, cor, k: T * (1 - k[..., None]) + cor * k[..., None]
    b = lambda y0, sy, sg: np.exp(-((y - y0) / sy) ** 2 - (g / sg) ** 2); T = mis(T, c(249, 208, 194), .85 * b(-.012, .030, 42)); T = mis(T, c(240, 188, 172), .75 * b(.030, .019, 27)); T = mis(T, c(250, 214, 200), .55 * np.exp(-((y - .006) / .035) ** 2 - ((180 - g) / 40) ** 2))
    T = mis(T, c(240, 199, 186), .8 * (1 - suave(y, -.112, -.098)) * np.ones_like(u))   # a sombra da saia
    r = np.zeros((H * 4, W * 4), np.uint8); X = lambda gr: int((.5 + gr / 360) * W * 4); Yp = lambda v: int((v + COXA - alto[0]) / (alto[-1] - alto[0]) * H * 4)
    for l in (-1, 1):
        for p in ([(34, -.006), (31, .010), (25, .024)], [(180 - 26, -.016), (180 - 23, .002), (180 - 25, .020)]):
            t = np.linspace(0, 1, 40); gx, gy = [np.interp(t, [0, .5, 1], [q[i] for q in p]) for i in (0, 1)]
            for i in range(39): cv2.line(r, (X(l * gx[i]), Yp(gy[i])), (X(l * gx[i + 1]), Yp(gy[i + 1])), 255, max(1, int(9 * np.sin(np.pi * (.12 + .8 * t[i])))), cv2.LINE_AA)
    T = mis(T, c(150, 92, 82), .62 * cv2.resize(r, (W, H), interpolation=cv2.INTER_AREA) / 255.); px = (alto[-1] - alto[0]) / H; U = np.ones_like(u)
    barra = .144 + .004 * np.cos(np.radians(g)) * 0; T = mis(T, meia, suave(y, barra - px, barra + px) * U); T = mis(T, c(96, 90, 104), np.clip(1.15 - np.abs(y - barra) / .0011, 0, 1) * U); T = mis(T, c(42, 46, 72), (1 - suave(y, -.166 - px, -.166 + px)) * U); T = mis(T, c(20, 18, 32), np.clip(1.15 - np.abs(y + .166) / .0011, 0, 1) * U)
    cv2.imwrite(str(O / 'perna.webp'), T.clip(0, 255).astype(np.uint8), [cv2.IMWRITE_WEBP_QUALITY, 92])
def main():
    separa(); m, alto, _ = aneis(); p = pe(m, alto); k = alto <= COXA + .307 - .040; al = alto[k]; tor = -np.interp(COXA + .307 - .034, alto, m['P'][0, :, :, 0].mean(1)); m = dict(m, v=m['v'][k] / m['v'][k][-1], peso=m['peso'][k], larg=m['larg'][k], P=m['P'][:, k]); meio = m['P'][:, -1:].mean(2, keepdims=True); m['P'][:, -1:] = meio + (m['P'][:, -1:] - meio) * .9; m['larg'][-1] *= .9; pinta(m, al); g = lambda x: np.asarray(x).round(5).tolist()   # a perna acaba dentro do cano da meia, que ja e do pe
    J = dict(quadril=g(QUADRIL), torno=[g(tor), -.307], meia=dict(luz=[.976, .973, .957], sombra=[.80, .81, .865], linha=[.33, .33, .37]), fora=.02, pe=p, manga={q: g(np.ravel(v)) if np.ndim(v) else g(v) for q, v in m.items()}, barra=round(float((COXA + .144 - al[0]) / (al[-1] - al[0])), 4)); (O / 'perna.json').write_text(json.dumps(J, separators=(',', ':'))); print('perna.json', (O / 'perna.json').stat().st_size // 1024, 'KB; tornozelo', J['torno'])
    f = O / 'saia.json'; s, e = json.loads(f.read_text()), json.loads((O / 'montada.json').read_text())['encaixe']['saia']; c = lambda X, Y, Z: [round(X * 1000 / e['s'], 1), round((e['y'] - Y) * 1000 / e['s'], 1), round((Z - e['z']) * 1000 / e['s'], 1)]; r = lambda v: round((v + .009) * 1000 / e['s'], 1)
    s['pernas'] = [[c(*QUADRIL), c(.0635, .372, -.0135), r(.064), r(.057)], [c(.0635, .372, -.0135), c(.059, TORNO, -.022), r(.046), r(.030)]]; f.write_text(json.dumps(s))   # as pernas paradas, para o corte da saia
if __name__ == '__main__': main()
