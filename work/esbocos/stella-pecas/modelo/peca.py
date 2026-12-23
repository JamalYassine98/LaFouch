"""UMA PARTE DELA, INTEIRA (dono 23/12 12:12: "voce ve o defeito e o que realmente precisa - dali voce pega a parte e atualiza na oficina da stella").
A folha do Flow (a mesma peca nos 8 lados, 2 filas de 4) chega em 4 fotos da tela; aqui ela e emendada, cada lado solto do fundo, medido, e so entra se passar.
   python3 peca.py saia foto1 foto2 foto3 foto4   -> ../desenhos/partes/saia.png (a folha) e pecas/saia.npz (um lado por chave) """
import sys, pathlib, cv2, numpy as np
A = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(A)); f32 = np.float32; LADOS = ['frente', 'frente34', 'esquerda', 'costas34', 'costas', 'costas34d', 'direita', 'direita34']; FOLHA = A.parent / 'desenhos/partes'; PRONTAS = A / 'pecas'
def emenda(fs, W=2560, H=1440, alto=629):   # as fotos: cima-esquerda, cima-direita, baixo-esquerda, baixo-direita; a de baixo comeca `alto` pontos abaixo (medido na propria emenda)
    a, b, c, d = [cv2.imread(f) for f in fs]; h, w = a.shape[:2]; m = None
    for y in range(alto - 6, alto + 7): e = np.abs(a[y:h].astype(f32) - c[:h - y]).mean(); m = min(m or (9e9, 0), (e, y))
    y = m[1]; o = np.zeros((y + h, w * 2, 3), np.uint8); o[:h, :w], o[:h, w:] = a, b; o[y:, :w], o[y:, w:] = c, d; print('emenda em %d, diferenca %.2f' % (y, m[0])); return o[:H]
def solta(I, minimo=4000):   # cada peca fora do fundo cinza: a linha escura fecha, o que esta fora dela e fundo
    J = I.astype(f32); fundo = cv2.GaussianBlur(cv2.medianBlur(cv2.resize(I, None, fx=.125, fy=.125, interpolation=cv2.INTER_AREA), 5), (0, 0), 1); bg = np.median(J[[5, -5]].reshape(-1, 3), 0); d = np.abs(J - bg).max(2); livre = (cv2.GaussianBlur(d, (0, 0), 1) < 9).astype(np.uint8); n, l, s, c = cv2.connectedComponentsWithStats(livre, connectivity=4); fora = np.isin(l, [i for i in range(1, n) if s[i, 0] == 0 or s[i, 1] == 0 or s[i, 0] + s[i, 2] == I.shape[1]]) & (livre > 0)
    n, l, s, c = cv2.connectedComponentsWithStats((~fora).astype(np.uint8)); P = []
    for i in range(1, n):
        if s[i, 4] < minimo: continue
        x, y, w, h = s[i, 0] - 8, s[i, 1] - 8, s[i, 2] + 16, s[i, 3] + 16; m = (l[y:y + h, x:x + w] == i).astype(np.uint8); q = J[y:y + h, x:x + w]; miolo = cv2.erode(m, np.ones((3, 3)), iterations=2); cor = cv2.inpaint(q.astype(np.uint8), 1 - miolo, 3, cv2.INPAINT_TELEA); al = cv2.GaussianBlur(cv2.erode(m, np.ones((3, 3))).astype(f32), (0, 0), .8); P.append((x, y, np.dstack([cor, (al * 255).astype(np.uint8)])))
    P.sort(key=lambda p: (p[1] + p[2].shape[0] / 2 > I.shape[0] / 2, p[0])); return P
def mede(P):   # o que tem de ser igual nos 8 lados
    o = []
    for x, y, q in P: m = q[..., 3] > 128; ys, xs = np.where(m); H = np.ptp(ys) + 1; L = lambda t: np.ptp(np.where(m[ys.min() + int(H * t)])[0]) + 1; o.append([H, L(.06), L(.5), L(.9), *np.median(q[m][:, :3], 0)])
    return np.array(o, float)
if __name__ == '__main__':
    n = sys.argv[1]; FOLHA.mkdir(exist_ok=True); PRONTAS.mkdir(exist_ok=True); I = emenda(sys.argv[2:6]); cv2.imwrite(str(FOLHA / (n + '.png')), I); P = solta(I); print(len(P), 'pecas'); M = mede(P); print('altura · largura em cima, no meio, embaixo · cor'); [print('%-10s' % l, *['%5d' % v for v in r]) for l, r in zip(LADOS, M)]; print('altura varia %.1f%%' % (np.ptp(M[:, 0]) / M[:, 0].mean() * 100))
    np.savez_compressed(PRONTAS / (n + '.npz'), **{l: p[2] for l, p in zip(LADOS, P)}, lugar=np.array([p[:2] for p in P]))
