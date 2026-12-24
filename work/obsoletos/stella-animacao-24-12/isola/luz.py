"""A LUZ DO QUARTO em cima dela (dono 22/12 19:34: "ela parece 'fora do cenário' e não parte dele"). Um lugar so.
A direcao da luz sai da pintura: o vidro da janela (parede x=1.465) cai na mancha do chao: cada 1 de altura anda 0,874 para a esquerda.
Faz: a luz da janela que passa por ela (onde o raio cruza o corpo), o lado escuro, o contorno, a sombra dela no chao, o reflexo no piso e o ar do quarto."""
import cv2, numpy as np
from pontas import tela, M, f as FOCO
f32 = np.float32; CAI = .874; JANELA = np.array([1.465, .47, -.97]); TV = np.array([.62, .55, -1.485]); DIR = M[:, 0]
liso = lambda t: np.clip(t, 0, 1) ** 2 * (3 - 2 * np.clip(t, 0, 1)); faixa = lambda v, a, b, m: liso((v - a + m) / (2 * m)) * liso((b + m - v) / (2 * m))
def raio(x, h, z):   # quanto da luz da janela chega neste ponto do quarto (0 a 1), com as duas madeiras no meio
    c = x - CAI * h; return faixa(z, -1.115, -.80, .028) * faixa(c, .60, 1.224, .014) * (1 - .75 * faixa(z, -.985, -.955, .008)) * (1 - .75 * faixa(c, .925, .952, .008))
def olho(P): return M.T @ (P - np.array([0, 1, 0]))
class Luz:
    def __init__(s, R, oc):
        s.R, s.oc = R, oc; s.H, s.W = R.shape[:2]; s.ar = cv2.resize(cv2.GaussianBlur(cv2.resize(R, None, fx=.125, fy=.125, interpolation=cv2.INTER_AREA), (0, 0), 9), (s.W, s.H))
        t = np.zeros(R.shape[:2], f32); cv2.fillPoly(t, [np.array([(975, 660), (1322, 884), (1240, 1100), (300, 1100), (512, 880)])], 1.); s.liso = 1 - cv2.GaussianBlur(t, (0, 0), 2)   # o tapete nao reflete
    @staticmethod
    def paleta(q, ganho):   # cada video do Flow veio com um claro diferente: o cabelo e a blusa vao para o claro das pinturas aprovadas; o escuro (saia, traco) fica
        a = q[..., 3:]; u = q[..., :3] / np.maximum(a, .02); y = u @ np.array([.114, .587, .299], f32); k = 1 + (ganho - 1) * liso((y - 62) / 60); u = u * k[..., None]; m = u.max(2, keepdims=True); esc = ((y < 58) & (a[..., 0] > .6)).astype(np.uint8); esc = cv2.morphologyEx(esc, cv2.MORPH_OPEN, np.ones((9, 9), np.uint8)); pano = cv2.GaussianBlur(esc.astype(f32), (0, 0), 2)[..., None]; MAR = np.array([66, 47, 42], f32); ym = MAR @ np.array([.114, .587, .299], f32); med = float(np.median(y[esc > 0])) if esc.any() else ym   # a saia: os videos do Flow a deixam quase preta; vai para o azul-marinho das pinturas aprovadas e guarda as pregas (dono 22:34); traco fino fica
        u = u * (1 - pano) + (MAR * (1 + ((y - med) / max(med, 12)).clip(-.6, .8) * .38)[..., None]) * pano; m = u.max(2, keepdims=True); u = np.where(m > 236, u * (236 + (m - 236) * .25) / np.maximum(m, 1), u); return np.dstack([u.clip(0, 250) * a, a])
    def poe(s, q, c, chaoy, no_ar=0., reto=None):
        """q = ela ja no lugar (cor*a, a) · c = (x, z) do apoio no quarto · chaoy = a linha do chao na tela"""
        P = np.array([c[0], 0, c[1]]); p0 = tela(P); K = FOCO / -olho(P + [0, .26, 0])[2]; a = q[..., 3]; ys, xs = np.where(a > .02); m = 90; y0, y1, x0, x1 = max(ys.min() - m, 0), min(ys.max() + m * 3, s.H), max(xs.min() - m * 3, 0), min(xs.max() + m, s.W); r = np.s_[y0:y1, x0:x1]
        g = q[r]; A = g[..., 3]; h, w = A.shape; Y, X = np.mgrid[y0:y1, x0:x1].astype(f32); topo = tela(P + [0, .518, 0])[1]; alto = np.clip((chaoy - Y) / (p0[1] - topo), 0, 1.3) * .518; lado = (X - p0[0]) / K
        x, z = P[0] + DIR[0] * lado, P[2] + DIR[2] * lado; feixe = raio(x, alto, z)
        # o volume: a silhueta vira um relevo macio e diz para que lado cada parte esta virada
        d = cv2.distanceTransform((A > .5).astype(np.uint8), cv2.DIST_L2, 5); e = float(max(K * .075, 8)); b = cv2.GaussianBlur(f32(np.sqrt(np.clip(d / e, 0, 1) * (2 - np.clip(d / e, 0, 1))) * e), (0, 0), 2.2); nx, ny = -cv2.Sobel(b, cv2.CV_32F, 1, 0, scale=1 / 8), cv2.Sobel(b, cv2.CV_32F, 0, 1, scale=1 / 8); nz = 1 / np.sqrt(nx * nx + ny * ny + 1); nx, ny = nx * nz, ny * nz
        if reto is not None: nx, ny = nx * (1 - reto[r]), ny * (1 - reto[r])   # o livro e chato: nao ganha relevo de corpo
        def vem(L): v = olho(L) - olho(P + [0, .28, 0]); n = np.linalg.norm(v); v = v / n; return v, 1 / (1 + (n / .75) ** 2)
        (vj, fj), (vt, ft) = vem(JANELA), vem(TV); kj = nx * vj[0] + ny * vj[1] + nz * vj[2]; kt = np.clip(nx * vt[0] + ny * vt[1] + nz * vt[2], 0, 1)
        volta = .86 + .14 * liso(alto / .42); escuro = np.array([.86, .85, .88], f32) * volta[..., None]   # o ar azul do quarto; perto do chao chega menos luz
        meia = liso(kj * .5 + .62)[..., None]; cor = g[..., :3] * (1 - (1 - escuro) * .22) * (.93 + .12 * meia * (.6 + .8 * fj))   # o quarto ilumina, nao troca a cor dela (dono 22/12 22:33): o cabelo fica prateado claro como nas pinturas aprovadas (claro 217, blusa 231)
        cor += g[..., :3] * (feixe * (.35 + .65 * liso(kj * .6 + .55)))[..., None] * np.array([.06, .15, .20], f32)        # a luz dourada da janela em cima dela
        chao = s.R[int(np.clip(chaoy, 0, s.H - 30)) - 30:int(np.clip(chaoy, 0, s.H - 30)) + 30, int(max(p0[0] - 110, 0)):int(p0[0] + 110)].reshape(-1, 3).mean(0); cor += g[..., :3] * ((chao * .5 + chao.mean() * .5) / 255 * .26) * (np.clip(.75 - alto / .42, 0, 1) * (.55 + .45 * np.clip(-ny, 0, 1)))[..., None]   # o chao claro devolve a cor dele, de baixo para cima
        borda = np.clip(A - cv2.GaussianBlur(cv2.erode(A, np.ones((5, 5))), (0, 0), 1), 0, 1); fio = liso((kj - .05) * 2.2) * borda * (1 if reto is None else 1 - reto[r])
        linha = np.clip(A - cv2.erode(A, np.ones((3, 3))), 0, 1); cor *= (1 - .62 * linha * (1 - .55 * liso(kj * 2)))[..., None]   # a beirada clara do recorte vira o traco escuro do desenho
        cor += (fio * (.25 + .9 * feixe) * (.5 + fj))[..., None] * np.array([70, 92, 104], f32) + (kt ** 2 * borda * ft)[..., None] * np.array([60, 46, 14], f32)
        cor = cor * .955 + s.ar[r] * A[..., None] * .045   # o ar entre nos e ela
        # no chao: a sombra que a janela faz, o reflexo no piso e o escuro bem embaixo do pe
        lar = float(np.ptp(xs)) * .75 + 20; ref = lambda alt: f32([[p0[0] - lar, chaoy - alt * (p0[1] - topo) / .518], [p0[0] + lar, chaoy - alt * (p0[1] - topo) / .518]]); cantos = np.vstack([ref(0), ref(.5)[::-1]]) - [x0, y0]
        def deita(fn): o = []; [o.append(fn(sg * lar / K, al)) for sg, al in ((-1, 0), (1, 0), (1, .5), (-1, .5))]; return cv2.getPerspectiveTransform(f32(cantos), f32(np.array([tela(v) for v in o]) - [x0, y0]))
        so = cv2.warpPerspective(A, deita(lambda l, al: P + DIR * [1, 0, 1] * l + np.array([-CAI * al, 0, 0])), (w, h)); so = cv2.GaussianBlur(so, (0, 0), 3.5) * .55 + cv2.GaussianBlur(so, (0, 0), 11) * .45
        es = cv2.warpPerspective(g, deita(lambda l, al: P + DIR * [1, 0, 1] * l + np.array([0, -al, 0])), (w, h)); es = cv2.GaussianBlur(es, (0, 0), 3.2); some = np.clip(1 - (Y - chaoy) / (K * .30), 0, 1)[..., None]
        oc = 1 - s.oc[r]; F = s.R[r]; lum = cv2.GaussianBlur(F.mean(2), (0, 0), 3); claro = liso((lum - 62) / 70); F = F * (1 - (so * (.20 + .42 * claro) * oc * (1 - .5 * no_ar))[..., None])
        F = F * (1 - es[..., 3:] * some * .20 * (s.liso[r] * oc)[..., None]) + es[..., :3] * np.array([.8, .74, .72], f32) * some * .20 * (s.liso[r] * oc)[..., None]
        O = s.R.copy(); k = oc[..., None]; O[r] = F * (1 - A[..., None] * k) + cor * k; return O
