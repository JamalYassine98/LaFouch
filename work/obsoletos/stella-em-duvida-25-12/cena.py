# A CENA DELA ESCUTANDO, em movimento leve, para o ESBOÇO (24/12): parte da pintura do Flow (cena-escutando.jpg) e das duas reações desenhadas pelo Qwen no PC
# (poses/: entendeu, em dúvida — só o quadrado dela; o quarto é o da pintura). Ela escuta → entendeu → escuta → ficou em dúvida. Os três arcos pintados saem e o som anda da
# caixinha até o fone; a luz do fone responde; as seis luzes do aro e as estrelas piscam de leve; ela respira. O vídeo de verdade, se aprovado, sai do Flow.
import cv2, numpy as np, subprocess, math, sys
A = cv2.imread('cena-escutando.jpg')
# os três arcos pintados saem: no lugar deles, o mesmo chão e a mesma borda da mesa de 88 px ao lado (a borda sobe 33 px nesse trecho)
z, v = (slice(955, 1064), slice(1236, 1330)), (slice(922, 1031), slice(1324, 1418)); d = A[z].astype(np.float32) - A[v].astype(np.float32); b = lambda q, r: cv2.GaussianBlur(q, (0, 0), r)
f = (d.sum(2) - b(d.sum(2), 7) > 16).astype(np.uint8); f[72:, :13] = 0; f[:14] = 0; f[:, 76:] = 0; f = cv2.dilate(f, np.ones((5, 5), np.uint8)).astype(np.float32); fora = 1 - cv2.dilate(f, np.ones((5, 5), np.uint8))[..., None]; luz = b(d * fora, 6) / (b(fora[..., 0], 6)[..., None] + 1e-3)
f = b(f, .8)[..., None]; A[z] = np.clip(A[z] * (1 - f) + (A[v] + luz) * f, 0, 255).astype(np.uint8)   # com a luz daqui
if '--ela' in sys.argv: cv2.imwrite('ela.png', cv2.resize(A[760:1440, 1150:1830], (1024, 1024), interpolation=cv2.INTER_LANCZOS4)); sys.exit()   # só ela, para a mão de desenhista (o quarto não é redesenhado)
W, H, FPS = 960, 540, 24; F = W / 2560; k = F * 2; Y, X = np.mgrid[0:H * 2, 0:W * 2].astype(np.float32)
def pose(nome):   # a pintura com o quadrado dela trocado pelo desenho da reação, sem emenda à vista
    if nome == 'escuta': return A
    p = cv2.resize(cv2.imread('poses/%s.png' % nome), (680, 680), interpolation=cv2.INTER_AREA).astype(np.float32); f = np.zeros((680, 680), np.float32); f[26:654 + 26, 100:640] = 1; f = b(f, 9)[..., None]
    q = A.astype(np.float32); q[760:1440, 1150:1830] = q[760:1440, 1150:1830] * (1 - f) + p * f; return q.astype(np.uint8)
P = {n: cv2.resize(pose(n), (W * 2, H * 2), interpolation=cv2.INTER_AREA) for n in ('escuta', 'entendeu', 'em-duvida')}
if '--cenas' in sys.argv: [cv2.imwrite('cena-%s.jpg' % n, pose(n), [1, 93]) for n in P if n != 'escuta']
g = cv2.cvtColor(P['escuta'], cv2.COLOR_BGR2GRAY).astype(np.float32); ceu = np.zeros_like(g); ceu[int(10 * k):int(720 * k), int(2140 * k):int(2490 * k)] = 1
est = np.clip((g - b(g, 6) - 25) / 60, 0, 1) * ceu; est = b(est, 1.2); fase = (np.floor(X / 40) * 1.7 + np.floor(Y / 40) * 2.9)
aro = [((1100 + x) * k, (780 + y) * k) for x, y in ((391, 45), (463, 20), (549, 37), (598, 82), (528, 106), (440, 88))]; fone = (1574 * k, 994 * k); cx, cy = 1216 * k, 1050 * k
halo = lambda p, r: np.exp(-((X - p[0]) ** 2 + (Y - p[1]) ** 2) / (2 * r * r))
HA, HF = [halo(p, 13 * k) for p in aro], halo(fone, 20 * k)
Q = np.hypot(X - cx, Y - cy); T = np.arctan2(Y - cy, X - cx); leque = np.exp(-((T + math.radians(17)) / math.radians(24)) ** 4)
corpo = np.exp(-((X - 1590 * k) / (190 * k)) ** 4 - ((Y - 1040 * k) / (230 * k)) ** 4)   # ela inteira: respira, e dá um pulinho de nada ao reagir
def filma(saida, roteiro):
    """roteiro = [(o que ela faz, por quantos segundos)]. Uma cena só = um laço de 5 s para o app: o fim emenda no começo (tudo o que se mexe dá voltas inteiras em 5 s)."""
    o = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', '%dx%d' % (W, H), '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-crf', '23', '-preset', 'slow', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', '-an', saida], stdin=subprocess.PIPE)
    n = 0; laco = len(roteiro) == 1
    for i, (nome, dura) in enumerate(roteiro):
        antes = P[roteiro[i - 1][0]]; alegre = nome == 'entendeu'
        for j in range(round(dura * FPS)):
            s, t = j / FPS, n / FPS; n += 1; v = 1 if laco else min(1, (j + 1) / 4)   # a virada em 4 quadros, como no anime (no app quem vira é a tela: .stPalco)
            base = P[nome] if v == 1 else cv2.addWeighted(antes, 1 - v, P[nome], v, 0)
            pulo = 0 if nome == 'escuta' else (-7 if alegre else 3) * k * math.exp(-s * 5) * math.sin(min(s * 9, math.pi))
            q = cv2.remap(base, X, Y - ((pulo + 0.9 * math.sin(2 * math.pi * t / 2.5)) * corpo).astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
            q += (est * (0.55 + 0.45 * np.sin(2 * math.pi * t / 5 + fase)))[..., None] * 60 - est[..., None] * 25
            for l, h in enumerate(HA): q += h[..., None] * ((40 if alegre else 18) * math.sin(2 * math.pi * (t * (1 if alegre else .4) + l / 6)) + (22 if alegre else 0))
            som = 0 if nome != 'escuta' else 1 if laco else min(1, s / .5) * min(1, max(0, dura - .35 - s) / .4)   # o som toca enquanto ela escuta e se cala antes de ela reagir
            if som:
                onda = np.zeros_like(X)
                for a in range(6):
                    u = (t * 1.2 + a / 2) % 3; onda += np.exp(-((Q - (46 + 78 * u) * k) / (2.6 * k)) ** 2) * math.sin(math.pi * min(u / 2.6, 1)) * .5 if u < 2.6 else 0
                q += (onda * leque)[..., None] * np.array([150, 165, 255], np.float32) * .62 * som + HF[..., None] * np.array([120, 120, 255], np.float32) * (.12 + .28 * max(0, math.sin(2 * math.pi * t * 1.2)) ** 2) * som
            o.stdin.write(cv2.resize(np.clip(q, 0, 255).astype(np.uint8), (W, H), interpolation=cv2.INTER_AREA).tobytes())
    o.stdin.close(); o.wait()

if '--app' in sys.argv:   # as três cenas do app (www/img/stella/cenas)
    d = sys.argv[sys.argv.index('--app') + 1]; [filma('%s/%s.mp4' % (d, c), [(n, 5)]) for n, c in (('escuta', 'escutando'), ('entendeu', 'entendeu'), ('em-duvida', 'duvida'))]
else: filma('escutando.mp4', [('escuta', 3.6), ('entendeu', 2.6), ('escuta', 3.2), ('em-duvida', 2.6)])   # a aprovada (24/12 23:10)
