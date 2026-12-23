"""O MODELO DELA (dono 22/12 22:41: "o que eu queria era ter o MODELO dela em perfeito estado, e dali poder fazer quantas animacoes a gente quiser").
Um angulo da folha aprovada (desenhos/em-pe) vira pecas inteiras: o que ficava escondido atras de outra peca tambem e pintado. Nada e redesenhado: a cor e o traco sao os da folha.
   python3 pecas.py            -> a folha das pecas, para conferir"""
import cv2, numpy as np, pathlib
A = pathlib.Path(__file__).parent; f32 = np.float32; H = W = 1024
def limpa(I):   # a sobra do fundo verde sai da beirada; o traco escuro fica
    a = I[..., 3].astype(f32) / 255; c = I[..., :3].astype(f32); m = (c[..., 0] + c[..., 2]) / 2; perto = cv2.dilate((a < .98).astype(np.uint8), np.ones((9, 9))) > 0
    sobra = np.maximum(c[..., 1] - np.maximum(m, np.minimum(c[..., 0], c[..., 2]) + 2), 0) * perto; c[..., 1] -= sobra; c -= (sobra * .8)[..., None]
    return c.clip(0, 255), np.clip((a - .35) / .6, 0, 1)
def area(p, mole=.6): m = np.zeros((H * 4, W * 4), np.uint8); cv2.fillPoly(m, [np.int32(np.array(p, f32) * 4)], 255); m = cv2.resize(m, (W, H), interpolation=cv2.INTER_AREA).astype(f32) / 255; return cv2.GaussianBlur(m, (0, 0), mole) if mole else m
def estende(c, vale, onde):   # leva a cor da peca para dentro do lugar escondido
    y, x = np.where(onde > 0); y0, y1, x0, x1 = max(y.min() - 30, 0), y.max() + 30, max(x.min() - 30, 0), x.max() + 30
    s = (slice(y0, y1), slice(x0, x1)); q = cv2.inpaint(c[s].astype(np.uint8), ((vale[s] < .9)).astype(np.uint8), 4, cv2.INPAINT_TELEA).astype(f32); o = c.copy(); o[s] = q; return o
FRENTE34 = dict(
    arquivo='frente34.png',
    ossos=dict(quadril=(505, 548), cintura=(502, 440), peito=(505, 330), pescoco=(512, 262), ombroD=(584, 300), cotoveloD=(596, 405), pulsoD=(619, 535), pontaD=(638, 606), ombroE=(441, 296), cotoveloE=(422, 405), pulsoE=(398, 522), pontaE=(384, 590),
               coxaE=(476, 560), joelhoE=(485, 738), peE=(494, 902), dedosE=(445, 945), coxaD=(541, 560), joelhoD=(546, 742), peD=(562, 912), dedosD=(515, 960)),
    bracoD=[(588, 279), (595, 282), (599, 288), (603, 302), (607, 325), (610, 350), (614, 366), (640, 380), (680, 480), (680, 620), (618, 620), (612, 590), (606, 541), (600, 521), (588, 510), (583, 480), (578, 455), (575, 435), (571, 410), (567, 385), (562, 362), (560, 342), (564, 322), (571, 302), (579, 287)],
    bracoE=[(450, 271), (441, 275), (435, 283), (431, 298), (428, 315), (424, 335), (421, 350), (400, 360), (340, 480), (340, 620), (396, 600), (402, 570), (409, 532), (419, 500), (430, 470), (440, 448), (440, 433), (429, 417), (433, 400), (436, 385), (434, 365), (433, 345), (436, 330), (442, 312), (446, 296)],
    tronco=[(462, 264), (478, 258), (491, 249), (496, 256), (490, 264), (499, 277), (528, 262), (575, 265), (588, 274), (597, 288), (592, 312), (580, 335), (566, 352), (563, 366), (566, 390), (569, 428), (561, 446), (500, 456), (440, 446), (429, 417), (433, 400), (436, 385), (434, 365), (433, 345), (434, 328), (436, 305), (440, 285), (450, 270)],
    pescoco=[(494, 225), (535, 215), (535, 235), (528, 263), (499, 277), (489, 265), (495, 252)],
    saia=[(440, 434), (470, 436), (500, 439), (525, 442), (561, 435), (561, 447), (576, 468), (584, 500), (589, 511), (601, 522), (606, 541), (613, 580), (640, 612), (640, 640), (585, 652), (500, 660), (430, 650), (380, 625), (388, 605), (402, 566), (410, 530), (419, 500), (430, 470), (440, 448)],
    frente=[(300, 0), (700, 0), (700, 170), (606, 185), (600, 205), (592, 235), (579, 265), (572, 268), (560, 274), (550, 282), (546, 293), (549, 303), (558, 311), (552, 316), (545, 309), (540, 317), (533, 326), (519, 326), (528, 316), (523, 304), (522, 292), (530, 277), (525, 266), (526, 254), (533, 236), (534, 226), (515, 234), (499, 242), (488, 243), (470, 231), (456, 216), (452, 206), (455, 238), (463, 262), (464, 280), (457, 292), (451, 301), (452, 310), (458, 317), (449, 316), (442, 306), (442, 297), (450, 285), (450, 272), (444, 262), (437, 240), (434, 212), (300, 205)],
    pernaE=[(430, 640), (507, 640), (507, 700), (512, 780), (512, 935), (400, 965), (400, 900), (440, 700)], pernaD=[(508, 640), (600, 640), (600, 985), (480, 985), (480, 948), (530, 900), (530, 800), (508, 700)])
def corta(M):
    c, a = limpa(cv2.imread(str(A.parent / 'desenhos/em-pe' / M['arquivo']), -1)); P = {}; m = {k: area(M[k]) for k in ('bracoD', 'bracoE', 'tronco', 'pescoco', 'saia', 'frente', 'pernaE', 'pernaD')}
    yy, xx = np.mgrid[:H, :W].astype(f32); por = lambda k: (c, m[k] * a)
    P['frente'] = por('frente'); P['bracoD'] = por('bracoD'); P['saia'] = por('saia'); P['pescoco'] = (estende(c, m['pescoco'] * (1 - m['frente']), m['pescoco']), m['pescoco'])
    fr = np.maximum(m['frente'], m['bracoE'] * 0); t_ = m['tronco']; ve = t_ * (1 - fr) * (1 - np.where(xx > 575, m['bracoD'], 0)); ve = cv2.erode(ve, np.ones((3, 3))) * (yy < 438); P['tronco'] = (estende(c, np.where(t_ > .5, ve, 0), t_), t_)
    # o braco de la continua por tras da saia e do tronco
    b = m['bracoE'] * a * (1 - m['frente']); atras = area([(446, 272), (452, 300), (446, 330), (446, 400), (447, 440), (438, 470), (428, 500), (420, 531), (404, 530), (415, 480), (425, 440), (425, 400), (430, 340), (436, 290)]); dentro = cv2.erode(b, np.ones((7, 7))); P['bracoE'] = (np.where((b > .6)[..., None] & (cv2.erode(b, np.ones((3, 3))) > .5)[..., None] | (xx < 425)[..., None] & (yy > 531)[..., None], c, estende(c, dentro, np.maximum(b, atras))), np.maximum(b, atras))
    # o cabelo de tras: tudo o que sobra dele, e o que o pescoco e os ombros tapavam
    resto = a * (yy < 364) * np.prod([1 - np.where(m[k] > .5, 1, 0) for k in ('frente', 'bracoD', 'bracoE', 'pescoco')], 0) * (1 - (area([(462, 264), (478, 258), (494, 249), (499, 277), (533, 262), (548, 247), (552, 262), (575, 265), (592, 276), (605, 330), (605, 450), (430, 450), (440, 285), (450, 270)], 0) > .5)); tampa = area([(438, 150), (600, 150), (604, 250), (606, 300), (590, 292), (560, 285), (460, 285), (440, 262)], 1.5)
    P['costas'] = (np.where((resto > .6)[..., None], c, estende(c, cv2.erode(resto.astype(f32), np.ones((3, 3))) * (yy > 200), np.maximum(tampa, resto))), np.maximum(resto, tampa).astype(f32))
    for k, (x0, x1, topo) in dict(pernaE=(462, 505, (452, 505)), pernaD=(511, 578, (512, 574))).items():   # a coxa continua ate o quadril, por baixo da saia
        q, al = c.copy(), m[k] * a * (yy > 652); l = 668; v = cv2.remap(c, xx + (l - yy).clip(0) * (.10 if k == 'pernaE' else .02), np.where(yy < l, l, yy).astype(f32), cv2.INTER_LINEAR); al_ = cv2.remap(m[k] * a, xx + (l - yy).clip(0) * (.10 if k == 'pernaE' else .02), np.where(yy < l, l, yy).astype(f32), cv2.INTER_LINEAR); P[k] = (v, al_ * (yy > 535))
    P['frente'] = (c, P['frente'][1]); som = P['frente'][0].copy()
    for (x, y, r1, r2), l in (((463, 178, 16, 17), 1), ((521, 177, 19, 18), 1)):   # a palpebra: a pele dela cobre o olho e o cilio desce
        e = cv2.GaussianBlur(np.clip(1.6 - 1.6 * np.maximum(((xx - x) / r1) ** 2 + ((yy - y) / r2) ** 2 - .62, 0) / .38, 0, 1).astype(f32), (0, 0), .8); pele = np.array([214, 228, 251], f32); som = som * (1 - e[..., None]) + pele * e[..., None]
        s = 8; L = np.zeros((80 * s, 80 * s), np.uint8); cv2.ellipse(L, (40 * s, int(34 * s)), (int(r1 * .92 * s), int(8 * s)), 0, 18, 162, 255, int(2.1 * s), cv2.LINE_AA); L = cv2.resize(L, (80, 80), interpolation=cv2.INTER_AREA).astype(f32) / 255; Y, X = y - 34, x - 40; g = som[Y:Y + 80, X:X + 80]; g[:] = g * (1 - L[..., None]) + np.array([62, 48, 58], f32) * L[..., None]
    P['fecha'] = (som, P['frente'][1]); return P
ORDEM = ['costas', 'bracoE', 'pernaE', 'pernaD', 'pescoco', 'tronco', 'saia', 'bracoD', 'frente']
if __name__ == '__main__':
    P = corta(FRENTE34); T = []
    for k in [None] + ORDEM + ['fecha']:
        o = np.full((H, W, 3), 150, f32)
        for n in (ORDEM if k is None else [k]): c, a = P[n]; o = o * (1 - a[..., None]) + c * a[..., None]
        o = o[40:980, 350:670].astype(np.uint8).copy(); cv2.putText(o, k or 'inteira', (6, 24), 0, .8, (0, 0, 0), 2); T.append(o)
    while len(T) % 6: T.append(np.full_like(T[0], 150))
    cv2.imwrite('/tmp/s3/cenas/pecas.png', np.vstack([np.hstack(T[i:i + 6]) for i in range(0, len(T), 6)]).astype(np.uint8))
