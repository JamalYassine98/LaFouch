"""AS COISAS EM OUTRO ESTADO (Flow, imagem, 0 credito, 23/12): cama aberta e sem nada, mesa limpa, caderno fechado, cadeira virada para a janela. Cada pintura foi feita em cima da do quarto;
aqui ela volta para o lugar certo (posicao e cor medidas contra a mesma pintura sem mudanca) e vira peca.   python3 encaixa.py -> ../estados.npz"""
import cv2, numpy as np, pathlib
A = pathlib.Path(__file__).resolve().parent; f32 = np.float32; R = cv2.imread(str(A.parents[2] / 'isola/R.png')); H, W = R.shape[:2]; le = lambda n: cv2.imread(str(A / (n + '.jpg')))
def onde(i):   # do desenho para o quarto
    s = cv2.SIFT_create(6000); a, da = s.detectAndCompute(cv2.cvtColor(i, 6), None); b, db = s.detectAndCompute(cv2.cvtColor(R, 6), None); m = [p for p, q in cv2.BFMatcher().knnMatch(da, db, k=2) if p.distance < .72 * q.distance]
    M, k = cv2.estimateAffine2D(f32([a[p.queryIdx].pt for p in m]), f32([b[p.trainIdx].pt for p in m]), ransacReprojThreshold=1.2); r = np.linalg.norm((np.c_[f32([a[p.queryIdx].pt for p in m]), np.ones(len(m))] @ M.T) - f32([b[p.trainIdx].pt for p in m]), axis=1)[k[:, 0] > 0]; print(' encaixe', k.sum(), 'pontos, erro', r.mean().round(2), 'escala', M[0, 0].round(3)); return M
def leva(i, M): return cv2.warpAffine(i.astype(f32), M, (W, H), flags=cv2.INTER_AREA if 0 else cv2.INTER_LINEAR), cv2.warpAffine(np.ones(i.shape[:2], f32), M, (W, H))
def macio(i): return cv2.GaussianBlur(i.astype(f32), (0, 0), .55)
g = lambda i, s: cv2.GaussianBlur(i, (0, 0), s); Z = np.load(A.parent / 'pecas.npz'); o = {}; r = R.astype(f32)
def cor(i, v):   # a cor do quarto: medida so onde nada mudou
    d = np.abs(g(i, 1.5) - g(r, 1.5)).max(2); m = ((v > .99) & (cv2.dilate((d > 16).astype(np.uint8), np.ones((9, 9))) == 0)).astype(f32)[..., None]; q = g(r * m, 22) / np.maximum(g(i * m, 22), 1e-3); w = g(np.repeat(m, 3, 2), 22); k = np.where(w > .03, q, 1.); return (i * k).clip(0, 255)
P = {}
for base, nomes in (('mesa-0', ('mesa-limpa', 'caderno-fechado', 'cadeira-virada-a', 'cadeira-virada-b')), ('cama-0', ('cama-sem-nada', 'cama-aberta'))):
    print(base); M0 = onde(le(base)); P[base] = leva(macio(le(base)), M0)
    for n in nomes: print(n); I = le(n); i, v = leva(macio(I), onde(I) if n == 'cadeira-virada-b' else M0); P[n] = cor(i, v), v
P['mesa-0'] = cor(*P['mesa-0']), P['mesa-0'][1]
def guarda(n, c, a, s=None):   # uma peca: cor, forma e a sombra que ela faz no que esta embaixo
    m = (a > .004) | ((s.min(2) < .985) if s is not None else False); ys, xs = np.where(m); q = np.s_[max(ys.min() - 2, 0):ys.max() + 3, max(xs.min() - 2, 0):xs.max() + 3]; o[n + '.x'], o[n + '.y'] = q[1].start, q[0].start; o[n + '.cor'] = c[q].clip(0, 255).astype(np.uint8); o[n + '.a'] = a[q].astype(f32); o[n + '.s'] = (s if s is not None else np.ones_like(r))[q].astype(f32)
def poli(p): m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [np.int32(np.array(p) * 8)], 255, cv2.LINE_AA, 3); return m / f32(255)
def maior(m): k, L, st, _ = cv2.connectedComponentsWithStats(m.astype(np.uint8)); return (L == 1 + st[1:, 4].argmax()).astype(np.uint8)
# o tampo limpo entra na mesa
V, L = P['mesa-0'][0], P['mesa-limpa'][0]; tampo = cv2.erode(poli([(706, 688), (965, 592), (1099, 684), (833, 806)]), np.ones((5, 5))); mudou = g(cv2.dilate((np.abs(g(V, 1) - g(L, 1)).max(2) > 9).astype(f32) * tampo, np.ones((9, 9))), 1.5)[..., None] * tampo[..., None]; guarda('tampo', L, mudou[..., 0])
# o caderno fechado, tirado de cima da mesa limpa
F = P['caderno-fechado'][0]; d = np.abs(F - L).max(2) * tampo; n = maior(cv2.morphologyEx((d > 30).astype(np.uint8), cv2.MORPH_CLOSE, np.ones((7, 7)))); c, _ = cv2.findContours(n, 0, 1); n = cv2.fillPoly(n, [cv2.convexHull(np.vstack(c))], 1); n = cv2.erode(n, np.ones((3, 3))); a = g(n.astype(f32), .7); s = g((F + 6) / (L + 6), 2).clip(.45, 1.); s = np.where((cv2.dilate(n, np.ones((25, 25))) > 0)[..., None], s, 1.); guarda('caderno-fechado', F, a, g(f32(s), 1.5))
# a cama nos outros estados: a pintura troca so em volta dela
cama = g(cv2.dilate(poli([(118, 640), (150, 640), (172, 700), (484, 594), (512, 596), (590, 684), (592, 800), (556, 812), (560, 800), (190, 902), (150, 902)]), np.ones((9, 9))), 3)
for n in ('cama-sem-nada', 'cama-aberta'): i, v = P[n]; m = cama * (g(cv2.dilate((np.abs(g(i, 1.2) - g(r, 1.2)).max(2) > 10).astype(f32), np.ones((15, 15))), 3)) * (v > .5); guarda(n, i, m)
# a cadeira virada: o contorno marcado na pintura e afinado pela cor
I = le('cadeira-virada-b'); p = np.array([(166, 216), (176, 212), (322, 288), (340, 306), (356, 344), (372, 341), (528, 424), (532, 440), (524, 454), (536, 628), (530, 636), (520, 632), (508, 470), (408, 540), (370, 752), (358, 758), (350, 750), (382, 545), (366, 542), (366, 554), (358, 559), (349, 555), (348, 540), (236, 478), (196, 650), (188, 656), (180, 650), (214, 462), (202, 430), (190, 330)]); m = np.zeros(I.shape[:2], np.uint8); cv2.fillPoly(m, [p], 1); G = np.where(cv2.erode(m, np.ones((9, 9))) > 0, 1, np.where(m > 0, 3, np.where(cv2.dilate(m, np.ones((9, 9))) > 0, 2, 0))).astype(np.uint8); cv2.grabCut(I, G, None, np.zeros((1, 65)), np.zeros((1, 65)), 5, cv2.GC_INIT_WITH_MASK); m = maior(((G == 1) | (G == 3)).astype(np.uint8)); m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((5, 5)))
Mb = onde(I); a = cv2.warpAffine(g(m.astype(f32), 1.), Mb, (W, H)); cv2.imwrite('/tmp/cv.png', np.hstack([I, (I * (g(m.astype(f32), 1.)[..., None]) + np.array([80, 200, 80]) * (1 - g(m.astype(f32), 1.)[..., None])).astype(np.uint8)])); np.savez_compressed('/tmp/virada.npz', a=a, i=P['cadeira-virada-b'][0]); guarda('cadeira-virada', P['cadeira-virada-b'][0], a)
np.savez_compressed(A.parent / 'estados.npz', **o); print({k: v.shape for k, v in o.items() if k.endswith('.a')})
prova = r * (1 - 0); 
def poe(T, n): x, y = o[n + '.x'], o[n + '.y']; a = o[n + '.a'][..., None]; q = np.s_[y:y + a.shape[0], x:x + a.shape[1]]; T[q] = T[q] * o[n + '.s'] * (1 - a) + o[n + '.cor'] * a
T1, T2 = r.copy(), r.copy(); poe(T1, 'cama-aberta'); poe(T1, 'tampo'); poe(T1, 'caderno-fechado'); poe(T2, 'cama-sem-nada'); poe(T2, 'tampo'); cv2.imwrite('/tmp/est.png', np.vstack([T1[560:902, 90:1130], T2[560:902, 90:1130]]))
