"""AS PARTES QUE FALTAVAM, COM A VOLTA INTEIRA (dono 23/12 16:41: "monta tudo menos as pernas então").
   Blusa: as 120 fotos do video dela. Braco: um corpo solido com a forma e a pintura da folha das 6 dobras do cotovelo (bracos.png); de frente e de costas, a folha dos 8 lados (oficina/braco.js). Mao: corpo solido medido no desenho, com cada dedo articulado (oficina/mao.js).
   Grava em oficina/: blusa-0/1.webp, gola.webp, manga.webp e montada.json. Medidas em pontos; PX = pontos por metro dela."""
import cv2, numpy as np, json, pathlib
from scipy.ndimage import gaussian_filter1d as gs
from scipy.interpolate import PchipInterpolator
A = pathlib.Path(__file__).resolve().parent; O = A / 'oficina'; LADOS = ['frente', 'frente34', 'esquerda', 'costas34', 'costas', 'costas34d', 'direita', 'direita34']; PX = 1300; J = dict(PX=PX)
def dobra_macia(i, H):   # a dobra do cotovelo era um risco fechado que, de longe, parecia um furo na manga (dono 23/12 23:37): vira so sombra
    for k in range(1, len(i) // H):
        c = i[k * H:(k + 1) * H].astype(np.float32); g = c.mean(2); m = np.zeros_like(g); r = slice(int(.43 * H), int(.60 * H)); m[r] = ((cv2.GaussianBlur(g, (0, 0), 14) - g)[r] > 12); m = cv2.GaussianBlur(cv2.dilate(m, np.ones((9, 9))), (0, 0), 4)[..., None].clip(0, 1); i[k * H:(k + 1) * H] = (c * (1 - m) + cv2.GaussianBlur(c, (0, 0), 9) * m).clip(0, 255)
    return i
def solta(rgba): a = rgba[..., 3:] / 255.; rgba = rgba.copy(); rgba[..., :3] = np.where(a > .004, rgba[..., :3] / np.maximum(a, .004), 0); return np.clip(rgba, 0, 255).astype(np.uint8)   # da cor multiplicada para a cor solta
LUZ = np.float32([229, 244, 251])   # a cor do tecido branco na luz, medida na blusa e na manga do desenho aprovado: uma so para as duas pecas
def tom_de(q): p = np.vstack([x[x[..., 3] > 200][::7, :3] for x in q[::6]]).astype(np.float32); l = p.sum(1); return LUZ / np.median(p[(l > np.percentile(l, 60)) & (l < np.percentile(l, 92))], 0)
def folha(nome, q, col, tom=None):
    if tom is not None: q = [np.dstack([np.clip(x[..., :3] * np.float32(tom), 0, 255).astype(np.uint8), x[..., 3]]) for x in q]
    h, w = q[0].shape[:2]; n = len(q); L = -(-n // col); f = np.zeros((L * h, col * w, 4), np.uint8); [f.__setitem__(np.s_[(i // col) * h:(i // col + 1) * h, (i % col) * w:(i % col + 1) * w], x) for i, x in enumerate(q)]; cv2.imwrite(str(O / nome), f, [cv2.IMWRITE_WEBP_QUALITY, 88])
def abertura(F):   # onde sai o pescoco (dono 23/12 17:15: "ela tem que VESTIR a roupa"): da borda da frente da gola para cima. O fundo da gola e mais escuro que a frente e cercado pela linha; segue de foto em foto
    n = len(F); O_ = np.zeros((n,) + F[0].shape[:2], np.float32)
    for seq in (range(0, 46), range(n - 1, 92, -1)):
        antes = None
        for i in seq:
            f = cv2.GaussianBlur(F[i][190:420], (3, 3), 0).astype(np.float32); g = f[..., 1] - np.maximum(f[..., 0], f[..., 2]); l = f @ np.float32([.11, .59, .3]); k, lab, st, _ = cv2.connectedComponentsWithStats(cv2.erode(((l > 150) & (l < 222) & (g < 40)).astype(np.uint8), np.ones((3, 3))), connectivity=4); m = np.zeros(lab.shape, bool)
            for q in range(1, k):
                p = lab == q
                if (antes is None and (p[55, 360] or p[110, 360])) or (antes is not None and st[q, 4] > 25 and (p & antes).sum() > .55 * st[q, 4]): m |= p
            m = cv2.morphologyEx(m.astype(np.uint8), cv2.MORPH_CLOSE, np.ones((9, 9))) > 0
            if m.sum() < 200: break
            antes = cv2.dilate(m.astype(np.uint8), np.ones((5, 5))) > 0; m = cv2.dilate(m.astype(np.uint8), np.ones((3, 3))) > 0; c = np.where(m.any(0))[0]; fim = len(m) - 1 - np.argmax(m[::-1], 0); fim = cv2.GaussianBlur(np.interp(np.arange(m.shape[1]), c, fim[c]).astype(np.float32)[None], (5, 1), 0)[0]
            O_[i, :420] = (np.arange(420)[:, None] <= 190 + fim[None]) & (np.arange(m.shape[1]) >= c[0]) & (np.arange(m.shape[1]) <= c[-1])
    return O_
def blusa():
    c = cv2.VideoCapture(str(A / '../desenhos/partes/flow/volta-blusa.mp4')); F = []
    while True:
        ok, f = c.read()
        if not ok: break
        F.append(f)
    n = len(F); P = []; cor = np.zeros((n, 2))
    for i, f in enumerate(F):
        f = f.astype(np.float32); g = f[..., 1] - np.maximum(f[..., 0], f[..., 2]); a = np.clip(1 - (g - 12) / 170, 0, 1); a[a < .06] = 0; fundo = np.float32([10, 236, 6]); x = f - fundo * (1 - a[..., None]); x[..., 1] = np.minimum(x[..., 1], np.maximum(x[..., 0], x[..., 2]) * 1.0 + a * 4); P.append(np.dstack([np.clip(x, 0, 255), a * 255]))
        l = np.where(a[960:1030].mean(0) > .5)[0]; cor[i] = l[0], l[-1]
    w = gs(cor[:, 1] - cor[:, 0], 1.2, mode='wrap'); eixo = gs(cor.mean(1), 4, mode='wrap')
    lado1 = np.average(np.arange(36, 50), weights=(w[36:50].max() + 1 - w[36:50])**2); lado2 = np.average(np.arange(92, 106), weights=(w[92:106].max() + 1 - w[92:106])**2); costas = 60 + np.argmax(gs(w, 3)[60:82])
    # o angulo de cada foto: a barra e uma elipse; a largura dela diz quanto ja girou
    b = min(w[36:50].min(), w[92:106].min()); no = [(0, 0)]; Q = [(0, lado1, 0, w[0], 1), (lado1, costas, 90, w[costas], 0), (costas, lado2, 180, w[costas], 1), (lado2, n, 270, w[0], 0)]
    for a0, a1, g0, lar, desce in Q:
        for i in range(int(np.ceil(a0)) + 2, int(a1) - 1, 2):
            s2 = (lar**2 - w[i]**2) / (lar**2 - b**2)
            if .14 < s2 < .86: t = np.degrees(np.arcsin(np.sqrt(s2))); no.append((i, g0 + (t if desce else 90 - t)))
        no.append((a1, g0 + 90))
    lim = [no[0]]
    for i, t in no[1:]:
        if t > lim[-1][1] + .3 and i > lim[-1][0]: lim.append((i, t))
    ang = PchipInterpolator(*zip(*lim))(np.arange(n)); ang = np.r_[ang[0], gs(np.r_[ang, 360 + ang[:9]], 1.5)[1:n]]
    # os dois lados dela sao iguais: cada foto da segunda metade e o espelho de uma da primeira, e e ela que diz o angulo (a largura da barra sozinha errava ate 8 graus)
    mini = lambda i, e: cv2.warpAffine(P[i], np.float32([[(-1 if e else 1) * .25, 0, 80 - (-1 if e else 1) * eixo[i] * .25], [0, .25, -45]]), (160, 230), flags=cv2.INTER_AREA) / 255; I0 = [mini(i, 0) for i in range(costas + 4)]; par = {0: 0.}
    for j in range(costas + 3, n):
        m = mini(j, 1); c_ = np.array([np.abs(m - q).mean() for q in I0]); i = int(c_.argmin()); f = 0. if i in (0, len(c_) - 1) else .5 * (c_[i - 1] - c_[i + 1]) / (c_[i - 1] - 2 * c_[i] + c_[i + 1]); par[j] = i + f
    novo = {j: 360 - np.interp(v, np.arange(n), ang) for j, v in par.items() if j}; print('angulo pelo espelho x pela barra, maior diferenca', round(max(abs(novo[j] - ang[j]) for j in novo), 1)); no = [(i, ang[i]) for i in range(0, costas - 2, 3)]
    for j in sorted(novo):
        if novo[j] > no[-1][1] + .6 and novo[j] < 359: no.append((j, novo[j]))
    no.append((n, 360.)); ang = PchipInterpolator(*zip(*no))(np.arange(n)); ang = np.r_[ang[0], gs(np.r_[ang, 360 + ang[:9]], 1.2)[1:n]]
    for i, f in enumerate(F):   # a cava fechada: com o braco levantado ve-se ali o pano, nunca um buraco
        g = f.astype(np.float32); vd = g[..., 1] - np.maximum(g[..., 0], g[..., 2]) > 60; l = cv2.GaussianBlur(g @ np.float32([.11, .59, .3]), (3, 3), 0); k, lab = cv2.connectedComponents(vd.astype(np.uint8)); fora = vd & (lab == lab[5, 5]); m = vd & ~fora; esc = (l > 120) & (l < 203) & ~vd; esc[:300] = 0; esc[700:] = 0; k, lab, st, _ = cv2.connectedComponentsWithStats(cv2.erode(esc.astype(np.uint8), np.ones((3, 3)))); perto = cv2.dilate(m.astype(np.uint8), np.ones((25, 25))) > 0
        for q in range(1, k):
            if st[q, 4] > 500 and st[q, 1] < 480 and (l[lab == q].mean() < 192 or (perto & (lab == q)).any()): m |= lab == q
        if m.sum() < 60: continue
        m = cv2.dilate(cv2.morphologyEx(cv2.morphologyEx(m.astype(np.uint8), cv2.MORPH_CLOSE, cv2.getStructuringElement(2, (31, 31))), cv2.MORPH_OPEN, cv2.getStructuringElement(2, (41, 41))), cv2.getStructuringElement(2, (13, 13))); d_ = (m > 0) & ~(cv2.dilate(fora.astype(np.uint8), np.ones((7, 7))) > 0); a_ = cv2.GaussianBlur(d_.astype(np.float32), (0, 0), 1.5)[..., None]; P[i] = P[i] * (1 - a_) + np.r_[np.median(P[i][(P[i][..., 3] > 250) & (P[i][..., :3].sum(2) > 640)][:, :3], 0) * .985, 255].astype(np.float32) * a_
    AB = abertura(F); gola = []; E = J['encaixe']; OB = E['braco']['ombro']; EB = E['blusa']
    # o tamanho dela no desenho aprovado (dono 23/12 17:05: "pq ela não veste a roupa?"): mais larga que o cos, cai fofa por cima dele e acaba na costura
    W, H = 380, 446; ey = .384e-3 * PX; out = []; Y, X = np.mgrid[:H, :W].astype(np.float32); suave = lambda v, a, b: (lambda q: q * q * (3 - 2 * q))(np.clip((v - a) / (b - a), 0, 1)); yv = 204 + (Y - 8) / ey
    for i, p in enumerate(P):
        t = np.radians(ang[i]); m = lambda a, b: np.hypot(245 * a * np.cos(t), 192 * b * np.sin(t)) / np.hypot(245 * np.cos(t), 192 * np.sin(t)); k = suave(yv, 262, 400); ex = (m(.43e-3, .47e-3) * (1 - k) + m(.478e-3, .555e-3) * k) * PX; xv = eixo[i] + (X - W / 2 - .018 * PX * np.sin(t) * (1 - suave(yv, 330, 620))) / ex   # a gola fica no eixo do pescoco, um pouco atras do peito
        o = cv2.remap(cv2.GaussianBlur(p, (0, 0), .6), np.float32(xv), np.float32(yv), 1); u = np.clip((xv - eixo[i]) / (w[i] / 2), -1, 1); d = (1000 + 42 * np.sqrt(1 - u * u) - yv) * ey; a = np.clip(d + .5, 0, 1); l = np.clip(2.6 - np.abs(d - 1.2), 0, 1) * o[..., 3] / 255 * .9; o *= a[..., None]; o[..., :3] = o[..., :3] * (1 - l[..., None]) + np.float32([70, 76, 95]) * (l * a)[..., None]; 
        for l_ in (1, -1):   # onde a manga nasce a blusa e so pano liso (dono 18:45, "a montagem do ombro"): a costura e a sombra da cava sao da blusa sem manga; no braco de tras a costura fica, porque a manga sai de tras dela
            ox = OB[0] * l_ * np.cos(t) - OB[2] * np.sin(t); oz = OB[0] * l_ * np.sin(t) + OB[2] * np.cos(t); vale = float(suave(np.float64(np.sin(t) * l_), -.42, -.12)); perto = abs(np.sin(t))
            if vale: cx = W / 2 + (ox + EB['z'] * np.sin(t)) * PX / (EB['l'] * np.cos(t)**2 + EB['f'] * np.sin(t)**2); cy = 8 + (EB['y'] - OB[1] + (oz - EB['z'] * np.cos(t)) * .12) * PX + 14; e = np.hypot((X - cx) / (50 + 16 * perto), (Y - cy) / np.where(Y < cy, 42, 98)); k_ = ((1 - suave(e, .8, 1.35)) * vale)[..., None]; c_ = o[o[..., 3] > 250][:, :3]; s_ = c_.sum(1); pano = np.median(c_[(s_ > np.percentile(s_, 60)) & (s_ < np.percentile(s_, 92))], 0); o[..., :3] = o[..., :3] * (1 - k_) + pano * o[..., 3:] / 255 * k_   # pano: a mesma cor da luz da manga
        ab = cv2.remap(cv2.GaussianBlur(AB[i], (0, 0), .8), np.float32(xv), np.float32(yv), 1)[..., None]; out.append(solta((o * (1 - ab)).clip(0, 255))); gola.append(solta((o * ab).clip(0, 255))[:78])
    tom = tom_de(out); folha('blusa-0.webp', out[:60], 10, tom); folha('blusa-1.webp', out[60:], 10, tom); folha('gola.webp', gola, 10, tom); J['blusa'] = dict(w=W, h=H, x=W / 2, y=8, col=10, ang=[round(float(v), 2) for v in ang]); print('blusa: de lado nas fotos', round(lado1, 1), round(lado2, 1), 'costas', costas, 'passo maior', round(float(np.diff(ang).max()), 1), 'graus')
def braco():
    H, NF = 600, 720; z = np.load(A / 'pecas/braco.npz'); V = []; E = np.zeros((8, H, 2)); y_ = np.arange(H, dtype=np.float32)
    for i, l in enumerate(LADOS):
        q = z[l].astype(np.float32); ys = np.where((q[..., 3] > 128).any(1))[0]; q = q[ys[0]:ys[-1] + 1]; q = np.clip(cv2.resize(q, (round(q.shape[1] * H / q.shape[0]), H), interpolation=3), 0, 255); V.append(q)
        for y in range(H): x = np.where(q[y, :, 3] > 128)[0]; E[i, y] = x[0], x[-1] + 1
    cx = E[:, 30:90].mean((1, 2)); w = (E[..., 1] - E[..., 0]) / 2; c = E.mean(2) - cx[:, None]; T = np.arange(8) * np.pi / 4
    q2 = np.linalg.lstsq(np.stack([np.ones(8), np.cos(2 * T), np.sin(2 * T)], 1), w**2, rcond=None)[0]; q2[1:] = gs(q2[1:], 6, axis=1); zc = gs((c[6] - c[2]) / 2, 10); zc -= zc[60]; xc = gs((c[0] - c[4]) / 2, 10); xc -= xc[60]   # cada fatia e uma elipse; o eixo, dos lados puros
    def tira(i, fs): mx = (E[i].mean(1)[:, None] + w[i][:, None] * np.sin(np.radians(fs - 45 * i))[None] * .985 - .5).astype(np.float32); return cv2.remap(V[i][..., :3], mx, np.repeat(y_[:, None], len(fs), 1), 2, borderMode=1)
    tex = np.zeros((H, NF, 3), np.float32); dis = cv2.DISOpticalFlow_create(2); cl = cv2.createCLAHE(4, (4, 8)); cinza = lambda q: cl.apply(cv2.cvtColor(np.clip(q, 0, 255).astype(np.uint8), 6))
    for i in range(8):   # cada lado so da o seu meio; na emenda os dois desenhos sao alinhados antes de se juntar
        fs = np.arange(-20, 65.01, .5) + 45 * i; a, b = tira(i, fs), tira((i + 1) % 8, fs if i < 7 else fs - 360); ga, gb = cinza(a), cinza(b); f, g = [np.clip(cv2.GaussianBlur(dis.calc(*q, None), (0, 0), 7), -26, 26) for q in ((ga, gb), (gb, ga))]
        X, Y = np.meshgrid(np.arange(len(fs), dtype=np.float32), y_); p = np.clip((fs - 45 * i - 2) / 41, 0, 1); p = (p * p * (3 - 2 * p)).astype(np.float32)[None]; aa = cv2.remap(a, X - f[..., 0] * p, Y - f[..., 1] * p, 1, borderMode=1); bb = cv2.remap(b, X - g[..., 0] * (1 - p), Y - g[..., 1] * (1 - p), 1, borderMode=1)
        tex[:, (np.arange(90) + 90 * i) % NF] = (aa * (1 - p[..., None]) + bb * p[..., None])[:, 40:130]
    tex[:16] = tex[16:17]; tex[-9:] = tex[-10:-9]; p = tex[60:560].reshape(-1, 3); l = p.sum(1); tex *= LUZ / np.median(p[(l > np.percentile(l, 40)) & (l < np.percentile(l, 90))], 0)
    return tex   # frente e costas do braco; de lado mandam as 6 dobras
def dobras(volta):   # O BRACO DELA E O DA FOLHA DAS 6 DOBRAS (dono 23/12 18:52): a cada angulo do cotovelo, a forma e a pintura sao as do desenho; entre um e outro, passa de um para o seguinte
    H, NF, N = 600, 720, 6; q = cv2.imread(str(A / 'bracos.png')); f = (np.abs(cv2.GaussianBlur(q, (3, 3), 0).astype(int) - np.median(q[:200].reshape(-1, 3), 0)).max(2) < 16).astype(np.uint8); _, l = cv2.connectedComponents(f); m = cv2.morphologyEx((l != np.bincount(l[f > 0]).argmax()).astype(np.uint8), cv2.MORPH_OPEN, np.ones((5, 5)))
    # os marcos, vistos no desenho: [topo, cotovelo por fora, prega por dentro, costura do punho fora e dentro, barra fora e dentro]
    MARCO = [[(77, 47), (43, 415), (155, 398), (72, 617), (158, 610), (78, 660), (156, 657)], [(298, 47), (270, 420), (376, 382), (368, 602), (442, 564), (391, 635), (457, 598)], [(524, 47), (495, 420), (602, 370), (682, 527), (718, 462), (713, 547), (750, 484)], [(790, 47), (768, 425), (866, 340), (978, 437), (980, 361), (1016, 437), (1023, 360)], [(1092, 47), (1100, 440), (1167, 308), (1288, 325), (1245, 267), (1313, 303), (1273, 243)], [(1390, 47), (1415, 446), (1457, 258), (1554, 285), (1497, 237), (1572, 253), (1515, 208)]]
    PARTE = [26, 20, 5]; V = [0, .565, .885, 1.]; v = np.concatenate([np.linspace(V[k], V[k + 1], n, endpoint=k == 2) for k, n in enumerate(PARTE)]); n = len(v); P = np.zeros((N, n, 2, 2)); C, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    for d, M_ in enumerate(MARCO):
        M_ = np.array(M_, float); M_ = np.stack([M_[:, 0] / .60606 + 60, (M_[:, 1] - 23) / .60606 + 220], 1); c = max(C, key=lambda c: (cv2.pointPolygonTest(c, tuple(M_[0] + [0, 60]), True) > 0) * len(c))[:, 0].astype(float); c = gs(c, 2.5, axis=0, mode='wrap'); k = [int(np.linalg.norm(c - p, axis=1).argmin()) for p in M_]; L = len(c)
        for lado, ks in ((0, (k[0], k[1], k[3], k[5])), (1, (k[0], k[2], k[4], k[6]))):
            r = []
            for e in range(3):
                a, b = ks[e], ks[e + 1]; ida, volta_ = (b - a) % L, (a - b) % L; ix = (a + np.arange(ida + 1)) % L if ida < volta_ else (a - np.arange(volta_ + 1)) % L; p = c[ix]; s_ = np.r_[0, np.cumsum(np.linalg.norm(np.diff(p, axis=0), axis=1))]; t = np.linspace(0, 1, PARTE[e], endpoint=e == 2)
                r.append(np.stack([np.interp(t * s_[-1], s_, p[:, i]) for i in (0, 1)], 1))
            P[d, :, lado] = np.concatenate(r)
    # em metros: o eixo do ombro no alto, o punho reto embaixo; cada dobra desenrolada em volta do cotovelo, para o osso ter sempre a mesma medida
    em = .4515 / np.linalg.norm(P[0, -1].mean(0) - P[0, 0].mean(0)); peso = np.clip((v - V[1] + .10) / .20, 0, 1); peso = peso * peso * (3 - 2 * peso); G = np.zeros_like(P); ang = []; alt = .0385
    desce = P[0, 9].mean(0) - P[0, 0].mean(0); piv = lambda d: P[d, 0].mean(0) + desce / np.linalg.norm(desce) * alt / em; e0 = P[0, -1].mean(0) - piv(0); e0 /= np.linalg.norm(e0); r0 = np.array([[e0[1], -e0[0]], [e0[0], e0[1]]]); kc = PARTE[0]
    for d in range(N):
        g = (P[d] - piv(d)) @ r0.T * em; z, y = g[..., 0], g[..., 1]
        if d == 0: cot = np.array([0., float(g[kc, :, 1].mean())]); fim = g[-1].mean(0); Lf = np.linalg.norm(fim - cot)
        w = g[-1].mean(0) - cot; a = 0. if d == 0 else float(np.arctan2(w[0], w[1])); a = a if a >= 0 else a + 2 * np.pi; ang.append(a); u = w / np.linalg.norm(w)   # z para a frente, y para baixo
        g = g + ((g - cot) @ u)[..., None] * u * (peso[:, None, None] * (Lf / np.linalg.norm(w) - 1))
        for i in range(n): G[d, i] = (g[i] - cot) @ np.array([[np.cos(peso[i] * a), np.sin(peso[i] * a)], [-np.sin(peso[i] * a), np.cos(peso[i] * a)]]) + cot
    print('dobras em graus', [round(np.degrees(a)) for a in ang], 'cotovelo', cot.round(3), 'punho', fim.round(3))
    larg = np.linalg.norm(P[0, :, 1] - P[0, :, 0], axis=1) * em; larg = np.r_[larg[0], gs(larg[1:], 1.)]
    T = []; fs = np.arange(NF) / NF * 2 * np.pi; fino = np.linspace(0, n - 1, 4 * n); iv = np.interp(np.arange(H) / (H - 1), v, np.arange(n)); sn, cs = np.sin(fs), np.cos(fs); lado = np.clip((np.abs(sn) - .30) / .42, 0, 1); lado = (lado * lado * (3 - 2 * lado))[None, :, None]; yv = np.interp(np.arange(H) / (H - 1), [0, .885, .90, 1], [0, .895, .91, .985]) * (H - 1)
    base = cv2.remap(volta.astype(np.float32), np.repeat(np.arange(NF, dtype=np.float32)[None], H, 0), np.repeat(yv.astype(np.float32)[:, None], NF, 1), 1)
    for d in range(N):
        O_, I_ = [np.stack([np.interp(iv, np.arange(n), P[d, :, e, i]) for i in (0, 1)], 1) for e in (0, 1)]; u = .5 + .5 * cs * .90; X = O_[:, None] + (I_ - O_)[:, None] * u[None, :, None]; t = cv2.remap(q.astype(np.float32), X[..., 0].astype(np.float32), X[..., 1].astype(np.float32), 2); p = t[120:520, :].reshape(-1, 3); s_ = p.sum(1); t *= LUZ / np.median(p[(s_ > np.percentile(s_, 40)) & (s_ < np.percentile(s_, 90))], 0); t = base * (1 - lado) + t * lado; k_ = np.clip((np.arange(H) - 30) / 22, 0, 1)[:, None, None]; t = LUZ * (1 - k_) + t * k_; T.append(np.hstack([t[:, -8:], t, t[:, :8]]))
    cv2.imwrite(str(O / 'manga.webp'), dobra_macia(np.vstack(T).clip(0, 255).astype(np.uint8), H), [cv2.IMWRITE_WEBP_QUALITY, 90]); g = lambda x: np.asarray(x).round(5).tolist()
    J['manga'] = dict(v=g(v), peso=g(peso), ang=g(ang), larg=g(larg), cot=g(cot[1]), fim=g(fim[1]), P=g(G.ravel()))   # P: por dobra e por anel, [z, y] de fora e [z, y] de dentro, desenrolados
def mao():   # as cores da mao, do desenho; a forma e as juntas dela moram em oficina/mao.js
    z = np.load(A / 'pecas/mao.npz')['esquerda']; p = z[z[..., 3] > 250][:, :3].astype(float); l = p @ [.11, .59, .3]; q = lambda a, b: [round(float(v) / 255, 4) for v in np.median(p[(l >= np.percentile(l, a)) & (l <= np.percentile(l, b))], 0)[::-1]]; J['pele'] = dict(luz=q(45, 80), sombra=q(8, 16), linha=q(0, 2.5))
if __name__ == '__main__': J['encaixe'] = json.loads((O / 'montada.json').read_text())['encaixe']; blusa(); dobras(braco()); mao(); (O / 'montada.json').write_text(json.dumps(J))   # o encaixe e do encaixador (encaixa.py)
