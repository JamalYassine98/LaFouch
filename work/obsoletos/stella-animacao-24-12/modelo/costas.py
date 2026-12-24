"""A STELLA DE COSTAS, EM PECAS, NO QUARTO (dono 23/12 10:10: "Pq nao usou a Stella?"). O esqueleto gravado e solido (hitbox.py) manda; as partes pintadas dela acompanham, na camera do quarto.
As partes sao do Flow, inteiras: costas34d-partes.png (corpo) e costas-cabecas.png (cabeca com o cabelo, dos dois lados; a lua so existe no lado esquerdo dela). O corpo virado para a esquerda e o mesmo desenho espelhado.
   python3 costas.py gravacoes/janela-solida.npz saida.mp4 [quadros,separados,por,virgula -> .png]"""
import sys, pathlib, math, cv2, numpy as np, skia
A = pathlib.Path(__file__).resolve().parent; sys.path[:0] = [str(A.parent / 'isola'), str(A)]
import partes as PA, sala as S, boneco as BO; from ossos_modelo import Peca, sm; from pontas import M, C, f as FOCO
U = .518 / 1.45; un = lambda v: v / max(np.linalg.norm(v), 1e-9); f32 = np.float32
NOMES = ['cabelo curto', 'cabelo solto', 'tronco', 'bracoE', 'bracoD', 'saia', 'pernaE', 'pernaD']   # a ordem na folha; os dois primeiros nao se usam: a cabeca vem inteira da outra folha
JUNTAS = dict(tronco=dict(ombroE=(35, 85), ombroD=(222, 82), cintE=(50, 292), cintD=(254, 292)), bracoE=[(145, 50), (100, 210), (55, 402), (35, 490)], bracoD=[(44, 50), (81, 225), (116, 422), (136, 515)], pernaE=[(72, 60), (62, 325), (52, 592), (140, 612)], pernaD=[(77, 60), (57, 335), (47, 614), (135, 634)])
PX = dict(tronco=.00095, braco=.00112, perna=.00112, saia=.00108, cabeca=.259 / 658)   # quantos metros dela vale um ponto de cada desenho (medido na figura inteira aprovada)
OSSOS = dict(bracoE=(12, 13, 14, 26), bracoD=(40, 41, 42, 54), pernaE=(67, 68, 69, 70), pernaD=(72, 73, 74, 75))
def carrega():   # as pecas dos dois lados: 'D' = virada para a direita (como na folha), 'E' = espelhada
    f = cv2.resize(cv2.imread(str(A / 'costas34d-partes.png')), None, fx=1.7, fy=1.7, interpolation=cv2.INTER_CUBIC); im = lambda c, a: np.dstack([c, a * 255]).clip(0, 255).astype(np.uint8); L = dict(zip(NOMES, [im(c, a) for *_, c, a in PA.recorta(f, 8)])); cab = [im(c, a) for *_, c, a in PA.recorta(cv2.resize(cv2.imread(str(A / 'costas-cabecas.png')), None, fx=2, fy=2, interpolation=cv2.INTER_CUBIC), 2)]; o = {}; t = L['tronco']; m = np.zeros(t.shape[:2], np.uint8); cv2.ellipse(m, (219, 110), (32, 74), -4, 0, 360, 1, -1); m[:, 250:] = 0; dentro = cv2.erode((t[..., 3] > 250).astype(np.uint8), np.ones((9, 9))); t[..., :3] = cv2.inpaint(t[..., :3].copy(), m * dentro, 5, cv2.INPAINT_TELEA)   # a cava da manga vira pano: quando o braco sai do lugar nao aparece buraco
    for n in ('pernaE', 'pernaD'): L[n][..., 3] = (L[n][..., 3] * np.clip((np.arange(L[n].shape[0]) - 70) / 30, 0, 1)[:, None]).astype(np.uint8)   # o corte de cima da coxa fica sempre dentro da saia
    for lado in 'DE':
        for n in NOMES[2:]:
            i = L[n]; w = i.shape[1]; j = JUNTAS.get(n); nn = n
            if lado == 'E':
                i = i[:, ::-1].copy(); troca = lambda k: k[:-1] + dict(D='E', E='D')[k[-1]] if k[-1] in 'DE' else k; nn = troca(n); j = {troca(k): (w - 1 - x, y) for k, (x, y) in j.items()} if isinstance(j, dict) else [(w - 1 - x, y) for x, y in j] if j else None
            p = margem(i); o[lado, nn] = (p, j if j is None or isinstance(j, dict) else np.array(j, float), w)
        o[lado, 'cabeca'] = (margem(cab[lado == 'E'], 24), np.array([(525, 350) if lado == 'D' else (384, 350)], float), cab[lado == 'E'].shape[1])
    o['E', 'bracoD'] = o['D', 'bracoD']   # virada para a mesa, as duas maos apoiam com o dorso para cima
    return o
def margem(i, passo=12): q = np.zeros((i.shape[0] + 8, i.shape[1] + 8, 4), np.uint8); q[4:-4, 4:-4] = i; p = Peca(q, passo); p.p = p.p - 4; return p
def tela(P): q = (np.asarray(P, float) - [0, 1, 0]) @ M; return np.stack([C[0] + FOCO * q[..., 0] / -q[..., 2], C[1] - FOCO * q[..., 1] / -q[..., 2]], -1)
def articula(p, J, Q, larg, meia):   # OSSO FIRME: cada osso e um pedaco rigido (so encurta quando aponta para longe da camera, a largura nunca muda). A dobra acontece em arco, so em volta da junta, do tamanho de meia largura do braco
    seg = []
    for i in range(len(J) - 1): u, v = (J[i + 1] - J[i]), (Q[i + 1] - Q[i]); L, N = np.linalg.norm(u), max(np.linalg.norm(v), 1e-6); u, v = u / L, v / N; seg.append((u, v, N / L))
    leva = lambda d, s: np.outer(d @ s[0] * s[2], s[1]) + np.outer(d @ [-s[0][1], s[0][0]] * larg, [-s[1][1], s[1][0]]); r = Q[0] + leva(p - J[0], seg[0]); passou = np.ones(len(p))
    for i in range(1, len(seg)):
        d = p - J[i]; m = meia[i]; w = passou * sm(-m, m, d @ un(seg[i - 1][0] + seg[i][0])) * (d @ seg[i - 1][0] > -2. * m); a, b = r - Q[i], leva(d, seg[i]); ra, rb = np.linalg.norm(a, axis=1), np.linalg.norm(b, axis=1); A_, B_ = np.arctan2(a[:, 1], a[:, 0]), np.arctan2(b[:, 1], b[:, 0]); g = A_ + ((B_ - A_ + np.pi) % (2 * np.pi) - np.pi) * w; k = ra * (1 - w) + rb * w; r = Q[i] + np.stack([k * np.cos(g), k * np.sin(g)], 1); passou = w
    return r
MAO, PE = .102 * U, .100 * U   # da junta do pulso a ponta dos dedos; do tornozelo a ponta do pe
macio_ = lambda a: np.convolve(np.pad(a, 1, mode='edge'), [.25, .5, .25], 'valid')
class Cabelo:   # O PANO DELA: cinco mechas de elos que nao esticam, com peso, que batem nas costas, nos bracos, na cadeira e no tampo
    ELOS, COMP = 6, .378 * U
    def __init__(s): s.x = None
    def passo(s, P, G, q, voltas=8):
        import hitbox as HB; H = P[6] * .35 + P[7] * .65; fr = G[6] @ np.array([0, 0, 1.]); fr = un(fr * [1, 0, 1]); ld = np.cross([0, 1., 0], fr); cima = G[6] @ np.array([0, 1., 0]); raiz = np.array([H - fr * .105 * U * np.cos(a) + ld * .105 * U * np.sin(a) - cima * .01 * U for a in np.radians([-75, -38, 0, 38, 75])]); L = s.COMP / s.ELOS
        if s.x is None: s.x = raiz[:, None] - np.arange(s.ELOS + 1)[None, :, None] * np.array([0, L, 0]); s.v = s.x.copy(); voltas = 240
        r0 = getattr(s, 'r', raiz); s.r = raiz; C_ = [(b[0], b[1]) for n, g in BO.corpo(P, G[6]).items() if n.split()[0] in ('barriga', 'ombros', 'quadril', 'braco', 'pescoco', 'rosto', 'cabelo') for b in g[::4]]; cp = np.array([c for c, _ in C_]); cr = np.array([r for _, r in C_]) + .012 * U; dt = 1 / 30 / 8
        for v in range(voltas):
            y = s.x + (s.x - s.v) * .965 + np.array([0, -9.81 * U * .55 * dt * dt, 0]); s.v = s.x; s.x = y; s.x[:, 0] = r0 + (raiz - r0) * min((v + 1) / 8, 1)
            for _ in range(5):
                for k in range(s.ELOS): d = s.x[:, k + 1] - s.x[:, k]; n = np.linalg.norm(d, axis=1, keepdims=True).clip(1e-9); e = d * (1 - L / n); s.x[:, k + 1] -= e * (1. if k == 0 else .5); s.x[:, k] += 0 if k == 0 else e * .5
                y = s.x[:, 1:].reshape(-1, 3); d = y[:, None] - cp[None]; n = np.linalg.norm(d, axis=2); f = cr[None] - n; j = f.argmax(1); m = f[np.arange(len(y)), j]; y = y + np.where(m > 0, m, 0)[:, None] * d[np.arange(len(y)), j] / n[np.arange(len(y)), j][:, None].clip(1e-9)
                for poly, y0, y1 in ((HB.poli(q.mesa()), *HB.TAMPO), HB.encosto(q)): h, D = HB.caixa(y, np.full(len(y), .008 * U), poly, y0, y1); y = y + np.maximum(h, 0)[:, None] * D
                s.x[:, 1:] = y.reshape(5, s.ELOS, 3)
        return s.x
class Stella:
    def __init__(s): s.P = carrega(); s.cam = np.array([0, 1., 0])
    def junta(s, P, G):   # tudo o que o desenho precisa de um quadro da gravacao
        hq = (P[67] + P[72]) / 2; foge = lambda p: math.atan2(p[0], p[2]); rel = lambda v, p: (math.degrees(math.atan2(v[0], v[2]) - foge(p)) + 180) % 360 - 180; ex = P[67] - P[72] + P[12] - P[40]; frente = np.cross(ex, [0, 1., 0]); return hq, rel(frente, hq), rel(G[6] @ np.array([0, 0, 1.]), P[6])
    def pinta(s, P, G, na, k, lados, mechas, baixo, q):   # devolve duas camadas: o que esta debaixo do tampo e o resto. k = pontos da imagem por ponto do quarto
        hq = (P[67] + P[72]) / 2; px = lambda p: FOCO / np.linalg.norm(np.asarray(p) - s.cam) * k * U; corpo, cab = lados; pega = lambda n: s.P[corpo, n]; dist = lambda p: np.linalg.norm(p - s.cam); pecas = {}; s.ossos = []
        eixo = un(P[67] - P[72]); cint = hq * .52 + P[3] * .48; e = px(cint)
        pe, J, w = pega('tronco'); meio = lambda a, b, t: np.array(J[a], float) * (1 - t) + np.array(J[b], float) * t; om = meio('ombroE', 'ombroD', .5); ci = meio('cintE', 'cintD', .5); ombro = (P[12] + P[40]) / 2; JT = np.array([ci + (ci - om) * .12, ci * .45 + om * .55, om + (om - ci) * .28]); alvo = [cint - (ombro - cint) * .12, cint * .45 + ombro * .55 + (P[3] - hq) * .0, ombro + (ombro - cint) * .28]; Q = na(np.array(alvo)); pecas['tronco'] = (pe, articula(pe.p, JT, Q, e * PX['tronco'], (0, 60))); s.ossos.append(na(np.array([hq, cint, ombro, P[4], P[6]])))
        for l in 'ED':
            i = OSSOS['perna' + l]; pe, J, _ = pega('perna' + l); pt = P[i[2]] + un(P[i[3]] - P[i[2]]) * PE; Q = na(np.array([P[i[0]], P[i[1]], P[i[2]], pt])); pecas['perna' + l] = (pe, articula(pe.p, J, Q, px(P[i[1]]) * PX['perna'], (0, 42, 22))); s.ossos.append(Q)
            i = OSSOS['braco' + l]; pe, J, _ = pega('braco' + l); pt = P[i[2]] + un(P[i[3]] - P[i[2]]) * MAO; Q = na(np.array([P[i[0]], P[i[1]], P[i[2]], pt])); pecas['braco' + l] = (pe, articula(pe.p, J, Q, px(P[i[1]]) * PX['braco'], (0, 38, 16))); s.ossos.append(Q)
        # a saia: presa na cintura, cai pela bacia e segue as coxas; o comprimento nunca muda, e o pano sai de dentro dos moveis
        import hitbox as HB; pe, _, w = pega('saia'); x, y = pe.p[:, 0], pe.p[:, 1]; u = (y - 30) / 325; lat = (x - w / 2) * PX['saia']; r = sm(-.10, .10, lat)[:, None]; d = np.maximum(u, 0) * .345 * U; ate = .115 * U; c3 = cint + (cint - hq) * .02; desce = un(hq - cint); cam = {}
        for l, (h, j) in dict(E=(67, 68), D=(72, 73)).items(): t = un(P[j] - P[h]); fl = sm(.95, .35, -t[1]); dr = un(np.array([0, -1., 0]) * (1 - (.55 + .45 * fl)) + t * (.55 + .45 * fl)); cam[l] = c3 + np.outer(np.minimum(d, ate), desce) + np.outer(np.maximum(d - ate, 0), dr) - np.outer(np.maximum(-u, 0) * .345 * U, desce)
        tan = np.zeros((len(u), 2)); o_ = np.argsort(u)
        for l, peso in (('E', 1 - r), ('D', r)):   # a largura e sempre atravessada ao pano: em pe, para os lados; sentada, por cima da coxa
            c_ = na(cam[l]); a_ = np.array([np.interp(np.clip(u + s_, -.09, 1.), u[o_], c_[o_, z]) for s_ in (.16, -.16) for z in (0, 1)]).T; v_ = a_[:, :2] - a_[:, 2:]; tan = tan + peso * v_ / np.linalg.norm(v_, axis=1, keepdims=True).clip(1e-6)
        tan = tan / np.linalg.norm(tan, axis=1, keepdims=True).clip(1e-6); p3 = cam['E'] * (1 - r) + cam['D'] * r; aba = p3 + np.outer(lat * U * tan[:, 1], M[:, 0]); fora = np.zeros_like(aba); senta = min(P[68, 1], P[73, 1]) > min(P[67, 1], P[72, 1]) - .09 * U; s.bateu = 0.
        for nome, poly, y0, y1 in [('mesa', q.mesa(), *HB.TAMPO)] + [(m, HB.F.FIXOS[m], 0, a) for m, a in HB.ALTO.items()] + ([] if senta else [('cadeira', q.cadeira(), 0, HB.ASSENTO)]): h, D = HB.caixa(aba, np.full(len(aba), .006 * U), HB.poli(poly), y0, y1); h = np.maximum(h, 0) * (u > .1); s.bateu = max(s.bateu, h.max() / U * 100); fora += h[:, None] * D
        c = na(p3) + na(aba + fora) - na(aba); pecas['saia'] = (pe, c + np.stack([lat * e * tan[:, 1], -lat * e * tan[:, 0]], 1)); s.barra = pecas['saia'][1]; s.pe_saia = pe
        # a cabeca e um osso so; o cabelo comprido segue as mechas: cada elo do desenho tem tamanho fixo e so gira
        pe, J, _ = s.P[cab, 'cabeca']; e = px(P[6]) * PX['cabeca'] * 1.02; cr = P[6] * .35 + P[7] * .65; o = na(cr); c = na(cr + G[6] @ np.array([0, .12, 0]) * U) - o; th = math.atan2(c[0], -c[1]) * .85; gira = lambda v, a: np.stack([v[..., 0] * np.cos(a) - v[..., 1] * np.sin(a), v[..., 0] * np.sin(a) + v[..., 1] * np.cos(a)], -1); d = pe.p - J[0]; rig = o + e * gira(d, th)
        y0, passo = 30, 960 / Cabelo.ELOS; M_ = na(mechas); ordem = np.argsort(M_[:, 0, 0]); M_ = M_[ordem]; col = np.linspace(-1, 1, 5) * 300; cx = -20.; fio = []
        for m, cc in zip(M_, col):   # o angulo de cada elo vem da mecha; o tamanho, do desenho
            v = np.diff(m, axis=0); an = np.arctan2(-v[:, 0], v[:, 1]); an = np.clip(macio_(an) * .6, -.3, .3); pts = [np.array([cc + cx, y0])]; base = o + e * gira(pts[0], th); q_ = [base]
            for a in an: q_.append(q_[-1] + e * passo * np.array([-np.sin(a), np.cos(a)]))
            fio.append((np.array(q_), np.r_[th, an]))
        for a_, b_ in ((0, 1), (1, 2), (2, 3), (3, 4)): x0_ = fio[a_][0][:, 0]; x1_ = fio[b_][0][:, 0]; falta = np.maximum(.6 * 150 * e - (x1_ - x0_), 0); x1_ += falta   # as mechas nunca se cruzam
        t = (d[:, 1] - y0) / passo; seg = np.clip(t, 0, Cabelo.ELOS); X = np.clip((d[:, 0] - cx + 300) / 150, 0, 4); solto = np.zeros_like(rig); peso = np.zeros(len(d))
        for i_, (q_, an) in enumerate(fio):
            w_ = np.clip(1 - np.abs(X - i_), 0, 1); p_ = np.stack([np.interp(seg, np.arange(len(q_)), q_[:, z]) for z in (0, 1)], 1); g = np.interp(seg, np.arange(len(an)), an); extra = np.maximum(t - Cabelo.ELOS, 0) * passo; dx = d[:, 0] - (col[i_] + cx); solto += w_[:, None] * (p_ + e * np.stack([dx * np.cos(g) - extra * np.sin(g), dx * np.sin(g) + extra * np.cos(g)], 1))
        w = sm(-.25, .9, t)[:, None]; pecas['cabeca'] = (pe, rig * (1 - w) + solto * w); s.fios = [f[0] for f in fio]
        peito = dist((P[12] + P[40]) / 2); atras = [l for l in 'ED' if dist(P[OSSOS['braco' + l][1]]) * .5 + dist(P[OSSOS['braco' + l][2]]) * .5 > peito + .01 * U]; ord_ = sorted('ED', key=lambda l: -dist(P[OSSOS['perna' + l][1]])); mesa = [l for l in 'ED' if baixo(P[OSSOS['perna' + l][1]])]
        f1 = ['perna' + l for l in ord_ if l in mesa] + (['saia'] if mesa else []); f2 = ['perna' + l for l in ord_ if l not in mesa]; tr = ['braco' + l for l in atras]; f2 = (tr + f2 if not mesa else f2) + ([] if mesa else ['saia']); f2 = (f2 if not mesa else f2 + tr) + ['tronco'] + ['braco' + l for l in 'ED' if l not in atras] + ['cabeca']; s.feitas = pecas; return [[pecas[n] for n in f] for f in (f1, f2)]
    def forma(s, P, G, na, HW, so=None):   # a hitbox vista pela camera: a sombra de todas as bolas
        m = np.zeros(HW, np.uint8)
        for n, g in BO.corpo(P, G[6]).items():
            if so and n.split()[0] not in so or so and len(so) > 1 and n.split()[-1] != so[-1]: continue
            for p, ra, _ in g: cv2.circle(m, tuple(int(v) for v in na(p)), int(round(ra * FOCO / np.linalg.norm(p - s.cam) * BO.K)), 255, -1)
        return m
    def confere(s, P, G, na, i, HW):   # o desenho cabe na hitbox? quanto da peca vestida passa para fora dela, em cm dela
        for n, so in {'bracoE': ('braco', 'antebraco', 'mao', 'E'), 'bracoD': ('braco', 'antebraco', 'mao', 'D'), 'pernaE': ('coxa', 'joelho', 'canela', 'meia', 'pe', 'E'), 'pernaD': ('coxa', 'joelho', 'canela', 'meia', 'pe', 'D')}.items():
            pe, pt = s.feitas[n]; sup = skia.Surface(HW[1], HW[0]); cv = sup.getCanvas(); cv.clear(0); pe.desenha(cv, pt); a = sup.toarray()[..., 3] > 128; m = s.forma(P, G, na, HW, so); fora = cv2.distanceTransform((m == 0).astype(np.uint8), cv2.DIST_L2, 5) * a; c = FOCO / np.linalg.norm(P[OSSOS[n][1]] - s.cam) * BO.K * U / 100; s.erro[i, n] = (round(float(fora.max() / c), 1), round(float((fora > c).sum() / max(a.sum(), 1) * 100), 1))
    def desenha_x(s, f, P, G, na):   # o raio-x: a hitbox (verde), os ossos (branco), os ligamentos (amarelo) e as mechas (rosa)
        f = (f * .45).astype(np.uint8); m = s.forma(P, G, na, f.shape[:2]); v = f.copy(); v[m > 0] = (v[m > 0] * .6 + np.array([90, 200, 90]) * .4).astype(np.uint8); c, _ = cv2.findContours(m, cv2.RETR_LIST, cv2.CHAIN_APPROX_NONE); cv2.drawContours(v, c, -1, (120, 255, 140), 2, cv2.LINE_AA); I = lambda p: tuple(int(x) for x in p)
        sup = skia.Surface(f.shape[1], f.shape[0]); cv = sup.getCanvas(); cv.clear(0); s.pe_saia.desenha(cv, s.barra); c, _ = cv2.findContours((sup.toarray()[..., 3] > 128).astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE); cv2.drawContours(v, c, -1, (255, 170, 90), 3, cv2.LINE_AA)
        for Q in s.fios: cv2.polylines(v, [np.int32(Q)], False, (200, 130, 255), 2, cv2.LINE_AA)
        for Q in s.ossos: cv2.polylines(v, [np.int32(Q)], False, (255, 255, 255), 5, cv2.LINE_AA); [cv2.circle(v, I(q), z, c_, -1, cv2.LINE_AA) for q in Q for z, c_ in ((11, (20, 60, 90)), (8, (60, 200, 255)))]
        return v
LUZ = np.array([.93, .95, .97])   # a luz do quarto, em BGR
def filme(arq, sai, quais=None, r=(444, 250, 1604, 902), fim=45, raio_x=False):
    import subprocess; g = np.load(arq); P, G, cad = g['P'], g['G'], g['cad']; n = len(P); s = Stella(); q = S.Quarto(); q.acomoda('copo', 'Stella', 'as cores para desenhar', na_mesa=True); ve, guarda = q.ve, {}
    def visto():
        z = round(q.e['cadeira']['z'], 5)
        if z not in guarda: guarda.clear(); guarda[z] = ve()
        return guarda[z]
    q.ve = visto; L = [s.junta(P[i], G[i])[1:] for i in range(n)]; lado = lambda v: 'E' if v > 0 else 'D'; larg, alto = (r[2] - r[0]), (r[3] - r[1]); K = BO.K; cab = Cabelo()
    ff = None if quais else subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s {larg}x{alto} -r 30 -i - -c:v libx264 -crf 15 -preset veryfast -pix_fmt yuv420p -movflags +faststart {sai}'.split(), stdin=subprocess.PIPE); fotos = []; s.erro = {}
    for i in range(max(quais) + 1 if quais else n):
        q.e['cadeira']['z'] = float(cad[i]); mechas = cab.passo(P[i], G[i], q)
        if quais and i not in quais: continue
        f, mesa, enc, _, baixo = BO.palco(P[i], q, r); na = lambda p: (tela(p) - [r[0], r[1]] + .5) * K - .5; H, W = f.shape[:2]
        for nivel, pecas in enumerate(s.pinta(P[i], G[i], na, K, (lado(L[i][0]), lado(L[i][1])), mechas, baixo, q)):
            if not pecas: continue
            sup = skia.Surface(W, H); cv = sup.getCanvas(); cv.clear(0); [p.desenha(cv, pt) for p, pt in pecas]; im = sup.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType, alphaType=skia.kPremul_AlphaType).astype(f32); v = 1 - enc if nivel else (1 - mesa) * (1 - enc); f = f * (1 - im[..., 3:] / 255 * v) + im[..., :3] * f32(LUZ) * v
        f = f.clip(0, 255).astype(np.uint8)
        if raio_x: s.confere(P[i], G[i], na, i, (H, W)); s.erro[i, 'saia bateu'] = round(s.bateu, 1); f = np.hstack([f, s.desenha_x(f, P[i], G[i], na)])
        o = cv2.resize(f, None, fx=1 / K, fy=1 / K, interpolation=cv2.INTER_AREA)
        if ff: ff.stdin.write(o.tobytes()); ultimo = o
        else: fotos.append(o)
    if ff: [ff.stdin.write(ultimo.tobytes()) for _ in range(fim)]; ff.stdin.close(); ff.wait(); return s
    return s, fotos
if __name__ == '__main__': filme(sys.argv[1], sys.argv[2])
