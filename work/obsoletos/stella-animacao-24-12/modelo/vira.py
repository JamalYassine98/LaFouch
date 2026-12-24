"""ELA GIRANDO NO LUGAR (o plano, etapa 2). Os 8 lados de lados.npz; entre dois lados cada ponto marcado do corpo (olho, lua, ombro, cotovelo, barra da saia, pe) anda do lugar dele num desenho ao lugar dele no outro.
Metade do caminho e do desenho A, a outra metade do B: nunca dois desenhos misturados (nao ha fantasma). python3 vira.py saida.mp4"""
import cv2, numpy as np, pathlib, sys, subprocess
A = pathlib.Path(__file__).parent; f32 = np.float32; H, W = 1000, 600
# cada ponto: onde esta na frente, no meio de lado, no perfil esquerdo, quase de costas, de costas (os lados da direita sao os mesmos, virados)
P = {
 'topo': [(300, 40), (298, 40), (312, 40), (300, 40), (300, 40)], 'cab-e': [(213, 145), (210, 140), (219, 125), (208, 118), (215, 145)], 'cab-d': [(387, 145), (387, 145), (397, 145), (385, 145), (385, 145)], 'cima-e': [(232, 85), (230, 80), (240, 75), (232, 75), (232, 85)], 'cima-d': [(368, 85), (370, 80), (380, 80), (368, 80), (368, 85)],
 'lua': [(365, 118), (350, 118), (312, 117), (270, 115), (232, 115)], 'orelha': [(374, 165), (357, 168), (322, 168), (258, 170), (222, 170)], 'olho-e': [(331, 163), (309, 163), (259, 158), (218, 158), None], 'olho-d': [(270, 163), (250, 163), None, None, None], 'nariz': [(300, 185), (265, 185), (230, 177), (221, 180), None], 'queixo': [(300, 229), (279, 228), (252, 220), (233, 212), None], 'boca': [(300, 203), (277, 203), (247, 197), None, None],
 'cab-meio-d': [(394, 200), (395, 195), (405, 200), (398, 200), (398, 200)], 'ponta-d': [(430, 316), (433, 316), (434, 325), (429, 316), (429, 316)], 'ponta-e': [(172, 315), (196, 310), (243, 297), (202, 298), (171, 316)], 'mecha-e': [(262, 300), (241, 300), (247, 290), None, None], 'mecha-d': [(348, 303), (318, 307), (265, 305), None, None],
 'peito': [(230, 340), (222, 340), (238, 340), None, None], 'costa': [(370, 340), (352, 340), (364, 340), None, None],
 'cint-e': [(237, 432), (228, 432), (242, 432), (250, 430), (239, 430)], 'cint-d': [(363, 432), (350, 432), (352, 432), (361, 430), (361, 430)], 'barra-e': [(183, 602), (181, 600), (208, 607), (194, 600), (182, 599)], 'barra-d': [(417, 602), (411, 600), (407, 605), (418, 598), (418, 599)], 'barra-m': [(300, 638), (290, 638), (300, 639), (300, 639), (300, 638)],
 # o braco esquerdo dela (o que passa na frente do corpo no perfil)
 'be-dentro': [(372, 350), (350, 350), (297, 350), (202, 350), (198, 350)], 'be-fora': [(402, 350), (401, 350), (355, 350), (260, 350), (228, 350)], 'be-cot-d': [(392, 470), (372, 470), (281, 470), (170, 470), (173, 470)], 'be-cot-f': [(441, 470), (431, 470), (345, 470), (227, 470), (215, 470)], 'be-pul-d': [(407, 524), (395, 524), (282, 530), (172, 527), (176, 508)], 'be-pul-f': [(439, 520), (427, 520), (322, 530), (208, 527), (200, 508)], 'be-mao': [(455, 591), (432, 597), (292, 592), (166, 594), (180, 572)],
 # as pernas: a esquerda dela e a direita dela
 'pe-j-a': [(311, 700), (309, 700), (280, 700), (249, 700), (239, 700)], 'pe-j-b': [(362, 700), (362, 700), (339, 700), (302, 700), (289, 700)], 'pe-m-a': [(322, 820), (329, 820), (304, 830), (261, 830), (239, 820)], 'pe-m-b': [(361, 820), (370, 820), (348, 830), (307, 830), (280, 820)], 'pe-ponta': [(311, 952), (287, 953), (238, 952), (224, 916), (246, 952)], 'pe-calc': [(356, 950), (366, 920), (348, 945), (305, 948), (291, 952)],
 'pd-j-a': [(239, 700), (239, 700), (269, 700), (319, 700), (311, 700)], 'pd-j-b': [(289, 700), (289, 700), (281, 702), (369, 700), (362, 700)], 'pd-m-a': [(239, 820), (253, 812), (290, 818), (335, 812), (322, 820)], 'pd-m-b': [(280, 820), (295, 810), (303, 820), (376, 812), (361, 820)], 'pd-ponta': [(246, 952), (218, 935), (229, 925), (304, 905), (311, 952)], 'pd-calc': [(291, 952), (295, 905), (300, 915), (369, 928), (356, 952)]}
# o braco direito dela some atras do corpo no perfil: vai para tras de um lado e sai do outro
BD = {'fora': [(198, 350), (203, 350), (238, 350), (402, 350), (402, 350)], 'cot': [(159, 470), (172, 470), (226, 470), (427, 470), (427, 470)], 'pul': [(161, 522), (171, 512), (222, 512), (424, 505), (424, 508)], 'mao': [(145, 591), (160, 576), (214, 580), (420, 572), (420, 572)]}; BD2 = {'fora': (357, 350), 'cot': (372, 470), 'pul': (384, 512), 'mao': (396, 572)}
FIXO = [(0, 0), (300, 0), (600, 0), (0, 500), (600, 500), (0, 1000), (300, 1000), (600, 1000)]
def pares(i, j):   # os pontos que os dois desenhos tem
    a, b = [], []
    for k, v in P.items():
        if v[i] and v[j]: a.append(v[i]); b.append(v[j])
    for k, v in BD.items(): q = BD2[k] if (i, j) == (2, 3) else v[i]; a.append(q); b.append(v[j])
    return f32(a), f32(b)
LADO = ['frente', 'frente34', 'esquerda', 'costas34', 'costas', 'costas34d', 'direita', 'direita34']; Z = {k: v for k, v in np.load(A / 'lados.npz').items()}
for k in Z: a = Z[k][..., 3:].astype(f32) / 255; Z[k] = np.dstack([Z[k][..., :3] * a, a * 255]).astype(f32)
def passo(n):   # do lado n ao n+1: os dois desenhos e os pontos de cada um
    n %= 8; m = (n + 1) % 8
    if n < 4: a, b = pares(n, n + 1)
    else: b, a = pares(8 - n - 1, 8 - n); a, b = a * [-1, 1] + [600, 0], b * [-1, 1] + [600, 0]
    return LADO[n], LADO[m], f32(a), f32(b)
gx, gy = np.meshgrid(np.arange(0, W + 8, 8, dtype=f32), np.arange(0, H + 8, 8, dtype=f32))
def leva(img, de, para):   # chapa fina: cada ponto marcado vai exatamente para o lugar; o resto acompanha
    de, para = np.vstack([de, FIXO]).astype(float), np.vstack([para, FIXO]).astype(float); n = len(de); U = lambda r2: r2 * np.log(r2 + 1e-6); K = U(((para[:, None] - para[None]) ** 2).sum(2)) + np.eye(n) * 260.; Q = np.hstack([np.ones((n, 1)), para]); L = np.block([[K, Q], [Q.T, np.zeros((3, 3))]]); c = np.linalg.solve(L, np.vstack([de - para, np.zeros((3, 2))])); g = np.stack([gx.ravel(), gy.ravel()], 1).astype(float); d = U(((g[:, None] - para[None]) ** 2).sum(2)) @ c[:n] + np.hstack([np.ones((len(g), 1)), g]) @ c[n:]; m = (g + d).reshape(*gx.shape, 2).astype(f32); m = cv2.warpAffine(m, f32([[8, 0, 0], [0, 8, 0]]), (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    return cv2.remap(img, m[..., 0], m[..., 1], cv2.INTER_CUBIC, borderMode=cv2.BORDER_CONSTANT).clip(0, 255)
CORPO = [k for k in P if not k.startswith(('be-', 'pe-', 'pd-'))]
def lado(g, anda=.5):   # g: 0 a 8, uma volta. Cada desenho anda so ate onde nao deforma (anda = parte do caminho); no meio da virada, que e o instante mais rapido, troca
    n = int(np.floor(g)) % 8; t = g - np.floor(g); a, b, pa, pb = passo(n); dificil = n in (1, 2, 5, 6); s = t * anda if t < .5 else (1 - t) * anda
    if s < 1e-3: return Z[a] if t < .5 else Z[b]
    img, de, para = (Z[a], pa, pb) if t < .5 else (Z[b], pb, pa); i0 = min(n, 7 - n); q = de + (para - de) * s
    if dificil:   # o braco e as pernas passam na frente do corpo: acompanham o corpo onde estao, sem puxar
        nomes = [k for k in P if P[k][i0] and P[k][i0 + 1]]; c = np.array([k in CORPO for k in nomes] + [False] * 4); de, q = de[c], q[c]; yq = [700, 830, 940]; pe = f32([[x, y] for y in yq for x in (230, 300, 370)]); de, q = np.vstack([de, pe]), np.vstack([q, pe])
    return leva(img, de, q)
def no_fundo(q, F=(205, 207, 207)): return (q[..., :3] + np.array(F, f32) * (1 - q[..., 3:] / 255)).clip(0, 255).astype(np.uint8)
if __name__ == '__main__':
    if sys.argv[1].endswith('.png'): L = [no_fundo(lado(g))[:, 90:510] for g in (.25, .49, .51, 1.25, 1.49, 1.51, 1.75, 2.25, 2.49, 2.51, 2.75, 3.49)]; cv2.imwrite(sys.argv[1], cv2.resize(np.vstack([np.hstack(L[:6]), np.hstack(L[6:])]), None, fx=.75, fy=.75, interpolation=cv2.INTER_AREA)); sys.exit()
    FPS = 24; cur = lambda u: u * u * u * (u * (6 * u - 15) + 10)
    PASSOS = [(.8, 0, 0), (.75, 0, 4), (.7, 4, 4), (.75, 4, 8), (.9, 8, 8), (2.4, 8, 12), (.5, 12, 12), (2.4, 12, 16), (.6, 16, 16)]   # gira rapido (como gente) e depois devagar, para conferir
    f = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-crf', '15', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', sys.argv[1]], stdin=subprocess.PIPE)
    for dur, a, b in PASSOS:
        n = round(dur * FPS)
        for k in range(n): f.stdin.write(no_fundo(lado(a + (b - a) * cur((k + 1) / n))).tobytes())
    f.stdin.close(); f.wait()
