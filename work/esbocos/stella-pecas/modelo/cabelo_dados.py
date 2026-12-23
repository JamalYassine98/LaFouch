"""O CABELO E A CABECA DELA, NA VOLTA INTEIRA (dono 23/12: 13:46 "solicitar videos da volta completa"; 14:04 "se a montagem esta correta ele nao precisaria de correcao"; 14:08 HITBOX no encaixe, "e CABELO nao pano"; 14:13 "so o cabelo pede o cabelo").
   O cabelo e uma peruca inteira e oca (volta-cabelo-detalhe.mp4, aprovado 14:59); a cabeca (volta-cabeca.mp4) veste por dentro. Os dois giram no mesmo passo: 48 lados, para oficina/fios.js.
   ATRAS da cabeca vai o avesso inteiro; na FRENTE dela, o resto da mesma pintura (a mascara diz so isso: o que passa na frente). As costuras dizem onde uma mecha acaba e a outra comeca: pelo traco pintado mais perto.
   Regua: 2480 pontos = 1 m, x=0 no eixo, y=0 no alto do cabelo.      python3 cabelo_dados.py [previa.jpg]"""
import sys, json, pathlib, cv2, numpy as np
A = pathlib.Path(__file__).resolve().parent; F_, O = A.parent / 'desenhos/partes/flow', A / 'oficina'; N, CW, CH, T0, ALTO, EIXO = 48, 704, 900, 12, 202, 360; E = lambda n: np.ones((n, n), np.uint8); D = lambda q: cv2.distanceTransform((~q).astype(np.uint8), cv2.DIST_L2, 5)
def quadros(f):
    v, o = cv2.VideoCapture(str(F_ / f)), []
    while 1:
        ok, q = v.read()
        if not ok: return o
        o.append(q)
# em que angulo esta cada quadro: medido pelas orelhas e pelo nariz da cabeca (as orelhas dos dois videos caem no mesmo lugar)
QA = [0, 7, 11, 15, 19, 23, 27, 30, 34, 38, 42, 46, 49, 53, 57, 61, 65, 69, 72, 76, 80, 84, 88, 92, 95, 99, 103, 107, 111, 115, 119]; AN = [0, 3, 8, 16, 26, 34, 42, 49, 57, 67, 77, 85, 93, 102, 113, 127, 144, 165, 175, 185, 201, 223, 240, 254, 264, 282, 298, 314, 331, 346, 359]
ang = cv2.GaussianBlur(np.interp(range(120), QA, AN)[None].astype(np.float32), (0, 0), 1.5)[0]; ANG = [k * 360 / N for k in range(N)]; perto_ = lambda t: [0] + [int(np.abs(t - g).argmin()) for g in ANG[1:]]
# o cabelo tem o seu proprio passo (192 quadros): ate as costas, pela lua; dali em diante, pelo quanto a pintura andou (conferido com o espelho do primeiro lado)
QL = [0, 18, 24, 30, 36, 42, 48, 54, 60, 66, 72, 78, 84, 90, 96, 102, 108, 118, 124, 132, 138, 144, 150, 156, 162, 168, 172, 176, 180, 184, 188, 191]; AL = [0, 1, 8, 22, 35, 48, 60, 73, 86, 99, 112, 125, 138, 149, 157, 165, 172, 181, 187, 199, 209, 219, 230, 243, 258, 277, 291, 307, 322, 338, 352, 360]
AW = cv2.GaussianBlur(np.interp(range(192), QL, AL)[None].astype(np.float32), (0, 0), 1.5)[0]; QUAL, QW = perto_(ang), perto_(AW)
def verde(q):   # beirada = traco x fundo: acha quanto e traco e devolve a cor dele limpa
    q = q.astype(np.float32); bg = q[20, 20]; d = q[..., 1] - np.maximum(q[..., 0], q[..., 2]); a = np.where(d > 150, 0, 1 - np.clip((d - 8) / 205, 0, 1)); c = ((q - (1 - a[..., None]) * bg) / np.maximum(a[..., None], .08)).clip(0, 255); c[..., 1] = np.minimum(c[..., 1], np.where(a < .97, (c[..., 0] + c[..., 2]) / 2 + 4, np.maximum(c[..., 0], c[..., 2])))
    s = a > .8; n = cv2.blur(s.astype(np.float32), (5, 5)); f = cv2.blur(c * s[..., None], (5, 5)) / np.maximum(n, .04)[..., None]; c = np.where((~s & (n > .04))[..., None], np.minimum(c, f + 20), c); return c, np.clip((a - .12) / .8, 0, 1)
# FRENTE E TRAS PELA POSICAO (dono 14:28), nao pela cor: a mecha do lado do rosto esta presa num ponto da cabeca (52 graus para o lado, a 165 do eixo); girou, calcula-se onde ela cai. Antes dela e a abertura; depois da orelha, o pescoco.
#   beirada: (angulo na cabeca, distancia do eixo, para que lado fica a abertura). A pintura so ajeita poucos pontos, ate o traco mais perto, e o ajuste anda liso de um quadro para o outro.
HB = np.arange(264, 460, 6); ROSTO = lambda h: 52 + 0 * h; ATRAS = lambda h: np.interp(h, [370, 400, 460], [78, 77, 74]);
def onde(fi, t, R=165): return EIXO + R * np.sin(np.radians(fi - t))
def costura(V, x0, lado, larg):   # o traco escuro mais perto da posicao calculada, de cima ate embaixo, sem dar pulo
    g = np.arange(-larg, larg + 1, 2); C = np.stack([V[ALTO + h - 2:ALTO + h + 3][:, np.clip(x0[q] + g, 1, 718).astype(int)].mean(0) for q, h in enumerate(HB)]) / 70 + (g / larg) ** 2 * .7; T, B, u = C.copy(), np.zeros(C.shape, int), np.arange(len(g))
    for q in range(1, len(HB)): p = T[q - 1][None] + .02 * (u[:, None] - u[None]) ** 2; B[q] = p.argmin(1); T[q] += p.min(1)
    k = [int(T[-1].argmin())]; [k.append(int(B[q][k[-1]])) for q in range(len(HB) - 1, 0, -1)]; return g[np.array(k[::-1])] + 3. * lado
def beiradas(cs):   # os tres contornos em cada quadro, com o ajuste alisado no tempo
    r = {}
    for nome, fi, larg in (('rosto', ROSTO, 14), ('atras', ATRAS, 10)):
        for s in (1, -1):
            P = np.stack([onde(s * fi(HB), AW[i]) for i in range(len(cs))]); A_ = np.stack([costura(cs[i], P[i], -s if nome != 'atras' else s, larg) for i in range(len(cs))]); A_ = np.median(np.stack([np.roll(A_, d, 0) for d in range(-3, 4)]), 0); A_ = cv2.GaussianBlur(np.vstack([A_[-9:], A_, A_[:9]]).astype(np.float32), (0, 0), sigmaX=.9, sigmaY=2.2)[9:-9]; r[nome, s] = P + A_
    return r
def avesso(c, a, i, B):
    H, W = a.shape; t = AW[i]; h = np.arange(H) - ALTO; X = np.arange(W)[None]; L = lambda n, s: np.interp(h, HB, B[n, s][i])[:, None]; passa = lambda d: np.clip(d / 1.6 + .5, 0, 1); frente = lambda fi: np.cos(np.radians(fi - t)) > .2; ab = np.ones((H, W), np.float32) * (abs(180 - t) < 180 - 1)
    if frente(52) or frente(-52):
        e = passa(L('rosto', 1) - X) if frente(52) else (X < -1); d = passa(X - L('rosto', -1)) if frente(-52) else (X > W); ab = np.float32((e if frente(52) else 1.) * (d if frente(-52) else 1.) * np.ones((H, W)))
    else: ab = np.zeros((H, W), np.float32)
    b, g, r = c[..., 0], c[..., 1], c[..., 2]; V = c.max(2); roxo = (a > .9) & (b - g > 1) & (r - g > 3) & (r - g < 48) & (V >= 95) & (V < 202); roxo = cv2.morphologyEx(roxo.astype(np.uint8), cv2.MORPH_OPEN, E(5)) > 0; claro = cv2.morphologyEx(((a > .9) & ~roxo & (V >= 100)).astype(np.uint8), cv2.MORPH_OPEN, E(5)) > 0; cor = ~claro & (D(roxo) < D(claro)) & (D(roxo) < 14); limpa = lambda q, n_: np.isin((z := cv2.connectedComponentsWithStats(q.astype(np.uint8)))[1], [j for j in range(1, z[0]) if z[2][j, 4] > n_]); cor = limpa(cor, 500); cor = ~limpa(~cor, 500); cor = np.clip((cv2.GaussianBlur(cor.astype(np.float32), (0, 0), 1.8) - .5) * 4 + .5, 0, 1)
    hh = h[:, None]; pos = np.clip((hh - 276) / 10., 0, 1); m = np.where(hh > 95, ab * (pos + (1 - pos) * cor), 0)   # so entre os fios da franja quem diz e a pintura: ali nao ha beirada lisa
    for s in (1, -1):
        p = np.abs((s * 80 - t + 180) % 360 - 180); jan = np.clip((hh - 300) / 8., 0, 1) * np.clip((66 - p) / 6., 0, 1) * np.clip((36 - (t if s > 0 else 360 - t) + 80) / 5., 0, 1)   # embaixo da orelha, enquanto o pescoco esta deste lado, o avesso passa por tras dele
        m = np.maximum(m, jan * cor * (passa(X - L('atras', s) + 14) * passa(onde(122, t) + 14 - X) if s > 0 else passa(L('atras', s) + 14 - X) * passa(X - onde(-122, t) + 14)))
        if frente(s * 52) and min(t, 360 - t) < 60: q = np.clip((hh - 372) / 8., 0, 1) * (np.abs(X - L('rosto', s)) < 46); m = m * (1 - q) + cor * q   # abaixo do queixo a mecha abre em curva
    if min(t, 360 - t) < 58:
        for s in (1, -1): m = np.maximum(m, cor * (hh > 260) * (hh < 470) * (np.abs(X - L('rosto', s)) < 26))   # o vao fino entre a pontinha da franja e a mecha
    return m
def frente(q, c, a, i, B):   # a parte da peruca que passa na frente da cabeca e do avesso: ate o queixo pela posicao; dali para baixo pelo traco que contorna cada mecha
    m = 1 - avesso(c, a, i, B); t = AW[i]; lon = min(t, 360 - t)
    if lon > 118: return m
    H, W = a.shape; h = np.arange(H)[:, None] - ALTO; b, g, r = c[..., 0], c[..., 1], c[..., 2]; V = c.max(2); so = a > .9; limpa = lambda q_, n_: np.isin((z := cv2.connectedComponentsWithStats(q_.astype(np.uint8)))[1], [j for j in range(1, z[0]) if z[2][j, 4] > n_])
    roxo = so & (b - g > 1) & (r - g > 3) & (r - g < 48) & (V >= 95) & (V < 202) & (h > 240); rosa = so & (h > 430) & (V < 222) & (V > 120) & (r - g > 40) & (b - g > 6); de = limpa(cv2.morphologyEx((roxo | rosa).astype(np.uint8), cv2.MORPH_OPEN, E(7)), 900); fo = limpa(cv2.morphologyEx((so & (V >= 226)).astype(np.uint8), cv2.MORPH_OPEN, E(3)), 60) & ~de
    k = np.zeros((H, W), np.int32); k[a < .1] = 3; k[de] = 1; k[fo] = 2; k = cv2.watershed(c.astype(np.uint8).copy(), k); n, l, st, _ = cv2.connectedComponentsWithStats((k == 2).astype(np.uint8)); f = np.isin(l, [j for j in range(1, n) if st[j, 4] > 1500 and st[j, 1] < ALTO + 330])
    if lon > 26:   # a mecha do OUTRO lado do rosto ja passou para tras: inteira, nao so ate o queixo
        s = 1 if t < 180 else -1; e = np.interp(455, HB, B['rosto', s][i]); n, l, st, ce = cv2.connectedComponentsWithStats(f.astype(np.uint8)); fx = slice(ALTO + 436, ALTO + 500); f = np.isin(l, [j for j in range(1, n) if (lambda z: len(z) == 0 or (np.median(z) - e) * s > -50)(np.where(l[fx] == j)[1])])
    X = np.arange(W)[None]; y0 = slice(ALTO + 440, ALTO + 476)
    for s, perto in ((1, t < 118 or t > 330), (-1, t > 242 or t < 30)):   # o cabelo de fora, de cada lado que se ve: da beirada de dentro dele para fora, ate as pontas
        if not perto: continue
        x = []
        for y in range(y0.start, y0.stop, 4):
            u = np.where(a[y] > .5)[0]; e = u.max() if s > 0 else u.min(); w = f[y][::-s] if s > 0 else f[y]; w = f[y, :e + 1][::-1] if s > 0 else f[y, e:]; p = np.argmax(w); z = np.where(~w[p:])[0]; x.append(e - s * (p + (z[0] if len(z) else 0)))
        x = np.median(x); f |= (h > 455) & (a > .1) & ((X >= x) if s > 0 else (X <= x))
    f = limpa(f & (h > 430), 900); f = cv2.GaussianBlur(cv2.morphologyEx(f.astype(np.uint8), cv2.MORPH_CLOSE, E(5)).astype(np.float32), (0, 0), 1.1); p = np.clip((h - 446) / 10., 0, 1); return m * (1 - p) + np.clip((f - .5) * 2.5 + .5, 0, 1) * p
def fundo(p, f, k):   # o avesso inteiro daquele lado: o que as mechas tapam e completado com a cor do avesso em volta, para nunca abrir buraco quando elas balancam
    lon = min(ANG[k], 360 - ANG[k])
    if lon > 112: return np.zeros_like(p)
    q = p.astype(np.float32); d = (q[..., 3] > 235) & (f < .04) & (np.arange(CH)[:, None] > T0 + 230); d = cv2.erode(d.astype(np.uint8), E(5)).astype(np.float32); o = q[..., :3] * d[..., None]; A_ = np.zeros((CH, CW, 3), np.float32); w = np.zeros((CH, CW), np.float32)
    for g in (5, 12, 28, 70): b = cv2.GaussianBlur(o, (0, 0), g); n = cv2.GaussianBlur(d, (0, 0), g); u = (1 - w) * np.clip(n * 6, 0, 1); A_ += b / np.maximum(n, 1e-4)[..., None] * u[..., None]; w += u
    A_ += (1 - w)[..., None] * (o.sum((0, 1)) / max(d.sum(), 1)); liv = cv2.GaussianBlur(((f < .04) & (q[..., 3] > 20)).astype(np.float32), (0, 0), 1.2); cor_ = np.where(q[..., 3:] > 20, q[..., :3] * 255 / np.maximum(q[..., 3:], 1), A_); cor_ = cor_ * liv[..., None] + A_ * (1 - liv[..., None])
    casco = cv2.erode(cv2.morphologyEx((q[..., 3] > 128).astype(np.uint8), cv2.MORPH_CLOSE, E(5)), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (23, 23))).astype(np.float32)
    casco = cv2.GaussianBlur(casco, (0, 0), 2) * np.clip((np.arange(CH)[:, None] - T0 - 70) / 60., 0, 1); al = np.maximum(casco, liv * q[..., 3] / 255); return np.dstack([cor_ * al[..., None], 255 * al]).clip(0, 255).astype(np.uint8)
S_ = .965; VESTE = np.float32([[S_, 0, 360 * (1 - S_)], [0, S_, 210 - 214 * S_]])   # a cabeca no tamanho em que a orelha dela cai na orelha da peruca
Y0, X0 = ALTO - T0, EIXO - CW // 2; corta = lambda p: p[Y0:Y0 + CH, X0:X0 + CW]; comp = lambda b, p: b * (1 - p[..., 3:] / 255) + p[..., :3]; junta = lambda c, a: np.dstack([c * a[..., None], 255 * a]).astype(np.float32)
hq, wq = quadros('volta-cabeca.mp4'), quadros('volta-cabelo-detalhe.mp4'); CA, CB, MA, TI, FU = [], [], [], [], []; u8 = lambda p: p.clip(0, 255).astype(np.uint8); BE = beiradas([np.where(q[..., 1].astype(int) - np.maximum(q[..., 0], q[..., 2]) > 100, 200, q.max(2)).astype(np.uint8) for q in wq])
for k in range(N):
    i = QUAL[k]; c, a = verde(hq[i]); CA.append(u8(corta(cv2.warpAffine(junta(c, a), VESTE, (720, 1280))))); w = QW[k]; c, a = verde(wq[w]); CB.append(u8(corta(junta(c, a)))); MA.append(corta(frente(wq[w], c, a, w, BE)).astype(np.float32)); FU.append(fundo(CB[-1], MA[-1], k)); TI.append(u8(corta(np.where(a > .5, c.max(2), 60))))
if len(sys.argv) > 1:
    o = [cv2.resize(comp(comp(comp(np.full((CH, CW, 3), 205, np.float32), FU[k]), CA[k]), CB[k] * MA[k][..., None]).clip(0, 255).astype(np.uint8), None, fx=.42, fy=.42, interpolation=cv2.INTER_AREA) for k in range(0, N, 2)]; cv2.imwrite(sys.argv[1], np.vstack([np.hstack(o[j:j + 8]) for j in range(0, 24, 8)]))
def folha(ps, col, esc): r = [cv2.resize(p.astype(np.float32), None, fx=esc, fy=esc, interpolation=cv2.INTER_AREA) for p in ps]; return np.vstack([np.hstack(r[j:j + col]) for j in range(0, len(r), col)])
def grava(n, ps, col, esc): r = folha(ps, col, esc); cv2.imwrite(str(O / n), np.dstack([np.where(r[..., 3:] > 1, r[..., :3] * 255 / np.maximum(r[..., 3:], 1), 0), r[..., 3]]).clip(0, 255).astype(np.uint8), [cv2.IMWRITE_WEBP_QUALITY, 86])
HW, HH = 420, 620
for j in range(3): grava(f'cabelo-{j}.webp', CB[16 * j:16 * j + 16], 4, .8)
grava('fundo.webp', FU, 8, .5); grava('cabecas.webp', [p[:HH, (CW - HW) // 2:(CW + HW) // 2] for p in CA], 8, .9); cv2.imwrite(str(O / 'avesso.webp'), (folha(MA, 8, .5) * 255).clip(0, 255).astype(np.uint8), [cv2.IMWRITE_WEBP_QUALITY, 90])
hs = list(range(150, 831, 20)); lar = lambda p, h: (lambda x: (x.min() - CW / 2, x.max() - CW / 2) if len(x) else (0, 0))(np.where(p[T0 + h - 8:T0 + h + 8, :, 3].max(0) > 128)[0]); S = lambda v: [round(float(x), 1) for x in cv2.GaussianBlur(np.maximum.accumulate(np.float32(v))[None], (0, 0), 1.6)[0]]
la = S([(lar(CB[24], h)[1] - lar(CB[24], h)[0]) / 2 for h in hs]); tr = S([lar(CB[12], h)[1] for h in hs])
# as mechas: 17 em volta da nuca e uma de cada lado do rosto; e, em cada lado, a costura entre duas vizinhas que se veem
RAIZ, PONTA, NF, K, LIN = 170, 830, 17, 12, 24; H_ = [RAIZ + (PONTA - RAIZ) * q / (K - 1) for q in range(K)]; F = []
for i in range(NF): f = np.radians((2 * i / (NF - 1) - 1) * 104); F.append([[-np.sin(f) * np.interp(h, hs, la) * .93, h, -np.cos(f) * np.interp(h, hs, tr) * (.95 if np.cos(f) > 0 else .6)] for h in H_])
for l in (1, -1): F.append([[l * np.interp(h, [170, 200, 300, 400, 500, 700], [150, 150, 140, 125, 108, 118]), h, np.interp(h, [170, 300, 400, 500, 700], [92, 88, 84, 92, 104])] for h in [RAIZ + 530 * q / (K - 1) for q in range(K)]])
F = np.float32(F); yl = np.linspace(-T0, CH - T0, LIN); COST = []
for k in range(N):
    t = np.radians(ANG[k]); X = F[..., 0] * np.cos(t) - F[..., 2] * np.sin(t); Z = F[..., 0] * np.sin(t) + F[..., 2] * np.cos(t); perto = [m for m in range(NF + 2) if Z[m, 4:9].mean() > (-60 if m < NF else -118)]; perto.sort(key=lambda m: X[m, 4:9].mean()); ts = cv2.GaussianBlur(TI[k].astype(np.float32), (0, 0), 1.2); cs = []
    for a_, b_ in zip(perto, perto[1:]):
        xa, xb = [np.interp(yl, F[m, :, 1], X[m]) for m in (a_, b_)]; me = (xa + xb) / 2; r = np.clip((xb - xa) * .38, 3, 20); g = np.linspace(-1, 1, 21); C = np.zeros((LIN, 21))
        for j in range(LIN): y = int(np.clip(yl[j] + T0, 6, CH - 7)); x = np.clip(me[j] + g * r[j] + CW / 2, 0, CW - 1).astype(int); C[j] = ts[y - 6:y + 7, x].mean(0) / 60 + g ** 2 * .5
        T = C.copy(); B = np.zeros((LIN, 21), int); u = np.arange(21)
        for j in range(1, LIN): p = T[j - 1][None] + .06 * (u[:, None] - u[None]) ** 2; B[j] = p.argmin(1); T[j] += p.min(1)
        q = [int(T[-1].argmin())]; [q.append(int(B[j][q[-1]])) for j in range(LIN - 1, 0, -1)]; cs.append([int(round(me[j] + g[q[LIN - 1 - j]] * r[j])) for j in range(LIN)])
    COST.append(dict(m=perto, c=cs))
json.dump(dict(N=N, ang=ANG, CW=CW, CH=CH, T0=T0, HW=HW, HH=HH, LIN=LIN, fios=[[[round(float(v), 1) for v in p] for p in f] for f in F], nuca=NF, costura=COST), open(O / 'cabelo.json', 'w'), separators=(',', ':')); print('lado', la[::5], 'tras', tr[::5]); print([len(c['m']) for c in COST][::4], {p.name: p.stat().st_size for p in O.glob('cab*')}, (O / 'avesso.webp').stat().st_size)
