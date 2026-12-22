"""O LIVRO COM HITBOX (dono 22/12 20:06: "ela so erra no MOMENTO que pega o livro... os nossos livros tem hitbox"). Um lugar so.
O livro verde que esta encostado na estante do quarto e o que ela pega: tem o lugar dele (LA), sai para fora da estante pela frente, nunca pela tabua,
sempre preso na mesma pinca dos dedos, e chega ao lugar da mao no desenho 71 (MAO). A partir dai quem leva e o proprio desenho. O lugar dele na estante fica vazio."""
import cv2, numpy as np
f32 = np.float32; K = 1184 / 1280; O = np.array([420, 236.]); H, W = 902, 1604; Q = 71   # Q = o desenho em que o livro ja esta na mao
liso = lambda t: np.clip(t, 0, 1) ** 2 * (3 - 2 * np.clip(t, 0, 1))
MAO = f32([(877, 332), (893, 397), (936.5, 379.5), (928, 312.5)])              # no video: lombada em cima, quina de baixo, capa em baixo, capa em cima
LA = (f32([(262, 198), (322, 428), (440, 380), (414, 178)]) / 4 + [1140, 480] - O).astype(f32) / f32(K)      # o mesmo livro na estante
FORMA = np.array([(877.5, 332), (884, 393), (893, 396.5), (935.5, 379), (926.8, 313.8), (919, 308.5), (881, 322)])  # o contorno dele na mao
no = lambda pts, k=1.: np.round(np.array(pts) * k * 16).astype(np.int32)
def cheio(pts, forma=(H, W)): m = np.zeros(forma, np.uint8); cv2.fillPoly(m, [no(pts)], 255, cv2.LINE_AA, 4); return m.astype(f32) / 255
G = np.array([(864, 306), (893, 308), (900.5, 323), (899, 327), (894, 325), (889, 320), (881, 325), (889.5, 335), (886, 335.5), (872, 332), (862, 325)])   # a mao em cima dele
class Livro:
    def __init__(s, R, Z, F, S):
        s.R = R; q = F[Q]; livro = cheio(FORMA, q.shape[:2]); mao = cheio(G, q.shape[:2])
        cor = cv2.inpaint(q, cv2.dilate((mao > .02).astype(np.uint8), np.ones((3, 3))) * 255, 3, cv2.INPAINT_TELEA)
        s.tex = np.dstack([cor.astype(f32) * livro[..., None], livro]); s.so_mao = np.maximum(1 - livro, mao)   # o que e dela (sem o livro) no desenho 71
        # a estante sem ele: a madeira vazia e a capa do livro do lado, que ele tapava
        p = lambda *l: np.array(l) / 4 + [1140, 480]; x, y = int(Z['pilha-vermelha.x']), int(Z['pilha-vermelha.y']); a = Z['pilha-vermelha.a']; s.pilha = np.zeros((H, W), f32); s.pilha[y:y + a.shape[0], x:x + a.shape[1]] = a
        s.pilha *= cheio(p((372, 330), (480, 290), (700, 375), (700, 560), (560, 560), (335, 460), (335, 405), (372, 400)))
        onde = cv2.GaussianBlur(cheio(p((252, 186), (290, 172), (400, 150), (426, 185), (445, 400), (340, 440), (290, 440), (276, 400), (258, 210))), (0, 0), .7) * (1 - s.pilha)
        V = Z['fundo'].astype(f32).copy(); sombra = cv2.GaussianBlur(cheio(p((235, 395), (330, 440), (460, 395), (380, 330))), (0, 0), 5); V *= (1 - .38 * sombra)[..., None]
        capa = cheio(p((252, 180), (366, 148), (372, 345), (238, 397))); yy, xx = np.mgrid[0:H, 0:W].astype(f32); tom = np.clip(1 - (xx - 1202) / 32 * .30 - (yy - 520) / 60 * .12, .5, 1)[..., None] * np.array([44, 55, 48], f32)
        V = V * (1 - capa[..., None]) + tom * capa[..., None]; t = np.zeros((H, W), np.uint8); cv2.polylines(t, [no(p((252, 180), (366, 148), (372, 345), (238, 397)))], True, 255, 1, cv2.LINE_AA, 4); V = V * (1 - .6 * t[..., None] / 255.) + np.array([14, 18, 20], f32) * .6 * t[..., None] / 255.
        s.vazia = R * (1 - onde[..., None]) + V * onde[..., None]
        # o desenho dele como esta na estante (o canto que a pilha tapa e completado)
        m = cheio(p((258, 196), (292, 178), (398, 158), (416, 180), (442, 380), (324, 431), (286, 431))); cor = cv2.inpaint(R.clip(0, 255).astype(np.uint8), ((s.pilha > .05) & (m > .02)).astype(np.uint8) * 255, 4, cv2.INPAINT_TELEA).astype(f32); s.tex0 = np.dstack([cor * m[..., None], m])
    def lugar(s, t):   # t = 0 na estante, 1 na mao: primeiro sai para fora (para nos), depois sobe com a mao
        return f32(LA * (1 - t) + MAO * t + f32([-9, 9]) * np.sin(np.pi * np.clip(t * 1.25, 0, 1)) * (1 - t * .4))
    def desvio(s, t): q = s.lugar(t); return cv2.perspectiveTransform(f32([[(890, 330)]]), cv2.getPerspectiveTransform(MAO, q))[0, 0] - [890, 330]   # quanto a pinca andou
    def poe(s, B, t):   # devolve o quarto com ele e a camada dele sozinha
        q = f32(s.lugar(t) * K + O); a = cv2.warpPerspective(s.tex, cv2.getPerspectiveTransform(MAO, q), (W, H), flags=cv2.INTER_AREA); b = cv2.warpPerspective(s.tex0, cv2.getPerspectiveTransform(f32(LA * K + O), q), (W, H), flags=cv2.INTER_LINEAR)
        c = liso((t - .01) / .22); a[..., :3] *= .62 + .38 * liso(t / .8); ramo = cv2.warpPerspective(np.tile(np.linspace(-.5, 1.5, 200, dtype=f32), (200, 1)), cv2.getPerspectiveTransform(f32([(50, 50), (50, 150), (150, 150), (150, 50)]), q), (W, H), borderMode=cv2.BORDER_REPLICATE); g = a * c + b * (1 - c); tapa = s.pilha * np.clip((ramo - (.2 + t * 2.6)) * 12, 0, 1)   # o que ja passou da frente da pilha aparece; o resto ainda esta atras dela
        g = g * (1 - tapa)[..., None]
        so = cv2.GaussianBlur(g[..., 3], (0, 0), 5); so = np.roll(so, (7, 5), (0, 1)) * .45 * liso(t * 4) * (1 - g[..., 3]); return B * (1 - so[..., None]) * (1 - g[..., 3:]) + g[..., :3], B * (1 - so[..., None]), g
    def braco(s, f, a, d):   # o desenho 71 com a mao levada por d (o braco acompanha, o corpo fica)
        d = f32(d); h, w = a.shape; Y, X = np.mgrid[0:h, 0:w].astype(f32); u = ((X - 812) * .80 + (Y - 262) * .60) / 62; p = liso(u) * liso((X - 806) / 18) * liso((Y - 236) / 26); p = cv2.GaussianBlur(p, (0, 0), 4)
        mx, my = X - p * d[0], Y - p * d[1]
        for _ in range(6): k = cv2.remap(p, mx, my, 1); mx, my = X - k * d[0], Y - k * d[1]
        return cv2.remap(f, mx, my, cv2.INTER_CUBIC), cv2.remap(a, mx, my, 1)
