"""As pinturas de COMECO e FIM de cada cena: ela, no tamanho que a camera do quarto manda, no quartinho da acao."""
import sys, cv2, numpy as np, pathlib
A = pathlib.Path(__file__).resolve().parent; D = A.parent / 'desenhos'; sys.path.insert(0, str(A))
d = np.load(A.parent / 'quarto3d/cam.npy'); f, M, C = d[0], d[1:].reshape(3, 3), np.array([802, 451.]); ALTURA = .518
def chao(u, v): r = M @ np.array([(u - C[0]) / f, -(v - C[1]) / f, -1]); return np.array([0, 1, 0]) + r / -r[1]
def tela(P): q = M.T @ (P - np.array([0, 1, 0])); return np.array([C[0] + f * q[0] / -q[2], C[1] - f * q[1] / -q[2]])
def solta(nome, espelha=False, sem_lua=False):
    i = cv2.imread(str(D / 'em-pe' / (nome + '.png')), -1).astype(np.float32); a = cv2.GaussianBlur(cv2.erode(i[..., 3], np.ones((5, 5))), (0, 0), .8) / 255; c = i[..., :3]; c[..., 1] = np.minimum(c[..., 1], np.maximum(c[..., 0], c[..., 2]))   # sem o verde do fundo na beirada
    if sem_lua:   # vista do lado direito: a lua fica no outro lado da cabeca
        cc = c.clip(0, 255).astype(np.uint8); h = cv2.cvtColor(cc, cv2.COLOR_BGR2HSV); ys, xs = np.where(a > .5); y0 = ys.min(); topo = np.zeros(a.shape, bool); topo[y0:y0 + int((ys.max() - y0) * .16)] = True
        n, l, st, _ = cv2.connectedComponentsWithStats(cv2.dilate(((h[..., 0] > 14) & (h[..., 0] < 36) & (h[..., 1] > 75) & topo & (a > .9)).astype(np.uint8), np.ones((9, 9)))); k = 1 + np.argmax(st[1:, 4]); x, y, w, hh = st[k][:4]; print('lua', x, y, w, hh)
        m = np.zeros(a.shape, np.uint8); m[y - 6:y + hh + 6, x - 6:x + w + 6] = 1   # a mecha ao lado, da mesma altura, entra no lugar
        v = np.roll(c, -(w + 18), 1); g = cv2.GaussianBlur(m.astype(np.float32), (0, 0), 5)[..., None]; c = c * (1 - g) + v * g
    ys, xs = np.where(a > .5); q = np.dstack([c * a[..., None], a])[ys.min():ys.max() + 1, xs.min():xs.max() + 1]; return q[:, ::-1] if espelha else q
def poe(R, q, u, v, luz=(.80, .80, .84), alto=None):
    P = chao(u, v); t = tela(P + [0, ALTURA, 0])[1]; s = (alto or v - t) / q.shape[0]; w, h = round(q.shape[1] * s), round(q.shape[0] * s); g = cv2.resize(q, (w, h), interpolation=cv2.INTER_AREA); x, y = round(u - w / 2), round(v - h)
    so = np.zeros(R.shape[:2], np.float32); cv2.ellipse(so, (int(u), int(v - 8)), (int(w * .32), int(w * .1)), 12, 0, 360, 1., -1); so = cv2.GaussianBlur(so, (0, 0), 8) * .5; R = R * (1 - so[..., None])
    r = R[y:y + h, x:x + w]; k = np.array(luz, np.float32) * np.linspace(1.04, .93, h, dtype=np.float32)[:, None, None]; g = g[:r.shape[0]]; k = k[:r.shape[0]]; r[:] = r * (1 - g[..., 3:]) + g[..., :3] * k; print(h, 'px', (x, y)); return R
def janela(R, x, y, larg): return cv2.resize(R[y:y + round(larg * 9 / 16), x:x + larg].clip(0, 255).astype(np.uint8), (1920, 1080), interpolation=cv2.INTER_LANCZOS4)
def sentada(q=150):   # ela sentada no chao, recortada da cena da televisao (a placa ja isolou)
    v = cv2.VideoCapture(str(D / 'cenas/tv.mp4')); v.set(cv2.CAP_PROP_POS_FRAMES, q); f = v.read()[1].astype(np.float32); a = np.clip((np.load(A / 'silhueta-tv.npz')['s'][q].astype(np.float32) / 255 - .42) / .4, 0, 1); a = cv2.GaussianBlur(a, (3, 3), 0)
    ys, xs = np.where(a > .5); return np.dstack([f * a[..., None], a])[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
def poe_sentada(R, q, u, v):
    P = chao(u, v); h = v - tela(P + [0, ALTURA, 0])[1]; s = h * .196 / 138; q = cv2.resize(q, None, fx=s, fy=s, interpolation=cv2.INTER_AREA if s < 1 else cv2.INTER_CUBIC); alt = q.shape[0]
    return poe(R, q, u, v, luz=(1., 1., 1.), alto=alt)
if __name__ == '__main__':
    J = (420, 236, 1184); V = cv2.imread(str(D / 'cenarios/estrelas.png')).astype(np.float32)
    def grava(n, R, J=J): cv2.imwrite(str(D / 'cenarios' / (n + '.png')), janela(R, *J))
    grava('estrelas-comeco', poe(V, solta('direita34'), 640, 770)); grava('estrelas-fim', poe(V, solta('costas34', True, True), 1240, 735))
    grava('alegria-comeco', poe(V, solta('frente'), 1010, 640)); grava('alegria-fim', poe_sentada(V, sentada(), 900, 815))
    grava('volta-comeco', poe(V, solta('direita34'), 790, 755)); grava('volta-fim', poe(V, solta('frente'), 790, 755))
    # a alegria no corredor livre do quarto (atras da mesa ate a janela): o caminho e o tamanho nascem certos aqui e a montagem nao mexe neles
    grava('corrida-comeco', poe(V, solta('frente'), 640, 770)); grava('corrida-fim', poe_sentada(V, sentada(), 1262, 800))
    # levantar: comeca onde a corrida acaba no quarto e termina onde a cena da janela acaba (as cenas se ligam sem corte)
    grava('levantar-comeco', poe_sentada(V, sentada(), 1308, 800)); grava('levantar-fim', poe(V, solta('costas34', True, True), 1240, 735))
    # o livro: so a estante com os livros
    L = cv2.imread(str(D / 'cenarios/livro.png')).astype(np.float32); grava('livro-comeco', poe(L, solta('costas34', True, True), 1240, 735))
    # levantar do chao onde ela sentou (o comeco e a corrida-fim) e pegar um livro na estante
    L = cv2.imread(str(D / 'cenarios/livro.png')).astype(np.float32)
    grava('levanta-fim', poe(V, solta('frente'), 1262, 800)); grava('livro-comeco', poe(L, solta('frente'), 1130, 712))
    # ao lado da cama (a camera vai para a esquerda) e ao lado da cadeira
    le = lambda n: cv2.imread(str(D / 'cenarios' / (n + '.png'))).astype(np.float32); grava('cama-comeco', poe(le('cama'), solta('frente'), 690, 790), (0, 236, 1184)); grava('cadeira-comeco', poe(le('cadeira'), solta('frente'), 1210, 790))
    # a hora de pegar o livro (dono 22/12 20:28: "todos esses detalhes podemos pegar no google flow"): ela abaixada com o NOSSO livro na estante -> o mesmo livro na mao e o lugar vazio
    from livro import Pega, K, O; L = le('livro'); v = cv2.VideoCapture(str(D / 'cenas/livro.mp4')); F = [v.read()[1] for _ in range(80)]; S = np.load(A / 'silhueta-livro.npz')['s']; G = Pega(L, F[71]); G.escuro = lambda t: .74 + .26 * t
    def ela(i, j, so=1.): a = cv2.GaussianBlur(np.clip((S[j].astype(np.float32) / 255 - .4) / .4, 0, 1), (3, 3), 0) * so; return cv2.warpAffine(np.dstack([F[i].astype(np.float32) * a[..., None], a]), np.float32([[K, 0, O[0]], [0, K, O[1]]]), (1604, 902), flags=cv2.INTER_AREA)
    def cena(R, q, u=1012, w=754): so = np.zeros(R.shape[:2], np.float32); cv2.ellipse(so, (u + 4, w - 4), (46, 13), 8, 0, 360, 1., -1); so = cv2.GaussianBlur(so, (0, 0), 7) * .5; return R * (1 - so[..., None]) * (1 - q[..., 3:]) + q[..., :3]
    grava('pega-base', cena(L, ela(33, 33)), (756, 283, 848))   # mais perto (a mao e o livro com mais detalhe) e com o livro da propria pintura do quarto
