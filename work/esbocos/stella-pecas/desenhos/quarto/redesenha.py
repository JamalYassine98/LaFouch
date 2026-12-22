"""A estante redesenhada com mais detalhe entra no quarto (dono 22/12 20:41: "Deixar todos os livros no mesmo nivel de detalhes").
As duas pinturas do Flow (estante-nova.jpg cheia, estante-vazia.jpg) casam ponto a ponto com o recorte (974, 393, 630 x 354) do quarto; a cor de cada parte volta para a noite do quarto.
Muda isola/R.png e, em pecas.npz, o fundo e os livros. Rodar uma vez so, sobre o quarto antigo."""
import cv2, numpy as np, pathlib
f32 = np.float32; Q = pathlib.Path(__file__).resolve().parent; I = Q.parent.parent / 'isola'; k = 4; x, y, w, h = 974, 393, 630, 354
BEIRA = [(1134, 462), (1146, 455), (1180, 446), (1186, 434), (1198, 424), (1206, 414), (1234, 405), (1274, 418), (1300, 440), (1304, 470), (1352, 494), (1376, 520), (1395, 512), (1436, 528), (1440, 510), (1450, 498), (1486, 496), (1500, 540), (1492, 560), (1536, 584), (1536, 600), (1512, 706), (1448, 740), (1128, 566)]
VAZIA = [(1134, 462), (1160, 448), (1178, 436), (1190, 420), (1222, 424), (1226, 446), (1262, 452), (1300, 440), (1304, 470), (1400, 516), (1428, 528), (1428, 602), (1470, 604), (1504, 590), (1536, 588), (1536, 600), (1512, 706), (1448, 740), (1128, 566)]
lab = lambda i: cv2.cvtColor(i.astype(f32) / 255, cv2.COLOR_BGR2LAB); mole = lambda i: cv2.GaussianBlur(i, (0, 0), 7 * k)
def entra(R, nome, beira):
    N = cv2.resize(cv2.imread(str(Q / nome)), (w * k, h * k), interpolation=cv2.INTER_AREA); A = cv2.resize(R[y:y + h, x:x + w].clip(0, 255).astype(np.uint8), (w * k, h * k), interpolation=cv2.INTER_CUBIC)
    a, n = lab(A), lab(N); n += (mole(a) - mole(n)) * f32([.7, .62, .62]); C = cv2.cvtColor(n, cv2.COLOR_LAB2BGR).clip(0, 1) * 255; m = np.zeros((h * k, w * k), np.uint8); cv2.fillPoly(m, [np.array([((u - x) * k, (v - y) * k) for u, v in beira], np.int32)], 255); m = cv2.GaussianBlur(m.astype(f32) / 255, (0, 0), 1.3 * k)[..., None]
    p = lambda i: cv2.resize(i, (w, h), interpolation=cv2.INTER_AREA); S = R.astype(f32).copy(); m1 = p(m)[..., None]; S[y:y + h, x:x + w] = S[y:y + h, x:x + w] * (1 - m1) + p(C) * m1; return S
R = entra(cv2.imread(str(I / 'R.png')), 'estante-nova.jpg', BEIRA); cv2.imwrite(str(I / 'R.png'), R.clip(0, 255).astype(np.uint8)); Z = dict(np.load(Q / 'pecas.npz')); t = Z['fundo'].dtype
Z['fundo'] = entra(Z['fundo'], 'estante-vazia.jpg', VAZIA).clip(0, 255).astype(t)
for n in ('livros-de-pe', 'pilha-verde', 'caixa', 'pilha-vermelha', 'livros-direita', 'livros-esquerda', 'plantinha'):
    a, b = int(Z[n + '.x']), int(Z[n + '.y']); H, W = Z[n + '.a'].shape; Z[n + '.cor'] = R[b:b + H, a:a + W].astype(Z[n + '.cor'].dtype)
np.savez_compressed(Q / 'pecas.npz', **Z)
