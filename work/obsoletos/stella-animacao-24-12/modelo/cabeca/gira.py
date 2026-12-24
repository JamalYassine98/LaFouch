"""O MOVIMENTO DA CABECA: a pintura inteira, sem corte; so muda o lugar de cada ponto. Vale para viradas pequenas (ate ~9 graus); as grandes sao dos desenhos pintados.
Forma aprovada pelo dono nas poses paradas (23/12 01:29); a medida e forma.py: contorno do rosto 0,03%, cranio 0,44%."""
import cv2, numpy as np, math
from regioes import sm, H, W, V, I
yy, xx = np.mgrid[:H, :W].astype(np.float32); EIXO, PIV = 640., 1010.   # o meio do pescoco e a altura em que a cabeca balanca
# A PINTURA INTEIRA, SEM CORTE: um campo so de movimento. O rosto manda no rosto; perto da franja ele passa aos poucos para o cabelo; abaixo do queixo passa aos poucos para o pescoco.
from scipy.ndimage import distance_transform_edt as _edt
I0 = I.astype(np.float32); BL = lambda m, r: cv2.GaussianBlur(m.astype(np.float32), (0, 0), r)
PRESO = 1 - sm(1090, 1480, yy); _f = _edt(~V['rosto']); PRESO = np.maximum(PRESO, 1 - sm(24, 260, _f)); PRESO = BL(PRESO, 9)   # 1 na cabeca, 0 no ombro
PONTA = (sm(900, 1640, yy) ** 1.4 * BL(sm(10, 120, _edt(~V['pesc'])), 12) * BL(sm(0, 90, _edt(~V['rosto'])), 10)).astype(np.float32)   # quanto a ponta do cabelo balanca
# O ROSTO NAO MUDA DE FORMA: contorno, franja e orelha tem a mesma fundura (andam e giram inteiros). Dentro dele, olhos, nariz e boca estao um pouco a frente; atras, a nuca fica para tras.
_d = _edt(V['rosto']); _alto = BL(sm(0, 150, _d) * (1 - sm(1090, 1150, yy)), 24)
FUND = (300. + 55 * _alto - 45 * sm(860, 1260, xx)).astype(np.float32); FUND = BL(FUND, 12)
def anda(giro, alto, tomba, solta):   # para onde vai cada ponto
    X = xx - EIXO; Y = yy - PIV; a, b, c = math.radians(giro), math.radians(alto), math.radians(tomba); X1 = X + FUND * math.sin(a); Z1 = FUND; Y1 = Y - Z1 * math.sin(b); X2 = X1 * math.cos(c) - Y1 * math.sin(c); Y2 = X1 * math.sin(c) + Y1 * math.cos(c)
    (ex, ey), (dx, dy), (bx, by), r = solta if len(solta) == 4 else ((0, 0), (0, 0), (0, 0), 0); pe, pd = PONTA * (1 - LADO), PONTA * LADO   # cada mecha tem a sua mola; o corpo acompanha um pouco
    return ((X2 - X) * PRESO + ex * pe + dx * pd + r * PONTA * np.sin(yy / 95. + 1.3 * LADO) + bx * (1 - PRESO)).astype(np.float32), ((Y2 - Y) * PRESO + ey * pe + dy * pd + by * (1 - PRESO)).astype(np.float32)
LADO = sm(420, 640, xx).astype(np.float32)   # 0 = mecha da esquerda, 1 = a da direita
MARG = 90   # folga dos lados, para a cabeca nunca sair do quadro
_P = lambda m: cv2.copyMakeBorder(m, 0, 0, MARG, MARG, cv2.BORDER_REPLICATE); XX, YY = np.meshgrid(np.arange(W + 2 * MARG, dtype=np.float32), np.arange(H, dtype=np.float32))
def quadro(giro=0., alto=0., tomba=0., solta=(0., 0., 0.), pintura=None):
    dx, dy = map(_P, anda(giro, alto, tomba, solta)); ix, iy = XX - dx, YY - dy
    for _ in range(5): ix, iy = XX - cv2.remap(dx, ix, iy, 1, borderMode=cv2.BORDER_REPLICATE), YY - cv2.remap(dy, ix, iy, 1, borderMode=cv2.BORDER_REPLICATE)
    return cv2.remap(_P(I0 if pintura is None else pintura), ix, iy, cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_REPLICATE).clip(0, 255)
def dobra(*t):   # a menor area que um ponto fica tendo (1 = igual; perto de 0 = dobrou)
    dx, dy = anda(*t); return float(((1 + np.gradient(dx, axis=1)) * (1 + np.gradient(dy, axis=0)) - np.gradient(dx, axis=0) * np.gradient(dy, axis=1)).min())
