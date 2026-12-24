"""O QUARTO DELA PARA A OFICINA (dono 23/12 22:16: "vamos experimentar tudo dentro do quarto dela?"). Nada novo e pintado aqui: le o quarto que ja existe (isola/sala.py, a memoria dele), a camera (quarto3d/cam.npy), as hitboxes (corpos.py) e as pecas (pecas.npz).
   python3 quarto_dados.py [quarto.json]   -> oficina/quarto.webp, oficina/movel-*.webp, oficina/quarto.json"""
import sys, json, pathlib, numpy as np, cv2
A = pathlib.Path(__file__).resolve().parent; O_ = A / 'oficina'; sys.path[:0] = [str(A.parent / 'isola'), str(A.parent)]
import sala as SA; from pontas import M, f, C, D, chao; from fisica import FIXOS; from corpos import CHAO, CORPOS; from PIL import Image
q = SA.Quarto(sys.argv[1] if len(sys.argv) > 1 else None); T = q.ve()[0].clip(0, 255).astype(np.uint8); H, W = T.shape[:2]
# em dobro: a pintura em dobro que ja existe; onde o quarto esta diferente dela (a cadeira sem ela, o caderno), o quarto como esta
g = cv2.imread(str(D / 'quarto/quarto-2x.jpg')); d = np.abs(cv2.resize(g, (W, H), interpolation=cv2.INTER_AREA).astype(int) - T).max(2); m = cv2.morphologyEx((d > 14).astype(np.uint8), cv2.MORPH_OPEN, np.ones((2, 2), np.uint8)); m = cv2.GaussianBlur(cv2.dilate(m, np.ones((13, 13), np.uint8)).astype(np.float32), (0, 0), 3); m = cv2.resize(m, (2 * W, 2 * H))[..., None]
g = (g * (1 - m) + cv2.resize(T, (2 * W, 2 * H), interpolation=cv2.INTER_LANCZOS4) * m).clip(0, 255).astype(np.uint8); Image.fromarray(g[..., ::-1]).save(O_ / 'quarto.webp', quality=88, method=6)
CRU = np.load(D / 'quarto/pecas.npz')   # a mesa e a cama como foram recortadas: as de sala.py levam junto remendos do tapete e do chao, que nao tapam ninguem
def folha(*ns):   # quanto cada movel tapa quem esta atras dele
    a = np.zeros((H, W), np.float32)
    for n in ns: F = SA.Z if n == 'cadeira' else CRU; k = F[n + '.a']; x, y = int(F[n + '.x']), int(F[n + '.y']); h, w = k.shape; r = np.s_[y:min(y + h, H), x:min(x + w, W)]; a[r] = np.maximum(a[r], k[:H - y, :W - x])
    b = (a > .5).astype(np.uint8)
    if 'mesa' in ns: t = np.zeros_like(b); cv2.fillConvexPoly(t, np.int32([(712, 690), (965, 597), (1093, 684), (831, 803)]), 1); b = ((b & (cv2.dilate(t, np.ones((7, 7), np.uint8)) | (cv2.GaussianBlur(T, (0, 0), 1).max(2) < 104))) | t).astype(np.uint8)   # o tampo sem furinhos, e as pernas escuras sem o tapete claro em volta
    l, z = cv2.connectedComponentsWithStats(b)[1:3]; b = (l == 1 + z[1:, 4].argmax()).astype(np.uint8); b = cv2.morphologyEx(b, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8)); return cv2.GaussianBlur(b.astype(np.float32), (0, 0), .7)
PISA = {'cama': FIXOS['cama'], 'estante': FIXOS['estante'], 'planta': FIXOS['vaso'], 'mesa': q.mesa(), 'cadeira': q.cadeira()}; PECAS = {'mesa': ('mesa', 'caderno'), 'cadeira': ('cadeira',), 'cama': ('cama',), 'planta': ('planta',)}; J = {}
for n, ns in PECAS.items():
    a = folha(*ns); ys, xs = np.where(a > .02); x0, y0, x1, y1 = xs.min(), ys.min(), xs.max() + 1, ys.max() + 1; k = np.zeros((y1 - y0, x1 - x0, 4), np.uint8); k[..., 3] = (a[y0:y1, x0:x1] * 255).round(); Image.fromarray(k).save(O_ / f'movel-{n}.webp', lossless=True, exact=False); J[n] = [int(x0), int(y0), int(x1 - x0), int(y1 - y0)]
lst = lambda P: [[round(float(x), 4), round(float(z), 4)] for x, z in P]
o = dict(W=W, H=H, f=float(f), C=[float(v) for v in C], M=[[float(v) for v in l] for l in M], ela=.518, chao=lst([chao(x + 2, y + 1)[[0, 2]] for x, y in CHAO]), pisa={n: lst(P) for n, P in PISA.items()}, moveis=J, tapete=[[x + 2, y + 1] for x, y in CORPOS['tapete'][1]])
(O_ / 'quarto.json').write_text(json.dumps(o)); print({p.name: p.stat().st_size // 1024 for p in sorted(O_.glob('*')) if p.name.startswith(('quarto', 'movel'))})
