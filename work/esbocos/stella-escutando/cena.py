# A CENA DELA ESCUTANDO, em movimento leve, para o ESBOÇO (24/12): parte da pintura do Flow (cena-escutando.jpg). Os três arcos pintados saem e o som anda da
# caixinha até o fone; a luz do fone responde; as seis luzes do aro e as estrelas piscam de leve; ela respira. O vídeo de verdade, se aprovado, sai do Flow.
import cv2, numpy as np, subprocess, math, sys
A = cv2.imread('cena-escutando.jpg')
# os três arcos pintados saem: no lugar deles, o mesmo chão e a mesma borda da mesa de 88 px ao lado (a borda sobe 33 px nesse trecho)
z, v = (slice(955, 1064), slice(1236, 1330)), (slice(922, 1031), slice(1324, 1418)); d = A[z].astype(np.float32) - A[v].astype(np.float32); b = lambda q, r: cv2.GaussianBlur(q, (0, 0), r)
f = (d.sum(2) - b(d.sum(2), 7) > 16).astype(np.uint8); f[72:, :13] = 0; f[:14] = 0; f[:, 76:] = 0; f = cv2.dilate(f, np.ones((5, 5), np.uint8)).astype(np.float32); fora = 1 - cv2.dilate(f, np.ones((5, 5), np.uint8))[..., None]; luz = b(d * fora, 6) / (b(fora[..., 0], 6)[..., None] + 1e-3)
f = b(f, .8)[..., None]; A[z] = np.clip(A[z] * (1 - f) + (A[v] + luz) * f, 0, 255).astype(np.uint8)   # com a luz daqui
if '--ela' in sys.argv: cv2.imwrite('ela.png', cv2.resize(A[760:1440, 1150:1830], (1024, 1024), interpolation=cv2.INTER_LANCZOS4)); sys.exit()   # só ela, para a mão de desenhista (o quarto não é redesenhado)
W, H, FPS, S = 960, 540, 24, 5; N = FPS * S; F = W / 2560; B = cv2.resize(A, (W * 2, H * 2), interpolation=cv2.INTER_AREA); k = F * 2; Y, X = np.mgrid[0:H * 2, 0:W * 2].astype(np.float32)
g = cv2.cvtColor(B, cv2.COLOR_BGR2GRAY).astype(np.float32); ceu = np.zeros_like(g); ceu[int(10 * k):int(720 * k), int(2140 * k):int(2490 * k)] = 1
est = np.clip((g - cv2.GaussianBlur(g, (0, 0), 6) - 25) / 60, 0, 1) * ceu; est = cv2.GaussianBlur(est, (0, 0), 1.2); fase = (np.floor(X / 40) * 1.7 + np.floor(Y / 40) * 2.9)
aro = [((1100 + x) * k, (780 + y) * k) for x, y in ((391, 45), (463, 20), (549, 37), (598, 82), (528, 106), (440, 88))]; fone = (1574 * k, 994 * k); cx, cy = 1216 * k, 1050 * k
halo = lambda p, r: np.exp(-((X - p[0]) ** 2 + (Y - p[1]) ** 2) / (2 * r * r))
HA, HF = [halo(p, 13 * k) for p in aro], halo(fone, 20 * k)
R = np.hypot(X - cx, Y - cy); T = np.arctan2(Y - cy, X - cx); leque = np.exp(-((T + math.radians(17)) / math.radians(24)) ** 4)
corpo = np.exp(-((X - 1560 * k) / (150 * k)) ** 2 - ((Y - 1110 * k) / (120 * k)) ** 2)
o = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', '%dx%d' % (W, H), '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-crf', '20', '-preset', 'slow', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', 'escutando.mp4'], stdin=subprocess.PIPE)
for n in range(N):
    t = n / N; q = cv2.remap(B, X, Y + (0.9 * math.sin(2 * math.pi * t * 2) * corpo).astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
    q += (est * (0.55 + 0.45 * np.sin(2 * math.pi * t + fase)))[..., None] * 60 - est[..., None] * 25
    for i, h in enumerate(HA): q += h[..., None] * (18 * math.sin(2 * math.pi * (t * 2 + i / 6)))
    onda = np.zeros_like(X)
    for j in range(9):   # três sons por volta, três arcos em cada um
        u = (t * 3 + j / 3) % 3; r = (46 + 78 * u) * k
        if u < 3: onda += np.exp(-((R - r) / (2.6 * k)) ** 2) * math.sin(math.pi * min(u / 2.6, 1)) * 0.5
    q += (onda * leque)[..., None] * np.array([150, 165, 255], np.float32) * 0.62
    q += HF[..., None] * np.array([120, 120, 255], np.float32) * (0.12 + 0.28 * max(0, math.sin(2 * math.pi * t * 3)) ** 2)
    o.stdin.write(cv2.resize(np.clip(q, 0, 255).astype(np.uint8), (W, H), interpolation=cv2.INTER_AREA).tobytes())
o.stdin.close(); o.wait()
