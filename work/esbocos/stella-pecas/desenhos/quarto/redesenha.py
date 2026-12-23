"""A estante redesenhada com mais detalhe entra no quarto (dono 22/12 20:41: "Deixar todos os livros no mesmo nivel de detalhes").
As duas pinturas do Flow (estante-nova.jpg cheia, estante-vazia.jpg) casam ponto a ponto com o recorte (974, 393, 630 x 354) do quarto; a cor de cada parte volta para a noite do quarto.
Depois (dono 20:50, "Concordo") o quarto todo: quatro partes de 900 x 506 (novo-*.jpg) e as mesmas sem os moveis (novo-vazio-*.jpg).
Muda isola/R.png, quarto-2x.jpg (o mesmo quarto em dobro, para a camera de perto) e, em pecas.npz, o fundo e todas as pecas.
A estante entra uma vez so (funcao estante); o quarto parte do R.png e do fundo que ja tem a estante nova. Rodar uma vez so."""
import cv2, numpy as np, pathlib
f32 = np.float32; Q = pathlib.Path(__file__).resolve().parent; I = Q.parent.parent / 'isola'; k = 4; x, y, w, h = 974, 393, 630, 354
BEIRA = [(1134, 462), (1146, 455), (1180, 446), (1186, 434), (1198, 424), (1206, 414), (1234, 405), (1274, 418), (1300, 440), (1304, 470), (1352, 494), (1376, 520), (1395, 512), (1436, 528), (1440, 510), (1450, 498), (1486, 496), (1500, 540), (1492, 560), (1536, 584), (1536, 600), (1512, 706), (1448, 740), (1128, 566)]
VAZIA = [(1134, 462), (1160, 448), (1178, 436), (1190, 420), (1222, 424), (1226, 446), (1262, 452), (1300, 440), (1304, 470), (1400, 516), (1428, 528), (1428, 602), (1470, 604), (1504, 590), (1536, 588), (1536, 600), (1512, 706), (1448, 740), (1128, 566)]
lab = lambda i: cv2.cvtColor(i.astype(f32) / 255, cv2.COLOR_BGR2LAB); mole = lambda i: cv2.GaussianBlur(i, (0, 0), 7 * k)
def entra(R, nome, beira):
    N = cv2.resize(cv2.imread(str(Q / nome)), (w * k, h * k), interpolation=cv2.INTER_AREA); A = cv2.resize(R[y:y + h, x:x + w].clip(0, 255).astype(np.uint8), (w * k, h * k), interpolation=cv2.INTER_CUBIC)
    a, n = lab(A), lab(N); n += (mole(a) - mole(n)) * f32([.7, .62, .62]); C = cv2.cvtColor(n, cv2.COLOR_LAB2BGR).clip(0, 1) * 255; m = np.zeros((h * k, w * k), np.uint8); cv2.fillPoly(m, [np.array([((u - x) * k, (v - y) * k) for u, v in beira], np.int32)], 255); m = cv2.GaussianBlur(m.astype(f32) / 255, (0, 0), 1.3 * k)[..., None]
    p = lambda i: cv2.resize(i, (w, h), interpolation=cv2.INTER_AREA); S = R.astype(f32).copy(); m1 = p(m)[..., None]; S[y:y + h, x:x + w] = S[y:y + h, x:x + w] * (1 - m1) + p(C) * m1; return S
CANTO = {'cima-esq': (0, 0), 'cima-dir': (704, 0), 'baixo-esq': (0, 396), 'baixo-dir': (704, 396)}; H, W, LW, LH = 902, 1604, 900, 506
def parte(A2, nome, x, y):   # uma parte do Flow, casada com o quarto (em dobro) e com a cor do quarto
    a = A2[2 * y:2 * (y + LH), 2 * x:2 * (x + LW)]; n = cv2.resize(cv2.imread(str(Q / nome)), (2 * LW, 2 * LH), interpolation=cv2.INTER_CUBIC); g = lambda i: cv2.GaussianBlur(cv2.Laplacian(cv2.GaussianBlur(cv2.cvtColor(i, cv2.COLOR_BGR2GRAY).astype(f32), (0, 0), 3), cv2.CV_32F), (0, 0), 3)
    M = np.eye(2, 3, dtype=f32); c, M = cv2.findTransformECC(g(a), g(n), M, cv2.MOTION_AFFINE, (3, 200, 1e-6)); n = cv2.warpAffine(n, M, (2 * LW, 2 * LH), flags=cv2.INTER_CUBIC | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE); print(nome, 'casa', round(c, 3), 'anda', M[:, 2].round(1))
    la, ln = lab(a), lab(n); b = lambda i: cv2.GaussianBlur(i, (0, 0), 22); ln += (b(la) - b(ln)) * f32([.8, .75, .75]); return cv2.cvtColor(ln, cv2.COLOR_LAB2BGR).clip(0, 1) * 255
def junta(A, nomes):
    A2 = cv2.resize(A, (2 * W, 2 * H), interpolation=cv2.INTER_CUBIC); O = A2.astype(f32).copy(); f = lambda t, a, b: np.clip((t - a) / (b - a), 0, 1); u, v = np.arange(2 * W) / 2, np.arange(2 * H) / 2; P = {k: parte(A2, n, *CANTO[k]) for k, n in nomes.items()}
    for lado in ('cima', 'baixo'):   # a emenda da direita com a esquerda, depois a de baixo com a de cima
        F = O.copy(); x, y = CANTO[lado + '-esq']; F[2 * y:2 * (y + LH), :2 * LW] = P[lado + '-esq']; m = f(u, 740, 860)[2 * 704:][None, :, None]; r = F[2 * y:2 * (y + LH), 2 * 704:]; r[:] = r * (1 - m) + P[lado + '-dir'] * m
        if lado == 'cima': O = F; continue
        m = f(v, 410, 490)[:, None, None]; O = O * (1 - m) + F * m
    return O
if __name__ == '__main__':
    R0 = cv2.imread(str(I / 'R.png')); Z = dict(np.load(Q / 'pecas.npz')); t = Z['fundo'].dtype; F0 = Z['fundo'].clip(0, 255).astype(np.uint8)
    R2 = junta(R0, {k: 'novo-%s.jpg' % k for k in CANTO}); V2 = junta(F0, {'cima-esq': 'novo-cima-esq.jpg', **{k: 'novo-vazio-%s.jpg' % k for k in ('cima-dir', 'baixo-esq', 'baixo-dir')}})
    def estante(B2, B, nome, beira):   # a estante guarda o desenho dela, que e mais fino
        N = entra(B, nome, beira); m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [np.array(beira, np.int32)], 255); m2 = cv2.GaussianBlur(cv2.resize(m, (2 * W, 2 * H), interpolation=cv2.INTER_LINEAR).astype(f32) / 255, (0, 0), 2.5)[..., None]
        A = cv2.resize(B[y:y + h, x:x + w], (w * k, h * k), interpolation=cv2.INTER_CUBIC); n = lab(cv2.resize(cv2.imread(str(Q / nome)), (w * k, h * k), interpolation=cv2.INTER_AREA)); a = lab(A); n += (mole(a) - mole(n)) * f32([.7, .62, .62]); C = cv2.resize(cv2.cvtColor(n, cv2.COLOR_LAB2BGR).clip(0, 1) * 255, (2 * w, 2 * h), interpolation=cv2.INTER_AREA)
        r = np.s_[2 * y:2 * (y + h), 2 * x:2 * (x + w)]; B2[r] = B2[r] * (1 - m2[r]) + C * m2[r]; return B2
    R2 = estante(R2, R0, 'estante-nova.jpg', BEIRA); V2 = estante(V2, F0, 'estante-vazia.jpg', BEIRA)   # leva junto a parede de tras dos livros
    m = np.zeros((H, W), f32); a, b = int(Z['plantinha.x']), int(Z['plantinha.y']); pa = Z['plantinha.a']; m[b:b + pa.shape[0], a:a + pa.shape[1]] = pa; m = cv2.GaussianBlur(cv2.dilate(m, np.ones((9, 9))), (0, 0), 2); m[:, :1424] *= np.clip((np.arange(1424) - 1410) / 14, 0, 1)   # atras da plantinha fica a madeira que o quarto ja tinha
    m = cv2.resize(m, (2 * W, 2 * H))[..., None]; V2 = V2 * (1 - m) + cv2.resize(F0, (2 * W, 2 * H), interpolation=cv2.INTER_CUBIC) * m
    meio = lambda i: cv2.resize(i, (W, H), interpolation=cv2.INTER_AREA).clip(0, 255); R = meio(R2); V = meio(V2)
    cv2.imwrite(str(Q / 'quarto-2x.jpg'), R2.clip(0, 255), [1, 95]); cv2.imwrite(str(I / 'R.png'), R.astype(np.uint8)); Z['fundo'] = V.astype(t)
    ns = [n for n in Z['nomes'] if n not in ('sentada', 'copo')]
    for i, n in enumerate(ns):
        a, b = int(Z[n + '.x']), int(Z[n + '.y']); hh, ww = Z[n + '.a'].shape; tapa = np.zeros((H, W), f32)   # onde outra peca esta na frente, fica a tinta que ela ja tinha
        for o in ns[i + 1:]: u, v = int(Z[o + '.x']), int(Z[o + '.y']); q = Z[o + '.a']; tapa[v:v + q.shape[0], u:u + q.shape[1]] = np.maximum(tapa[v:v + q.shape[0], u:u + q.shape[1]], q)
        m = cv2.GaussianBlur(cv2.dilate((tapa > .02).astype(f32), np.ones((5, 5))), (0, 0), .8)[b:b + hh, a:a + ww, None]; Z[n + '.cor'] = (R[b:b + hh, a:a + ww] * (1 - m) + Z[n + '.cor'].astype(f32) * m).astype(Z[n + '.cor'].dtype)
    np.savez_compressed(Q / 'pecas.npz', **Z)
