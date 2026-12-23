"""AS PECAS E AS JUNTAS DO MODELO: onde fica cada junta no desenho e como uma peca inteira se dobra. Quem mexe e a gravacao (veste.py)."""
import numpy as np, skia, pathlib
A = pathlib.Path(__file__).parent; f32 = np.float32; sm = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(np.clip((np.asarray(x, float) - a) / (b - a), 0, 1))
J = dict(bacia=(780, 798), lombar=(779, 733), cintura=(778, 668), peito=(783, 548), pescoco=(790, 425), cabeca=(800, 352), ombroD=(893, 462), cotoveloD=(918, 664), pulsoD=(952, 822), pontaD=(975, 930), ombroE=(690, 458), cotoveloE=(658, 652), pulsoE=(605, 804), pontaE=(586, 890),
         quadrilE=(716, 806), joelhoE=(738, 1135), tornoE=(746, 1372), bolaE=(697, 1432), dedosE=(660, 1452), quadrilD=(836, 806), joelhoD=(850, 1145), tornoD=(852, 1392), bolaD=(800, 1458), dedosD=(762, 1477)); J = {k: np.array(v, float) for k, v in J.items()}   # medidas 23/12: o meio da manga e da perna na pintura; a altura do quadril, pelos 5 desenhos em pe e 652 quadros dos videos dela (o esqueleto lido por gesto/ossos.py)
METRO = 1362 / 1.45   # quantos pontos do desenho valem um metro dela: da cabeca ao pe, 1,45 m (dono 23/12 00:39)
def giro(p, c, g):   # cada ponto gira o quanto lhe cabe em volta da junta: dobra em arco, nao encolhe
    g = np.radians(g); d = p - c; s, k = np.sin(g), np.cos(g); return c + np.stack([d[..., 0] * k - d[..., 1] * s, d[..., 0] * s + d[..., 1] * k], -1)
class Peca:
    def __init__(s, img, passo=14):
        a = img[..., 3]; ys, xs = np.where(a > 4); s.x0, s.y0, x1, y1 = xs.min() - 2, ys.min() - 2, xs.max() + 3, ys.max() + 3; q = img[s.y0:y1, s.x0:x1].astype(f32); q[..., :3] *= q[..., 3:] / 255
        s.im = skia.Image.fromarray(np.ascontiguousarray(q.clip(0, 255).astype(np.uint8)), skia.kBGRA_8888_ColorType, skia.AlphaType.kPremul_AlphaType)
        w, h = x1 - s.x0, y1 - s.y0; nx, ny = max(w // passo, 2), max(h // passo, 2); X, Y = np.meshgrid(np.linspace(0, w, nx + 1), np.linspace(0, h, ny + 1)); s.uv = np.stack([X, Y], -1).reshape(-1, 2); s.p = s.uv + [s.x0, s.y0]
        i = np.arange((nx + 1) * (ny + 1)).reshape(ny + 1, nx + 1); a_, b, c, d = i[:-1, :-1].ravel(), i[:-1, 1:].ravel(), i[1:, :-1].ravel(), i[1:, 1:].ravel(); s.tri = np.stack([a_, b, c, b, d, c], -1).ravel().tolist(); s.pts = [skia.Point(*map(float, v)) for v in s.uv]
        s.tinta = skia.Paint(AntiAlias=True, Shader=s.im.makeShader(skia.TileMode.kDecal, skia.TileMode.kDecal, skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear)))
    def desenha(s, cv, P): cv.drawVertices(skia.Vertices(skia.Vertices.kTriangles_VertexMode, [skia.Point(float(x), float(y)) for x, y in P], s.pts, None, s.tri), s.tinta, skia.BlendMode.kSrcOver)
class Modelo:
    def __init__(s): G = np.load(A / 'frente34.npz'); s.P = {k: Peca(G[k]) for k in G.files}
