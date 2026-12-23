"""ONDE fica cada parte da cabeca na pintura (rosto, franja, colo...). So marca; nenhum ponto da pintura e cortado nem mudado."""
import cv2, numpy as np, pathlib
sm = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(np.clip((np.asarray(x, float) - a) / (b - a), 0, 1))
ROSTOS = cv2.imread(str(pathlib.Path(__file__).parent.parent / 'rostos.png')); I = cv2.resize(ROSTOS[50:770, 130:640], (1224, 1728), interpolation=cv2.INTER_LANCZOS4)   # a primeira cabeca, grande
H, W = I.shape[:2]; f = I.astype(np.float32)
def poli(*P):
    m = np.zeros((H * 2, W * 2), np.uint8)
    for p in P: cv2.fillPoly(m, [np.int32(np.array(p) * 2)], 255)
    return cv2.resize(m, (W, H), interpolation=cv2.INTER_AREA) > 127
# --- fora dela (o fundo liso), por inundacao que para no traco
g = cv2.cvtColor(I, cv2.COLOR_BGR2LAB).astype(int); cz = cv2.cvtColor(I, cv2.COLOR_BGR2GRAY); FUNDO = np.median(f[:30].reshape(-1, 3), 0); fd = np.median(g[:30].reshape(-1, 3), 0)
claro = (cz > 158).astype(np.uint8); n, l, s, _ = cv2.connectedComponentsWithStats(claro, connectivity=4); igual = np.abs(g - fd).max(2) < 9; fora = l == l[5, 5]
for k in range(1, n):   # os vaos entre as mechas: claros, da cor do fundo por inteiro, e so embaixo
    if s[k, 4] > 60 and s[k, 1] > 940 and k != l[5, 5]:
        if igual[l == k].mean() > .55: fora |= l == k
fora = cv2.morphologyEx(fora.astype(np.uint8), cv2.MORPH_CLOSE, np.ones((3, 3), np.uint8)) > 0
ela = ~fora
# --- as janelas por onde se ve a pele entre as mechas da franja (por dentro do traco do cabelo)
JAN = [(222, 762), (222, 742), (225, 700), (229, 650), (234, 600), (238, 570), (243, 538), (244, 600), (248, 650), (259, 681), (272, 702), (279, 697), (277, 650), (283, 600), (293, 550), (305, 500), (323, 450), (341, 398), (334, 450), (336, 500), (342, 550), (351, 600), (371, 650), (395, 690), (417, 707), (412, 676), (404, 645), (396, 606), (408, 630), (424, 658), (442, 688), (462, 706), (458, 684), (450, 660), (438, 622), (449, 646), (463, 674), (481, 689), (500, 693), (548, 696), (546, 680), (541, 640), (538, 600), (535, 562), (543, 598), (560, 640), (572, 666), (585, 689), (590, 680), (587, 650), (583, 600), (582, 550), (586, 500), (590, 450), (591, 424), (597, 450), (616, 500), (641, 550), (667, 600), (700, 650), (728, 685), (747, 702), (742, 672), (734, 638), (722, 600), (714, 572), (727, 600), (752, 645), (786, 692), (815, 723), (815, 780), (806, 850), (791, 900), (763, 950), (742, 976), (728, 994), (760, 974), (795, 938), (819, 908), (815, 950), (807, 1000), (799, 1032), (793, 1048)]
ROSTO_C = [(793, 1048), (770, 1080), (700, 1118), (600, 1160), (540, 1183), (500, 1190), (480, 1186), (420, 1156), (340, 1108), (292, 1064), (266, 1014), (252, 960), (243, 900), (234, 850), (226, 812), (214, 775)]
rosto_v = poli(JAN + ROSTO_C[1:])   # o rosto que se ve
# a borda de baixo do rosto e a do traco: acerta pela escuridao
orelha_v = poli([(955, 742), (968, 731), (985, 727), (1003, 733), (1016, 748), (1027, 775), (1032, 810), (1030, 850), (1018, 885), (998, 915), (970, 940), (950, 953), (939, 957), (943, 900), (949, 850), (953, 800)])
# pescoco e colo
pesc_v = poli([(516, 1186), (540, 1184), (600, 1162), (700, 1119), (766, 1083), (768, 1100), (767, 1140), (764, 1168), (752, 1184), (735, 1220), (720, 1270), (715, 1310), (720, 1345), (735, 1375), (752, 1393), (730, 1424), (712, 1460), (701, 1500), (700, 1516), (660, 1534), (600, 1550), (560, 1553), (500, 1549), (450, 1534), (410, 1500), (392, 1450), (389, 1400), (396, 1355), (412, 1325), (430, 1310), (480, 1292), (522, 1268), (522, 1230), (516, 1195)], [(799, 1251), (846, 1284), (822, 1322), (790, 1352), (782, 1325), (782, 1290), (788, 1265)]) & ela
esq_v = ela & poli([(100, 790), (156, 806), (176, 826), (186, 822), (172, 797), (196, 806), (228, 823), (236, 858), (243, 905), (253, 962), (266, 1016), (292, 1066), (312, 1082), (350, 1400), (330, 1700), (60, 1700), (60, 1200)])
esq_v &= ~rosto_v & ~pesc_v
S_v = ela & poli([(940, 957), (952, 953), (970, 941), (998, 916), (1018, 886), (1022, 868), (1030, 910), (1036, 948), (1046, 1000), (1070, 1200), (1070, 1400), (930, 1450), (930, 1720), (660, 1720), (680, 1560), (700, 1500), (712, 1460), (730, 1424), (757, 1392), (790, 1356), (822, 1322), (846, 1290), (862, 1255), (876, 1225), (886, 1200), (898, 1150), (906, 1130), (926, 1022)])
atras_v = ela & (poli([(950, 604), (1200, 604), (1200, 900), (1040, 952), (1034, 946), (1030, 905), (1022, 868), (1034, 830), (1034, 790), (1022, 745), (1003, 731), (985, 725), (966, 729), (957, 738), (957, 640)]) | poli([(766, 1080), (796, 1052), (790, 1085), (778, 1130), (764, 1168), (768, 1140)]))
luaestrela = cv2.morphologyEx(((g[..., 2] - 128 > 17) & poli([(820, 400), (1080, 400), (1080, 620), (820, 620)])).astype(np.uint8), cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8)); luaestrela = cv2.dilate(luaestrela, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (15, 15))); lua_v = (luaestrela > 0) & ((cz < 118) | (g[..., 2] - 128 > 14)); lua_v = cv2.morphologyEx(lua_v.astype(np.uint8), cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8)); n, l, s, _ = cv2.connectedComponentsWithStats(lua_v); lua_v = np.isin(l, [k for k in range(1, n) if s[k, 4] > 900]) | poli([(1013, 428), (1032, 457), (1066, 461), (1047, 492), (1059, 531), (1018, 516), (990, 531), (990, 498), (974, 470), (1002, 460)])
frente_v = ela & ~rosto_v & ~orelha_v & ~pesc_v & ~esq_v & ~S_v & ~atras_v & ~lua_v
V = dict(esq=esq_v & ~frente_v, atras=atras_v, pesc=pesc_v & ~S_v, S=S_v & ~orelha_v, orelha=orelha_v, rosto=rosto_v & ela, frente=frente_v, lua=lua_v)
for k in list(V):
    n, l, s_, _ = cv2.connectedComponentsWithStats(V[k].astype(np.uint8))
    for c in range(1, n):
        if s_[c, 4] < 700:
            m = l == c; an = (cv2.dilate(m.astype(np.uint8), np.ones((5, 5), np.uint8)) > 0) & ~m; viz = max((j for j in V if j != k), key=lambda j: int((V[j] & an).sum()))
            if (V[viz] & an).any(): V[k] = V[k] & ~m; V[viz] = V[viz] | m
