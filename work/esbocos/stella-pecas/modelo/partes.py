"""O MODELO DELA (dono 22/12 22:41: "o que eu queria era ter o MODELO dela em perfeito estado, e dali poder fazer quantas animacoes a gente quiser").
As partes sao pintadas INTEIRAS pelo Flow, de graca (dono 22:45: "pq em vez de recortar voce ja nao pede ao google flow TODAS as partes?"); a figura inteira do mesmo angulo (desenhos/em-pe) so diz o tamanho e o lugar de cada uma.
   python3 partes.py     -> encaixa e guarda <angulo>.npz; mostra a montada ao lado da original"""
import cv2, numpy as np, pathlib
A = pathlib.Path(__file__).parent; f32 = np.float32; K = 1.535   # um ponto da figura inteira = 1,535 da folha das partes
NOMES = ['costas', 'saia', 'cabeca', 'tronco', 'pernaD', 'pernaE', 'bracoD', 'bracoE']; X0 = dict(costas=498, saia=1770, cabeca=112, tronco=951, pernaD=2439, pernaE=2205, bracoD=1526, bracoE=1267)
def solta(J):   # tira do fundo cinza: so o que o fundo alcanca por fora (e os buracos lisos) e fundo; a prata do cabelo, quase da mesma cor, fica
    J = J.astype(f32); d = np.abs(J - 205).max(2); fundo = np.zeros(d.shape, np.uint8); n, l, s, c = cv2.connectedComponentsWithStats((d < 26).astype(np.uint8), connectivity=4); fundo[l == 1 + np.argmax(s[1:, 4])] = 1   # a linha escura fecha cada parte
    n, l, s, c = cv2.connectedComponentsWithStats((cv2.GaussianBlur(d, (0, 0), 1) < 7).astype(np.uint8), connectivity=4)
    for i in range(1, n):
        if 70 < s[i, 4] < 20000 and np.abs(np.median(J[l == i], 0) - 205).max() < 4 and J[l == i].std(0).max() < 3.5: fundo[cv2.dilate((l == i).astype(np.uint8), np.ones((3, 3))) > 0] = 1
    dentro = 1 - fundo; n, l, s, c = cv2.connectedComponentsWithStats(dentro); P = {}
    for i in np.argsort(-s[1:, 4])[:8] + 1:
        k = min(X0, key=lambda q: abs(X0[q] - s[i, 0])); x, y, w, h = s[i, 0] - 6, s[i, 1] - 6, s[i, 2] + 12, s[i, 3] + 12; m = (cv2.GaussianBlur((l[y:y + h, x:x + w] == i).astype(f32), (0, 0), 1.7) > .5).astype(np.uint8); q = J[y:y + h, x:x + w]
        miolo = cv2.erode(m, np.ones((3, 3), np.uint8), iterations=2); cor = cv2.inpaint(q.astype(np.uint8), 1 - miolo, 3, cv2.INPAINT_TELEA).astype(f32); cor = np.where(miolo[..., None] > 0, q, np.minimum(cor, cv2.erode(cor, np.ones((5, 5))) * .9))
        P[k] = (cor, cv2.GaussianBlur(np.clip(cv2.GaussianBlur(m.astype(f32), (0, 0), 1.6) * 2.2 - .95, 0, 1), (0, 0), .5))
    return P
PERTO = dict(costas=(614, 79), saia=(605, 650), cabeca=(635, 75), tronco=(649, 368), pernaD=(753, 787), pernaE=(648, 794), bracoD=(836, 398), bracoE=(560, 398))   # onde procurar (pontos da figura inteira x K)
def encaixa(P, I):   # o lugar de cada parte: onde ela mais se parece com a figura inteira
    a = I[..., 3:].astype(f32) / 255; F = cv2.resize(I[..., :3].astype(f32) * a + 205 * (1 - a), None, fx=K, fy=K, interpolation=cv2.INTER_CUBIC); o = {}
    for k, (c, al) in P.items():
        ve = al.copy(); h, w = al.shape   # so compara com o que aparece na figura inteira
        if k.startswith('perna'): ve[:int(h * .30)] = 0
        if k == 'costas': ve[:, int(w * .18):int(w * .80)] = 0; ve[:int(h * .35)] = 0
        if k == 'tronco': ve[:int(h * .3)] = 0
        if k == 'cabeca': ve[int(h * .78):] = 0
        if k == 'bracoE': ve[:int(h * .3)] = 0; ve[:, int(w * .75):] = 0
        if k == 'saia': ve[:int(h * .5)] = 0
        if k == 'bracoE': o[k] = (556, 405, .98, 0); continue   # quase todo escondido pelo tronco e pela saia: medido no ombro e na mao
        m = (None,); X, Y = PERTO[k]
        for e in np.arange(.97, 1.011, .01):
            t = cv2.resize(c, None, fx=e, fy=e, interpolation=cv2.INTER_AREA); v = cv2.resize(ve, (t.shape[1], t.shape[0])); R = cv2.matchTemplate(F, t, cv2.TM_SQDIFF, mask=np.dstack([v] * 3)) / v.sum(); R[~np.isfinite(R)] = 1e9; L = np.full_like(R, 1e9); f = (slice(max(Y - 45, 0), Y + 45), slice(max(X - 45, 0), X + 45)); L[f] = R[f]; R = L; _, _, p, _ = cv2.minMaxLoc(R)
            if m[0] is None or R[p[1], p[0]] < m[0]: m = (R[p[1], p[0]], e, p)
        o[k] = (m[2][0], m[2][1], m[1], round(float(m[0]) ** .5 / 3 ** .5, 1))
    return o, F
ORDEM = ['costas', 'bracoE', 'pernaE', 'pernaD', 'saia', 'gola', 'pescoco', 'tronco', 'bracoD', 'cabeca', 'fecha']   # de tras para a frente
def area(p, hw): m = np.zeros((hw[0] * 4, hw[1] * 4), np.uint8); cv2.fillPoly(m, [np.int32(np.array(p, f32) * 4)], 255); return cv2.GaussianBlur(cv2.resize(m, (hw[1], hw[0]), interpolation=cv2.INTER_AREA).astype(f32) / 255, (0, 0), .6)
def separa(P):   # o pescoco sai da cabeca e fica ENTRE as costas e a frente da gola
    c, a = P['cabeca']; hw = a.shape; d = lambda p: [(x - 106, y - 395) for x, y in p]
    n = area(d([(230, 691), (250, 683), (270, 674), (286, 665), (286, 683), (278, 703), (275, 720), (279, 732), (285, 739), (275, 757), (271, 770), (272, 786), (225, 792), (188, 780), (186, 745), (190, 721), (224, 716), (228, 700)]), hw); vale = cv2.erode((n * a > .9).astype(np.uint8), np.ones((3, 3), np.uint8))
    todo = area(d([(226, 655), (226, 700), (223, 718), (196, 724), (194, 745), (204, 768), (228, 780), (262, 779), (300, 772), (306, 745), (304, 712), (290, 700), (290, 640), (250, 640)]), hw); P['pescoco'] = (cv2.inpaint(c.astype(np.uint8), 1 - vale, 4, cv2.INPAINT_TELEA).astype(f32), todo); P['cabeca'] = (c, a * (1 - n))
    c, a = P['tronco']; P['gola'] = (c, a); b = area([(x - 945, y + 330 - 383) for x, y in [(1046, 107), (1041, 90), (1046, 70), (1078, 56), (1116, 56), (1122, 72), (1105, 90), (1076, 106), (1056, 114)]], a.shape); P['tronco'] = (c, a * (1 - b)); return P
if __name__ == '__main__':
    P = solta(cv2.imread(str(A / 'frente34-partes.png'))); np.set_printoptions(suppress=True); o, F = encaixa(P, cv2.imread(str(A.parent / 'desenhos/em-pe/frente34.png'), -1)); C = np.full_like(F, 205); print({k: v for k, v in o.items()})
    P = separa(P); o['pescoco'] = o['cabeca']; o['gola'] = o['tronco']; o['saia'] = (o['saia'][0], o['saia'][1], o['saia'][2], 0); G = {}
    for k in ORDEM[:-1]:
        c, a = P[k]; x, y, e, _ = o[k]; M = np.float32([[e, 0, x], [0, e, y]]); s = (F.shape[1], F.shape[0]); c = cv2.warpAffine(c, M, s, flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); a = cv2.warpAffine(a, M, s); G[k] = np.dstack([c, a * 255]).clip(0, 255).astype(np.uint8); a = a[..., None]; C = C * (1 - a) + c * a
    fe = G['cabeca'].copy(); yy, xx = np.mgrid[:fe.shape[0], :fe.shape[1]].astype(f32); som = fe[..., :3].astype(f32)
    for x, y, r1, r2 in ((711, 272, 25, 26), (799, 271, 29, 27)):   # a palpebra, enquanto o Flow nao pinta a dela
        e = np.clip((1 - ((xx - x) / r1) ** 2 - ((yy - y) / r2) ** 2) * 5, 0, 1); som = som * (1 - e[..., None]) + np.array([213, 229, 252], f32) * e[..., None]; L = np.zeros((fe.shape[0], fe.shape[1]), np.uint8); cv2.ellipse(L, (int(x * 16), int((y - 2) * 16)), (int((r1 - 2) * 16), 13 * 16), 0, 12, 168, 255, 4, cv2.LINE_AA, 4); L = cv2.GaussianBlur(L, (0, 0), .6)[..., None] / 255.; som = som * (1 - L) + np.array([66, 48, 58], f32) * L
    G['fecha'] = np.dstack([som.clip(0, 255), fe[..., 3]]).astype(np.uint8)
    np.savez_compressed(A / 'frente34.npz', **G); r = lambda q: q[60:1510, 530:1040]
    cv2.imwrite('/tmp/s3/cenas/monta.png', np.hstack([r(F), r(C), (np.abs(r(F) - r(C))).clip(0, 255)]).astype(np.uint8))
