"""ELA PEGA O LIVRO (dono 22/12 20:06 "os nossos livros tem hitbox"; 20:26 "repare na hora que ela pega o livro"). Um lugar so para o gesto.
E o livro `verde` da estante.py do comeco ao fim (o mesmo livro, a mesma capa): inclina para fora, sai pela frente, sobe com a mao; a estante e a pilha tapam pela distancia.
O corpo: gira dando dois passinhos, desce freando, abre a mao, fecha nos dedos, puxa com o corpo todo. No desenho 71 quem leva e o proprio desenho."""
import cv2, numpy as np
from scipy.optimize import least_squares
from estante import Estante, Livro as Caixa, FACES, bate, tabuas
from pontas import tela
f32 = np.float32; K = 1184 / 1280; O = np.array([420, 236.]); H, W = 902, 1604; Q = 71; PINCA = np.array([890., 330.])
liso = lambda t: np.clip(t, 0, 1) ** 2 * (3 - 2 * np.clip(t, 0, 1)); mistura = lambda a, b, t: a * (1 - t) + b * t
CANTOS = {(0, 1, 0): (877.6, 332), (0, 1, 1): (888, 336), (1, 1, 1): (927.6, 313), (1, 1, 0): (919, 308.3), (0, 0, 1): (893, 396.8), (1, 0, 1): (936.2, 379.3), (0, 0, 0): (884, 393)}   # o livro na mao, no desenho 71 (video)
G = np.array([(864, 306), (893, 308), (900.5, 323), (899, 327), (894, 325), (889, 320), (881, 325), (889.5, 335), (886, 335.5), (872, 332), (862, 325)])   # a mao em cima dele
def cheio(pts, forma): m = np.zeros(forma, np.uint8); cv2.fillPoly(m, [np.round(np.array(pts) * 16).astype(np.int32)], 255, cv2.LINE_AA, 4); return m.astype(f32) / 255
video = lambda p: (tela(p) - O) / K
class Pega:
    def __init__(s, R, quadro):
        s.E = Estante(R); s.B = s.E.L['verde']; s.R = R; s.vazia = s.E.quadro({'verde': (None, 1)}); fora = [CANTOS[k] for k in ((0, 1, 0), (0, 0, 0), (0, 0, 1), (1, 0, 1), (1, 1, 1), (1, 1, 0))]; forma = quadro.shape[:2]
        dentro = cv2.erode((cheio(fora, forma) > .9).astype(np.uint8), np.ones((3, 3))); mao = cv2.dilate((cheio(G, forma) > .02).astype(np.uint8), np.ones((3, 3))); r = np.s_[285:420, 850:965]
        s.tinta = quadro.copy(); s.tinta[r] = cv2.inpaint(quadro[r], ((1 - dentro) | mao)[r] * 255, 3, cv2.INPAINT_TELEA); s.so_mao = np.maximum(1 - cheio([np.array(p) + (np.array(p) - (906, 352)) * .03 for p in fora], forma), cheio(G, forma))
        # onde ele esta no quarto quando chega na mao: a caixa que cai em cima do desenho
        def cx(v): return Caixa(s.B.d * v[6], s.B.h * v[6], s.B.w * v[6], v[:3], *v[3:6])
        e = lambda v: np.r_[np.concatenate([video(cx(v).ponto(k)) - p for k, p in CANTOS.items()]), (v[0] - 1.262) * 300, (v[6] - 1.1) * 20]
        v = least_squares(e, [1.262, .06, -1.06, 0, 0, 0, 1.1]).x; B = s.B; s.fim = v; s.erro = np.abs(e(v)[:-2]).max(); s.v0 = np.array([*B.p, B.inclina, B.vira, B.tomba, 1.])
        s.v1 = s.v0 + [0, 0, 0, .06, 0, -.24, 0]; s.v2 = s.v0 * [1, 1, 1, .35, 1, 1, 1] + [-.062, .004, .004, 0, 0, -.20, .03]; s.cx = cx; s.resto = {k: np.array(p) - video(cx(v).ponto(k)) for k, p in CANTOS.items()}
    def caixa(s, t): return s.cx(mistura(mistura(mistura(s.v0, s.v1, liso(t / .28)), s.v2, liso((t - .18) / .42)), s.fim, liso((t - .48) / .52)))   # inclina · sai pela frente · sobe com a mao
    def cantos(s, t): B = s.caixa(t); c = liso((t - .48) / .52); return {k: video(B.ponto(k)) + s.resto[k] * c for k in CANTOS}
    def desvio(s, t):   # quanto a pinca dos dedos andou: ela mora no canto da lombada
        c = s.cantos(t); q = lambda c: f32([c[k] for k in ((0, 1, 1), (1, 1, 1), (1, 0, 1), (0, 0, 1))]); return cv2.perspectiveTransform(f32([[PINCA]]), cv2.getPerspectiveTransform(q(CANTOS), q(c)))[0, 0] - PINCA
    def camada(s, t):   # o livro ja no lugar, na camera do quarto (cor*a, a), tapado pelo que esta na frente dele
        c = s.cantos(t); g = np.zeros((H, W, 4), f32); k2 = 3; todos = np.array(list(c.values())) * K + O; x0, y0 = np.floor(todos.min(0)).astype(int) - 3; x1, y1 = np.ceil(todos.max(0)).astype(int) + 4; w, h = (x1 - x0) * k2, (y1 - y0) * k2; T = np.zeros((h, w, 3), f32); A = np.zeros((h, w), f32); t8 = np.zeros((h, w), np.uint8)
        for n in ('cima', 'lombada', 'capa'):
            p = f32([(np.array(c[k]) * K + O - [x0, y0]) * k2 for k in FACES[n]]); m = cheio(p, (h, w))[..., None]; T = T * (1 - m) + cv2.warpPerspective(s.tinta, cv2.getPerspectiveTransform(f32([CANTOS[k] for k in FACES[n]]), p), (w, h), flags=cv2.INTER_CUBIC).astype(f32) * m; A = np.maximum(A, m[..., 0]); cv2.polylines(t8, [np.round(p * 16).astype(np.int32)], True, 255, 2, cv2.LINE_AA, 4)
        T *= (1 - .62 * t8.astype(f32) / 255)[..., None]; i = np.zeros(s.E.forma, np.int32) - 9; z = np.full(s.E.forma, 9., f32); s.E.caixa(s.caixa(t), 0, i, z); qx, qy = s.E.q[:2]
        frente = np.minimum(np.where(s.E.id0 // 6 == s.E.n.index('verde'), 9, s.E.z0), np.where(s.E.id0 == -3, s.E.zf, 9)); tapa = cv2.resize(((frente < z - .002) & (z < 9)).astype(f32), (s.E.q[2] - qx, s.E.q[3] - qy), interpolation=cv2.INTER_AREA); tapa = cv2.dilate(tapa, np.ones((3, 3))) if t < .2 else tapa
        r = np.s_[y0:y1, x0:x1]; g[r] = cv2.resize(np.dstack([T * A[..., None], A]), (x1 - x0, y1 - y0), interpolation=cv2.INTER_AREA); g[s.E.q[1]:s.E.q[3], qx:s.E.q[2]] *= (1 - tapa)[..., None]; return g
    def escuro(s, t): return .50 + .40 * liso((t - .15) / .7)   # dentro da estante chega menos luz
    def quarto(s, t):   # o quarto com o livro onde ele esta
        g = s.camada(t); g[..., :3] *= s.escuro(t); so = cv2.GaussianBlur(np.roll(g[..., 3], (7, 5), (0, 1)), (0, 0), 5) * .45 * liso(t * 3) * (1 - g[..., 3]); return s.vazia * (1 - so[..., None]) * (1 - g[..., 3:]) + g[..., :3]
    def prova(s):
        L = [B for n, B in s.E.L.items() if n != 'verde'] + tabuas(); return [round(t, 2) for t in np.linspace(0, 1, 41) if any(bate(s.caixa(t), b) for b in L)]
def mexe(q, dx, dy):   # leva cada ponto do desenho por (dx, dy)
    h, w = q.shape[:2]; Y, X = np.mgrid[0:h, 0:w].astype(f32); a, b = X - dx, Y - dy
    for _ in range(6): a, b = X - cv2.remap(dx, a, b, 1), Y - cv2.remap(dy, a, b, 1)
    return cv2.remap(q, a, b, cv2.INTER_LINEAR)
_Y, _X = np.mgrid[0:720, 0:1280].astype(f32)
def braco(q, d, corpo=0.):   # a mao vai para onde `d` manda e o braco acompanha; o corpo se inclina `corpo` pontos para a estante (os pes ficam)
    p = cv2.GaussianBlur(liso(((_X - 812) * .80 + (_Y - 262) * .60) / 62) * liso((_X - 806) / 18) * liso((_Y - 236) / 26), (0, 0), 4); c = corpo * liso((452 - _Y) / 330); v = corpo * liso((452 - 330) / 330)
    return mexe(q, f32(p * (d[0] - v) + c), f32(p * d[1] + np.abs(c) * .25))
def passo(q, longe, perto):   # o pe levanta do chao: o de tras (longe) e o da frente (perto), em pontos
    sobe = liso((_Y - 395) / 75); lado = liso((_X - 764) / 12); return mexe(q, np.zeros_like(_X), f32(-sobe * (lado * longe + (1 - lado) * perto)))
