"""AS PARTES QUE FALTAVAM, COM A VOLTA INTEIRA (dono 23/12 16:41: "monta tudo menos as pernas então").
   Blusa: as 120 fotos do video dela. Braco: um corpo solido (a forma sai dos 8 contornos) com a pintura dos 8 lados enrolada nele, uma so. Mao: corpo solido medido no desenho (mao.c), com as cores e a linha dele.
   Grava em oficina/: blusa-0/1.webp, braco.webp, mao.webp e montada.json. Medidas em pontos; PX = pontos por metro dela."""
import cv2, numpy as np, json, pathlib, subprocess, tempfile
from scipy.ndimage import gaussian_filter1d as gs
from scipy.interpolate import PchipInterpolator
A = pathlib.Path(__file__).resolve().parent; O = A / 'oficina'; LADOS = ['frente', 'frente34', 'esquerda', 'costas34', 'costas', 'costas34d', 'direita', 'direita34']; PX = 1300; J = dict(PX=PX)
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
    AB = abertura(F); gola = []
    # o tamanho dela no desenho aprovado (dono 23/12 17:05: "pq ela não veste a roupa?"): mais larga que o cos, cai fofa por cima dele e acaba na costura
    W, H = 380, 446; ey = .384e-3 * PX; out = []; Y, X = np.mgrid[:H, :W].astype(np.float32); suave = lambda v, a, b: (lambda q: q * q * (3 - 2 * q))(np.clip((v - a) / (b - a), 0, 1)); yv = 204 + (Y - 8) / ey
    for i, p in enumerate(P):
        t = np.radians(ang[i]); m = lambda a, b: np.hypot(245 * a * np.cos(t), 192 * b * np.sin(t)) / np.hypot(245 * np.cos(t), 192 * np.sin(t)); k = suave(yv, 262, 400); ex = (m(.43e-3, .47e-3) * (1 - k) + m(.478e-3, .555e-3) * k) * PX; xv = eixo[i] + (X - W / 2 - .018 * PX * np.sin(t) * (1 - suave(yv, 330, 620))) / ex   # a gola fica no eixo do pescoco, um pouco atras do peito
        o = cv2.remap(cv2.GaussianBlur(p, (0, 0), .6), np.float32(xv), np.float32(yv), 1); u = np.clip((xv - eixo[i]) / (w[i] / 2), -1, 1); d = (1000 + 42 * np.sqrt(1 - u * u) - yv) * ey; a = np.clip(d + .5, 0, 1); l = np.clip(2.6 - np.abs(d - 1.2), 0, 1) * o[..., 3] / 255 * .9; o *= a[..., None]; o[..., :3] = o[..., :3] * (1 - l[..., None]) + np.float32([70, 76, 95]) * (l * a)[..., None]; ab = cv2.remap(cv2.GaussianBlur(AB[i], (0, 0), .8), np.float32(xv), np.float32(yv), 1)[..., None]; out.append(solta((o * (1 - ab)).clip(0, 255))); gola.append(solta((o * ab).clip(0, 255))[:78])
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
    tex[:16] = tex[16:17]; tex[-9:] = tex[-10:-9]; tex = np.hstack([tex, tex[:, :4]]); LINHA = np.array([70, 76, 95.]); S = 3; e = .385 / ((.97 - .085) * H) * PX; W, Hs = 190, int(H * e) + 10; out = []; LW = 260; X = (np.arange(LW * S) + .5) / S - LW / 2; Y = np.clip((np.arange(H * S) + .5) / S - .5, 0, H - 1)
    for k in range(120):
        t = np.radians(3 * k); r = np.interp(Y, y_, np.sqrt(np.maximum(q2[0] + q2[1] * np.cos(2 * t) + q2[2] * np.sin(2 * t), .25)))[:, None]; x0 = np.interp(Y, y_, xc * np.cos(t) - zc * np.sin(t))[:, None]; u = (X[None] - x0) / r; m = np.abs(u) <= 1
        im = cv2.remap(tex, ((np.degrees(np.arcsin(np.clip(u, -1, 1))) + 3 * k) % 360 * 2).astype(np.float32), np.repeat(Y[:, None], LW * S, 1).astype(np.float32), 1); som = np.clip((u - .62) * 6, 0, 1) * .10 + np.clip((-u - .80) * 7, 0, 1) * .06
        d = cv2.distanceTransform(cv2.copyMakeBorder(m.astype(np.uint8), 2, 2, 2, 2, 0), 2, 5)[2:-2, 2:-2] / S; v = (Y / H)[:, None]; g = np.clip((v - .16) / .26, 0, 1); dentro = np.clip(np.cos(t) * 2.2, -1, 1); some = np.where(u < 0, max(dentro, 0), max(-dentro, 0)) * (1 - g); some = np.maximum(some, np.clip(abs(np.sin(t)) * 2 - 1, 0, 1) * np.clip((.17 - v) / .06, 0, 1))   # costurado na blusa: do lado do corpo a linha e a sombra somem perto do ombro
        l = (np.clip(2.5 - d, 0, 1) * .93 * (1 - some))[..., None]; im = im * (1 - (som * (1 - some))[..., None] * np.array([1.05, 1.15, .95])); im = im * (1 - l) + LINHA * l; o = np.dstack([im * m[..., None], m * 255.]).astype(np.float32); o = cv2.resize(o, (LW, H), interpolation=3)
        out.append(solta(cv2.warpAffine(o, np.float32([[e, 0, W / 2 - LW / 2 * e], [0, e, 4]]), (W, Hs), flags=1).clip(0, 255)))
    folha('braco.webp', out, 20, tom_de(out)); y1 = int(.97 * H); J['braco'] = dict(w=W, h=Hs, x=W / 2, y=4 + .085 * H * e, col=20, py=4 + y1 * e, px=float(xc[y1] * e), pz=float(zc[y1] * e), r=62 * e)
def mao():
    W, H, S, E = 128, 206, 3, PX * .138 / 328; z = np.load(A / 'pecas/mao.npz')['esquerda']; p = z[z[..., 3] > 250][:, :3].astype(float); l = p @ [.11, .59, .3]; q = lambda a, b: np.median(p[(l >= np.percentile(l, a)) & (l <= np.percentile(l, b))], 0); PELE, SOM, LINHA = q(45, 80), q(8, 16), q(0, 2.5); out = []
    with tempfile.TemporaryDirectory() as d:
        subprocess.run(['gcc', '-O3', '-march=native', '-ffast-math', '-fopenmp', str(A / 'mao.c'), '-o', d + '/mao', '-lm'], check=True); subprocess.run([d + '/mao', d + '/o', str(W), str(H), str(S), '120', str(E)], check=True); R = np.fromfile(d + '/o', 'f4').reshape(120, H * S, W * S, 5)
    for o in R:
        D, nx, ny, nz, _ = [o[..., i] for i in range(5)]; m = D > -900; k = np.clip((.52 - (nx * -.42 + ny * -.28 + nz * .86)) * 7, 0, 1)[..., None]; im = PELE * (1 - k) + (PELE * .25 + SOM * .75) * k; k = np.clip((nx * -.6 + nz * .8 - .93) * 10, 0, 1)[..., None] * .25; im = im * (1 - k) + np.clip(PELE + [14, 10, 4], 0, 255) * k
        dd = np.where(m, D, -300).astype(np.float32); l = cv2.dilate(((dd - cv2.erode(dd, np.ones((3, 3))) > 8) & m).astype(np.float32), cv2.getStructuringElement(2, (3, 3))) * .95; b = cv2.distanceTransform(cv2.copyMakeBorder(m.astype(np.uint8), 1, 1, 1, 1, 0), 2, 5)[1:-1, 1:-1] / S; l = np.maximum(l, np.clip(1.7 - b, 0, 1) * .95)[..., None]; im = im * (1 - l) + LINHA * l   # onde um dedo passa na frente do outro ha uma linha
        out.append(solta(cv2.resize(np.dstack([im * m[..., None], m * 255.]).astype(np.float32), (W, H), interpolation=3).clip(0, 255)))
    folha('mao.webp', out, 20); J['mao'] = dict(w=W, h=H, x=W / 2, y=38 * E, col=20)
if __name__ == '__main__': J['encaixe'] = json.loads((O / 'montada.json').read_text())['encaixe']; blusa(); braco(); mao(); (O / 'montada.json').write_text(json.dumps(J))   # o encaixe e do encaixador (encaixa.py)
