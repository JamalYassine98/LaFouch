"""O MANEQUIM DO ESQUELETO DENTRO DO QUARTO COMO ELE ESTA (isola/sala.py): para ver a pose e o movimento antes de vestir. O que e solido mora em hitbox.py. Nao e o desenho dela."""
import sys, pathlib, cv2, numpy as np
A = pathlib.Path(__file__).resolve().parent; sys.path[:0] = [str(A.parent / 'isola'), str(A)]
import sala as S; from pontas import tela, f as FOCO
f32 = np.float32; U = .518 / 1.45; K = 2; CAM = np.array([0, 1., 0]); PELE, BLUSA, SAIA, CABELO, MEIA = (188, 214, 246), (214, 228, 238), (92, 62, 44), (214, 206, 206), (238, 236, 236)
def corpo(P, G):   # bolas ao longo dos ossos: cada grupo e um pedaco dela, com o raio em metros dela, MEDIDO no desenho dela (costas34d-partes.png)
    B = {}; faz = lambda n, a, b, ra, rb, c: B.__setitem__(n, [(a * (1 - t) + b * t, (ra * (1 - t) + rb * t) * U, c) for t in np.linspace(0, 1, 30)]); q = (P[67] + P[72]) / 2; H = P[6] * .35 + P[7] * .65; fr = G @ np.array([0, 0, 1.]); ci = np.array([0, U, 0])
    for l, (o, c, p, m), (h, k, t, d) in (('E', (12, 13, 14, 26), (67, 68, 69, 70)), ('D', (40, 41, 42, 54), (72, 73, 74, 75))):
        faz('braco ' + l, P[o], P[c], .049, .045, BLUSA); faz('antebraco ' + l, P[c], P[p], .048, .040, BLUSA); faz('mao ' + l, P[p], P[m], .028, .026, PELE); faz('coxa ' + l, P[h], P[k], .085, .06, SAIA); faz('joelho ' + l, P[h] * .2 + P[k] * .8, P[k], .057, .053, PELE); faz('canela ' + l, P[k], P[t], .052, .036, PELE); faz('meia ' + l, P[k] * .45 + P[t] * .55, P[t], .046, .038, MEIA); faz('pe ' + l, P[t] - (P[d] - P[t]) * .22 - ci * .026, P[d] + (P[d] - P[t]) * .05, .042, .032, MEIA)
    faz('barriga', q, P[3], .115, .095, BLUSA); faz('quadril', q, q + ci * .04, .12, .11, SAIA); faz('ombros', P[12] * .6 + P[40] * .4, P[40] * .6 + P[12] * .4, .08, .08, BLUSA); faz('pescoco', P[4], P[6], .04, .05, PELE)
    B['cabelo'] = [(H, .125 * U, CABELO)]; B['rosto'] = [(H + fr * .045 * U - ci * .03, .098 * U, PELE)]; B['nariz'] = [(H + fr * .142 * U - ci * .04, .016 * U, (150, 170, 235))]; B['lua'] = [(H + G @ np.array([1., 0, 0]) * .118 * U + ci * .03, .03 * U, (90, 200, 245))]; return B   # a lua, do lado esquerdo dela, mostra para onde a cabeca virou
ENCOSTO = [(1006, 790), (1015, 762), (1050, 746), (1132, 704), (1138, 740), (1106, 862), (1096, 912), (984, 912)]   # o pedaco da cadeira que fica entre ela e nos (o assento fica embaixo dela)
_z = np.load(S.D / 'quarto/pecas.npz'); MESA = np.zeros((S.H, S.W), f32); _y, _x = int(_z['mesa.y']), int(_z['mesa.x']); MESA[_y:_y + _z['mesa.a'].shape[0], _x:_x + _z['mesa.a'].shape[1]] = _z['mesa.a']
def mascara(n, d): a = S.Z[n + '.a']; o = np.zeros((S.H, S.W), f32); x, y = int(S.Z[n + '.x']), int(S.Z[n + '.y']); o[y:y + a.shape[0], x:x + a.shape[1]] = a; return cv2.warpAffine(o, f32(d), (S.W, S.H))
def palco(P, q, r):   # o quarto cortado, o que a mesa e o encosto tapam, e a sombra dos pes: o mesmo para o manequim e para ela
    T, _ = q.ve(); oc = cv2.warpAffine(MESA, S.anda((.68, -.9), q.e['mesa']['x'], q.e['mesa']['z']), (S.W, S.H)); c = q.e['cadeira']; d = f32(S.onde_cadeira(c['z'], c['x'])); e = np.zeros((S.H, S.W), np.uint8); cv2.fillPoly(e, [np.int32(cv2.transform(f32(ENCOSTO)[None], d)[0])], 1); enc = mascara('cadeira', d) * e; x0, y0, x1, y1 = r; g = lambda i: cv2.resize(i[y0:y1, x0:x1], None, fx=K, fy=K, interpolation=cv2.INTER_CUBIC); f, mesa, enc = g(T), g(oc)[..., None], g(enc)[..., None]; m = f32(q.mesa()); na = lambda p: ((tela(p) - [x0, y0] + .5) * K - .5)
    so = np.zeros(f.shape[:2], f32); [cv2.ellipse(so, tuple(int(v) for v in na((P[a] + P[b]) / 2 * [1, 0, 1])), (46, 18), 0, 0, 360, 1., -1) for a, b in ((69, 70), (74, 75))]; f = f * (1 - (cv2.GaussianBlur(so, (0, 0), 9) * .55)[..., None] * (1 - mesa))
    tapa = P[0][2] < q.cadeira()[2][1] and P[0][0] < q.cadeira()[1][0] + .16; return f, mesa, enc * tapa, na, lambda p: p[1] < .232 and p[2] < m[:, 1].max() + .004 and m[:, 0].min() - .2 < p[0] < m[:, 0].max() + .01   # o ultimo: este ponto esta debaixo do tampo?
def cena(P, G, q, r=(560, 330, 1560, 902)):   # o quarto, com o manequim dentro
    f, mesa, enc, na, baixo = palco(P, q, r); B = corpo(P, G)
    for sob in (True, False):
        c_, a = f.copy(), np.zeros(f.shape[:2], np.uint8)
        for gr in sorted(B.values(), key=lambda g: -np.mean([np.linalg.norm(b[0] - CAM) for b in g])):
            for ext in (2.5, 0):
                for p, ra, cor in gr:
                    if baixo(p) != sob: continue
                    o = tuple(int(v * 16) for v in na(p)); rr = int((ra * FOCO / np.linalg.norm(p - CAM) * K + ext) * 16); cv2.circle(c_, o, rr, tuple(v * (.4 if ext else 1) for v in cor), -1, cv2.LINE_AA, 4); cv2.circle(a, o, rr, 255, -1, cv2.LINE_AA, 4)
        a = (a / 255.)[..., None] * (1 - (mesa if sob else 0)) * (1 - enc); f = f * (1 - a) + c_ * a
    return f.clip(0, 255).astype(np.uint8)
def guias(poses, pasta):   # uma imagem 16:9 por pose, no quarto como ele esta naquela hora: serve de guia para a pintura dela
    d = np.load(poses); Q = U * .73; q = S.Quarto(); q.acomoda('copo', 'Stella', 'as cores para desenhar', na_mesa=True); ix = [0] + list(range(2, len(d['q']) - 3)); L = [(d['P'][i] * Q, d['G'][i]) for i in ix]
    g = np.load(A / 'gravacoes/reto.npz'); p = g['posed_joints'][69].astype(float); h = np.radians(108); R = np.array([[np.cos(h), 0, np.sin(h)], [0, 1, 0], [-np.sin(h), 0, np.cos(h)]]); L.append((((p - p[0] * [1, 0, 1]) @ R.T) * Q + [1.02, 0, -.775], R @ g['global_rot_mats'][69][6])); L.append((d['P'][-1] * Q, d['G'][-1])); vazio = {}
    for k, (P, G) in enumerate(L):
        if k == 3: q.muda('cadeira', 'Stella', 'empurrou a mesa', z=float(d['recua']))
        r = VISTA[k > 9]; cv2.imwrite('%s/guia-%02d.jpg' % (pasta, k + 1), cv2.resize(cena(P, G, q, r), (1600, 900), interpolation=cv2.INTER_AREA), [1, 90])
VISTA = [(560, 339, 1560, 902), (444, 250, 1604, 902)]   # perto (na mesa) e longe (o caminho e a janela)
if __name__ == '__main__': guias(sys.argv[1], sys.argv[2])
