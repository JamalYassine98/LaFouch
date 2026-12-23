"""O MODELO DELA (dono 22/12 22:41: "o que eu queria era ter o MODELO dela em perfeito estado, e dali poder fazer quantas animacoes a gente quiser").
As partes sao pintadas INTEIRAS pelo Flow, de graca (dono 22:45: "pq em vez de recortar voce ja nao pede ao google flow TODAS as partes?"); a figura inteira do mesmo angulo (desenhos/em-pe) so diz o tamanho e o lugar de cada uma.
   python3 partes.py     -> encaixa e guarda <angulo>.npz; mostra a montada ao lado da original"""
import cv2, numpy as np, pathlib
A = pathlib.Path(__file__).parent; f32 = np.float32; K = 1.535   # um ponto da figura inteira = 1,535 da folha das partes
NOMES = ['costas', 'saia', 'cabeca', 'tronco', 'pernaD', 'pernaE', 'bracoD', 'bracoE']; X0 = dict(costas=498, saia=1770, cabeca=112, tronco=951, pernaD=2439, pernaE=2205, bracoD=1526, bracoE=1267)
def recorta(J, quantas):   # tira do fundo liso as maiores partes: (x, y, cor, quanto cobre). A linha escura fecha cada uma; a prata do cabelo, quase da cor do fundo, fica
    J = J.astype(f32); bg = np.median(J.reshape(-1, 3), 0); d = np.abs(J - bg).max(2); fundo = np.zeros(d.shape, np.uint8); n, l, s, c = cv2.connectedComponentsWithStats((d < 26).astype(np.uint8), connectivity=4); fundo[l == 1 + np.argmax(s[1:, 4])] = 1
    n, l, s, c = cv2.connectedComponentsWithStats((cv2.GaussianBlur(d, (0, 0), 1) < 7).astype(np.uint8), connectivity=4)
    for i in range(1, n):
        if not (28 < s[i, 4] < 20000 and np.abs(np.median(J[l == i], 0) - bg).max() < 4 and J[l == i].std(0).max() < 5): continue
        v = (l == i).astype(np.uint8); cerca = (cv2.dilate(v, np.ones((19, 19))) > 0) & (cv2.dilate(v, np.ones((5, 5))) == 0); ys, xs = np.where(v); an = np.arctan2(*(np.stack(np.where(cerca & (d > 62)), 0) - np.array([[ys.mean()], [xs.mean()]]))); volta = len(np.unique((an * 18 / np.pi).astype(int))) / 36
        if volta > .72: fundo[(cv2.dilate((l == i).astype(np.uint8), np.ones((9, 9))) > 0) & (d < 60)] = 1   # os vaos entre as mechas, ate a linha
    n, l, s, c = cv2.connectedComponentsWithStats(1 - fundo); o = []
    for i in np.argsort(-s[1:, 4])[:quantas] + 1:
        x, y, w, h = max(s[i, 0] - 6, 0), max(s[i, 1] - 6, 0), s[i, 2] + 12, s[i, 3] + 12; m = (cv2.GaussianBlur((l[y:y + h, x:x + w] == i).astype(f32), (0, 0), 1.7) > .5).astype(np.uint8); q = J[y:y + h, x:x + w]
        miolo = cv2.erode(m, np.ones((3, 3), np.uint8), iterations=2); cor = cv2.inpaint(q.astype(np.uint8), 1 - miolo, 3, cv2.INPAINT_TELEA).astype(f32); cor = np.where(miolo[..., None] > 0, q, np.minimum(cor, cv2.erode(cor, np.ones((5, 5))) * .9))
        o.append((x, y, cor, cv2.GaussianBlur(np.clip(cv2.GaussianBlur(m.astype(f32), (0, 0), 1.6) * 2.2 - .95, 0, 1), (0, 0), .5)))
    return sorted(o, key=lambda v: v[0])
solta = lambda J: {min(X0, key=lambda q: abs(X0[q] - x - 6)): (c, a) for x, y, c, a in recorta(J, 8)}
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
ORDEM = ['costas', 'bracoE', 'pernaE', 'pernaD', 'saia', 'gola', 'pescoco', 'tronco', 'bracoD', 'cabeca']   # de tras para a frente
def area(p, hw): m = np.zeros((hw[0] * 4, hw[1] * 4), np.uint8); cv2.fillPoly(m, [np.int32(np.array(p, f32) * 4)], 255); return cv2.GaussianBlur(cv2.resize(m, (hw[1], hw[0]), interpolation=cv2.INTER_AREA).astype(f32) / 255, (0, 0), .6)
def separa(P):   # o pescoco sai da cabeca e fica ENTRE as costas e a frente da gola
    c, a = P['cabeca']; hw = a.shape; d = lambda p: [(x - 106, y - 395) for x, y in p]
    n = area(d([(230, 691), (250, 683), (270, 674), (286, 665), (286, 683), (278, 703), (275, 720), (279, 732), (285, 739), (275, 757), (271, 770), (272, 786), (225, 792), (188, 780), (186, 745), (190, 721), (224, 716), (228, 700)]), hw); vale = cv2.erode((n * a > .9).astype(np.uint8), np.ones((3, 3), np.uint8))
    todo = area(d([(226, 655), (226, 700), (223, 718), (196, 724), (194, 745), (204, 768), (228, 780), (262, 779), (300, 772), (306, 745), (304, 712), (290, 700), (290, 640), (250, 640)]), hw); P['pescoco'] = (cv2.inpaint(c.astype(np.uint8), 1 - vale, 4, cv2.INPAINT_TELEA).astype(f32), todo); P['cabeca'] = (c, a * (1 - n))
    c, a = P['tronco']; P['gola'] = (c, a); b = area([(x - 945, y + 330 - 383) for x, y in [(1046, 107), (1041, 90), (1046, 70), (1078, 56), (1116, 56), (1122, 72), (1105, 90), (1076, 106), (1056, 114)]], a.shape); P['tronco'] = (c, a * (1 - b)); return P
if __name__ == '__main__':
    P = solta(cv2.imread(str(A / 'frente34-partes.png'))); np.set_printoptions(suppress=True); o, F = encaixa(P, cv2.imread(str(A.parent / 'desenhos/em-pe/frente34.png'), -1)); C = np.full_like(F, 205); print({k: v for k, v in o.items()})
    P = separa(P); o['pescoco'] = o['cabeca']; o['gola'] = o['tronco']; o['saia'] = (o['saia'][0], o['saia'][1], o['saia'][2], 0); G = {}
    for k in ORDEM:
        c, a = P[k]; x, y, e, _ = o[k]; M = np.float32([[e, 0, x], [0, e, y]]); s = (F.shape[1], F.shape[0]); c = cv2.warpAffine(c, M, s, flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); a = cv2.warpAffine(a, M, s); G[k] = np.dstack([c, a * 255]).clip(0, 255).astype(np.uint8); a = a[..., None]; C = C * (1 - a) + c * a
    np.savez_compressed(A / 'frente34.npz', **G); r = lambda q: q[60:1510, 530:1040]
    cv2.imwrite('/tmp/s3/cenas/monta.png', np.hstack([r(F), r(C), (np.abs(r(F) - r(C))).clip(0, 255)]).astype(np.uint8))
