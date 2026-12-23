"""A ESTANTE COM HITBOX, E CADA LIVRO TAMBEM (dono 22/12 20:18: "a estante nao tem hitbox, e os outros livros tambem nao, mas a filosofia e a mesma"). Um lugar so.
Cada livro e uma caixa de verdade no quarto (fundo, altura, grossura, inclinacao), medida nos cantos da pintura pela camera do quarto; a estante sao as tabuas dela.
Quem tapa quem sai da distancia ate os olhos. O livro que ninguem mexe e a propria pintura; o que sai leva a tinta dele e deixa o lugar vazio.
python3 estante.py confere (as caixas sobre a pintura) | olha 0,24 48,72 | prova | grava"""
import cv2, numpy as np, pathlib, sys
from scipy.optimize import least_squares
from pontas import tela, M, f as FOCO, C as CENTRO, D, A
f32 = np.float32; OLHO = np.array([0, 1., 0]); H, W = 902, 1604
raio = lambda u, v: M @ np.array([(u - CENTRO[0]) / FOCO, -(v - CENTRO[1]) / FOCO, -1])
def em(u, v, eixo, valor): r = raio(u, v); return OLHO + r * (valor - OLHO[eixo]) / r[eixo]   # o ponto do quarto que esta neste ponto da tela, num plano
FRENTE, FUNDO, TOPO, ESQ, DIR = 1.341, 1.464, .1463, -1.247, -.757
# as tabuas, lidas na frente da estante (x = FRENTE)
CHAO = em(1240, 604.5, 0, FRENTE)[1]; TETO = em(1240, 526, 0, FRENTE)[1]; L1 = em(1148, 520, 0, FRENTE)[2]; L2 = em(1441.5, 660, 0, FRENTE)[2]; M1, M2 = em(1283, 555, 0, FRENTE + .03)[2], em(1290, 555, 0, FRENTE + .03)[2]
TABUAS = [(FRENTE, FUNDO, TETO, TOPO, ESQ, DIR), (FRENTE, FUNDO, 0, CHAO, ESQ, DIR), (FRENTE, FUNDO, 0, TOPO, ESQ, L1), (FRENTE, FUNDO, 0, TOPO, L2, DIR), (FUNDO - .002, FUNDO, 0, TOPO, ESQ, DIR)]
g1 = lambda *p: [(1175 + x / 12, 405 + y / 12) for x, y in p]; g2 = lambda *p: [(1140 + x / 10, 485 + y / 10) for x, y in p]; g3 = lambda *p: [(1290 + x / 9, 510 + y / 9) for x, y in p]
# em pe: a lombada (em cima esq, em cima dir, embaixo dir, embaixo esq) e o canto de tras em cima · deitado: em cima frente-esq, frente-dir, tras-dir e embaixo frente-dir
PE = {'vermelho-alto': (TOPO, g1((340, 180), (445, 235), (372, 895), (262, 845), (795, 125))), 'vermelho-baixo': (TOPO, g1((440, 345), (528, 375), (475, 960), (378, 900))), 'agua-1': (TOPO, g1((560, 285), (665, 330), (585, 1020), (485, 968), (960, 190))),
      'agua-2': (TOPO, g1((668, 330), (800, 370), (735, 1082), (592, 1022), (1140, 245))), 'areia': (TOPO, g1((822, 480), (955, 525), (882, 1140), (745, 1085), (1200, 375))), 'rosa': (TOPO, g1((970, 500), (1085, 545), (1008, 1192), (890, 1145), (1430, 425))),
      'tijolo': (CHAO, g2((215, 145), (305, 185), (235, 745), (145, 710), (470, 130))), 'vinho': (CHAO, g2((308, 190), (425, 240), (365, 830), (245, 750), (590, 185))), 'palha': (CHAO, g2((430, 250), (540, 310), (470, 885), (372, 825), (710, 250))),
      'musgo': (CHAO, g2((540, 315), (625, 385), (572, 940), (485, 890), (860, 310))), 'verde': (CHAO, g2((650, 425), (715, 465), (790, 1022), (710, 1012), (1035, 383))),
      'canela': (CHAO, g3((275, 668), (318, 680), (125, 1110), (55, 1065))), 'mel': (CHAO, g3((325, 665), (415, 690), (335, 1215), (240, 1165), (560, 605))), 'ameixa': (CHAO, g3((420, 695), (515, 735), (435, 1255), (340, 1215), (660, 660))),
      'oliva': (CHAO, g3((520, 745), (640, 800), (555, 1310), (442, 1260), (780, 720))), 'azul': (CHAO, g3((645, 805), (750, 860), (668, 1350), (560, 1310), (1020, 740)))}
DEITADO = {'pilha-3': (CHAO, g2((875, 975), (1415, 1240), (1700, 1115), (1400, 1385))), 'pilha-2': ('pilha-3', g2((940, 915), (1420, 1160), (1735, 1025), (1415, 1238))), 'pilha-1': ('pilha-2', g2((935, 800), (1425, 1045), (1738, 905), (1420, 1150))),
           'menta-2': (TOPO, g3((615, 330), (978, 515), (1310, 345), (980, 592))), 'menta-1': ('menta-2', g3((640, 235), (1000, 375), (1325, 200), (1000, 465))), 'caixa': (CHAO, g3((770, 1095), (1350, 1390), (1480, 1310), (1275, 1712)))}
UN = np.array([(a, b, c) for a in (0, 1) for b in (0, 1) for c in (0, 1)], float)
FACES = {'lombada': [(0, 1, 0), (0, 1, 1), (0, 0, 1), (0, 0, 0)], 'cima': [(1, 1, 0), (1, 1, 1), (0, 1, 1), (0, 1, 0)], 'capa': [(0, 1, 1), (1, 1, 1), (1, 0, 1), (0, 0, 1)], 'outra': [(1, 1, 0), (0, 1, 0), (0, 0, 0), (1, 0, 0)], 'tras': [(1, 1, 1), (1, 1, 0), (1, 0, 0), (1, 0, 1)], 'baixo': [(0, 0, 0), (0, 0, 1), (1, 0, 1), (1, 0, 0)]}
class Livro:   # a caixa: fundo d (para a parede), altura h, grossura w; o pe em p; inclina = deitando para o lado, vira = girando em pe, tomba = para tras/frente
    def __init__(s, d, h, w, p, inclina=0., vira=0., tomba=0.): s.d, s.h, s.w, s.p, s.inclina, s.vira, s.tomba = d, h, w, np.array(p, float), inclina, vira, tomba
    def giro(s):
        c, e = np.cos(s.inclina), np.sin(s.inclina); a, b = np.cos(s.vira), np.sin(s.vira); k, l = np.cos(s.tomba), np.sin(s.tomba)
        return np.array([[a, 0, b], [0, 1, 0], [-b, 0, a]]) @ np.array([[k, l, 0], [-l, k, 0], [0, 0, 1]]) @ np.array([[1, 0, 0], [0, c, -e], [0, e, c]])
    def ponto(s, q): return s.p + s.giro() @ (np.array(q, float) * [s.d, s.h, s.w])
    def face(s, n): return np.array([s.ponto(q) for q in FACES[n]])
    def outro(s, dp=(0, 0, 0), **k): v = dict(inclina=s.inclina, vira=s.vira, tomba=s.tomba); v.update(k); return Livro(s.d, s.h, s.w, s.p + dp, **v)
def mede():
    L = {}
    for n, (y, q) in PE.items():
        b = [em(*q[3], 1, y), em(*q[2], 1, y)]; x = np.mean([b[0][0], b[1][0]]); h = em(*q[0], 0, x)[1] - y; tras = len(q) > 4; m = lambda v: Livro(v[0], v[1], v[2], (v[3], y, v[4]), v[5])
        def erro(v): B = m(v); r = [tela(B.ponto(k)) - q[i] for i, k in enumerate(((0, 1, 0), (0, 1, 1), (0, 0, 1), (0, 0, 0)))] + ([tela(B.ponto((1, 1, 1))) - q[4]] if tras else []); return np.r_[np.concatenate(r), 0 if tras else (v[0] - .075) * 200]
        r = least_squares(erro, [.07, h, abs(b[1][2] - b[0][2]) + 1e-3, x, b[0][2], 0]); L[n] = m(r.x); L[n].erro = np.abs(r.fun).max()
    for n, (y, q) in DEITADO.items():
        y = y if not isinstance(y, str) else L[y].p[1] + L[y].h; fd = em(*q[3], 1, y); h = em(*q[1], 0, fd[0])[1] - y; fe = em(*q[0], 1, y + h); td = em(*q[2], 1, y + h); m = lambda v: Livro(v[0], v[1], v[2], (v[3], y, v[4]), 0, v[5])
        def erro(v): B = m(v); return np.concatenate([tela(B.ponto(k)) - q[i] for i, k in enumerate(((0, 1, 0), (0, 1, 1), (1, 1, 1), (0, 0, 1)))])
        r = least_squares(erro, [abs(td[0] - fd[0]), h, abs(fd[2] - fe[2]), fd[0], fe[2], 0]); L[n] = m(r.x); L[n].erro = np.abs(r.fun).max()
    for n, B in L.items():   # embaixo a tabua de cima esconde o fundo do livro: todos tem o fundo do verde, que aparece inteiro
        if PE.get(n, (0,))[0] == CHAO: B.d = L['verde'].d
    return L
def bate(a, b, folga=.0045):   # duas caixas se atravessam? (a folga e o erro da medida na pintura)
    ga, gb = a.giro(), b.giro(); ea, eb = np.array([a.d, a.h, a.w]) / 2, np.array([b.d, b.h, b.w]) / 2; t = (b.p + gb @ eb) - (a.p + ga @ ea)
    for x in [*ga.T, *gb.T] + [np.cross(p, q) for p in ga.T for q in gb.T]:
        n = np.linalg.norm(x)
        if n > 1e-6 and abs(t @ x) / n > (np.abs(ga.T @ x) @ ea + np.abs(gb.T @ x) @ eb) / n - folga: return False
    return True
tabuas = lambda: [Livro(b - a, d - c, g - e, (a, c, e)) for a, b, c, d, e, g in TABUAS]
_r = np.random.default_rng(7); PANO = sum(cv2.GaussianBlur(_r.standard_normal((256, 256)).astype(np.float32), (0, 0), g, borderType=cv2.BORDER_REFLECT) * g * p for g, p in ((1.2, .10), (5, .16), (16, .20)))
NF = list(FACES); LADO = {'lombada': 1., 'cima': 1.05, 'capa': .74, 'outra': .9, 'tras': .8, 'baixo': .5}; liso = lambda t: np.clip(t, 0, 1) ** 2 * (3 - 2 * np.clip(t, 0, 1))
class Estante:
    def __init__(s, R, L=None, x0=1010, y0=330, x1=1604, y1=800):
        s.R, s.L = R.astype(f32), L or mede(); s.n = list(s.L); s.q = (x0, y0, x1, y1); s.k = 2; h, w = (y1 - y0) * 2, (x1 - x0) * 2; v, u = np.mgrid[0:h, 0:w].astype(f32); s.u, s.v = (u + .5) / 2 + x0 - .5, (v + .5) / 2 + y0 - .5; s.forma = (h, w)
        s.r = np.stack([(s.u - CENTRO[0]) / FOCO, -(s.v - CENTRO[1]) / FOCO, -np.ones_like(s.u)], -1) @ M.T.astype(f32); amp = lambda i: cv2.remap(i.astype(f32), s.u, s.v, cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE); Z = np.load(D / 'quarto/pecas.npz')
        s.I = amp(R); s.id0 = np.full(s.forma, -1, np.int32); s.z0 = np.full(s.forma, 9., f32)
        for B in tabuas(): s.caixa(B, -2, s.id0, s.z0)
        s.tab = (s.id0.copy(), s.z0.copy()); V = Z['fundo'].astype(f32).copy(); s.zf = np.full(s.forma, 9., f32)   # o que fica: os dois aparadores, a planta, a plantinha
        for zz, n, pts in ((s.L['rosa'].ponto((0, 0, 1))[2] + .001, 'livros-de-pe', g1((1092, 1200), (1112, 780), (1150, 700), (1220, 630), (1340, 603), (1425, 630), (1446, 700), (1450, 1080), (1585, 1165), (1585, 1220), (1330, 1345), (1070, 1222))), (s.L['vermelho-alto'].p[2] - .001, 'livros-de-pe', g1((25, 735), (140, 640), (175, 470), (240, 385), (318, 345), (300, 560), (258, 850))), (em(1463, 598, 1, TOPO)[2], 'plantinha', None), (-1.335, 'planta', None)):
            x, y = int(Z[n + '.x']), int(Z[n + '.y']); a = np.zeros((H, W), f32); a[y:y + Z[n + '.a'].shape[0], x:x + Z[n + '.a'].shape[1]] = Z[n + '.a']
            if pts: m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [np.round(np.array(pts) * 16).astype(np.int32)], 255, cv2.LINE_AA, 4); a = m.astype(f32) / 255
            s.zf = np.minimum(s.zf, np.where(amp(a) > .5, zz / np.minimum(s.r[..., 2], -1e-3), 9)).astype(f32); V = V * (1 - a[..., None]) + s.R * a[..., None]
        s.V = amp(V); s.fixo = s.zf < 9
        for n, B in s.L.items(): s.caixa(B, s.n.index(n) * 6, s.id0, s.z0)
        s.id0[(s.zf < s.z0) & s.fixo] = -3; s.cor, s.ve = {}, {}; B_ = lambda n: s.L[n]
        for n in s.n:
            i = s.n.index(n) * 6; m = lambda k: s.I[cv2.erode((s.id0 == i + k).astype(np.uint8), np.ones((5, 5))) > 0]; lom, cima = m(0), m(1); c = np.median(lom, 0) if len(lom) else np.array([70, 80, 90.]); s.cor[n] = {f: c * LADO[f] for f in NF}; s.cor[n]['cima'] = np.median(cima, 0) if len(cima) > 30 else np.array([95, 105, 112.])
            s.cor[n]['tras'] = s.cor[n]['cima'] * .8
            if n == 'pilha-2': s.cor[n]['cima'] = np.array([50., 46, 84])   # o do meio da pilha: capa vinho, como a beirada dele mostra
            if n in DEITADO or n in ('azul', 'verde'): s.cor[n]['capa'] = np.median(m(2), 0) if len(m(2)) else c
            else: k = c * LADO['capa']; s.cor[n]['capa'] = (k.mean() + (k - k.mean()) * 1.15).clip(0, 255)   # a capa que a pintura esconde: a cor da lombada, mais viva
            s.ve[n] = {}
            for j, f in enumerate(NF): q = np.zeros(s.forma, np.uint8); cv2.fillPoly(q, [np.round((np.array([tela(p) for p in B_(n).face(f)]) - [x0, y0]) * 2).astype(np.int32)], 1); s.ve[n][f] = (s.id0 == i + j).sum() / max(q.sum(), 1)   # quanto desta face a pintura mostra
    def caixa(s, B, i, ids, z, tinta=None):
        o = np.array([tela(B.ponto(q)) for q in UN]); x0, y0 = s.q[:2]; a, b = np.floor((o.min(0) - [x0, y0]) * 2 - 2).astype(int).clip(0), np.ceil((o.max(0) - [x0, y0]) * 2 + 3).astype(int); r = np.s_[a[1]:b[1], a[0]:b[0]]; ray = s.r[r]
        if ray.size == 0: return
        for k, n in enumerate(NF):
            p = B.face(n); e1, e2 = p[1] - p[0], p[3] - p[0]; nor = np.cross(e1, e2)
            if nor @ (p.mean(0) - OLHO) * (1 if np.dot(nor, p.mean(0) - B.ponto((.5, .5, .5))) > 0 else -1) >= 0: continue   # de costas para nos
            t = f32((p[0] - OLHO) @ nor) / (ray @ nor.astype(f32)); q = ray * t[..., None] - f32(p[0] - OLHO); fu, fv = q @ f32(e1 / (e1 @ e1)), q @ f32(e2 / (e2 @ e2)); m = (fu >= -.002) & (fu <= 1.002) & (fv >= -.002) & (fv <= 1.002) & (t > 0) & (t < z[r])
            z[r][m] = t[m]; ids[r][m] = i + k if i >= 0 else i
            if tinta is not None and m.any(): tinta(r, k, n, m, fu, fv, np.linalg.norm(e1), np.linalg.norm(e2), t)
    def pinta(s, n, T, luz):   # quem pinta cada face do livro n: a propria pintura onde ela mostra, e a capa nossa onde ela esconde
        i = s.n.index(n) * 6; B0 = s.L[n]
        def tinta(r, k, f, m, fu, fv, l1, l2, t):
            p = B0.face(f); P = p[0] + fu[m][:, None] * (p[1] - p[0]) + fv[m][:, None] * (p[3] - p[0]); q = (P - OLHO) @ M; U, Vv = CENTRO[0] - FOCO * q[:, 0] / q[:, 2], CENTRO[1] + FOCO * q[:, 1] / q[:, 2]
            a, b = f32((U - s.q[0] + .5) * 2 - .5)[None], f32((Vv - s.q[1] + .5) * 2 - .5)[None]; vis = s.visto(i + k) * (1. if s.ve[n][f] > (.3 if f != 'capa' or n in DEITADO or n == 'verde' else 2) else 0.); g = cv2.remap(vis, a, b, 1)[0]; c = cv2.remap(s.I, a, b, cv2.INTER_CUBIC)[0]
            px = FOCO / t[m] * 2; bo = np.minimum(np.minimum(fu[m], 1 - fu[m]) * l1, np.minimum(fv[m], 1 - fv[m]) * l2) * px; e = s.cor[n][f] * (1 + .10 * (.5 - fv[m]))[:, None]
            if f in ('capa', 'outra') and n in PE:   # pano gasto, cantos ralados, um fio dourado e a etiqueta: o mesmo traco dos que a pintura mostra
                a1, a2 = np.minimum(fu[m], 1 - fu[m]) * l1, np.minimum(fv[m], 1 - fv[m]) * l2; d = np.minimum(a1, a2); u8 = lambda q, o: f32((q * 96 + o * 37) % 255)[None]; pano = cv2.remap(PANO, u8(fu[m], s.n.index(n)), u8(fv[m] * 1.4, s.n.index(n)), 1)[0]; canto = np.clip(1 - np.hypot(a1, a2) / .011, 0, 1)
                e = e * (1 + pano * .55)[:, None] * (1 - .16 * np.clip(1 - fu[m] / .10, 0, 1))[:, None]; e = e + (canto * .30 + .22 * np.exp(-((d - .0055) / .0006) ** 2))[:, None] * (np.array([112, 158, 176.]) - e)
                et = np.clip(np.minimum((.22 - np.abs(fu[m] - .54)) * l1, (.055 - np.abs(fv[m] - .27)) * l2) * px / 1.2, 0, 1) if f == 'capa' else 0; e = e * (1 - np.asarray(et)[..., None] * .62) + np.asarray(et)[..., None] * .62 * (np.array([96, 128, 138.]) * (.9 + pano[:, None]))
            e = e * (1 - .72 * np.clip(1.6 - bo * .6, 0, 1))[:, None]; T[r][m] = np.clip((c * g[:, None] + e * (1 - g[:, None])) * luz, 0, 255)
        return tinta
    def solto(s, livros):   # livros fora da estante: {nome: (caixa, luz)} -> a cor e a forma, no tamanho do quarto
        ids, z, T = np.full(s.forma, -1, np.int32), np.full(s.forma, 9., f32), np.zeros(s.forma + (3,), f32); o = np.zeros((H, W, 4), f32); x0, y0, x1, y1 = s.q
        for n, (B, luz) in livros.items(): s.caixa(B, s.n.index(n) * 6, ids, z, s.pinta(n, T, luz))
        a = (ids >= 0).astype(f32); q = cv2.resize(np.dstack([T * a[..., None], a]), (x1 - x0, y1 - y0), interpolation=cv2.INTER_AREA); o[y0:y1, x0:x1] = q; return o
    def quadro(s, muda):   # muda = {nome: (caixa nova ou None = saiu, luz)} · devolve o quarto inteiro
        if not muda: return s.R.copy()
        ids, z = s.tab[0].copy(), s.tab[1].copy(); T = np.zeros(s.forma + (3,), f32); novo = np.zeros(s.forma, bool)
        for n in s.n:
            if n in muda and muda[n][0] is None: continue
            B, luz = muda.get(n, (s.L[n], 1.)); i = s.n.index(n) * 6
            s.caixa(B, i, ids, z, s.pinta(n, T, luz))
            if n in muda: novo |= (ids >= i) & (ids < i + 6)
        f = s.fixo & (s.zf < z); ids[f] = -3; era = np.zeros(s.forma, bool)
        for n in muda: i = s.n.index(n) * 6; era |= (s.id0 >= i) & (s.id0 < i + 6)
        perto = cv2.dilate(era.astype(np.uint8), np.ones((19, 19))) > 0; era = cv2.dilate(era.astype(np.uint8), np.ones((5, 5))) > 0; o = np.where((era & ~novo & (ids >= 0))[..., None], T, s.I); o = np.where((perto & (ids < 0))[..., None], s.V, o)
        mo = np.zeros(s.forma, f32)
        for n, (B, luz) in muda.items(): i = s.n.index(n) * 6; mo = np.maximum(mo, ((ids >= i) & (ids < i + 6)) * f32(liso(np.abs(B.p - s.L[n].p).max() / .02) if B is not None else 0))
        so = cv2.GaussianBlur(np.roll(mo, (12, -8), (0, 1)), (0, 0), 9) * .42; o = o * (1 - so * (1 - mo))[..., None]; o = np.where((novo & (ids >= 0))[..., None], T, o)
        x0, y0, x1, y1 = s.q; S = s.R.copy(); p = cv2.resize(o, (x1 - x0, y1 - y0), interpolation=cv2.INTER_AREA); mex = cv2.resize(cv2.dilate((perto | novo | (so > .01)).astype(np.uint8), np.ones((3, 3))).astype(f32), (x1 - x0, y1 - y0), interpolation=cv2.INTER_AREA)[..., None]; S[y0:y1, x0:x1] = S[y0:y1, x0:x1] * (1 - mex) + p * mex; return S
    def visto(s, k):
        if k not in s.cor: s.cor[k] = cv2.GaussianBlur(cv2.erode((s.id0 == k).astype(np.uint8), np.ones((5, 5)), borderValue=0).astype(f32), (0, 0), 1.2)
        return s.cor[k]
def solta(E, n, t, alvo):   # o caminho de um livro: primeiro sai reto para fora (nunca pela tabua nem pelo vizinho), so depois sobe e mostra a capa
    B = E.L[n]; fora = FRENTE - B.d - .012 - B.p[0] if B.p[0] > FRENTE - B.d else -.03; a, b = liso(t / .42), liso((t - .42) / .58); deit = n in DEITADO; fim = np.array(alvo) - B.p
    return B.outro((fora * a, 0, 0) + b * (fim - (fora, 0, 0)), inclina=B.inclina * (1 - b), vira=B.vira * (1 - b) + (-.72 if not deit else -.15) * b, tomba=(0 if not deit else -.45) * b)
def cenas():   # o video da prova: quem mexe em cada quadro
    ns = [n for n in PE] + [n for n in DEITADO if n != 'caixa']; E = Estante(cv2.imread(str(A / 'R.png'))); N = 24 * 11; o = {n: 1.0 + 2.2 * (E.L[n].p[2] + 1.22) / .33 for n in ns}
    voa = {'vinho': (1.17, .215, -1.245), 'agua-2': (1.19, .235, -1.115), 'verde': (1.10, .12, -1.06), 'azul': (1.17, .20, -.80), 'pilha-1': (1.08, .055, -.955)}
    def q(i):
        T = i / 24; m = {}
        for n in ns:
            a = np.sin(np.pi * np.clip((T - o[n]) / .9, 0, 1)) ** 2
            if a > .002: m[n] = (E.L[n].outro((-(.034 if n not in ('pilha-2', 'pilha-3', 'menta-2') else .012) * a, 0, 0)), 1 + .08 * a)
        for k, (n, alvo) in enumerate(voa.items()):
            t = np.clip(min((T - 4.7 - .22 * k) / 1.7, (10.7 - .22 * (4 - k) - T) / 1.7), 0, 1)
            if t > 0: m[n] = (solta(E, n, t, alvo), 1 + (.22 if n not in ('agua-2',) else 0) * liso(t))
        return m
    return E, N, q
if __name__ == '__main__' and sys.argv[1] != 'confere':
    E, N, q = cenas(); P = tabuas()
    if sys.argv[1] == 'olha': cv2.imwrite('/tmp/s3/cenas/t2.jpg', np.vstack([np.hstack([E.quadro(q(int(i)))[330:800, 980:1604] for i in l.split(',')]) for l in sys.argv[2:]])); sys.exit()
    ruim = {}   # a prova: algum livro atravessa a tabua ou o vizinho?
    par = {(a, b) for a in E.L for b in E.L if a < b and bate(E.L[a], E.L[b])}; print('ja encostados na pintura', par)
    for i in range(N):
        L = {n: B for n, B in E.L.items()}; L.update({n: v[0] for n, v in q(i).items()})
        for n in q(i):
            for k, t in enumerate(P):
                if bate(L[n], t): ruim[n, 'tabua', k] = i
            for b in L:
                if b != n and tuple(sorted((n, b))) not in par and bate(L[n], L[b]): ruim[tuple(sorted((n, b)))] = i
    print('atravessou', ruim or 'nada')
    if sys.argv[1] == 'grava':
        import subprocess; p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', '%dx%d' % (W, H), '-r', '24', '-i', '-', '-c:v', 'libx264', '-crf', '15', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', str(A / 'estante-viva.mp4')], stdin=subprocess.PIPE)
        for i in range(N): p.stdin.write(E.quadro(q(i)).clip(0, 255).astype(np.uint8).tobytes())
        p.stdin.close(); p.wait()
if __name__ == '__main__' and sys.argv[1] == 'confere':
    L = mede(); R = cv2.imread(str(A / 'R.png')); print('chao %.4f teto %.4f lados %.3f %.3f meio %.3f %.3f' % (CHAO, TETO, L1, L2, M1, M2))
    x0, y0, k = 1120, 395, 4; I = cv2.convertScaleAbs(cv2.resize(R[y0:745, x0:1560], None, fx=k, fy=k, interpolation=cv2.INTER_CUBIC), alpha=.8); np.random.seed(3)
    P = lambda p: tuple(np.round((tela(p) - [x0, y0]) * k * 16 + 8 * k).astype(int))
    def arestas(B, cor):
        for i, a in enumerate(UN):
            for b in UN[i + 1:]:
                if np.abs(a - b).sum() == 1: cv2.line(I, P(B.ponto(a)), P(B.ponto(b)), cor, 2, cv2.LINE_AA, 4)
    for a, b, c, d, e, g in TABUAS[:4]: arestas(Livro(b - a, d - c, g - e, (a, c, e)), (230, 230, 230))
    for i, (n, B) in enumerate(L.items()):
        print('%-15s fundo %.3f altura %.3f grossura %.3f x %.3f z %.3f inclina %5.1f vira %5.1f erro %.1f' % (n, B.d, B.h, B.w, B.p[0], B.p[2], np.degrees(B.inclina), np.degrees(B.vira), B.erro))
        arestas(B, tuple(int(v) for v in cv2.cvtColor(np.uint8([[[i * 47 % 180, 170, 255]]]), cv2.COLOR_HSV2BGR)[0, 0]))
    cv2.imwrite('/tmp/s3/cenas/raiox.png', I)
