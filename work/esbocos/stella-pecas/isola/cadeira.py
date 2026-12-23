"""ELA LEVANTA DA CADEIRA (dono 22/12 21:38: "Ela levantar da cadeira com hitbox"): python3 cadeira.py [quadros para olhar]
levanta.mp4 (escreve, larga o lapis, apoia as maos, levanta) ate o desenho 94; dali o Flow atravessava a cadeira e trocava a lua de lado: entram os giros da
cena levantar e os passos da cena da janela. A cadeira e uma peca solida: so anda para tras (+z) e ela so passa no vao que a cadeira abriu."""
import sys, importlib.util, pathlib, cv2, numpy as np, subprocess
QUADROS = sys.argv[1:]; sys.argv = ['monta-cena.py', 'cadeira']; A = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(A))
_s = importlib.util.spec_from_file_location('monta', A / 'monta-cena.py'); m = importlib.util.module_from_spec(_s); _s.loader.exec_module(m)
from pontas import tela, D, ALTURA
from ar import Ar
f32 = np.float32; W, H, Z, liso = m.W, m.H, m.Z, m.liso; P0 = np.array([.70, 0, -.745]); ANDA = .13; mapa = np.array([[.836, 0, 499.7], [0, .8346, 299.9]])   # o video cai em cima do nosso quarto
def le(n):
    v = cv2.VideoCapture(str(D / 'cenas' / (n + '.mp4'))); F = []
    while True:
        ok, f = v.read()
        if not ok: return F, np.load(A / ('silhueta-%s.npz' % n))['s']
        F.append(f)
FL, SL = le('levanta'); FG, SG = le('levantar')
def alfa(s): return cv2.GaussianBlur(liso((s.astype(f32) / 255 - .4) / .4), (3, 3), 0)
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
_c = (Z['cadeira.a'] > .5).astype(np.uint8); _c = cv2.morphologyEx(cv2.morphologyEx(_c, cv2.MORPH_CLOSE, cv2.getStructuringElement(2, (9, 9))), cv2.MORPH_OPEN, cv2.getStructuringElement(2, (15, 15))) | (_c * (np.mgrid[0:_c.shape[0], 0:1][0] > 130)); Z['cadeira.a'] = np.minimum(Z['cadeira.a'].astype(f32), cv2.GaussianBlur(_c.astype(f32), (0, 0), .9) * 1.15).clip(0, 1); _v, _u2 = np.mgrid[0:_c.shape[0], 0:_c.shape[1]]; _u2 = _u2 + int(Z['cadeira.x']); _v = _v + int(Z['cadeira.y']); Z['cadeira.a'] = Z['cadeira.a'] * (1 - ((_v < 763.5 - (_u2 - 1022) * .515) & (_u2 > 1022)))   # a beirada do assento sem os farrapos da pintura
SALAS = {}
def sala(d, com_lapis):
    ch = (round(d, 4), com_lapis)
    if ch not in SALAS:
        if len(SALAS) > 40: SALAS.clear()
        T = T0.copy()
        if com_lapis: peca(T, 'lapis', lapis())
        SALAS[ch] = (T, None); oc = peca(T, 'cadeira', onde_cadeira(d)); SALAS[ch] = (T, oc)
    return SALAS[ch]
# ---- ela sentada e levantando (levanta.mp4)
def na_mesa(i):
    a = alfa(SL[i])
    if i < 40:   # o lapis na mao e a perna debaixo da mesa: o que mudou em relacao a mesa vazia
        dif = cv2.GaussianBlur(np.abs(FL[i].astype(f32) - FL[236].astype(f32)).max(2), (0, 0), 1.); b = np.zeros_like(a); b[385:470, 452:525] = liso((dif[385:470, 452:525] - 26) / 22)
        z = (b > .4).astype(np.uint8) | (a > .5).astype(np.uint8); _, L = cv2.connectedComponents(z); b *= cv2.dilate((L == L[560, 590]).astype(np.uint8), np.ones((3, 3))); a = np.maximum(a, b)
    if i < 84:
        dif = cv2.GaussianBlur(np.abs(FL[i].astype(f32) - FL[236].astype(f32)).max(2), (0, 0), 1.); h = FL[i].astype(f32); pele = (h[..., 2] > h[..., 0] * 1.18) & (dif > 22); b = np.zeros_like(a); b[590:720, 418:520] = pele[590:720, 418:520]; b = cv2.morphologyEx(b, cv2.MORPH_OPEN, np.ones((5, 5))); b = cv2.GaussianBlur(cv2.dilate(b, np.ones((5, 5))), (0, 0), 1.); a = np.maximum(a, b)
    return solta(FL[i], a.clip(0, 1))
def cintura(F, S):   # a linha de cima da saia: meio e largura
    g = (S > 127) & (F[..., 0].astype(int) > F[..., 2].astype(int) + 8) & (F.max(2) < 95); g = cv2.morphologyEx(g.astype(np.uint8), cv2.MORPH_OPEN, np.ones((9, 9))); ys = np.where(g.sum(1) > 40)[0]; y = ys.min() + 10; x = np.where(g[y])[0]; return np.array([x.min(), x.max(), y - 10.])
DE, ATE = 80, 95; topo = lambda S: np.where((S > 127).sum(1) > 12)[0][0]
MAIOR = .15; FIM = np.array(m.C['onde'][-1]); maior = lambda c: 1 + MAIOR * float(np.linalg.norm(np.array(c) - FIM) / np.linalg.norm(P0[[0, 2]] - FIM))   # na mesa ela foi pintada maior que a medida da camera: a diferenca some no caminho, junto com a distancia
sg = (1 + MAIOR) * .925 * m.alt(P0[[0, 2]]) / m.alt(m.plano(m.chao(*(np.array([893, 612]) * .925 + [420, 236])))); pe = tela(P0)
G = [[sg, 0, pe[0] - sg * 893], [0, sg, pe[1] - sg * 612]]   # a cena levantar pousada ao lado da cadeira
cg = cintura(FG[112], SG[112]); cl = cintura(FL[94], SL[94]); alvo = np.array([(cg[0] + cg[1]) / 2 * sg + G[0][2], cg[2] * sg + G[1][2]]); tg = topo(SG[112]) * sg + G[1][2]; e94 = (alvo[1] - tg) / ((cl[2] - topo(SL[94])) * .8346); print('cintura', cg, cl, 'alvo', alvo.round(), 'tamanho em pe', round(e94, 3))
def Ml(i):   # o Flow aumentou ela ao ficar em pe: o tamanho volta ao da camera enquanto ela sobe
    t = float(liso((i - DE) / (ATE - 1 - DE))); e = 1 + (e94 - 1) * t; M = mapa.copy(); c = np.array([(cl[0] + cl[1]) / 2 * .836 + 499.7, cl[2] * .8346 + 299.9]); M[:, :2] *= e; M[:, 2] = (mapa[:, 2] - c) * e + c + (alvo - c) * t; return M
_f = FG[112].astype(int); _n = ((_f[..., 0] > _f[..., 2] + 4) & (_f.max(2) < 105) & (SG[112] > 127)).astype(np.uint8); _n[:int(cg[2])] = 0; _n = cv2.morphologyEx(cv2.morphologyEx(_n, cv2.MORPH_OPEN, np.ones((5, 5))), cv2.MORPH_CLOSE, np.ones((9, 9))); _b = np.where(_n.sum(1) > 60)[0].max()
_x = np.where(_n[_b - 6])[0]; _y0 = int(cg[2]); _h = np.arange(_y0, _b + 1); _u = (_h - _y0) / (_b - _y0); _dir = cg[1] - 12 + (_x.max() + 12 - cg[1]) * _u ** 1.05; _esq = np.array([np.where(_n[y])[0].min() if _n[y].any() else cg[0] for y in _h]); _pol = np.zeros_like(_n); cv2.fillPoly(_pol, [np.vstack([np.c_[_esq, _h], np.c_[_dir, _h][::-1]]).astype(np.int32)], 1)
_tapa = ((_pol > 0) & (cv2.erode(_n, np.ones((5, 5))) == 0) & (np.mgrid[0:720, 0:1280][1] > np.median(_x) + 6)).astype(np.uint8); SAIA = cv2.inpaint(FG[112], _tapa, 5, cv2.INPAINT_TELEA); _n = _pol   # onde o braco daquela cena tapava, a saia continua
SO_SAIA = _pol.astype(f32); SO_SAIA[_b - 10:, _x.min() + 6:_x.max() - 12] = 1; SO_SAIA = cv2.GaussianBlur(SO_SAIA, (0, 0), 1)
_c = lambda F, S: np.median(F[(F[..., 0].astype(int) > F[..., 2].astype(int) + 4) & (F.max(2) < 105) & (S > 127)].astype(f32), 0); TOM = 1 - np.minimum(_c(FL[88], SL[88]) / _c(FG[112], SG[112]), 1); _n2 = cv2.GaussianBlur(_n.astype(f32), (0, 0), 1)[..., None]; print('tom da saia', TOM.round(2))
def saia(i):   # o que a cadeira escondia e agora aparece: a mesma saia e as pernas dela, em pe
    c = cintura(FL[i], SL[i]); M = Ml(i); a, b = c[0] * M[0][0] + M[0][2], c[1] * M[0][0] + M[0][2]; y = c[2] * M[1][1] + M[1][2]; e = sg; q = solta(SAIA, np.maximum(alfa(SG[112]), cv2.GaussianBlur(_pol.astype(f32), (0, 0), 1)) * SO_SAIA); q[..., :3] *= 1 - TOM * _n2; q[:int(cg[2]) + 6] = 0; l = e * 1.04; return leva(q, [[l, 0, (a + b) / 2 - l * (cg[0] + cg[1]) / 2], [0, e, y - e * cg[2]]])
def sobre(a, b): return b * (1 - a[..., 3:]) + a
# ---- o roteiro: cada item = (desenho, onde ela pisa, quanto a cadeira andou, o lapis esta na mesa)
Q = []; INI = 6
def fase(i): return ANDA * float(liso((i - 87) / 15))
for i in range(INI, ATE): Q.append(('mesa', i))
giro = [112, 112, 110, 110, 108, 108, 107, 106, 105, 104, 103, 102, 101, 100, 100]
Q += [('meio', (('mesa', 94), ('gira', 112), t)) for t in (.34, .67)] + [('gira', i) for i in giro] + [('anda', i) for i in (12, 12, 13, 13, 14, 15, 16, 17)]+ [('anda', i) for i in m.SEQ]
N = len(Q)
def corpo(it, corta=True):
    n, i = it
    if n == 'mesa': q = leva(na_mesa(i), Ml(i)); return sobre(q, saia(i) * (1 - sala(fase(i), True)[1][..., None] * corta)) if i >= 81 else q   # a placa ja cortou ela na cadeira; so o que aparece de novo passa por tras da cadeira que andou
    if n == 'gira': return leva(solta(FG[i], alfa(SG[i])), G)
    if n == 'anda': px, p, e = m.onde(i); e *= maior(m.apoio(i)[1]); return leva(m.solta(i), [[e, 0, p[0] - e * px[0]], [0, e, p[1] - e * px[1]]])
    a, b, t = i; return m.meio(corpo(a, False), corpo(b), t)
LUZ = m.LUZ; AR = Ar(R)
def quadro(k):
    it = Q[k]; n, i = it; d = fase(INI + k); T, oc = sala(d, INI + k >= 34); q = corpo(it)
    if n == 'anda': c = m.apoio(i)[1]; cy = m.onde(i)[1][1]
    else: c, cy = P0[[0, 2]], pe[1]
    T = T.copy(); a = q[..., 3]
    if n == 'mesa': so = cv2.GaussianBlur(np.roll(np.roll(a, 7, 0), -5, 1), (0, 0), 5) * .30 * float(1 - liso((i - 80) / 14)); so[720:] = 0; T *= (1 - so)[..., None]   # a sombra das maos e dos bracos na mesa
    elif cy < H + 40:
        ys, xs = np.where(a > .5); b = ys.max(); L = xs[ys > b - 26]; so = np.zeros((H, W), f32); cv2.ellipse(so, (int(L.mean()), int(min(max(b, cy), H + 30) - 5)), (int(max(26, np.ptp(L) * .62)), 13), 8, 0, 360, 1., -1); T *= (1 - cv2.GaussianBlur(so, (0, 0), 5) * .6)[..., None]
        T[:] = T * (1 - oc[..., None]) + sala(d, INI + k >= 34)[0] * oc[..., None]
    LUZ.R, LUZ.oc = T, oc * float(n != 'mesa'); o = LUZ.poe(q, c, min(cy, H + 200)); return AR.poe(o, k / 24, a).clip(0, 255).astype(np.uint8)
if __name__ == '__main__':
    print('quadros', N, 'segundos', round(N / 24, 1))
    if QUADROS: cv2.imwrite('/tmp/s3/cenas/m-cadeira.jpg', np.vstack([np.hstack([cv2.resize(quadro(int(j))[380:902, 700:1400], None, fx=.8, fy=.8, interpolation=cv2.INTER_AREA) for j in l.split(',')]) for l in QUADROS])); sys.exit()
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', '%dx%d' % (W, H), '-r', '24', '-i', '-', '-c:v', 'libx264', '-crf', '15', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', str(A / 'cadeira-no-quarto.mp4')], stdin=subprocess.PIPE)
    for k in range(N): p.stdin.write(quadro(k).tobytes())
    p.stdin.close(); p.wait()
