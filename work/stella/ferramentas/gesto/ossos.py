"""OS OSSOS DE UMA IMAGEM OU DE UM VÍDEO (CLAUDINHO 23/12; dono: "tem todas as partes dela para montar… e com o esqueleto").
Lê a figura e devolve 133 pontos com a certeza de cada um: 17 do corpo, 6 dos pés, 68 do rosto, 21 de cada mão. Serve à régua (regua.py, o corpo)
e ao corpo único da Stella. Modelo: DWPose (IDEA-Research, Apache 2.0), dw-ll_ucoco_384.onnx, 134 MB, fora do projeto; roda sem placa.
   python3 ossos.py video.mp4 saida.npz      → P (quadros × 133 × x, y, certeza)"""
import os, sys, numpy as np, cv2
MODELO = os.environ.get('STELLA_OSSOS_MODELO') or '/home/claude/ferramentas/dwpose/dw-ll_ucoco_384.onnx'
W, H = 288, 384; MEDIA, DESVIO = np.array([123.675, 116.28, 103.53], np.float32), np.array([58.395, 57.12, 57.375], np.float32)
CORPO = dict(nariz=0, olhoE=1, olhoD=2, orelhaE=3, orelhaD=4, ombroE=5, ombroD=6, cotoveloE=7, cotoveloD=8, pulsoE=9, pulsoD=10, quadrilE=11, quadrilD=12, joelhoE=13, joelhoD=14, tornoE=15, tornoD=16)   # E e D = a esquerda e a direita DELA
PES, ROSTO, MAO_E, MAO_D = slice(17, 23), slice(23, 91), slice(91, 112), slice(112, 133)
LIGA = [(5, 7), (7, 9), (6, 8), (8, 10), (5, 6), (5, 11), (6, 12), (11, 12), (11, 13), (13, 15), (12, 14), (14, 16), (15, 17), (15, 19), (16, 20), (16, 22), (0, 1), (0, 2), (1, 3), (2, 4)] + [(b + a, b + c) for b in (91, 112) for f in range(5) for a, c in [(0, f * 4 + 1)] + [(f * 4 + k, f * 4 + k + 1) for k in (1, 2, 3)]]
_s = None
def _sessao():
    global _s
    if _s is None: import onnxruntime as o; k = o.SessionOptions(); k.intra_op_num_threads = 2; _s = o.InferenceSession(MODELO, k, providers=['CPUExecutionProvider'])
    return _s
def le(img, caixa):   # caixa = x0, y0, x1, y1 em volta dela
    x0, y0, x1, y1 = caixa; cx, cy = (x0 + x1) / 2, (y0 + y1) / 2; w, h = (x1 - x0) * 1.2, (y1 - y0) * 1.2
    if w / h > W / H: h = w * H / W
    else: w = h * W / H
    M = np.array([[W / w, 0, W / 2 - cx * W / w], [0, H / h, H / 2 - cy * H / h]]); q = cv2.cvtColor(cv2.warpAffine(img, M, (W, H), flags=cv2.INTER_LINEAR if w > W else cv2.INTER_CUBIC), cv2.COLOR_BGR2RGB)
    a, b = _sessao().run(None, {'input': ((q.astype(np.float32) - MEDIA) / DESVIO).transpose(2, 0, 1)[None]}); a, b = a[0], b[0]
    p = np.stack([a.argmax(1) / 2 / W * w + cx - w / 2, b.argmax(1) / 2 / H * h + cy - h / 2, np.minimum(a.max(1), b.max(1))], 1); return p
def caixa_de(p, forma, certeza=.3, sobra=.16):
    q = p[:23][p[:23, 2] > certeza]
    if len(q) < 5: return None
    x0, y0, x1, y1 = *q[:, :2].min(0), *q[:, :2].max(0); alto = max(y1 - y0, x1 - x0, 40); return (max(x0 - sobra * alto, 0), max(y0 - .2 * alto, 0), min(x1 + sobra * alto, forma[1]), min(y1 + .1 * alto, forma[0]))
def nota(p): return float(np.sort(p[:17, 2])[4:].mean())
def acha(img):   # onde ela esta, sem ninguem dizer: varre a imagem em janelas e afina na melhor
    h, w = img.shape[:2]; c = [(0, 0, w, h)] + [(x, y, x + l, y + a) for a, l in ((h, h * .75), (h * .75, h * .56), (h * .5, h * .38)) for x in np.arange(0, max(w - l, 1), l * .5) for y in np.arange(0, h - a + 1, max(a * .5, 1))]
    m = max((le(img, k) for k in c), key=nota)
    for sobra in (.45, .3, .16):   # primeiro larga, para um braço ou uma perna aberta não ficar de fora
        k = caixa_de(m, img.shape, sobra=sobra)
        if k is None: return m
        n = le(img, k); m = n if nota(n) >= nota(m) * .97 else m
    return m
def video(f, passo=1):
    c = cv2.VideoCapture(f); o = []; ant = None; k = -1
    while True:
        ok, i = c.read(); k += 1
        if not ok: break
        if k % passo: continue
        cx = caixa_de(ant, i.shape, sobra=.25) if ant is not None and nota(ant) > .45 else None; p = le(i, cx) if cx else acha(i)
        if cx and nota(p) < .45: p = acha(i)
        o.append(p); ant = p
    return np.array(o, np.float32)
def desenha(img, p, certeza=.3):
    for a, b in LIGA:
        if min(p[a, 2], p[b, 2]) > certeza: cv2.line(img, *[tuple(int(v * 8) for v in p[k, :2]) for k in (a, b)], (255, 200, 60) if a in (5, 7, 11, 13, 15) or 91 <= a < 112 else (60, 120, 255), 1 if a >= 91 else 2, cv2.LINE_AA, 3)
    return img
if __name__ == '__main__': np.savez_compressed(sys.argv[2], P=video(sys.argv[1]))
