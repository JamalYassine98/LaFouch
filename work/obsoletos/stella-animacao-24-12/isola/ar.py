"""O QUARTO RESPIRA em qualquer cena (um lugar so): as estrelas piscam no vidro, a poeira anda na luz da janela, o quadro pulsa de leve."""
import cv2, numpy as np
f32 = np.float32
class Ar:
    def __init__(s, R, sem=7):
        s.H, s.W = R.shape[:2]; r = np.random.default_rng(sem); v = np.zeros((s.H, s.W), np.uint8); cv2.fillPoly(v, [np.array([(1385, 20), (1430, 10), (1420, 110), (1370, 95)]), np.array([(1475, 5), (1535, 20), (1545, 135), (1462, 118)]), np.array([(1350, 150), (1425, 160), (1385, 410), (1325, 380)]), np.array([(1460, 160), (1535, 170), (1480, 460), (1410, 430)])], 1)
        g = R.max(2) - cv2.GaussianBlur(R.max(2), (0, 0), 4); p = (g == cv2.dilate(g, np.ones((9, 9)))) & (g > 38) & (v > 0); ys, xs = np.where(p); s.est = [(x, y, r.uniform(0, 6.28), r.uniform(.7, 2.2), .25 + .5 * r.random()) for x, y in zip(xs, ys)]
        b = np.zeros((s.H, s.W), f32); cv2.fillPoly(b, [np.array([(1325, 120), (1290, 415), (1215, 640), (1010, 560), (1120, 300)])], 1.); s.feixe = cv2.GaussianBlur(b, (0, 0), 28); s.po = np.c_[r.uniform(1000, 1330, 70), r.uniform(120, 660, 70), r.uniform(0, 6.28, 70), r.uniform(.6, 1.5, 70), r.uniform(-5, 5, 70), r.uniform(2, 7, 70)]
        t = np.zeros((s.H, s.W), f32); cv2.fillPoly(t, [np.array([(236, 150), (948, 70), (936, 404), (318, 580)])], 1.); s.tv = cv2.GaussianBlur(t, (0, 0), 14)[..., None] * f32([9, 7, 2])
    def poe(s, O, t, ela):
        O = O + s.tv * float(.5 * np.sin(t * 1.3) + .3 * np.sin(t * 2.9 + 1)) * (1 - ela)[..., None]; L = np.zeros((s.H, s.W), f32)
        for x, y, f, w, k in s.est: cv2.circle(L, (int(x * 8), int(y * 8)), 8, float(60 * k * np.sin(w * t + f)), -1, cv2.LINE_AA, 3)
        L = cv2.GaussianBlur(L, (0, 0), 1.1) * 2.2; P = np.zeros((s.H, s.W), f32)
        for x, y, f, r, vx, vy in s.po:
            u, v = 1000 + (x - 1000 + vx * t + 9 * np.sin(t * .5 + f)) % 330, 120 + (y - 120 + vy * t) % 540; cv2.circle(P, (int(u * 8), int(v * 8)), int(r * 8), float(.45 + .55 * np.sin(t * 1.1 + f)) * 95, -1, cv2.LINE_AA, 3)
        P = cv2.GaussianBlur(P.clip(0, 255), (0, 0), .8) * s.feixe * (1 - .6 * ela); return O + (L * (1 - ela))[..., None] + P[..., None] * f32([.72, .92, 1.])
