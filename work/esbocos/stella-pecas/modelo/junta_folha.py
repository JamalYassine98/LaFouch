"""Uma folha do Flow vista em 4 fotos de tela (cima-esq, cima-dir, baixo-esq, baixo-dir) -> uma imagem so:  python3 junta_folha.py saida.jpg foto1..4"""
import cv2, numpy as np, sys
f = [cv2.imread(a) for a in sys.argv[2:6]]; k = 1280 / 1997; y = round(981 * k); H = int(2246.6 * k); o = np.zeros((H, 2560, 3), np.uint8)
for im, (x0, y0) in zip(f, [(0, 0), (1280, 0), (0, y), (1280, y)]): h = min(im.shape[0], H - y0); o[y0:y0 + h, x0:x0 + 1280] = im[:h]
cv2.imwrite(sys.argv[1], o, [1, 95])
