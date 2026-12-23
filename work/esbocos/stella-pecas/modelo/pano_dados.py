"""O que o pano da pagina precisa de uma peca de roupa pintada nos 8 lados: as 8 pinturas numa folha so e o contorno dela no espaco (meia largura e meia fundura em cada altura, tiradas das proprias pinturas).
   python3 pano_dados.py saia -> oficina/saia.json"""
import sys, json, base64, pathlib, cv2, numpy as np
A = pathlib.Path(__file__).resolve().parent; L = ['frente', 'frente34', 'esquerda', 'costas34', 'costas', 'costas34d', 'direita', 'direita34']; n = sys.argv[1]; z = np.load(A / 'pecas' / (n + '.npz')); CW, CH = 640, 520; F = np.zeros((CH * 2, CW * 4, 4), np.uint8); C = []; pf = {}
def igual(q):   # a mesma cor de tecido na volta inteira: sai a mancha de luz pintada em cada lado (ela trocava a cor da saia ao girar, dono 23/12 13:46); ficam as pregas e o traco
    f32 = np.float32; Q = cv2.cvtColor(q[..., :3].astype(f32) / 255, cv2.COLOR_BGR2LAB); m = q[..., 3] > 200; pano = (m & (Q[..., 0] > 17)).astype(f32); g = lambda x, s: cv2.GaussianBlur(x * pano, (0, 0), s) / cv2.GaussianBlur(pano, (0, 0), s).clip(1e-3)
    lu = g(Q[..., 0], 38); Q[..., 0] += (COR[0] - lu) * np.clip((Q[..., 0] - 6) / 12, 0, 1) * .9
    for c in (1, 2): Q[..., c] = COR[c] + (Q[..., c] - g(Q[..., c], 20)) * .25
    o = q.copy(); o[..., :3] = (cv2.cvtColor(Q, cv2.COLOR_LAB2BGR) * 255).clip(0, 255).astype(np.uint8); return o
COR = np.median(np.vstack([cv2.cvtColor(z[l][..., :3].astype(np.float32) / 255, cv2.COLOR_BGR2LAB)[(z[l][..., 3] > 200) & (z[l][..., 1] > 40)] for l in L]), 0); print('cor do tecido', COR.round(1))
for k, l in enumerate(L):
    q = np.zeros((z[l].shape[0], z[l].shape[1] + 80, 4), np.uint8); q[:, 40:-40] = igual(z[l]); h, w = q.shape[:2]; m = q[..., 3] > 128; ys, xs = np.where(m); larga = np.array([np.ptp(np.where(r)[0]) if r.any() else 0 for r in m]); fim = int(larga.argmax()); q0 = q.copy()
    for y in range(ys.min() + 30, fim + 1):   # a linha pintada dos lados sai (quem a desenha e a forma, no angulo de agora) e a cor segue um pouco para fora
        r = np.where(m[y])[0]; a, b = r[0] + 11, r[-1] - 11; q[y, max(a - 48, 0):a] = q0[y, a]; q[y, b + 1:b + 49] = q0[y, b]
    x0, y0 = (CW - w) // 2, 8; F[(k // 4) * CH + y0:(k // 4) * CH + y0 + h, (k % 4) * CW + x0:(k % 4) * CW + x0 + w] = q
    cos = [np.where(m[y])[0] for y in range(ys.min() + 24, ys.min() + 44)]; meio = float(np.mean([(r[0] + r[-1]) / 2 for r in cos])); C.append([(k % 4) * CW + x0 + meio, (k // 4) * CH + y0 + int(ys.min())]); pf[l] = [(float(meio - np.where(m[y])[0][0]), float(np.where(m[y])[0][-1] - meio)) for y in range(ys.min(), ys.max() + 1)]
    # a cor continua um pouco para fora da linha, para a borda nunca mostrar o vazio
H = min(len(v) for v in pf.values()); t = np.linspace(0, 1, 40); g = lambda l: np.array([[np.interp(u * (H - 1), np.arange(len(pf[l])), [p[i] for p in pf[l]]) for i in (0, 1)] for u in t]); fr, co, es, di = g('frente'), g('costas'), g('esquerda'), g('direita')
a = (fr.sum(1) + co.sum(1)) / 4; frente = (es[:, 0] + di[:, 1]) / 2; atras = (es[:, 1] + di[:, 0]) / 2   # de lado: o que vai para a frente e o que vai para tras
al = F[..., 3:].astype(np.float32) / 255; cor = F[..., :3].astype(np.float32) * al; b = [cv2.GaussianBlur(x, (0, 0), 5) for x in (cor, al[..., 0])]; fora = b[0] / b[1][..., None].clip(1e-4); G = np.where(al > .98, F[..., :3], fora).clip(0, 255).astype(np.uint8); G[b[1] < 1e-3] = (45, 30, 25)
cv2.imwrite('/tmp/pc.png', G); d = lambda i, q: 'data:image/webp;base64,' + base64.b64encode(cv2.imencode('.webp', i, [cv2.IMWRITE_WEBP_QUALITY, q])[1]).decode()
o = dict(folha=d(np.dstack([G, F[..., 3]]), 92), W=CW * 4, H=CH * 2, meio=C, alto=H, a=a.round(1).tolist(), frente=frente.round(1).tolist(), atras=atras.round(1).tolist()); (A / 'oficina' / (n + '.json')).write_text(json.dumps(o)); print(H, a.round()[::5], frente.round()[::5], atras.round()[::5], len(o['folha']))
