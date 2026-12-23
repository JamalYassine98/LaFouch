"""A HITBOX DELA, NA FORMA DELA (dono 23/12 19:01: "se você caprichar BONITO, na hitbox, ela fica com certeza perfeita").
   O corpo solido sai dos contornos das proprias pinturas, em todos os angulos: em cada altura, a fatia que cabe dentro de todas as silhuetas (120 da cabeca, 120 da blusa, e a forma da saia).
   Grava oficina/corpo.json: de 1 em 1 cm de altura, a distancia do eixo ate a pele em 72 direcoes (0 = frente, 90 = lado esquerdo dela), em decimos de milimetro."""
import cv2, json, numpy as np, pathlib
from scipy.ndimage import gaussian_filter
O = pathlib.Path(__file__).resolve().parent / 'oficina'; c, m, s = [json.loads((O / f).read_text()) for f in ('cabelo.json', 'montada.json', 'saia.json')]; E = m['encaixe']
Y0, PASSO, N = .47, .01, 100; Y = Y0 + PASSO * np.arange(N); FI = np.radians(np.arange(72) * 5.)
def fatias(ang, ext):   # ext[foto, altura] = (esquerda, direita) na tela, em metros. O apoio em cada direcao -> a pele em cada direcao
    ps = np.r_[ang + 90, ang - 90]; h = np.r_[ext[..., 1], -ext[..., 0]]; R = np.full((N, 72), np.nan)
    for j in range(N):
        ok = np.isfinite(h[:, j])
        if ok.sum() < 60: continue
        d = np.cos(np.radians(ps[ok])[None] - FI[:, None]); R[j] = np.where(d > .05, np.maximum(h[ok, j], .001)[None] / np.maximum(d, .05), 9).min(1)
    return R
def beiras(a, x0, y): xs = np.where(a[y] > 128)[0] if 0 <= y < a.shape[0] else []; return (xs[0] - x0, xs[-1] + 1 - x0) if len(xs) > 2 else (np.nan, np.nan)
def cabeca():
    F = [cv2.imread(str(O / f'cabeca-{i}.webp'), -1)[..., 3] for i in (0, 1)]; h, w = F[0].shape[0] // 6, F[0].shape[1] // 10; e = E['cabeca']; u = e['s'] / 1000; par = np.array(c['par']); A = np.array(c['ang']) - np.array(c['des']); ang, ext = [], []
    for n in range(120):
        k = np.where(par == n)[0]
        if not len(k): continue
        ang.append(np.degrees(np.angle(np.exp(1j * np.radians(A[k])).mean()))); a = F[n // 60][(n % 60 // 10) * h:(n % 60 // 10 + 1) * h, (n % 10) * w:(n % 10 + 1) * w]; ext.append([np.array(beiras(a, w / 2, int(round(((e['y'] - y) / u + c['T0']) / c['HH'] * h)))) * c['HW'] / w * u for y in Y])
    return fatias(np.array(ang), np.array(ext))
def blusa():
    b, e = m['blusa'], E['blusa']; F = [cv2.imread(str(O / f'blusa-{i}.webp'), -1)[..., 3] for i in (0, 1)]; w, h = b['w'], b['h']; ext = []
    for n, g in enumerate(b['ang']):
        t = np.radians(g); lx = np.hypot(e['l'] * 116 * np.cos(t), e['f'] * 104 * np.sin(t)) / np.hypot(116 * np.cos(t), 104 * np.sin(t)); a = F[n // 60][(n % 60 // 10) * h:(n % 60 // 10 + 1) * h, (n % 10) * w:(n % 10 + 1) * w]; ext.append([np.array(beiras(a, b['x'], int(round(b['y'] + (e['y'] - y) * m['PX'])))) * lx / m['PX'] - e['z'] * np.sin(t) for y in Y])
    return fatias(np.array(b['ang']), np.array(ext))
def saia():
    e = E['saia']; R = np.full((N, 72), np.nan); T = lambda v, q: np.interp(q * (len(v) - 1), np.arange(len(v)), v); f = np.linspace(0, 2 * np.pi, 361)
    for j, y in enumerate(Y):
        q = ((e['y'] - y) * 1000 / e['s'] + 25) / s['alto']
        if not .05 < q < .95: continue
        X = np.sin(f) * T(s['a'], q) * e['s'] / 1000; Z = np.cos(f) * np.where(np.cos(f) > 0, T(s['frente'], q), T(s['atras'], q)) * e['s'] / 1000 + e['z']; R[j] = np.interp(FI, np.unwrap(np.arctan2(X, Z)), np.hypot(X, Z), period=2 * np.pi)
    return R
if __name__ == '__main__':
    C, B, S = cabeca(), blusa(), saia(); R = np.fmax(np.fmax(C, B), S); vazio = np.isnan(R[:, 0]); print('alturas sem corpo:', Y[vazio].round(2)); R[vazio] = 0
    L = (R + R[:, (-np.arange(72)) % 72]) / 2; R = np.where(R > 0, gaussian_filter(L, (.6, .8), mode=('nearest', 'wrap')), 0)   # os dois lados dela sao iguais
    for y in (1.40, 1.30, 1.25, 1.22, 1.19, 1.16, 1.13, 1.08, 1.0, .9, .85, .7, .5): j = int(round((y - Y0) / PASSO)); print(f'{y:.2f} m: frente {100 * R[j, 0]:.1f} lado {100 * R[j, 18]:.1f} costas {100 * R[j, 36]:.1f} cm')
    (O / 'corpo.json').write_text(json.dumps(dict(y0=Y0, passo=PASSO, n=N, pescoco=1.165, r=(R * 1e4).round().astype(int).ravel().tolist()), separators=(',', ':')))
