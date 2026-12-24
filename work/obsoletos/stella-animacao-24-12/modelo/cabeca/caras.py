"""As oito cabecas de rostos.png postas exatamente em cima da primeira; de cada uma so entra o pedaco que mudou (olhos ou boca). Mesmo metodo de rosto.py, no tamanho grande."""
import cv2, numpy as np
from regioes import ROSTOS as R, I as _I, H, W; I = _I.astype(np.float32)
NOMES = ['aberto', 'meio', 'fecha', 'feliz', 'a', 'o', 'e', 'espanto']; OLHO, BOCA = (196, 535, 900, 960), (300, 955, 730, 1130)
cin = lambda q: cv2.cvtColor(q.clip(0, 255).astype(np.float32), cv2.COLOR_BGR2GRAY); o = {'aberto': I}; F = []
for i in range(8):
    x, y = 130 + int(653.5 * (i % 4)), 50 + 733 * (i // 4); c = R[y:y + 720, x:x + 510]; c = cv2.copyMakeBorder(c, 0, 720 - c.shape[0], 0, 510 - c.shape[1], cv2.BORDER_REPLICATE); q = cv2.resize(c, (W, H), interpolation=cv2.INTER_LANCZOS4 ).astype(np.float32)
    ms = np.zeros((H, W), np.uint8); ms[40:560] = 255; m = np.eye(2, 3, dtype=np.float32); r_ = cv2.matchTemplate(cin(q), cin(I)[300:640, 700:1060], cv2.TM_CCOEFF_NORMED); p_ = cv2.minMaxLoc(r_)[3]; m[:, 2] = p_[0] - 700, p_[1] - 300; cc, m = cv2.findTransformECC(cin(I), cin(q), m, cv2.MOTION_AFFINE, (3, 80, 1e-6), ms, 5); q = cv2.warpAffine(q, m, (W, H), flags=cv2.INTER_CUBIC | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE); F.append(q); print(NOMES[i], 'igualdade %.4f' % cc, 'sobra no cabelo %.1f' % np.abs(cin(q) - cin(I))[60:560, 100:1000].mean())
def pedaco(i, caixa):
    a, b, c, d = caixa; df = np.abs(F[i] - I).max(2)[b:d, a:c]; m = (cv2.GaussianBlur(df, (0, 0), 3) > 13).astype(np.uint8); EL = lambda r: cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r + 1, 2 * r + 1)); m = cv2.morphologyEx(cv2.dilate(m, EL(9)), cv2.MORPH_CLOSE, EL(18)); n, l, s, _ = cv2.connectedComponentsWithStats(m); m = np.isin(l, [k for k in range(1, n) if s[k, 4] > 5000]).astype(np.float32); m[:12] = m[-12:] = 0; m[:, :12] = m[:, -12:] = 0; M = np.zeros((H, W, 1), np.float32); M[b:d, a:c, 0] = cv2.GaussianBlur(m, (0, 0), 5); return M
M = {('olho', NOMES[i]): (pedaco(i, OLHO), F[i]) for i in (1, 2, 3, 7)}; M |= {('boca', NOMES[i]): (pedaco(i, BOCA), F[i]) for i in (3, 4, 5, 6, 7)}; _f = {}
def cara(olho='aberto', boca='aberto'):
    if (olho, boca) not in _f:
        q = I.copy()
        for k in (('olho', olho), ('boca', boca)):
            if k in M: m, p = M[k]; q = q * (1 - m) + p * m
        _f[olho, boca] = q.clip(0, 255)
    return _f[olho, boca]
# o olhar: a iris anda dentro do olho; a palpebra e a borda do olho ficam
_y, _x = np.mgrid[:H, :W].astype(np.float32); _s = lambda a, b, v: (lambda t: t * t * (3 - 2 * t))(np.clip((v - a) / (b - a), 0, 1))
_B = sum((1 - _s(rx, rx + 30, np.abs(_x - cx))) * _s(712, 750, _y) * (1 - _s(845, 868, _y)) for cx, rx in ((342, 44), (687, 58))).astype(np.float32)
def olhar(img, g, v=0.):
    if abs(g) + abs(v) < .05: return img
    b, q = slice(690, 880), img.copy(); q[b] = cv2.remap(img, (_x - g * _B)[b], (_y - v * _B)[b], cv2.INTER_CUBIC); return q
if __name__ == '__main__':
    L = [cara(*t)[540:1220, 130:960].astype(np.uint8) for t in (('meio', 'aberto'), ('fecha', 'aberto'), ('feliz', 'feliz'), ('aberto', 'a'), ('aberto', 'o'), ('espanto', 'espanto'))]; cv2.imwrite('/tmp/s3/cenas/c.png', np.vstack([np.hstack(L[:3]), np.hstack(L[3:])]))
