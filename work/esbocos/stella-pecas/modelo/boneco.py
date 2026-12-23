"""O MANEQUIM DO ESQUELETO DENTRO DO QUARTO COMO ELE ESTA (isola/sala.py): para ver a pose parada antes do video, e para provar que nada atravessa nada. Nao e o desenho dela."""
import sys, pathlib, cv2, numpy as np
A = pathlib.Path(__file__).resolve().parent; sys.path[:0] = [str(A.parent / 'isola'), str(A)]
import sala as S; import fisica as F; from pontas import tela, f as FOCO
f32 = np.float32; U = .518 / 1.45; K = 2; CAM = np.array([0, 1., 0]); PELE, BLUSA, SAIA, CABELO, MEIA = (188, 214, 246), (214, 228, 238), (92, 62, 44), (214, 206, 206), (238, 236, 236)
def corpo(P, G):   # bolas ao longo dos ossos: cada grupo e um pedaco dela, com o raio em metros dela
    B = {}; faz = lambda n, a, b, ra, rb, c: B.__setitem__(n, [(a * (1 - t) + b * t, (ra * (1 - t) + rb * t) * U, c) for t in np.linspace(0, 1, 30)]); q = (P[67] + P[72]) / 2; H = P[6] * .35 + P[7] * .65; fr = G @ np.array([0, 0, 1.]); ci = np.array([0, U, 0])
    for l, (o, c, p, m), (h, k, t, d) in (('E', (12, 13, 14, 24), (67, 68, 69, 70)), ('D', (40, 41, 42, 52), (72, 73, 74, 75))):
        faz('braco ' + l, P[o], P[c], .045, .042, BLUSA); faz('antebraco ' + l, P[c], P[p], .042, .036, BLUSA); faz('mao ' + l, P[p], P[m], .03, .025, PELE); faz('coxa ' + l, P[h], P[k], .085, .06, SAIA); faz('joelho ' + l, P[h] * .2 + P[k] * .8, P[k], .057, .053, PELE); faz('canela ' + l, P[k], P[t], .052, .036, PELE); faz('meia ' + l, P[k] * .45 + P[t] * .55, P[t], .046, .038, MEIA); faz('pe ' + l, P[t], P[d], .038, .03, MEIA)
    faz('barriga', q, P[3], .115, .095, BLUSA); faz('quadril', q, q + ci * .04, .12, .11, SAIA); faz('ombros', P[12] * .6 + P[40] * .4, P[40] * .6 + P[12] * .4, .08, .08, BLUSA); faz('pescoco', P[4], P[6], .04, .05, PELE)
    B['cabelo'] = [(H, .125 * U, CABELO)]; B['rosto'] = [(H + fr * .045 * U - ci * .03, .098 * U, PELE)]; B['nariz'] = [(H + fr * .142 * U - ci * .04, .016 * U, (150, 170, 235))]; B['lua'] = [(H + G @ np.array([1., 0, 0]) * .118 * U + ci * .03, .03 * U, (90, 200, 245))]; return B   # a lua, do lado esquerdo dela, mostra para onde a cabeca virou
ENCOSTO = [(1006, 790), (1015, 762), (1050, 746), (1132, 704), (1138, 740), (1106, 862), (1096, 912), (984, 912)]   # o pedaco da cadeira que fica entre ela e nos (o assento fica embaixo dela)
def atravessa(B, q, senta):   # tudo o que entra num movel: (parte, movel, quantos cm)
    m, c = f32(q.mesa()), f32(q.cadeira()); den = lambda P, o: cv2.pointPolygonTest(o * 1000, (float(P[0]) * 1000, float(P[2]) * 1000), True) / 1000; r_ = {}
    def acha(n, movel, d):
        if d / U * 100 > r_.get((n, movel), 1.): r_[n, movel] = round(d / U * 100, 1)
    for n, g in B.items():
        for P, r, _ in g:
            if .205 < P[1] + r and P[1] - r < .24: acha(n, 'tampo da mesa', min(r + den(P, m), P[1] + r - .205, .24 - P[1] + r))
            if P[1] - r < .21: [acha(n, 'pe da mesa', r + .006 - np.hypot(*(P[[0, 2]] - p))) for p in m]
            if not senta and P[1] - r < .135: acha(n, 'cadeira', min(r + den(P, c), .135 - P[1] + r))
            for o, (tp, h) in {'estante': (0, .1463), 'cama': (0, .12), 'vaso': (0, .12)}.items():
                if P[1] - r < h: acha(n, o, min(r + den(P, F.FIXOS[o]), h - P[1] + r))
            if P[1] - r < -.004: acha(n, 'chao', r - P[1] - .015 * U)
    return r_
_z = np.load(S.D / 'quarto/pecas.npz'); MESA = np.zeros((S.H, S.W), f32); _y, _x = int(_z['mesa.y']), int(_z['mesa.x']); MESA[_y:_y + _z['mesa.a'].shape[0], _x:_x + _z['mesa.a'].shape[1]] = _z['mesa.a']
def mascara(n, d): a = S.Z[n + '.a']; o = np.zeros((S.H, S.W), f32); x, y = int(S.Z[n + '.x']), int(S.Z[n + '.y']); o[y:y + a.shape[0], x:x + a.shape[1]] = a; return cv2.warpAffine(o, f32(d), (S.W, S.H))
def cena(P, G, q, r=(560, 330, 1560, 902)):   # o quarto, com ela dentro: a mesa tapa o que esta embaixo dela, o encosto tapa o que esta atras dele
    T, _ = q.ve(); oc = cv2.warpAffine(MESA, S.anda((.68, -.9), q.e['mesa']['x'], q.e['mesa']['z']), (S.W, S.H)); c = q.e['cadeira']; d = f32(S.onde_cadeira(c['z'], c['x'])); e = np.zeros((S.H, S.W), np.uint8); cv2.fillPoly(e, [np.int32(cv2.transform(f32(ENCOSTO)[None], d)[0])], 1); enc = mascara('cadeira', d) * e; x0, y0, x1, y1 = r; g = lambda i: cv2.resize(i[y0:y1, x0:x1], None, fx=K, fy=K, interpolation=cv2.INTER_CUBIC); f, mesa, enc = g(T), g(oc)[..., None], g(enc)[..., None]; B = corpo(P, G); m = f32(q.mesa()); na = lambda p: ((tela(p) - [x0, y0] + .5) * K - .5)
    so = np.zeros(f.shape[:2], f32); [cv2.ellipse(so, tuple(int(v) for v in na((P[a] + P[b]) / 2 * [1, 0, 1])), (46, 18), 0, 0, 360, 1., -1) for a, b in ((69, 70), (74, 75))]; f = f * (1 - (cv2.GaussianBlur(so, (0, 0), 9) * .55)[..., None] * (1 - mesa))
    atras_enc = P[0][2] < q.cadeira()[2][1] and P[0][0] < q.cadeira()[1][0] + .16
    baixo = lambda p: p[1] < .232 and p[2] < m[:, 1].max() + .004 and m[:, 0].min() - .2 < p[0] < m[:, 0].max() + .01
    for sob in (True, False):
        c_, a = f.copy(), np.zeros(f.shape[:2], np.uint8)
        for gr in sorted(B.values(), key=lambda g: -np.mean([np.linalg.norm(b[0] - CAM) for b in g])):
            for ext in (2.5, 0):
                for p, ra, cor in gr:
                    if baixo(p) != sob: continue
                    o = tuple(int(v * 16) for v in na(p)); rr = int((ra * FOCO / np.linalg.norm(p - CAM) * K + ext) * 16); cv2.circle(c_, o, rr, tuple(v * (.4 if ext else 1) for v in cor), -1, cv2.LINE_AA, 4); cv2.circle(a, o, rr, 255, -1, cv2.LINE_AA, 4)
        a = (a / 255.)[..., None] * (1 - (mesa if sob else 0)) * (1 - (enc if atras_enc else 0)); f = f * (1 - a) + c_ * a
    return f.clip(0, 255).astype(np.uint8)
def guias(poses, pasta):   # uma imagem 16:9 por pose, no quarto como ele esta naquela hora: serve de guia para a pintura dela
    d = np.load(poses); Q = U * .73; q = S.Quarto(); q.acomoda('copo', 'Stella', 'as cores para desenhar', na_mesa=True); ix = [0] + list(range(2, len(d['q']) - 3)); L = [(d['P'][i] * Q, d['G'][i]) for i in ix]
    g = np.load(A / 'gravacoes/reto.npz'); p = g['posed_joints'][69].astype(float); h = np.radians(108); R = np.array([[np.cos(h), 0, np.sin(h)], [0, 1, 0], [-np.sin(h), 0, np.cos(h)]]); L.append((((p - p[0] * [1, 0, 1]) @ R.T) * Q + [1.02, 0, -.775], R @ g['global_rot_mats'][69][6])); L.append((d['P'][-1] * Q, d['G'][-1])); vazio = {}
    for k, (P, G) in enumerate(L):
        if k == 3: q.muda('cadeira', 'Stella', 'empurrou a mesa', z=float(d['recua']))
        r = VISTA[k > 9]; cv2.imwrite('%s/guia-%02d.jpg' % (pasta, k + 1), cv2.resize(cena(P, G, q, r), (1600, 900), interpolation=cv2.INTER_AREA), [1, 90])
VISTA = [(560, 339, 1560, 902), (444, 250, 1604, 902)]   # perto (na mesa) e longe (o caminho e a janela)
if __name__ == '__main__': guias(sys.argv[1], sys.argv[2])
