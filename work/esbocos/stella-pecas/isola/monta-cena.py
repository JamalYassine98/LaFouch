"""Poe no quarto COMPLETO a Stella isolada de uma cena feita no comodo vazio: python3 monta-cena.py <cena> [quadros para olhar]
Um lugar so para todas: o tamanho vem da camera do quarto (pontas.py); a cena diz so por onde ela anda."""
import cv2, numpy as np, subprocess, sys, pathlib
from pontas import chao, tela, D, A, ALTURA
from luz import Luz
nome = sys.argv[1]; FONTE = {'cadeira': 'janela'}.get(nome, nome); Z = np.load(D / 'quarto/pecas.npz'); S = np.load(A / ('silhueta-%s.npz' % FONTE))['s']; N = len(S); f32 = np.float32
R = cv2.imread(str(A / 'R.png')).astype(f32); H, W = R.shape[:2]; oc = np.zeros((H, W), f32)
for n in ('mesa', 'caderno', 'cadeira', 'lapis'):
    x, y = int(Z[n + '.x']), int(Z[n + '.y']); a = Z[n + '.a']; h, w = a.shape; oc[y:y + h, x:x + w] = np.maximum(oc[y:y + h, x:x + w], a)
# A FISICA (dono 22/12 19:24: "o movimento precisa fazer sentido com a direcao que ela esta indo e a velocidade tambem"): quem leva o corpo e o PE
# QUE ESTA NO CHAO. `pisa` = cada pe (ou joelho) que pisa: do quadro, ao quadro, ponto no video. O tamanho e a direcao de cada passo saem do proprio
# desenho (nunca se empurra nem se gira o caminho; so se escolhe de onde ela PARTE, em metros do quarto). `quadros` = os trechos usados: um ciclo inteiro
# da corrida sai (56 e 81 sao a mesma pose) ou se repete. `anda` = quadros em que o apoio muda sem passo (o joelho desce ao lado do pe).
CENAS = {'janela': dict(quadros=[(0, 239)], parte=None, pisa=[(0, 27, 231.8, 577), (33, 46, 324.7, 575), (50, 62, 420.3, 586), (69, 81, 523, 580), (98, 116, 711.5, 577), (127, 152, 819, 551), (165, 239, 892.1, 538)]),
         'alegria': dict(quadros=[(0, 56), (82, 239)], parte=(1.29, -1.03), pisa=[(0, 40, 637.5, 436.5), (45, 51, 624.5, 464), (58, 63, 633, 564), (70, 74, 594, 623), (84, 86, 629, 669), (95, 97, 597, 690), (99, 143, 606.2, 683), (146, 155, 541, 672), (178, 239, 464.5, 624)], mesmo={2: 4}, joelho={8: (-.012, .022)})}
for n, fim in (('corrida', 215), ('volta', 239), ('levantar', 167), ('livro', 143)): CENAS[n] = dict(quadros=[(0, fim)], parte=None, fixo=True, pisa=[(0, fim, 640, 560)])   # FIXO: o caminho e o tamanho nasceram certos na pintura; aqui nao se mexe neles
# A CORRIDA RENDE O QUE AS PERNAS PEDEM (dono 22/12 19:47: "ajustar a velocidade"): no video o pe que pisa voltava 100 px a cada passo, como numa esteira (o corpo andava
# menos que o passo). Sai um ciclo inteiro (74 e 96 sao a mesma pose) e o corpo anda mais em cada passo, na MESMA linha: arranca, corre, freia. `ritmo` = quadro do video: quantas vezes mais rapido
CENAS['corrida'].update(quadros=[(0, 74), (97, 215)], corre=(41, 108), sobra=26, firma=(113, 129, 24), pisadas=[(50, 58), (62, 69), (72, 80), (94, 101)], ritmo={0: 1.1, 26: 1.15, 38: 1.3, 46: 1.45, 100: 1.45, 108: 1.25, 118: 1.1, 140: 1.2, 170: 1.15, 182: 1., 215: 1.})
# da cadeira a janela (cadeira.py): os passos da cena da janela, sem um ciclo (54 e 88 sao a mesma pose), com cada pe pousado no caminho que sai da cadeira
CENAS['cadeira'] = dict(quadros=[(18, 54), (88, 239)], parte=(.70, -.745), pisa=[(0, 27, 231.8, 577), (33, 46, 324.7, 575), (48, 54, 415, 586), (88, 90, 620, 575), (98, 116, 711.5, 577), (127, 152, 819, 551), (165, 239, 892.1, 538)], onde=[(.70, -.745), (.79, -.762), (.885, -.795), (.885, -.795), (.985, -.83), (1.085, -.862), (1.155, -.886)])
CENAS['livro']['quadros'] = [(0, 7), (71, 143)]   # do 8 ao 70 entra o gesto refeito (livro.py): o Flow girava os pes sem passo e o livro atravessava a tabua
CENAS['levantar']['adiante'] = CENAS['corrida']['sobra'] + CENAS['corrida']['firma'][2]   # ela levanta exatamente de onde a corrida a deixou sentada
C = CENAS[nome]; K = np.array([1184 / 1280, 666 / 720]); O = np.array([420, 236]); SEQ = [i for a, b in C['quadros'] for i in range(a, b + 1)]
from pontas import M, f as FOCO, C as CENTRO
liso = lambda t: np.clip(t, 0, 1) ** 2 * (3 - 2 * np.clip(t, 0, 1)); poe3 = lambda c: np.array([c[0], 0, c[1]]); plano = lambda P: P[[0, 2]]
def testa(i): m = S[i] > 127; t = np.where(m.any(1))[0][0]; return np.median([np.ptp(np.where(m[y])[0]) for y in range(t + 18, t + 48)])
T = cv2.GaussianBlur(np.array([testa(i) for i in range(N)], f32)[None], (0, 0), 7, borderType=cv2.BORDER_REPLICATE)[0]   # o tamanho da cabeca no video
alt = lambda c: tela(poe3(c))[1] - tela(poe3(c) + [0, ALTURA, 0])[1]; PX = np.array([p[2:] for p in C['pisa']]); P0 = chao(*(PX[0] * K + O)); Z0 = -(M.T @ (P0 - [0, 1, 0]))[2]; REL = T[0] * K[0] / alt(plano(P0))
def real(px, i):   # onde este pe esta de verdade no quarto, com ela do tamanho certo (se o video a aumentou, e porque ela esta mais perto)
    u, v = np.array(px) * K + O; r = M @ np.array([(u - CENTRO[0]) / FOCO, -(v - CENTRO[1]) / FOCO, -1]); return plano(np.array([0, 1, 0]) + r * (Z0 * T[0] / T[i]))
MED = [int((a + b) / 2) for a, b, _, _ in C['pisa']]; ONDE = [np.array(C['parte'] if C['parte'] else plano(P0))]; usado = [any(a <= m <= b for a, b in C['quadros']) for m in MED]; salto = C.get('mesmo', {})
for k in range(1, len(PX)):
    if 'onde' in C: ONDE.append(np.array(C['onde'][k])); continue
    if k in salto.values(): ONDE.append(ONDE[[a for a, b in salto.items() if b == k][0]]); continue
    if C['parte'] is None: ONDE.append(plano(chao(*(PX[k] * K + O)))); continue
    ONDE.append(ONDE[k - 1] + (np.array(C['joelho'][k]) if k in C.get('joelho', {}) else real(PX[k], MED[k]) - real(PX[k - 1], MED[k - 1])))
def apoio(i):   # o ponto do video que esta no chao e onde ele fica no quarto
    for k, (a, b, _, _) in enumerate(C['pisa']):
        if a <= i <= b: return PX[k], ONDE[k]
        if i < a: t = liso((i - C['pisa'][k - 1][1]) / (a - C['pisa'][k - 1][1])); return PX[k - 1] * (1 - t) + PX[k] * t, ONDE[k - 1] * (1 - t) + ONDE[k] * t
    return PX[-1], ONDE[-1]
v = cv2.VideoCapture(str(D / 'cenas' / (FONTE + '.mp4'))); F = [v.read()[1] for _ in range(N)]
import json   # no quadro em que os pontos foram marcados a placa devolve a silhueta esburacada: vale a do quadro vizinho com o mesmo desenho
if C.get('fixo') and nome in ('levantar', 'livro'):
    S = S.copy()
    for k in map(int, json.loads((A / 'pontos.json').read_text())[nome]['quadros']):
        d, j = min((float(cv2.absdiff(F[k], F[j])[:, 640:960].mean()), j) for j in (k - 1, k + 1) if 0 <= j < N and (j in SEQ or k not in SEQ)); print('silhueta', k, '<-', j, round(d, 2))
        if d < 6: S[k] = S[j]
def solta(i):
    if i in PRONTO: return PRONTO[i]
    a = cv2.GaussianBlur(liso((S[i].astype(f32) / 255 - .4) / .4), (3, 3), 0); return np.dstack([F[i].astype(f32) * a[..., None], a])
def pe_no_chao(i): m = S[i] > 127; ys, xs = np.where(m); return np.array([xs[ys > ys.max() - 14].mean(), ys.max() - 3.])
if C.get('fixo'):   # so para a luz: por onde ela anda no quarto, alisado (o pe que sobe na corrida nao tira ela do chao)
    pes = np.array([pe_no_chao(i) for i in range(N)], f32); pes[:, 1] = cv2.dilate(pes[:, 1:2], np.ones((9, 1)))[:, 0]; pes = np.stack([cv2.GaussianBlur(pes[:, k][None], (0, 0), 5, borderType=cv2.BORDER_REPLICATE)[0] for k in (0, 1)], 1)
PRONTO = {}   # desenhos que nao estao no video, ja soltos do fundo
AVANCA = np.full(N, float(C.get('adiante', 0))); FASE = {}
if 'corre' in C:
    def testa_x(i): m = S[i] > 127; t = np.where(m.any(1))[0][0]; return np.median([np.where(m[y])[0].max() for y in range(t + 18, t + 48)])
    X = cv2.GaussianBlur(np.array([testa_x(i) for i in range(N)], f32)[None], (0, 0), 2.5, borderType=cv2.BORDER_REPLICATE)[0]; a, b = C['corre']; q = [i for i in SEQ if a <= i <= b]; n = len(q); t = np.arange(n)
    sobe = liso(t / 10.) * liso((n - 1 - t) / 11.); entra, sai = X[a] - X[a - 1], X[b + 1] - X[b]; base = np.where(t < n / 2, entra, sai) * (1 - sobe)   # comeca na velocidade que ela ja trazia e acaba na que o video segue
    cheia = sobe * (1 + .16 * cv2.GaussianBlur(np.array([1. if any(c <= i <= d for c, d in C['pisadas']) else -1. for i in q], f32)[None], (0, 0), 1.6)[0]); base[0] = cheia[0] = 0
    v = base + cheia * (X[b] + C['sobra'] - X[a] - base.sum()) / cheia.sum(); novo = X[a] + np.cumsum(v)
    for i, x in zip(q, novo): AVANCA[i] = x - X[i]
    c, d, mais = C['firma']; AVANCA[b + 1:] = C['sobra'] + mais * liso((np.arange(b + 1, N) - c) / (d - c))   # em pe, o pe que pisou fica onde esta
def apoio_luz(i): return plano(chao(*((pes[i] + [AVANCA[i], 0]) * K + O))) if C.get('fixo') else apoio(i)[1]
def onde(i):
    if C.get('fixo'): return pes[i], (pes[i] + [AVANCA[i], 0]) * K + O, K[0]
    px, c = apoio(i); return px, tela(poe3(c)), REL * alt(c) / T[i]
def camada(i):
    px, p, s = onde(i); return cv2.warpAffine(solta(i), f32([[s, 0, p[0] - s * px[0]], [0, s, p[1] - s * px[1]]]), (W, H), flags=cv2.INTER_AREA if s < .9 else cv2.INTER_LINEAR), p, s
# O DESENHO REPETIDO: na corrida o Flow segura cada desenho por dois quadros (12 por segundo) e ela da um tranco; no lugar do repetido entra o do meio
def muda(i, j): m = (S[i] > 127) | (S[j] > 127); return float(cv2.absdiff(F[i], F[j])[m].mean())
REP = {} if C.get('fixo') else {b: (a, c) for a, b, c in zip(SEQ, SEQ[1:], SEQ[2:]) if muda(b - 1, b) < 9 and muda(b, c) > 25}
gy, gx = np.mgrid[0:H, 0:W].astype(f32)
def cabeca(q): a = q[..., 3] > .5; t = np.where(a.any(1))[0][0]; return np.array([np.median([np.where(a[y])[0].mean() for y in range(t + 14, t + 36)]), t])
def meio(a, b, t=.5):   # o desenho entre dois, em t (0 = a, 1 = b)
    H, W = a.shape[:2]
    ca, cb = cabeca(a), cabeca(b); mv = lambda q, d: cv2.warpAffine(q, f32([[1, 0, d[0]], [0, 1, d[1]]]), (W, H)); a, b = mv(a, (cb - ca) * t), mv(b, (ca - cb) * (1 - t))
    ys, xs = np.where((a[..., 3] > .01) | (b[..., 3] > .01)); r = np.s_[max(ys.min() - 24, 0):ys.max() + 24, max(xs.min() - 24, 0):xs.max() + 24]; A1, B1 = a[r], b[r]; g = lambda q: cv2.cvtColor((q[..., :3] + 120 * (1 - q[..., 3:])).clip(0, 255).astype(np.uint8), cv2.COLOR_BGR2GRAY)
    d = cv2.DISOpticalFlow_create(2); d.setFinestScale(1); d.setPatchSize(12); d.setPatchStride(4); h, w = A1.shape[:2]; X, Y = gx[:h, :w], gy[:h, :w]
    ab, ba = (cv2.GaussianBlur(d.calc(g(p), g(q), None), (0, 0), 4) for p, q in ((A1, B1), (B1, A1))); m = lambda q, f, t: cv2.remap(q, X - f[..., 0] * f32(t), Y - f[..., 1] * f32(t), 1); U, V2 = m(A1, ab, t), m(B1, ba, 1 - t); o = np.zeros_like(a)
    k = cv2.GaussianBlur(cv2.dilate(((np.abs(U - V2).max(2) > 40) | (np.abs(U - V2)[..., 3] > .12)).astype(f32), np.ones((9, 9))), (0, 0), 2)[..., None]; o[r] = (U * (1 - t) + V2 * t) * (1 - k) + (V2 if t >= .5 else U) * k; return o   # onde os dois nao concordam, vale um so (nunca membro transparente)
def verde(q): b, g, r = cv2.split(q[..., :3]); m = ((g > r * 1.18) & (g > b * 1.04) & (q[..., 3] > .5)).astype(np.uint8); m = cv2.morphologyEx(cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((5, 5))), cv2.MORPH_CLOSE, np.ones((9, 9))); return cv2.GaussianBlur(cv2.dilate(m, np.ones((5, 5))).astype(f32), (0, 0), 1.5)
if nome == 'livro':   # o gesto inteiro (livro.py): do giro ate o desenho 71
    from livro import Pega, Q, braco, passo
    for i in range(Q, Q + 14): r = np.s_[i, 322:405, 835:890]; S[r] = np.clip((S[r].astype(f32) - 215) * 6.4, 0, 255)   # entre o braco e o livro a placa ficou em duvida: ali so vale a certeza
    PG = Pega(R, F[Q]); print('livro na mao, erro', round(PG.erro, 1), '· atravessa', PG.prova() or 'nada'); mao = solta(Q) * PG.so_mao[..., None]; d0 = PG.desvio(0); fila = []
    def poe(q, t=0.): PRONTO[N + len(fila)] = q; FASE[N + len(fila)] = t; pes_i.append(Q); fila.append(N + len(fila))
    pes_i = []; des = {k: solta(k) for k in (7, 10, 13, 16, 19, 22, 25, 28, 33, 37, 40, 43)}; sin = lambda t: float(np.sin(np.pi * np.clip(t, 0, 1)))
    for a, b, n in ((7, 10, 3), (10, 13, 3), (13, 16, 4), (16, 19, 4), (19, 22, 3), (22, 25, 3), (25, 28, 4), (28, 33, 6)):   # vira e se abaixa: um desenho por quadro, freando no fim
        for m in range(1, n + 1):
            u = m / n; u = 1 - (1 - u) ** 1.8 if b == 33 else u; q = des[b] if m == n else meio(des[a], des[b], u); poe(passo(q, 8 * sin(u if b == 16 else 0), 7 * sin(u if b == 19 else 0)))
    for m in range(5): poe(des[33])   # escolhe
    abre = braco(des[43], d0 + [-9, 3], 13); fecha = braco(mao, d0, 14)   # a mao aberta em cima do livro; os dedos fechados nele
    for a, b, n in ((des[33], des[37], 3), (des[37], braco(des[40], [-6, -14], 7), 3), (braco(des[40], [-6, -14], 7), abre, 3), (abre, abre, 2), (abre, fecha, 3)):
        for m in range(1, n + 1): poe(b if m == n or a is b else meio(a, b, m / n))
    for m in range(4): poe(braco(mao, d0, 14 + m * .5))   # segura e ajeita o peso
    n = 21
    for m in range(1, n): t = m / n; t = t * .75 + liso(t) * .25; poe(braco(mao, PG.desvio(t), 16 * (1 - liso(t / .75)) - 4 * sin((t - .45) / .55)), t)   # puxa com o corpo: ele volta junto com o livro
    pes = np.vstack([pes] + [pes[k:k + 1] for k in pes_i]); AVANCA = np.zeros(N + len(fila)); SEQ = list(range(0, 8)) + fila + list(range(Q, N)); PARADO = PG.quarto(0)
def base(i): return R if nome != 'livro' else PG.vazia if Q <= i < N else PG.quarto(FASE[i]) if FASE.get(i) else PARADO
def cena(i):
    q, p, s = camada(i)
    if i in REP: q = meio(camada(REP[i][0])[0], camada(REP[i][1])[0])
    a = q[..., 3]; ys, xs = np.where(a > .5); b = ys.max(); L = xs[ys > b - 22 * s - 8]
    no_ar = np.clip((p[1] - b) / 40, 0, 1); cx, lar = (L.min() + L.max()) / 2, max(26, (L.max() - L.min()) * .62); so = np.zeros((H, W), f32); cv2.ellipse(so, (int(cx * 8), int((max(b, p[1]) - 5) * 8)), (int(lar * (1 - .35 * no_ar) * 8), int((8 + lar * .13) * 8)), 8, 0, 360, 1., -1, shift=3); so = cv2.GaussianBlur(so, (0, 0), 5 + 5 * no_ar) * (.62 - .36 * no_ar) * (1 - oc)
    LUZ.R = base(i) * (1 - so[..., None]) + ceu(i); luz = lambda q: LUZ.poe(q, apoio_luz(i), max(b, p[1]) - 3, no_ar, verde(q) if nome == 'livro' else None); o = luz(q)
    if FASE.get(i, 0) > .25:   # o livro sai do escuro da estante e entra na mesma luz dela
        t = FASE[i]; g = PG.camada(t); LUZ.R = PG.vazia * (1 - so[..., None]); k = float(liso((t - .25) / .7)); o = o * (1 - k) + luz(q + g * (1 - q[..., 3:])) * k
    return o.clip(0, 255).astype(np.uint8)
LUZ = Luz(R, oc)
# a estrela cadente que o Flow pintou no vidro entra na janela do quarto
VID = np.zeros((720, 1280), f32); cv2.fillPoly(VID, [np.array([(1005, 0), (1086, 0), (1066, 205), (955, 160)]), np.array([(1098, 0), (1180, 0), (1155, 240), (1078, 210)])], 1.); VID = cv2.GaussianBlur(VID, (0, 0), 1.2)
def ceu(i):
    if nome != 'corrida' or i > 40: return 0
    d = np.clip(cv2.GaussianBlur(F[i].astype(f32) - F[0].astype(f32), (0, 0), .7) - 7, 0, 255) * VID[..., None] * 1.25; return cv2.warpAffine(d, f32(np.array([[K[0], 0, O[0]], [0, K[1], O[1]]])), (W, H))
def tempo():   # qual desenho aparece em cada instante: 60 por segundo na tela, para o ritmo mudar sem engasgo
    if 'ritmo' not in C: return SEQ, 24
    r = C['ritmo']; t = np.cumsum([1 / (24 * np.interp(i, list(r), list(r.values()))) for i in SEQ]); return [SEQ[int(np.searchsorted(t, k / 60, side='right'))] for k in range(int(t[-1] * 60))], 60
def grava(arq, w, h, gera):
    quais, fps = tempo(); p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', '%dx%d' % (w, h), '-r', str(fps), '-i', '-', '-c:v', 'libx264', '-crf', '15', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', str(arq)], stdin=subprocess.PIPE); ult = None
    for i in quais:
        if i != ult: im, ult = gera(i).tobytes(), i
        p.stdin.write(im)
    p.stdin.close(); p.wait()
def so_ela(i): q = solta(i); return (q[..., :3] + np.array([74, 52, 44], f32) * (1 - q[..., 3:])).clip(0, 255).astype(np.uint8)
if __name__ == '__main__':
    for k, o in enumerate(ONDE): print('apoio', k, C['pisa'][k][:2], 'quarto', o.round(3), 'tela', tela(poe3(o)).round())
    print('desenhos do meio', sorted(REP))
    if len(sys.argv) > 2 and sys.argv[2] == 'perto':   # so um pedaco, ampliado: perto x0,y0,x1,y1 <quadros>
        x0, y0, x1, y1 = map(int, sys.argv[3].split(',')); cv2.imwrite('/tmp/s3/cenas/m-%s.jpg' % nome, np.vstack([np.hstack([cv2.resize(cena(int(j))[y0:y1, x0:x1], None, fx=2.4, fy=2.4, interpolation=cv2.INTER_CUBIC) for j in l.split(',')]) for l in sys.argv[4:]])); sys.exit()
    if len(sys.argv) > 2: cv2.imwrite('/tmp/s3/cenas/m-%s.jpg' % nome, cv2.resize(np.vstack([np.hstack([cena(int(j))[200:902, 620:1604] for j in l.split(',')]) for l in sys.argv[2:]]), None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA)); sys.exit()
    grava(A / (nome + '-no-quarto.mp4'), W, H, cena)
    grava(A / (nome + '-so-ela.mp4'), 1280, 720, so_ela)
