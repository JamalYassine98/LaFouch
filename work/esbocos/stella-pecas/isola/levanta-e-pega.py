"""UMA CENA (dono 23/12 01:47: "me dá UMA animação; ela se levantando da cadeira e pegando um livro, só isso"). So o que ja existe, com CORTE DE CAMERA: nenhum movimento e colado nem esticado.
   1 aberto   levanta.mp4: levanta e anda ate a estante     2 perto  livro.mp4: se abaixa e estende a mao     3 detalhe  pega-mao.png (aprovada): a mao no livro     4 perto  livro.mp4: puxa, fica em pe e abre
   python3 levanta-e-pega.py saida.mp4"""
import cv2, numpy as np, pathlib, subprocess, sys
D = pathlib.Path(__file__).parent.parent / 'desenhos'; W, H = 1280, 720; EL = lambda r: cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r + 1, 2 * r + 1))
def filme(n):
    c = cv2.VideoCapture(str(D / 'cenas' / n)); o = []
    while 1:
        ok, f = c.read()
        if not ok: return o
        o.append(f)
S = np.load(pathlib.Path(__file__).parent / 'silhueta-levanta.npz')['s']
def lua_errada(f, k):   # dos desenhos 98 ao 182 a lua aparece no lado direito dela, ou nos dois: sai
    if not 98 <= k <= 182: return f
    m = S[k] > 128; ys, xs = np.where(m); t = ys.min(); L = cv2.cvtColor(f, cv2.COLOR_BGR2LAB).astype(int); z = m & (L[..., 2] - 128 > 15) & (L[..., 1] - 128 < 12); z[t + 105:] = 0; z[:t + 12] = 0; n, l, s, c = cv2.connectedComponentsWithStats(cv2.morphologyEx(z.astype(np.uint8), cv2.MORPH_CLOSE, EL(3))); b = xs[(ys < t + 60)]; meio = (b.min() + b.max()) / 2; q = np.zeros(m.shape, np.uint8)
    for i in range(1, n):
        if s[i, 4] > 12 and (k > 105 or c[i, 0] < meio) and s[i, 4] < 1500: q[l == i] = 1
    return cv2.inpaint(f, cv2.dilate(cv2.morphologyEx(q, cv2.MORPH_CLOSE, EL(8)), EL(7)), 6, cv2.INPAINT_TELEA) if q.any() else f
def perto(f, x, y, w):   # a camera: um pedaco do quadro, sempre 16:9
    h = w * 9 / 16; M = np.float32([[W / w, 0, -x * W / w], [0, H / h, -y * H / h]]); q = cv2.warpAffine(f, M, (W, H), flags=cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_REPLICATE); g = cv2.GaussianBlur(q, (0, 0), 1.6); return cv2.addWeighted(q, 1.45, g, -.45, 0)
sm = lambda t: t * t * (3 - 2 * t)
if __name__ == '__main__':
    A, B = filme('levanta.mp4'), filme('livro.mp4'); M = cv2.imread(str(D / 'cenarios' / 'pega-mao.png')); Q = []
    for k in range(30, 166): Q.append(lua_errada(A[k], k))
    for k in range(19, 44): Q.append(perto(B[k], 470, 18, 800))
    for i in range(16): t = sm(i / 15); Q.append(perto(M, 700 + 20 * t, 345 + 14 * t, 760 - 40 * t))
    for k in range(71, 144): Q.append(perto(B[k], 470, 18, 800))
    Q += [Q[-1]] * 10; print(len(Q) / 24, 's')
    f = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', '24', '-i', '-', '-c:v', 'libx264', '-crf', '15', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', sys.argv[1]], stdin=subprocess.PIPE)
    for q in Q: f.stdin.write(q.tobytes())
    f.stdin.close(); f.wait()
