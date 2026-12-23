"""O DESENHO DELA POR CIMA DO CORPO (a regra do dono, 23/12 11:15: o esqueleto dentro da Stella). As pecas pintadas moram no proprio desenho aprovado (lados.npz, `costas34`), cada uma presa nas juntas que nasceram dele (dela.npz): parada, ela e o desenho. Quando o corpo se mexe, cada osso leva a sua peca, sem esticar; a saia e o cabelo sao o pano de pano.py.
   python3 desenho.py            -> encaixa as pecas no desenho (pecas-costas.npz) e mostra ao lado do original
   python3 desenho.py video|x    -> o filme de levantar, ou as fotos com o raio-x"""
import sys, pathlib, math, cv2, numpy as np, skia
A = pathlib.Path(__file__).resolve().parent; sys.path[:0] = [str(A.parent / 'isola'), str(A)]
import dela as DE, partes as PA, sala as S, boneco as BO; from ossos_modelo import Peca, sm; from pontas import M, C, f as FOCO
f32 = np.float32; U = .518 / 1.45; un = lambda v: v / max(np.linalg.norm(v), 1e-9); LADO = 3; LUZ = f32([.93, .95, .97])   # o desenho `costas34`; a luz do quarto em BGR
def tela(P): q = (np.asarray(P, float) * U - [0, 1, 0]) @ M; return np.stack([C[0] + FOCO * q[..., 0] / -q[..., 2], C[1] - FOCO * q[..., 1] / -q[..., 2]], -1)   # metros dela, no quarto -> a pintura do quarto
def perto(P): return FOCO / np.linalg.norm(np.asarray(P) * U - [0, 1, 0], axis=-1) * U   # quantos pontos da pintura vale um metro dela, ali
NOMES = ['cabelo curto', 'cabelo solto', 'tronco', 'bracoE', 'bracoD', 'saia', 'pernaE', 'pernaD']; JF = dict(tronco=[(155, 330), (131, 35)], bracoE=[(145, 50), (55, 402)], bracoD=[(44, 50), (116, 422)], saia=[(150, 35), (150, 340)], pernaE=[(62, 325), (54, 575)], pernaD=[(57, 335), (48, 597)])   # duas juntas de cada peca, na folha
def encaixa():   # cada parte inteira da folha vai para o lugar dela no desenho: comeca pelas juntas e se acerta pela propria pintura
    s = DE.Oito(); W = {k[2:]: v for k, v in np.load(A / 'dela.npz').items() if k[:2] == 'j.'}; D = s.V['costas34'].astype(f32); a = D[..., 3:] / 255; alvo = D[..., :3] * a + 207 * (1 - a); f = cv2.resize(cv2.imread(str(A / 'costas34d-partes.png')), None, fx=1.7, fy=1.7, interpolation=cv2.INTER_CUBIC); L = dict(zip(NOMES, [(c, al) for *_, c, al in PA.recorta(f, 8)])); cab = [(c, al) for *_, c, al in PA.recorta(cv2.resize(cv2.imread(str(A / 'costas-cabecas.png')), None, fx=2, fy=2, interpolation=cv2.INTER_CUBIC), 2)][1]
    v = lambda n: s.ve(LADO, W[n]); troca = dict(bracoE='bracoD', bracoD='bracoE', pernaE='pernaD', pernaD='pernaE'); quero = dict(bracoE=('ombroE', 'pulsoE'), bracoD=('ombroD', 'pulsoD'), pernaE=('joelhoE', 'tornoE'), pernaD=('joelhoD', 'tornoD'), tronco=('lombar', 'pescoco')); o = {}
    c, al = L['tronco']; m = np.zeros(al.shape, np.uint8); cv2.ellipse(m, (219, 110), (32, 74), -4, 0, 360, 1, -1); m[:, 250:] = 0; L['tronco'] = cv2.inpaint(c.clip(0, 255).astype(np.uint8), m * cv2.erode((al > .98).astype(np.uint8), np.ones((9, 9))), 5, cv2.INPAINT_TELEA).astype(f32), al   # a cava vira pano
    for n in ('tronco', 'pernaD', 'pernaE', 'saia', 'bracoD', 'bracoE', 'cabeca'):
        c, al = cab if n == 'cabeca' else L[troca.get(n, n)]; w = al.shape[1]
        if n != 'cabeca': c, al = c[:, ::-1], al[:, ::-1]   # a folha e do outro lado: espelha
        if n == 'cabeca': e = 175 / 658 * 1.0; X = np.float32([[e, 0, 300 - e * al.shape[1] * .5], [0, e, 40]])
        else:
            (p0, p1) = [np.array([w - 1 - x, y], float) for x, y in JF[troca.get(n, n)]]
            if n == 'saia': q0, q1 = np.array([v('lombar')[0], 452.]), np.array([v('lombar')[0], 640.])
            else: q0, q1 = (v(k) for k in quero[n])
            z = complex(*(q1 - q0)) / complex(*(p1 - p0)); R = np.array([[z.real, -z.imag], [z.imag, z.real]]); X = np.c_[R, q0 - R @ p0].astype(f32)
        # afina: escala, giro e lugar que mais se parecem com a pintura, so onde a peca aparece
        me = np.zeros((1000, 600), f32); melhor = None; y_, x_ = np.mgrid[:1000, :600]; ve_ = {'cabeca': y_ < 330, 'tronco': (y_ > 330) & (y_ < 446), 'saia': (y_ > 460), 'pernaE': y_ > 668, 'pernaD': y_ > 668, 'bracoE': y_ > 330, 'bracoD': y_ > 400}[n]; viz = {'bracoD': s.t['costas34']['tudo'], }.get(n)
        from scipy.optimize import minimize; cen = np.array([al.shape[1] / 2, al.shape[0] / 2]); X0 = X.copy(); alv = cv2.GaussianBlur(alvo, (0, 0), 2.5); c5 = c.copy()
        def monta(q): s1, s2, g, tx, ty = q; r = np.array([[np.cos(g), -np.sin(g)], [np.sin(g), np.cos(g)]]); Y = np.eye(3); Y[:2, :2] = r @ np.diag([1 + s1, 1 + s2]); m0 = X0[:, :2] @ cen + X0[:, 2]; B = Y[:2, :2] @ X0[:, :2]; return np.c_[B, m0 + [tx * 20, ty * 20] - B @ cen].astype(f32)
        def custo(q):
            Z = monta(q); ca = cv2.warpAffine(c5, Z, (600, 1000), flags=cv2.INTER_AREA, borderMode=cv2.BORDER_REPLICATE); aa = cv2.warpAffine(al, Z, (600, 1000)); k = (aa > .5) & ve_
            if n == 'bracoD': k &= x_ > v('cotoveloD')[0] - 6   # do braco de la so aparece a beirada
            d = np.abs(cv2.GaussianBlur(ca, (0, 0), 2.5) - alv).mean(2); return float(np.minimum(d[k], 70).mean()) + (abs(q[0]) + abs(q[1])) * 12 + 12 * float(((aa > .5) & ve_ & (a[..., 0] < .5)).sum()) / max(k.sum(), 1)
        q = np.zeros(5)
        for passo in (.12, .05): q = minimize(custo, q, method='Powell', options=dict(maxiter=6, xtol=1e-3, ftol=1e-4), bounds=[(-.22, .22), (-.22, .22), (-.2, .2), (-1.6, 1.6), (-1.6, 1.6)]).x
        Z = monta(q); ca = cv2.warpAffine(c, Z, (600, 1000), flags=cv2.INTER_AREA, borderMode=cv2.BORDER_REPLICATE); aa = cv2.warpAffine(al, Z, (600, 1000)); print('%-8s diferenca %.1f  (largura %+.0f%% altura %+.0f%% giro %+.0f)' % (n, custo(q), q[0] * 100, q[1] * 100, math.degrees(q[2]))); o[n] = np.dstack([ca, aa * 255]).clip(0, 255).astype(np.uint8)
    np.savez_compressed(A / 'pecas-costas.npz', **o); R_ = np.full((1000, 600, 3), 207, f32)
    for n in ('bracoD', 'pernaD', 'pernaE', 'saia', 'tronco', 'bracoE', 'cabeca'): z = o[n].astype(f32); k = z[..., 3:] / 255; R_ = R_ * (1 - k) + z[..., :3] * k
    cv2.imwrite('/tmp/encaixe.png', np.hstack([alvo[20:980, 90:510], R_[20:980, 90:510], (alvo * .5 + R_ * .5)[20:980, 90:510], (np.abs(alvo - R_))[20:980, 90:510]]))
if __name__ == '__main__' and len(sys.argv) < 2: encaixa()
