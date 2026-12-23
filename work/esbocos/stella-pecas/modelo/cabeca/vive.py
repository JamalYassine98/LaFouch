"""Ela viva: respira, olha, inclina, pisca, sorri. A causa antes do efeito: a cabeca anda, o cabelo chega depois (mola). python3 vive.py saida.mp4"""
import sys, subprocess, math, cv2, numpy as np
from gira import quadro, H, W
from caras import cara, olhar
FPS, T = 24, 11.0; N = int(FPS * T)
def curva(ch, t):   # de pose em pose: sai devagar, chega devagar; segura entre elas
    for (a, va), (b, vb) in zip(ch, ch[1:]):
        if a <= t < b: u = (t - a) / (b - a); u = u * u * u * (u * (6 * u - 15) + 10); return va + (vb - va) * u
    return ch[-1][1] if t >= ch[-1][0] else ch[0][1]
GIRO = [(0, 0), (1.45, 0), (2.4, -9), (4.5, -8.4), (5.6, 4.5), (7.2, 4), (8.1, 1), (9.7, .6), (10.7, 0)]
ALTO = [(0, 0), (1.45, 0), (1.95, 2.4), (2.5, -2), (4.5, -1.4), (5.0, 2.8), (5.7, -.5), (7.2, 0), (8.1, 4.2), (9.5, 3), (10.6, 0)]
TOMBA = [(0, 0), (1.45, 0), (2.6, -3), (4.5, -2.4), (5.8, 3), (7.2, 2.6), (8.2, 7), (9.6, 6.2), (10.7, 0)]
OLHAR = [(0, 0), (1.22, 0), (1.36, -13), (2.0, -13), (2.7, -7), (4.22, -7), (4.36, 9), (5.2, 8), (5.9, 1), (6.7, 0)]   # os olhos vao antes da cabeca e voltam ao meio quando ela chega
PISCA = [1.75, 4.75, 6.35]; FELIZ = (7.95, 9.5)   # pisca quando vira (como gente) e uma vez no meio do olhar
def olho(t):
    if FELIZ[0] <= t < FELIZ[1]: return 'feliz'
    if FELIZ[0] - 4.5 / FPS <= t < FELIZ[0] - 2.5 / FPS or FELIZ[1] + 1.5 / FPS <= t < FELIZ[1] + 4.5 / FPS: return 'meio'
    if FELIZ[0] - 2.5 / FPS <= t < FELIZ[0] or FELIZ[1] <= t < FELIZ[1] + 1.5 / FPS: return 'fecha'
    for p in PISCA:
        k = round((t - p) * FPS)
        if k in (0, 3, 4): return 'meio'
        if k in (1, 2): return 'fecha'
    return 'aberto'
SORRI = [(0, 0), (FELIZ[0] - .5, 0), (FELIZ[0] - .08, 1), (FELIZ[1] + .1, 1), (FELIZ[1] + .6, 0)]   # a boca sorri aos poucos, antes dos olhos
def pinta(t):
    o, w = olho(t), curva(SORRI, t); q = cara(o); q = q if w < .01 else cara(o, 'feliz') if w > .99 else q * (1 - w) + cara(o, 'feliz') * w; return olhar(q, curva(OLHAR, t)) if o == 'aberto' else q
def poses():
    """o cabelo e um peso pendurado: a raiz (perto da orelha) anda com a cabeca; a ponta fica para tras, passa um pouco e para. Cada mecha tem comprimento e peso proprios."""
    K = [(38., 6.6, 20.), (27., 5.2, 23.)]; m = np.zeros((2, 2)); v = np.zeros((2, 2)); ant = va = None; b = np.zeros(2); o = []
    for i in range(-2 * FPS, N):
        t = i / FPS; r = math.sin(2 * math.pi * t / 3.6667); p = [curva(GIRO, t) + .35 * math.sin(2 * math.pi * t / 5.5), curva(ALTO, t) + .55 * r, curva(TOMBA, t) + .3 * math.sin(2 * math.pi * t / 5.5 + 1)]
        raiz = np.array([p[0] * 3. + p[2] * 3.5, -p[1] * 3.]); ant = raiz if ant is None else ant; vel = (raiz - ant) * FPS; ant = raiz; va = vel if va is None else va; ac = (vel - va) * FPS; va = vel
        for q, (k, c, g) in enumerate(K):
            for _ in range(8): v[q] += (-k * m[q] - c * v[q] - g * ac / 10) / (FPS * 8); m[q] += v[q] / (FPS * 8)
        b += (np.array([p[0] * 1.1 + p[2] * 1.3, -5.5 * r - abs(p[2]) * .5]) - b) * .11   # os ombros vao atras da cabeca, pouco, e a respiracao
        o.append((t, p, (tuple(m[0] * (1, .5) + b), tuple(m[1] * (1, .5) + b), tuple(b), 1.1 * math.sin(2 * math.pi * t / 3.6667 - 1))))
    return [q for q in o if q[0] >= 0]
if __name__ == '__main__':
    P = poses(); print('balanco maximo da ponta %.0f pontos' % max(abs(q[2][0][0] - q[2][2][0]) for q in P)); so = [int(float(x) * FPS) for x in sys.argv[2:]]
    if so: L = [cv2.resize(quadro(*P[i][1], P[i][2], pinta(P[i][0])).astype(np.uint8), None, fx=.4, fy=.4, interpolation=cv2.INTER_AREA) for i in so]; cv2.imwrite(sys.argv[1], np.vstack([np.hstack(L[k:k + 4]) for k in range(0, len(L), 4)])); sys.exit()
    w, h = 936, 1152; f = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{w}x{h}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-crf', '15', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', sys.argv[1]], stdin=subprocess.PIPE)
    for t, p, s in P: f.stdin.write(cv2.resize(quadro(*p, s, pinta(t)).astype(np.uint8), (w, h), interpolation=cv2.INTER_AREA).tobytes())
    f.stdin.close(); f.wait()
