"""Poe no quarto COMPLETO a Stella isolada de uma cena feita no comodo vazio: python3 monta-cena.py <cena> [quadros para olhar]
Um lugar so para todas: o tamanho vem da camera do quarto (pontas.py); a cena diz so por onde ela anda."""
import cv2, numpy as np, subprocess, sys, pathlib
from pontas import chao, tela, D, A, ALTURA
nome = sys.argv[1]; Z = np.load(D / 'quarto/pecas.npz'); S = np.load(A / ('silhueta-%s.npz' % nome))['s']; N = len(S); f32 = np.float32
R = cv2.imread(str(A / 'R.png')).astype(f32); H, W = R.shape[:2]; oc = np.zeros((H, W), f32)
for n in ('mesa', 'caderno', 'cadeira', 'lapis'):
    x, y = int(Z[n + '.x']), int(Z[n + '.y']); a = Z[n + '.a']; h, w = a.shape; oc[y:y + h, x:x + w] = np.maximum(oc[y:y + h, x:x + w], a)
# chao = onde o peso dela encosta no VIDEO (quadro: x, y) · vai = o mesmo ponto no QUARTO (None = o mesmo lugar) · troca = quadro em que o caminho comeca/acaba
CENAS = {'janela': dict(pe={0: (238, 577), 30: (240, 577), 160: (880, 539), 239: (886, 539)}, vai=None, frase=None),
         'alegria': dict(pe={0: (633, 437), 36: (633, 438), 44: (625, 455), 56: (608, 524), 72: (600, 622), 96: (585, 688), 104: (575, 684), 150: (545, 673), 168: (505, 627), 239: (495, 625)}, vai=((1100, 655), (1238, 800)), frase=(36, 104))}
C = CENAS[nome]; Q = np.array(sorted(C['pe'])); XY = np.array([C['pe'][q] for q in Q], float); K = np.array([1184 / 1280, 666 / 720]); O = np.array([420, 236])
pes = np.stack([cv2.GaussianBlur(np.interp(np.arange(N), Q, XY[:, k]).astype(f32)[None], (0, 0), 3, borderType=cv2.BORDER_REPLICATE)[0] for k in (0, 1)], 1)
liso = lambda t: np.clip(t, 0, 1) ** 2 * (3 - 2 * np.clip(t, 0, 1))
def testa(i): m = S[i] > 127; t = np.where(m.any(1))[0][0]; return np.median([np.ptp(np.where(m[y])[0]) for y in range(t + 18, t + 48)])
T = cv2.GaussianBlur(np.array([testa(i) for i in range(N)], f32)[None], (0, 0), 7, borderType=cv2.BORDER_REPLICATE)[0]   # o tamanho da cabeca no video
alt = lambda p: p[1] - tela(chao(*p) + [0, ALTURA, 0])[1]; REL = T[0] * K[0] / alt(pes[0] * K + O)   # a cabeca dela em relacao a altura, da pintura do comeco
v = cv2.VideoCapture(str(D / 'cenas' / (nome + '.mp4'))); F = [v.read()[1] for _ in range(N)]
def solta(i): a = cv2.GaussianBlur(liso((S[i].astype(f32) / 255 - .4) / .4), (3, 3), 0); return np.dstack([F[i].astype(f32) * a[..., None], a])
def onde(i):
    if C['vai'] is None: return pes[i] * K + O, K[0]
    a, b = C['frase']; y0, y1 = pes[a][1], pes[b][1]; u = 1. if i > b else np.clip((pes[i][1] - y0) / (y1 - y0), 0, 1); p = np.array(C['vai'][0]) * (1 - u) + np.array(C['vai'][1]) * u; return p, REL * alt(p) / T[i]
def cena(i):
    p, s = onde(i); q = cv2.warpAffine(solta(i), f32([[s, 0, p[0] - s * pes[i][0]], [0, s, p[1] - s * pes[i][1]]]), (W, H), flags=cv2.INTER_AREA if s < .9 else cv2.INTER_LINEAR); a = q[..., 3]; ys, xs = np.where(a > .5); b = ys.max(); L = xs[ys > b - 22 * s - 8]
    no_ar = np.clip((p[1] - b) / 40, 0, 1); cx, lar = (L.min() + L.max()) / 2, max(26, (L.max() - L.min()) * .62); so = np.zeros((H, W), f32); cv2.ellipse(so, (int(cx * 8), int((max(b, p[1]) - 5) * 8)), (int(lar * (1 - .35 * no_ar) * 8), int((8 + lar * .13) * 8)), 8, 0, 360, 1., -1, shift=3); so = cv2.GaussianBlur(so, (0, 0), 5 + 5 * no_ar) * (.5 - .22 * no_ar) * (1 - oc)
    k = (1 - oc)[..., None]; return (R * (1 - so[..., None]) * (1 - q[..., 3:] * k) + q[..., :3] * k).clip(0, 255).astype(np.uint8)
def grava(arq, w, h, gera):
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', '%dx%d' % (w, h), '-r', '24', '-i', '-', '-c:v', 'libx264', '-crf', '15', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', str(arq)], stdin=subprocess.PIPE)
    for i in range(N): p.stdin.write(gera(i).tobytes())
    p.stdin.close(); p.wait()
if len(sys.argv) > 2: cv2.imwrite('/tmp/s3/cenas/m.jpg', cv2.resize(np.vstack([np.hstack([cena(int(j))[200:902, 620:1604] for j in l.split(',')]) for l in sys.argv[2:]]), None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA)); sys.exit()
grava(A / (nome + '-no-quarto.mp4'), W, H, cena)
def so_ela(i): q = solta(i); return (q[..., :3] + np.array([74, 52, 44], f32) * (1 - q[..., 3:])).clip(0, 255).astype(np.uint8)
grava(A / (nome + '-so-ela.mp4'), 1280, 720, so_ela)
