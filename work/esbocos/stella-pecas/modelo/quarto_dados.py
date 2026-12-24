"""O QUARTO MONTAVEL DELA NA OFICINA (dono 23/12 22:50: "coloca o quarto montável com hitbox lembra?"). Nada novo e pintado aqui: le o quarto montavel que ja existe (isola/sala.py: o quarto vazio, cada peca, os estados e a memoria), a camera (quarto3d/cam.npy), as hitboxes (corpos.py, estante.py).
Cada peca sai em duas folhas: ela (cor e forma) e a sombra que faz. Quem junta, mexe e confere e oficina/quarto.js.
   python3 quarto_dados.py   -> oficina/vazio.webp, peca-*.webp, sombra-*.webp, quarto.json"""
import sys, json, pathlib, numpy as np, cv2
A = pathlib.Path(__file__).resolve().parent; O_ = A / 'oficina'; sys.path[:0] = [str(A.parent / 'isola'), str(A.parent)]
import sala as SA, estante as ES; from pontas import M, f, C, D, chao, tela; from fisica import FIXOS; from corpos import CHAO, CORPOS; from PIL import Image
f32 = np.float32; H, W = SA.H, SA.W; CRU = np.load(D / 'quarto/pecas.npz'); EST = SA.EST; G2 = cv2.imread(str(D / 'quarto/quarto-2x.jpg')).astype(f32); G1 = cv2.resize(G2, (W, H), interpolation=cv2.INTER_AREA)
PE = 180   # a pintura corta a mesa e a cadeira na beirada de baixo: quem se mexe precisa do pe inteiro
def dobro(T):   # em dobro: onde a pintura em dobro que ja existe e a mesma, ela; onde nao e, esta ampliada
    m = cv2.dilate(cv2.morphologyEx((np.abs(G1 - T).max(2) > 12).astype(np.uint8), cv2.MORPH_OPEN, np.ones((2, 2), np.uint8)), np.ones((9, 9), np.uint8)); m = cv2.resize(cv2.GaussianBlur(m.astype(f32), (0, 0), 2), (2 * W, 2 * H))[..., None]
    return (G2 * (1 - m) + cv2.resize(T.astype(f32), (2 * W, 2 * H), interpolation=cv2.INTER_LANCZOS4) * m).clip(0, 255)
def cheio(F, n, fora=1.):   # uma peca recortada, no tamanho do quarto
    k = F[n + '.a']; x, y = int(F[n + '.x']), int(F[n + '.y']); h, w = k.shape; r = np.s_[y:min(y + h, H), x:min(x + w, W)]; a, c, s = np.zeros((H, W), f32), np.zeros((H, W, 3), f32), np.ones((H, W, 3), f32); q = np.s_[:H - y, :W - x]
    a[r] = k[q]; c[r] = F[n + '.cor'][q]; s[r] = F[n + '.s'][q]; return a, c, s
def maior(a, topo=None):   # movel e um corpo so: sai o farrapo, fecha o furinho
    b = (a > .5).astype(np.uint8); b = b | topo if topo is not None else b; l, z = cv2.connectedComponentsWithStats(b)[1:3]; b = cv2.morphologyEx((l == 1 + z[1:, 4].argmax()).astype(np.uint8), cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8)); return cv2.GaussianBlur(b.astype(f32), (0, 0), .7)
def poligono(*p): m = np.zeros((H, W), np.uint8); cv2.fillConvexPoly(m, np.int32(p), 1); return m
P_ = {}
def pes(a, c, tubos, corpo=()):   # o que falta embaixo do quadro: tubos de aco e o fundo do assento, no lugar que a camera manda, com o traco da pintura
    K = 4; y0 = 860; I = np.zeros(((H + PE - y0) * K, W * K, 4), np.uint8); p = lambda q: np.int32([(x * K, (y - y0) * K) for x, y in q])
    for q in corpo: cv2.fillPoly(I, [p(q)], (30, 28, 28, 255), cv2.LINE_AA); cv2.polylines(I, [p(q)], True, (14, 12, 12, 255), 2 * K, cv2.LINE_AA)
    for q, g in tubos:
        for esp, cor, d in ((g, (16, 17, 18, 255), 0), (g - 4, (41, 45, 44, 255), 0), ((g - 4) * .42, (74, 79, 78, 255), -g * .12), ((g - 4) * .12, (100, 105, 104, 255), -g * .16)): cv2.polylines(I, [p([(x + d, y) for x, y in q])], False, cor, max(1, round(esp * K)), cv2.LINE_AA)
    I = cv2.resize(I, (W, H + PE - y0), interpolation=cv2.INTER_AREA).astype(f32); b, k = np.zeros((H + PE, W), f32), np.zeros((H + PE, W, 3), f32); b[y0:], k[y0:] = I[..., 3] / 255, I[..., :3] * 255 / np.maximum(I[..., 3:], 1)
    f_ = np.clip((np.arange(H + PE) - (H - 6)) / 4, 0, 1).astype(f32)[:, None]; a2, c2 = np.zeros((H + PE, W), f32), np.zeros((H + PE, W, 3), f32); a2[:H], c2[:H] = a, c; return a2 * (1 - f_) + b * f_, c2 * (1 - f_[..., None]) + k * f_[..., None]
def grava(n, a, c, s=None, **k):
    ys, xs = np.where(a > .02); x0, y0, x1, y1 = max(xs.min() - 2, 0), max(ys.min() - 2, 0), min(xs.max() + 3, W), min(ys.max() + 3, a.shape[0])
    cor = np.where(a[..., None] > .02, c, 0); m = cv2.inpaint(cor.clip(0, 255).astype(np.uint8)[y0:y1, x0:x1], (a[y0:y1, x0:x1] < .5).astype(np.uint8), 3, cv2.INPAINT_TELEA) if k.pop('sangra', True) else cor[y0:y1, x0:x1]; T = G1.copy(); T[y0:min(y1, H), x0:x1] = m[:H - y0]; q = cv2.resize(m.astype(f32), (2 * (x1 - x0), 2 * (y1 - y0)), interpolation=cv2.INTER_LANCZOS4).clip(0, 255); g = dobro(T)[2 * y0:2 * min(y1, H - 8), 2 * x0:2 * x1]; q[:len(g)] = g; al = cv2.resize(a[y0:y1, x0:x1], (q.shape[1], q.shape[0]), interpolation=cv2.INTER_CUBIC).clip(0, 1)
    Image.fromarray(np.dstack([q[..., ::-1], al * 255]).round().astype(np.uint8)).save(O_ / f'peca-{n}.webp', quality=88, alpha_quality=95, method=6); J = dict(caixa=[int(x0), int(y0), int(x1 - x0), int(y1 - y0)], **k)
    if s is not None and (s < .985).any():
        s = np.where(a[:H, :, None] > .5, 1, s); s = np.vstack([s, 1 - (1 - cv2.GaussianBlur(s[-1:].astype(f32), (0, 0), 14)) * np.linspace(1, 0, 110, dtype=f32)[:, None, None] ** 1.5]); s = cv2.GaussianBlur(s.astype(f32), (0, 0), 1); ys, xs = np.where(s.min(2) < .985); X0, Y0, X1, Y1 = xs.min(), ys.min(), xs.max() + 1, ys.max() + 1; Image.fromarray((s[Y0:Y1, X0:X1, ::-1].clip(0, 1) * 255).round().astype(np.uint8)).save(O_ / f'sombra-{n}.webp', quality=80, method=6); J['sombra'] = [int(X0), int(Y0), int(X1 - X0), int(Y1 - Y0)]
    P_[n] = J
lst = lambda P: [[round(float(x), 4), round(float(z), 4)] for x, z in P]; Q = SA.Quarto(None)
Image.fromarray(dobro(CRU['fundo'])[..., ::-1].astype(np.uint8)).save(O_ / 'vazio.webp', quality=88, method=6)
# --- os moveis
a, c, s = cheio(CRU, 'mesa'); t = poligono((712, 690), (965, 597), (1093, 684), (831, 803)); esc = cv2.GaussianBlur(SA.T0, (0, 0), 1).max(2) < 104; m = maior(a * (cv2.dilate(t, np.ones((7, 7), np.uint8)) | esc), t); at, ct, _ = cheio(EST, 'tampo'); c = c * (1 - at[..., None]) + ct * at[..., None]; c = np.where((a[..., None] < .5) & (at[..., None] < .5), SA.T0, c); m, c = pes(m, c, [([(727, 893), (764, 936), (820, 1002), (828, 1006), (830, 998), (829, 860)], 20)]); grava('mesa', m, c, s, pisa=lst(Q.mesa()), ancora=[.68, -.9], alto=.24)
a, c, s = cheio(CRU, 'cama'); grava('cama', maior(a), np.where(a[..., None] < .5, SA.T0, c), s, pisa=lst(FIXOS['cama']), ancora=[.3, -1.35], alto=.125, fixo=1)
for n in ('cama-aberta', 'cama-sem-nada'): a, c, s = cheio(EST, n); grava(n, a, c, None, de='cama')
a, c, s = cheio(CRU, 'planta'); l, z = cv2.connectedComponentsWithStats((a > .5).astype(np.uint8))[1:3]; grava('planta', cv2.GaussianBlur(np.isin(l, 1 + np.where(z[1:, 4] > 90)[0]).astype(f32), (0, 0), .7), np.where(a[..., None] < .5, SA.T0, c), s, pisa=lst(FIXOS['vaso']), ancora=[1.365, -1.35], alto=.115)
a, c, s = cheio(SA.Z, 'cadeira'); a, c = pes(a, c, [([(893, 865), (883.5, 966)], 14), ([(1079.5, 862), (1106, 992)], 12), ([(944, 879), (978, 905), (988, 913), (990, 922), (982, 1060)], 14)], [[(966, 896), (1020, 896), (1004, 907), (991, 912), (980, 907)]]); grava('cadeira', a, c, cheio(CRU, 'cadeira')[2], pisa=lst([(.606, -.823), (.742, -.823), (.742, -.69), (.606, -.69)]), ancora=[.674, -.757], alto=.155)
a, c, s = cheio(EST, 'cadeira-virada'); grava('cadeira-virada', a, c, s, de='cadeira', ancora=[1.01, -.77], pisa=lst(SA.PES_VIRADA))
# --- as coisas da mesa (a altura do tampo e .24)
nm = Q.na_mesa()
a, c, s = cheio(SA.CADERNO, 'caderno'); grava('caderno', a, c, None, pisa=lst(nm['o caderno']), ancora=[.68, -.9], base=.24, alto=.012)
a, c, s = cheio(EST, 'caderno-fechado'); grava('caderno-fechado', a, c, None, de='caderno', ancora=[.68, -.9], base=.24)
a, c, s = cheio(SA.Z, 'lapis'); grava('lapis', a, c, None, pisa=lst(nm['o lapis']), ancora=[.72, -.85], base=.24, alto=.006, sangra=False)
def solto(faz): k, b = SA.camada(faz); a = 1 - k.mean(2); return a, np.where(a[..., None] > .03, b / np.maximum(a[..., None], .03), 0)
q = dict(na_mesa=True, x=0., z=0., fora={}); a, c = solto(lambda T: SA.o_copo(T, q, None)); a = a * (cv2.dilate((a > .97).astype(np.uint8), np.ones((3, 3), np.uint8))); Q.e['copo']['na_mesa'] = True; nm = Q.na_mesa(); grava('copo', a, c, None, pisa=lst(nm['o copo']), ancora=[float(v) for v in SA.chapa((853.7, 650), .24)[[0, 2]]], base=.24, alto=.075, sangra=False)
# --- a estante: ela fica no quarto vazio; os livros, cada um com a sua caixa
L = ES.mede(); E = ES.Estante(SA.T0, x0=1010); grupos = ('livros-de-pe', 'pilha-verde', 'caixa', 'pilha-vermelha', 'livros-direita', 'livros-esquerda', 'plantinha'); V = CRU['fundo'].astype(f32).copy(); a = np.zeros((H, W), f32); cor = np.zeros((H, W, 3), f32)
cheia = V.copy(); [SA.poe(cheia, CRU, n) for n in grupos]; dif = cv2.dilate((np.abs(SA.T0 - V).max(2) > 9).astype(np.uint8), np.ones((3, 3), np.uint8)); dif[:, :1130] = 0; dif[755:] = 0; dif[:400] = 0; est = poligono((1186, 400), (1500, 500), (1536, 590), (1450, 740), (1130, 575), (1140, 450)); dif[cv2.dilate((cheio(CRU, 'planta')[0] > .02).astype(np.uint8), np.ones((9, 9), np.uint8)) > 0] = 0; l, z = cv2.connectedComponentsWithStats(dif & est)[1:3]; a = cv2.GaussianBlur(np.isin(l, 1 + np.where(z[1:, 4] > 400)[0]).astype(f32), (0, 0), .8); grava('livros', a, SA.T0, None, de='estante', sangra=False)
livros = {n: [[round(float(v), 4) for v in B_.ponto(u)] for u in ES.UN] for n, B_ in L.items()}
o = dict(W=W, H=H, f=float(f), C=[float(v) for v in C], M=[[float(v) for v in l] for l in M], ela=.518, chao=lst([chao(x + 2, y + 1)[[0, 2]] for x, y in CHAO]), tapete=[[x + 2, y + 1] for x, y in CORPOS['tapete'][1]], tampo=[.53, .83, -1., -.80], estante=dict(pisa=lst(FIXOS['estante']), alto=float(ES.TOPO)), livros=livros, pecas=P_)
(O_ / 'quarto.json').write_text(json.dumps(o)); print({p.name: p.stat().st_size // 1024 for p in sorted(O_.glob('*')) if p.name.startswith(('quarto', 'peca', 'sombra', 'vazio'))})
# a prova: as pecas juntas dao o mesmo quarto de sala.py?
T = cv2.cvtColor(np.array(Image.open(O_ / 'vazio.webp')), cv2.COLOR_RGB2BGR).astype(f32); q = Q.ve()[0]
for n in ('livros', 'planta', 'cama', 'mesa', 'copo', 'caderno', 'lapis', 'cadeira'):
    j = P_[n]
    if 'sombra' in j: x, y, w, h = j['sombra']; r = T[2 * y:2 * (y + h), 2 * x:2 * (x + w)]; r *= cv2.resize(cv2.cvtColor(np.array(Image.open(O_ / f'sombra-{n}.webp')), cv2.COLOR_RGB2BGR).astype(f32) / 255, (2 * w, 2 * h))[:r.shape[0]]
    x, y, w, h = j['caixa']; g = np.array(Image.open(O_ / f'peca-{n}.webp')).astype(f32); r = np.s_[2 * y:2 * (y + h), 2 * x:2 * (x + w)]; g = g[:T[r].shape[0]]; k = g[..., 3:] / 255; T[r] = T[r] * (1 - k) + g[..., 2::-1] * k
T = cv2.resize(T, (W, H), interpolation=cv2.INTER_AREA); d = np.abs(T - q).max(2); print('montado x sala.py: diferenca media %.2f, pontos com mais de 25: %.2f%%' % (d.mean(), 100 * (d > 25).mean())); cv2.imwrite('/tmp/qm/montado.jpg', np.vstack([np.hstack([T, q]), np.hstack([cv2.cvtColor((d * 5).clip(0, 255).astype(np.uint8), 8), cv2.resize(cv2.imread(str(O_ / 'mostra.jpg')), (W, H))])]).clip(0, 255).astype(np.uint8))
