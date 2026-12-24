"""Os quartinhos de cada acao (dono 22/12 18:56: "isolar cada comodo"): o mesmo quarto, so com a coisa que ela vai usar.
Um lugar so: as pecas vem de desenhos/quarto/pecas.npz; a estante, que e pintada junto da parede, sai aqui."""
import cv2, numpy as np, pathlib
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import spsolve
D = pathlib.Path(__file__).resolve().parent.parent / 'desenhos'; Z = np.load(D / 'quarto/pecas.npz'); F = Z['fundo'].astype(np.float32); H, W = F.shape[:2]
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
cima = 469 + (xx - 1079) * (685 - 469) / (1552 - 1079); baixo = 496 + (xx - 1077) * (716 - 496) / (1545 - 1077)   # as duas linhas do rodape, vistas dos dois lados da estante
B = np.zeros((H, W), np.uint8); cv2.fillPoly(B, [np.array([(1198, 436), (1141, 460), (1126, 570), (1447, 746), (1515, 706), (1541, 672), (1549, 640), (1540, 586)])], 1); B = cv2.dilate(B, np.ones((13, 13), np.uint8)) > 0; B[:, :1118] = False; B[:, 1552:] = False
B &= ~((yy < 425 + (xx - 1262) * .37 + 12) & (xx > 1255) & (xx < 1492))   # nunca o peitoril da janela
def liso(m):   # a cor de fora entra suave no buraco (Laplace); o rodape nao passa cor
    ys, xs = np.where(m); n = len(ys); k = -np.ones((H, W), int); k[ys, xs] = np.arange(n); I, J, V, b, g = [], [], [], np.zeros((n, 3)), np.zeros(n); lado = np.where(yy < cima, 0, np.where(yy > baixo, 2, 1))
    for dy, dx in ((0, 1), (0, -1), (1, 0), (-1, 0)):
        q = (ys + dy, xs + dx); igual = lado[q] == lado[ys, xs]; d = igual & (k[q] >= 0); f = igual & (k[q] < 0); i = np.arange(n); g += igual
        I.append(i[d]); J.append(k[q][d]); V.append(-np.ones(d.sum())); b[f] += FS[q][f]
    A = coo_matrix((np.r_[np.concatenate(V), g + 1e-9], (np.r_[np.concatenate(I), np.arange(n)], np.r_[np.concatenate(J), np.arange(n)]))).tocsc(); return ys, xs, np.stack([spsolve(A, b[:, c]) for c in range(3)], 1)
FS = cv2.medianBlur(F.clip(0, 255).astype(np.uint8), 7).astype(np.float32); V = F.copy()
for m in (B & (yy < cima), B & (yy > baixo)): ys, xs, v = liso(m); V[ys, xs] = v
e, d = 1114, 1546   # o rodape: o perfil da esquerda vira o da direita aos poucos
for x in range(1124, 1549):
    t = (x - e) / (d - e); c, r = cima[0, x], baixo[0, x]; h = np.arange(int(c) - 4, int(r) + 6); u = (h - c) / (r - c)
    P = [np.stack([np.interp(cima[0, X] + u * (baixo[0, X] - cima[0, X]), np.arange(H), F[:, X - 2:X + 3, k].mean(1)) for k in range(3)], 1) for X in (e, d)]
    s = B[h, x]; V[h[s], x] = (P[0] * (1 - t) + P[1] * t)[s]
m = cv2.GaussianBlur(B.astype(np.float32), (0, 0), 1.6)[..., None]; VAZIO = F * (1 - m) + V * m
def com(*nomes, estante=True):
    R = (F if estante else VAZIO).copy()
    for n in Z['nomes']:
        if n not in nomes: continue
        x, y = int(Z[n + '.x']), int(Z[n + '.y']); a = Z[n + '.a'][..., None]; h, w = a.shape[:2]; r = R[y:y + h, x:x + w]; r[:] = r * Z[n + '.s'].astype(np.float32) * (1 - a) + Z[n + '.cor'] * a
    return R.clip(0, 255).astype(np.uint8)
LIVROS = ('livros-de-pe', 'pilha-verde', 'caixa', 'pilha-vermelha', 'livros-direita', 'livros-esquerda')
CENAS = {'estrelas': com(estante=False), 'livro': com(*LIVROS), 'regar': com('planta', estante=False), 'televisao': com(estante=False), 'cadeira': com('mesa', 'caderno', 'lapis', 'cadeira', estante=False), 'cama': com('cama', estante=False)}
if __name__ == '__main__':
    (D / 'cenarios').mkdir(exist_ok=True)
    for n, i in CENAS.items(): cv2.imwrite(str(D / 'cenarios' / (n + '.png')), i)
