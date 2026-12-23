"""ELA LEVANTA DA CADEIRA (dono 22/12 21:38: "Ela levantar da cadeira com hitbox"): python3 cadeira.py [quadros para olhar]
Escreve, larga o lapis e levanta (levanta.mp4) -> vira pelo LADO CURTO, de costas (o giro da cena levantar; 22:11: "ela da uma volta esquisita") -> anda ate a janela (levanta.mp4).
A cadeira so anda porque o corpo dela a empurra: quanto mais ela sobe, mais as pernas esticadas a levam para tras."""
import sys, importlib.util, pathlib, cv2, numpy as np, subprocess
QUADROS = sys.argv[1:]; sys.argv = ['monta-cena.py', 'janela']; A = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(A))
_s = importlib.util.spec_from_file_location('monta', A / 'monta-cena.py'); m = importlib.util.module_from_spec(_s); _s.loader.exec_module(m)
from pontas import tela, D, ALTURA
from ar import Ar
import fisica as fis
f32 = np.float32; W, H, Z, liso = m.W, m.H, m.Z, m.liso; P0 = np.array([.70, 0, -.745]); mapa = np.array([[.836, 0, 499.7], [0, .8346, 299.9]])   # o video cai em cima do nosso quarto
def le(n):
    v = cv2.VideoCapture(str(D / 'cenas' / (n + '.mp4'))); F = []
    while True:
        ok, f = v.read()
        if not ok: return F, np.load(A / ('silhueta-%s.npz' % n))['s']
        F.append(f)
def remenda(F, S, ks):   # nos desenhos marcados a mao a placa devolve furos: a silhueta vem dos dois vizinhos, levada pelo movimento
    S = S.copy(); d = cv2.DISOpticalFlow_create(1); g = lambda i: cv2.cvtColor(F[i], cv2.COLOR_BGR2GRAY); gy, gx = np.mgrid[0:F[0].shape[0], 0:F[0].shape[1]].astype(f32)
    for k in ks: r = [cv2.remap(S[j], gx + f[..., 0], gy + f[..., 1], 1) for j in (k - 1, k + 1) for f in (d.calc(g(k), g(j), None),)]; S[k] = (r[0].astype(f32) + r[1]) / 2
    return S
FL, SL = le('levanta'); SL = remenda(FL, SL, (68, 88, 98, 104, 120, 136, 144, 160, 200)); FG, SG = le('levantar'); FJ, SJ = le('janela')
def alfa(s): return cv2.GaussianBlur(liso((cv2.GaussianBlur(s.astype(f32), (0, 0), 1.7) / 255 - .40) / .30), (3, 3), 0)   # a beirada da placa vem em degraus: alisa o contorno antes de cortar
def solta(F, a): return np.dstack([F.astype(f32) * a[..., None], a])
def leva(q, M): return cv2.warpAffine(q, f32(M), (W, H), flags=cv2.INTER_AREA)
# ---- a sala: tudo no lugar menos a cadeira e o lapis, que sao pecas
def peca(T, n, d=None, tudo=True):
    a = Z[n + '.a'].astype(f32)[..., None]; c, s = Z[n + '.cor'].astype(f32), Z[n + '.s'].astype(f32); x, y = int(Z[n + '.x']), int(Z[n + '.y']); h, w = a.shape[:2]
    if d is None: r = np.s_[y:y + h, x:x + w]; T[r] = T[r] * s * (1 - a) + c * a; return a
    I = np.zeros((H + 0, W, 4), f32); Q = np.ones((H, W, 3), f32); I[y:y + h, x:x + w] = np.dstack([c * a, a]); Q[y:y + h, x:x + w] = s; q = cv2.warpAffine(I, f32(d), (W, H), flags=cv2.INTER_LINEAR); Q = cv2.warpAffine(Q, f32(d), (W, H), borderValue=(1, 1, 1)); T *= Q * (1 - q[..., 3:]); T += q[..., :3]; return q[..., 3]
T0 = Z['fundo'].astype(f32).copy()
for n in Z['nomes']:
    if n not in ('sentada', 'copo', 'cadeira', 'lapis'): peca(T0, n)
R = m.R; k = np.zeros((H, W), np.uint8)
for n in ('cadeira', 'lapis'): x, y = int(Z[n + '.x']), int(Z[n + '.y']); h, w = Z[n + '.a'].shape; k[y:y + h, x:x + w] = 1
k = cv2.GaussianBlur(cv2.dilate(k, np.ones((9, 9))).astype(f32), (0, 0), 3)[..., None]; T0 = R * (1 - k) + T0 * k   # so onde elas estavam aparece o que ha atras
c0 = np.array([.80, 0, -.70])
def onde_cadeira(d):   # para tras no chao = para baixo e para a direita na tela, e um tico maior
    a, b = tela(c0), tela(c0 + [0, 0, d]); e = (tela(c0 + [.1, 0, d])[0] - b[0]) / (tela(c0 + [.1, 0, 0])[0] - a[0]); return [[e, 0, b[0] - e * a[0]], [0, e, b[1] - e * a[1]]]
def lapis():   # onde ela o largou, atras do caderno
    x, y = 917 - 0, 756; a, e = np.deg2rad(43), .74; c, s = np.cos(a) * e, np.sin(a) * e; u, v = 922., 736.; return [[c, -s, 974 - c * u + s * v], [s, c, 660 - s * u - c * v]]
_l = Z['lapis.cor'].astype(f32); _p = ((_l[..., 2] > _l[..., 0] * 1.5) & (_l[..., 2] > 70) & (Z['lapis.a'] > .5)).astype(np.uint8); _p = cv2.morphologyEx(cv2.morphologyEx(_p, cv2.MORPH_OPEN, np.ones((3, 3))), cv2.MORPH_CLOSE, np.ones((7, 7))); _q, _r, _t, _ = cv2.connectedComponentsWithStats(_p); _p = cv2.dilate((_r == 1 + _t[1:, 4].argmax()).astype(np.uint8), np.ones((5, 5)))
Z = dict(Z); Z['lapis.a'] = Z['lapis.a'] * cv2.GaussianBlur(_p.astype(f32), (0, 0), .7); Z['lapis.s'] = np.ones_like(Z['lapis.s'])   # so o lapis, sem o risco do caderno que veio junto
_e = np.array([(888, 842), (894, 836.5), (984, 794.5), (992, 792.5), (1006, 793), (1009, 783), (1015.5, 770.5), (1023, 764.5), (1050, 754), (1078, 741), (1100, 729), (1117, 714.8), (1122, 713.5), (1126.5, 717), (1126, 731), (1115, 765), (1106.5, 805), (1100, 848), (1094, 859), (1087.5, 867), (1094, 904), (1083, 904), (1077.5, 877.5), (1050, 886.5), (1008, 904), (978, 904), (940, 884), (927, 874), (914, 873), (903, 869), (899, 880), (896, 904), (882.5, 904), (885, 880), (889.5, 857), (886.5, 850)]) - [int(Z['cadeira.x']), int(Z['cadeira.y'])]
_g = np.zeros((4 * Z['cadeira.a'].shape[0], 4 * Z['cadeira.a'].shape[1]), np.uint8); cv2.fillPoly(_g, [np.round(_e * 4).astype(np.int32)], 255); _g = cv2.resize(cv2.GaussianBlur(_g, (0, 0), 2.4), Z['cadeira.a'].shape[::-1], interpolation=cv2.INTER_AREA).astype(f32) / 255
_k = cv2.inpaint(Z['cadeira.cor'].clip(0, 255).astype(np.uint8), (cv2.erode((Z['cadeira.a'] > .9).astype(np.uint8) * (_g > .98).astype(np.uint8), np.ones((3, 3))) == 0).astype(np.uint8), 3, cv2.INPAINT_TELEA); Z['cadeira.cor'] = _k.astype(f32); Z['cadeira.a'] = _g   # o contorno dela desenhado liso, sem os farrapos da pintura
SALAS = {}
def sala(d, com_lapis):
    ch = (round(d, 4), com_lapis)
    if ch not in SALAS:
        if len(SALAS) > 40: SALAS.clear()
        T = T0.copy()
        if com_lapis: peca(T, 'lapis', lapis())
        SALAS[ch] = (T, None); oc = peca(T, 'cadeira', onde_cadeira(d)); SALAS[ch] = (T, oc)
    return SALAS[ch]
# ---- ela, o video inteiro (levanta.mp4)
def na_mesa(i):
    a = alfa(SL[i])
    if i < 90:   # o lapis na mao e a perna debaixo da mesa: o que mudou em relacao a mesa vazia (a sombra, que so escurece por igual, fica de fora)
        A_, B_ = cv2.GaussianBlur(FL[i], (0, 0), .8).astype(f32), cv2.GaussianBlur(FL[236], (0, 0), .8).astype(f32); dif = np.abs(A_ - B_).max(2); r = (A_ + 8) / (B_ + 8); so = (r.max(2) - r.min(2) < .13) & (r.mean(2) < 1.03)
        if i < 34: b = np.zeros_like(a); b[380:470, 448:525] = ((dif > 24) & ~so)[380:470, 448:525]; b = cv2.morphologyEx(b, cv2.MORPH_CLOSE, np.ones((3, 3))); z = (b > 0).astype(np.uint8); a[380:470, 440:500] *= 1 - so[380:470, 440:500] * (r.mean(2) < .97)[380:470, 440:500]; _, L = cv2.connectedComponents(z | (a > .5).astype(np.uint8)); b *= L == L[560, 590]; a = np.maximum(a, cv2.GaussianBlur(b, (0, 0), .7))
        b = np.zeros_like(a); b[592:720, 410:520] = ((dif > 30) & ~so)[592:720, 410:520]; b = cv2.morphologyEx(cv2.morphologyEx(b, cv2.MORPH_OPEN, np.ones((5, 5))), cv2.MORPH_CLOSE, np.ones((9, 9))); a = np.maximum(a, cv2.GaussianBlur(b, (0, 0), 1.2))
    if i < 137: _, L, st, _ = cv2.connectedComponentsWithStats((a > .3).astype(np.uint8)); a = a * cv2.dilate((L == 1 + st[1:, 4].argmax()).astype(np.uint8), np.ones((3, 3)))   # nada solto: o que nao e ligado ao corpo dela sai
    return solta(FL[i], a.clip(0, 1))
Ml = lambda i: mapa
def navy(F, S): f = F.astype(int); g = ((f[..., 0] > f[..., 2] + 4) & (f.max(2) < 112) & (S > 127)).astype(np.uint8); g = cv2.morphologyEx(cv2.morphologyEx(g, cv2.MORPH_OPEN, np.ones((5, 5))), cv2.MORPH_CLOSE, np.ones((11, 11))); k, L, st, _ = cv2.connectedComponentsWithStats(g); return (L == 1 + st[1:, 4].argmax()).astype(np.uint8)
TOM0 = np.median(FL[88][navy(FL[88], SL[88]) > 0].astype(f32), 0); DOA = {}
def doa(q, k):   # a saia inteira e as duas pernas de um desenho em que nada tapava ela
    if (q, k) in DOA: return DOA[q, k]
    F, S = {'g': (FG, SG), 'j': (FJ, SJ)}[q]; F, S = F[k], S[k]; n = navy(F, S); ys = np.where(n.sum(1) > 30)[0]; y0, y1 = ys.min(), ys.max(); w = np.where(n[y0 + 10])[0]; b = np.where(n[y1 - 14])[0]; h = np.arange(y0, y1 + 1); u = (h - y0) / (y1 - y0)
    esq, dir = w.min() + (b.min() - w.min()) * u ** .95, w.max() + (b.max() - w.max()) * u ** .95; pol = np.zeros_like(n); cv2.fillPoly(pol, [np.vstack([np.c_[esq, h], np.c_[dir, h][::-1]]).astype(np.int32)], 1); pol[y1 - 16:] = 0; pol = pol | (n * (np.mgrid[0:720, 0:1][0] > y1 - 18)); pol = cv2.morphologyEx(pol, cv2.MORPH_OPEN, cv2.getStructuringElement(2, (9, 9)))
    tapa = ((pol > 0) & (cv2.erode(n, np.ones((3, 3))) == 0)).astype(np.uint8); P = cv2.inpaint(F, tapa, 5, cv2.INPAINT_TELEA); saia = solta(P, cv2.GaussianBlur(pol.astype(f32), (0, 0), .9)); tom = np.median(F[n > 0].astype(f32), 0)
    a = alfa(S) * (1 - cv2.dilate(n, np.ones((5, 5)))) * (1 - ((F[..., 2].astype(int) < F[..., 0].astype(int) + 6) & (F.max(2) < 120) & (np.mgrid[0:720, 0:1][0] < y1 + 14))); a[:y1 - 6] = 0; a = cv2.morphologyEx(a.astype(f32), cv2.MORPH_OPEN, np.ones((5, 5))); a[:, :b.min() + 4] = 0; a[:, b.max() - 6:] = 0; pes = np.where((a > .5).any(1))[0].max(); mm = np.where(a[y1 + 40] > .5)[0]; meio = (mm.min() + mm.max()) / 2; per = []
    for lado in (0, 1):
        p = a.copy(); x = np.arange(1280)[None]; p *= (x < meio) if lado == 0 else (x >= meio); _, L2, st2, _ = cv2.connectedComponentsWithStats((p > .3).astype(np.uint8)); p *= cv2.dilate((L2 == 1 + st2[1:, 4].argmax()).astype(np.uint8), np.ones((3, 3))); m_ = p > .5; yy, xx = np.where(m_); f = yy.max(); per.append((solta(F, p), (xx[yy < y1 + 8].mean(), y1 - 6.), (xx[yy > f - 12].mean(), float(f - 4))))
    DOA[q, k] = saia, tom, ((w.min() + w.max()) / 2, float(y0), float(w.max() - w.min())), (b.mean(), float(y1), float(b.max() - b.min())), per; return DOA[q, k]
def perna(p, hip, pe, larg):   # leva uma perna: o quadril aqui, o pe ali
    q, a, b = p; M = cv2.getAffineTransform(f32([a, b, [a[0] + 20, a[1]]]), f32([hip, pe, [hip[0] + 20 * larg, hip[1]]])); return cv2.warpAffine(q, M, (1280, 800), flags=cv2.INTER_LINEAR)
# de qual desenho vem a saia e as pernas em cada trecho, e o ponto do video onde cada pe pisa (esquerdo da tela, direito da tela)
TR = [(81, 99, ('g', 110)), (99, 107, ('g', 101)), (107, 115, ('j', 6)), (115, 124, ('j', 22)), (124, 152, ('j', 24))]
PE_E, PE_D, PE_A = np.array([672., 722]), np.array([712., 697]), np.array([752., 617])   # parada: esquerdo e direito; o primeiro passo
CIN = {}
def _cin(k):   # a cintura: onde a saia comeca, no meio do corpo
    if k not in CIN: n = navy(FL[k], SL[k]); y = np.where(n.sum(1) > 34)[0].min(); x = np.where(n[y + 4:y + 22])[1]; CIN[k] = [(np.percentile(x, 4) + np.percentile(x, 96)) / 2, float(y)]
    return CIN[k]
def cin(i): return np.median(np.array([_cin(k) for k in range(max(i - 2, 80), i + 3)]), 0)
def abaixo(i):   # a saia pintada so entra embaixo da linha em que a cadeira cortou a dela, nunca ao lado da cintura
    n = navy(FL[i], SL[i]); y, x = np.where(n); c = cin(i); r = np.zeros((800, 1280), f32); b = np.array([y[x == u].max() if (x == u).any() else -1 for u in range(1280)]); d = x.max(); y0 = b[max(d - 4, 0)]
    dir = np.array([d + 2 + max(v - y0, 0) * .34 for v in range(800)]); esq = x.min() - 2; v, u = np.mgrid[0:800, 0:1280]; lim = np.where(b >= 0, b - 7, 9999).astype(int); lim[d:] = y0 - 7; r = ((v > lim[None]) & (u >= esq) & (u <= dir[:, None])).astype(f32); return cv2.GaussianBlur(r, (0, 0), 1.2)
def tapado(i):   # tudo o que a cadeira escondia: volta uma camada para por DEBAIXO dela
    d = next(q for a, b, q in TR if a <= i < b); saia, tom, w, b, per = doa(*d); c = cin(i); ey = float(np.interp(i, [81, 100, 117, 128], [150, 147, 143, 126])) / (b[1] - w[1]); ex = float(np.interp(i, [81, 100, 117, 128], [172, 180, 158, 140])) / b[2]; e = ex; O = np.zeros((800, 1280, 4), f32); hem = np.array([c[0] + (b[0] - w[0]) * e, c[1] + (b[1] - w[1]) * ey]); t = float(liso((i - 124) / 4))
    pd = (PE_D + np.array([-22, 0]) * (1 - liso((i - 94) / 8))) * (1 - t) + PE_A * t + [0, -14 * np.sin(np.pi * t)]; pe = PE_E + np.array([-40, -4]) * (1 - liso((i - 99) / 9)) if i < 118 else PE_E * (1 - liso((i - 118) / 6)) + np.array([707., 694]) * liso((i - 118) / 6) if i < ENTRA - 3 else no_video(PASSOS.pe('e', 1.))
    if i > 129: pe = pe + (np.array([740., 652]) - pe) * float(liso((i - 129) / 6))
    if i < 136: O = sobre(perna(per[0], hem + [-19 * e, -18], pe, 1.3), O)
    O = sobre(perna(per[1], hem + [(17 - 27 * float(liso((i - 129) / 9))) * e, -18], pd, 1.3), O)
    if i < 122:
        s = saia.copy(); s[..., :3] *= (TOM0 / tom).clip(0, 1); O = sobre(cv2.warpAffine(s, f32([[e, 0, c[0] - e * w[0]], [0, ey, c[1] - ey * w[1]]]), (1280, 800)) * abaixo(i)[..., None], O)
    return O
def sem_lua(q, i):   # quando se ve o lado direito dela a lua esta escondida: ali fica o cabelo
    if not 101 <= i <= 184: return q
    a = q[..., 3]; ys, xs = np.where(a > .5); t = ys.min(); u = (q[..., :3] / np.maximum(a, .01)[..., None]).clip(0, 255).astype(np.uint8); h = cv2.cvtColor(u, cv2.COLOR_BGR2HSV); g = ((h[..., 0] > 12) & (h[..., 0] < 34) & (h[..., 1] > 78) & (a > .3)).astype(np.uint8); g[t + 105:] = 0; g[:t + 8] = 0
    k, L, st, _ = cv2.connectedComponentsWithStats(cv2.dilate(g, np.ones((7, 7)))); g = np.zeros_like(g)
    for n in range(1, k):
        if st[n, 4] > 60 and not (i < 104 and st[n, 0] > (xs.min() + xs.max()) / 2): g[L == n] = 1   # a que esta no lado esquerdo dela fica
    if not g.any(): return q
    g = cv2.dilate(g, np.ones((5, 5))); y0, y1 = np.where(g.any(1))[0][[0, -1]]; x0, x1 = np.where(g.any(0))[0][[0, -1]]; w = x1 - x0 + 6; v = np.roll(u, w, 1) if i > 108 or x0 > (xs.min() + xs.max()) / 2 else np.roll(u, -w, 1); va = np.roll(a, w if i > 108 or x0 > (xs.min() + xs.max()) / 2 else -w, 1)
    p = cv2.inpaint(u, g, 5, cv2.INPAINT_TELEA).astype(f32); k = (cv2.GaussianBlur((va > .98).astype(f32), (0, 0), 1) > .99)[..., None]; p = np.where(k, p * .35 + v.astype(f32) * .65, p); g = cv2.GaussianBlur(g.astype(f32), (0, 0), 1.6)[..., None].clip(0, 1); u = u * (1 - g) + p * g; return np.dstack([u * a[..., None], a])
def sobre(a, b): return b * (1 - a[..., 3:]) + a
# ---- o giro pelo lado curto: a cabeca, a cintura e o pe levados de onde ela se levantou ate o primeiro passo
SAI, ENTRA, G0, G1, NG = 90, 133, 115., 134., 20
def cabeca(F, S): m = (S > 127).astype(np.uint8); _, L, st, _ = cv2.connectedComponentsWithStats(m); m = L == 1 + st[1:, 4].argmax(); y, x = np.where(m); q = y.min(); return np.array([np.median(x[y < q + 80]), q]), float(np.median([np.ptp(np.where(m[v])[0]) for v in range(q + 22, q + 60)]))
def gcin(k): n = navy(FG[k], SG[k]); y = np.where(n.sum(1) > 34)[0].min(); x = np.where(n[y + 4:y + 18])[1]; return np.array([(np.percentile(x, 4) + np.percentile(x, 96)) / 2, float(y)])
KG = range(112, 137); _al = lambda v: cv2.GaussianBlur(np.array(v, f32), (1, 0), 1, sigmaY=2., borderType=cv2.BORDER_REPLICATE) if 0 else np.stack([cv2.GaussianBlur(np.array(v, f32)[:, c][None], (0, 0), 1.6, borderType=cv2.BORDER_REPLICATE)[0] for c in range(np.array(v).shape[1])], 1)
HG = _al([cabeca(FG[k], SG[k])[0] for k in KG]); WG = _al([gcin(k) for k in KG]); TG = _al([[cabeca(FG[k], SG[k])[1]] for k in KG])[:, 0]
def _baixo(k): y, x = np.where(SG[k] > 127); b = y.max(); return [np.median(x[y > b - 40]), b - 3.]
BG = _al([_baixo(k) for k in KG]); em = lambda V, g: np.array([np.interp(g, list(KG), V[:, c]) for c in range(V.shape[1])])
hs, ws = cabeca(FL[SAI], SL[SAI]); he, we = cabeca(FL[ENTRA], SL[ENTRA]); cs, ce = cin(SAI), cin(ENTRA); vs, ve = (cabeca(FL[SAI], SL[SAI])[0] - cabeca(FL[SAI - 4], SL[SAI - 4])[0]) / 4, (cabeca(FL[ENTRA + 4], SL[ENTRA + 4])[0] - he) / 4; cvs, cve = (cs - cin(SAI - 4)) / 4, (cin(ENTRA + 4) - ce) / 4
def curva(a, va, b, vb, u, n): h = lambda *c: c[0] + u * (c[1] + u * (c[2] + u * c[3])); return a * h(1, 0, -3, 2) + va * n * h(0, 1, -2, 1) + b * h(0, 0, 3, -2) + vb * n * h(0, 0, -1, 1)   # sai e chega com a velocidade que ela ja tinha
PE0, PE1 = np.array([694., 722]), np.array([752., 617]); _hsv = lambda F, S, k: np.median(F[k][(S[k] > 127)].astype(f32), 0); GANHO = (_hsv(FL, SL, SAI) + _hsv(FL, SL, ENTRA)) / 2 / _hsv(FG, SG, 124)
PASSOS = fis.Passos((.70, -.765), (.755, -.765), [('d', .05, .32, (.845, -.755)), ('e', .32, .62, (.866, -.80)), ('d', .63, .97, m.plano(m.chao(*(PE1 * [mapa[0][0], mapa[1][1]] + mapa[:, 2]))))])   # vira dando passos: direito, esquerdo, e o direito ja no caminho da janela
no_video = lambda P: (tela(np.array(P)) - mapa[:, 2]) / [mapa[0][0], mapa[1][1]]
def pernas(q, u, hem, e):   # cada perna vai do quadril ao ponto do chao em que ESTE pe esta
    per = doa('g', 110 if u < .34 else 125)[4]; O = np.zeros_like(q)
    for lado, pe, dx in ((0, 'e', -17), (1, 'd', 17)):
        P = no_video(PASSOS.pe(pe, u)); h = hem + [dx * e, -16]; p = per[lado]; n = np.linalg.norm(np.subtract(p[2], p[1])) * e; v = P - h; c = np.linalg.norm(v); P = h + v * min(1, 1.5 * n / c); O = sobre(perna(p, h, P, e), O)   # a perna nao estica: se o chao esta mais longe que ela, e porque o pe esta fora da tela
    return sobre(q, O)
def gira(u):   # u de 0 (levantou) a 1 (primeiro passo)
    g = G0 + (G1 - G0) * u; k = int(round(g)); q = solta(FG[k], alfa(SG[k])); q[..., :3] *= GANHO.clip(.85, 1.1); h, w, b = em(HG, k), em(WG, k), em(BG, k); H2, W2 = curva(hs, vs, he, ve, u, NG), curva(cs, cvs, ce, cve, u, NG); B2 = np.array([W2[0] + 6, W2[1] + 300.]); e_ = ws * (1 - u) + we * u; e_ = e_ / 97.
    e = ws * (1 - u) + we * u; e = e / np.interp(k, list(KG), TG); y = np.arange(800, dtype=f32); ys, cs_, cd, ex = [np.interp(y, [H2[1], W2[1], B2[1]], v) for v in ([h[1], w[1], b[1]], [h[0], w[0], b[0]], [H2[0], W2[0], B2[0]], [e, e * 1.03, e * 1.0])]
    f = float(liso((u - .42) / .5)); meio_ = float(np.sin(np.pi * np.clip((u - .15) / .75, 0, 1))); tr, pn = W2[1] - H2[1], B2[1] - W2[1]; ex = ex * np.interp(y, [H2[1] + .3 * tr, H2[1] + .8 * tr, W2[1], W2[1] + .28 * pn, W2[1] + .46 * pn, W2[1] + .56 * pn], [1, 1 - .17 * f, 1 - .05 * f, 1 - .20 * f - .08 * meio_, 1 - .27 * f - .10 * meio_, 1.])   # o rodopio vira uma virada: a saia e o cabelo abrem menos e ja chegam caidos
    y0 = y < H2[1]; ys[y0] = h[1] - (H2[1] - y[y0]) / e; y1 = y > B2[1]; ys[y1] = b[1] + (y[y1] - B2[1]); X = np.arange(1280, dtype=f32)[None]; mx = cs_[:, None] + (X - cd[:, None]) / ex[:, None]; r = lambda I: cv2.remap(I, mx.astype(f32), np.repeat(ys[:, None], 1280, 1).astype(f32), cv2.INTER_LINEAR)
    n = navy(FG[k], SG[k]); hy = np.where(n.sum(1) > 30)[0].max(); tira = np.ones((720, 1280), f32); n2 = cv2.dilate(n, np.ones((5, 5))); tira[hy + 1:] = n2[hy + 1:]; x = np.where(n[hy - 22])[0]; tira[hy + 1:hy + 7, :x.min() - 4] = 1; tira[hy + 1:hy + 7, x.max() + 5:] = 1; q = q * cv2.GaussianBlur(tira, (0, 0), .8)[..., None]   # da cena do giro ficam o corpo, as maos e a saia; as pernas sao postas no chao
    hem = np.array([np.interp(hy, [w[1], b[1]], [W2[0], B2[0]]), np.interp(hy, [w[1], b[1]], [W2[1], B2[1]])]); return pernas(r(q), u, hem, e_)
# ---- o roteiro: cada desenho no seu tempo; entre dois desenhos entra o do meio (48 por segundo, para o movimento nao dar degraus)
INI, FIM = 6, 236; _u = lambda k: (k + 1) / (NG + 1); BASE = [('L', i) for i in range(INI, SAI + 1)] + [('M', (('L', SAI), ('G', _u(0)), t)) for t in (.3, .65)] + [('G', _u(k)) for k in range(NG)] + [('M', (('G', _u(NG - 1)), ('L', ENTRA), t)) for t in (.3, .65)] + [('L', i) for i in range(ENTRA, FIM)]; NS = SAI - INI + 1; N = 2 * len(BASE) - 1
def sobe(b):   # quanto o corpo ja subiu (0 sentada, 1 em pe): a cintura diz
    n, i = b
    if n == 'M': return sobe(i[0]) * (1 - i[2]) + sobe(i[1]) * i[2]
    y = cin(i)[1] if n == 'L' and i >= 80 else 542. if n == 'L' else curva(cs, cvs, ce, cve, i, NG)[1]; return float(np.clip((536 - y) / (536 - 420), 0, 1))
def vira(b): n, i = b; return vira(i[0]) * (1 - i[2]) + vira(i[1]) * i[2] if n == 'M' else i if n == 'G' else float(i >= ENTRA)
# LEI 3: sentada, a batata da perna esta na beira do assento (z -0,823); em pe, a perna reta fica 6 cm atras; ao virar, o quadril varre mais 10. A cadeira vai o tanto que ela empurra
BEIRA, FUNDO, CX = -.823, -.69, (.606, .742); _r = np.maximum.accumulate([sobe(b) if k < NS + NG + 4 else 1. for k, b in enumerate(BASE)]); _v = np.array([float(liso(vira(b) / .5)) for b in BASE])
ANDOU = fis.empurra(BEIRA, BEIRA + .115 * _r + .08 * _v); ANDOU = cv2.GaussianBlur(f32(ANDOU)[None], (0, 0), 1., borderType=cv2.BORDER_REPLICATE)[0]
caixa_da = lambda d: {'cadeira': [(CX[0], BEIRA + d), (CX[1], BEIRA + d), (CX[1], FUNDO + d), (CX[0], FUNDO + d)]}
def desenho(p, d):
    return desenha(*BASE[p])
def desenha(n, i):
    if n == 'G': return gira(i)
    if n == 'M': return m.meio(desenha(*i[0]), desenha(*i[1]), i[2])
    q = sem_lua(na_mesa(i), i); q = np.vstack([q, np.zeros((80, 1280, 4), f32)])
    if 81 <= i < 146: q = sobre(q, tapado(i)); q = costura(q, i) if i <= SAI else q
    return q
def costura(q, i):   # a saia sem rasgo: o que ficou aberto entre o pedaco dela e o pintado fecha com a cor do lado
    c = cin(i); r = np.s_[int(c[1]) + 8:int(c[1]) + 175, max(int(c[0]) - 130, 0):int(c[0]) + 150]; a = (q[r][..., 3] > .75).astype(np.uint8); u = (q[r][..., :3] / np.maximum(q[r][..., 3:], .02)).clip(0, 255).astype(np.uint8); n = ((u[..., 0].astype(int) > u[..., 2] + 2) & (u.max(2) < 110) & (a > 0)).astype(np.uint8); f = cv2.morphologyEx(n, cv2.MORPH_CLOSE, cv2.getStructuringElement(2, (27, 27))); f = ((f > 0) & (cv2.erode(n, np.ones((3, 3))) == 0) & ~((a > 0) & (u.max(2) > 125))).astype(np.uint8)
    p = cv2.inpaint(u, f, 4, cv2.INPAINT_TELEA).astype(f32); g = cv2.GaussianBlur(f.astype(f32), (0, 0), .8)[..., None]; o = q.copy(); o[r] = q[r] * (1 - g) + np.dstack([p, np.ones(p.shape[:2], f32)]) * g; return o
def corpo(k):
    p, m2 = divmod(k, 2); d = ANDOU[p]; L_ = lambda p: np.dstack([leva(desenho(p, d), mapa)])
    if not m2: q = L_(p)
    else: q = m.meio(L_(p), L_(p + 1), .5)
    return q
def _pisa():   # o ponto do chao em que ela se apoia, para a luz e a sombra
    r = []
    for i in range(240):
        if i < 126: r.append([692., 708]); continue
        y, x = np.where(SL[i] > 127); r.append([x[y > y.max() - 14].mean(), y.max() - 3.])
    return np.stack([cv2.GaussianBlur(np.array(r, f32)[:, k][None], (0, 0), 4, borderType=cv2.BORDER_REPLICATE)[0] for k in (0, 1)], 1) * [mapa[0][0], mapa[1][1]] + mapa[:, 2]
PISA = _pisa()
LUZ = m.LUZ; AR = Ar(R)
def pisa(b):   # o pe que esta no chao
    n, i = b
    if n == 'M': return pisa(i[0]) * (1 - i[2]) + pisa(i[1]) * i[2]
    v = no_video(PASSOS.apoio(i)) if n == 'G' else PE1 + [0, 3] if ENTRA <= i < 139 else None; return PISA[i] if v is None else np.array(v) * [mapa[0][0], mapa[1][1]] + mapa[:, 2]
def quadro(k):
    p = k / 2; p0, p1 = int(p), min(int(p + .5), len(BASE) - 1); d = float(ANDOU[p0] + ANDOU[p1]) / 2; T0_, oc = sala(d, p0 >= 34); q = corpo(k); px = (pisa(BASE[p0]) + pisa(BASE[p1])) / 2; c = m.plano(m.chao(*px)); cy = px[1]; T = T0_.copy(); a = q[..., 3]
    if p < 90: so = cv2.GaussianBlur(np.roll(np.roll(a, 7, 0), -5, 1), (0, 0), 5) * .30 * float(1 - liso((p - 74) / 14)); so[720:] = 0; T *= (1 - so)[..., None]   # a sombra das maos e dos bracos na mesa
    u = float(liso((p - NS - 6) / 6))
    if u > 0:
        ys, xs = np.where(a > .5); b = ys.max(); L = xs[ys > b - 26]; so = np.zeros((H, W), f32); cv2.ellipse(so, (int(L.mean()), int(max(b, cy) - 5)), (int(max(26, np.ptp(L) * .62)), 13), 8, 0, 360, u, -1); T *= (1 - cv2.GaussianBlur(so, (0, 0), 5) * .6)[..., None]; T[:] = T * (1 - oc[..., None]) + T0_ * oc[..., None]
    # sentada ela esta NA cadeira (a placa ja a cortou no encosto); assim que levanta, a cadeira fica entre ela e nos
    na = float(p > SAI - INI - 9); LUZ.R, LUZ.oc = T, oc * na; o = LUZ.poe(q, c, cy); return AR.poe(o, k / 48, a).clip(0, 255).astype(np.uint8)
if __name__ == '__main__':
    pes = [(PASSOS.pe('e', v), PASSOS.pe('d', v)) for v in np.linspace(0, 1, 60)]; k0 = NS + 2; fis.prova('giro', pes, lambda k: caixa_da(float(np.interp(k / 59 * (NG - 1) + k0, range(len(ANDOU)), ANDOU))))
    print('quadros', N, 'segundos', round(N / 48, 1))
    if QUADROS: cv2.imwrite('/tmp/s3/cenas/m-cadeira.jpg', np.vstack([np.hstack([cv2.resize(quadro(int(j))[380:902, 700:1400], None, fx=.8, fy=.8, interpolation=cv2.INTER_AREA) for j in l.split(',')]) for l in QUADROS])); sys.exit()
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', '%dx%d' % (W, H), '-r', '48', '-i', '-', '-c:v', 'libx264', '-crf', '15', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', str(A / 'cadeira-no-quarto.mp4')], stdin=subprocess.PIPE)
    for k in range(N): p.stdin.write(quadro(k).tobytes())
    p.stdin.close(); p.wait()
