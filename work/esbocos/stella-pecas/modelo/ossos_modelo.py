"""OS OSSOS DO MODELO: um esqueleto so, as pecas inteiras presas nele. Quem quiser um movimento so diz os angulos; a peca se dobra na junta, sem esticar.
A fisica manda no resto: o pe que pisa fica preso no chao e e ele que leva o corpo; cabelo e saia chegam depois (mola).
   python3 ossos_modelo.py saida.mp4 [quadros soltos: 0.5,2,3 -> .png]"""
import cv2, numpy as np, skia, sys, math, subprocess, pathlib
A = pathlib.Path(__file__).parent; f32 = np.float32; sm = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(np.clip((np.asarray(x, float) - a) / (b - a), 0, 1))
J = dict(bacia=(780, 860), cintura=(778, 668), pescoco=(790, 425), cabeca=(800, 352), ombroD=(893, 462), cotoveloD=(915, 628), pulsoD=(951, 822), pontaD=(975, 930), ombroE=(690, 458), cotoveloE=(642, 640), pulsoE=(612, 806), pontaE=(586, 890),
         quadrilE=(716, 868), joelhoE=(736, 1135), tornoE=(749, 1372), dedosE=(660, 1452), quadrilD=(836, 868), joelhoD=(848, 1146), tornoD=(859, 1392), dedosD=(762, 1477)); J = {k: np.array(v, float) for k, v in J.items()}
CHAO = 1482.; SOLA = dict(E=[(655, 1458), (762, 1440)], D=[(752, 1482), (868, 1452)])
def giro(p, c, g):   # cada ponto gira o quanto lhe cabe em volta da junta: dobra em arco, nao encolhe
    g = np.radians(g); d = p - c; s, k = np.sin(g), np.cos(g); return c + np.stack([d[..., 0] * k - d[..., 1] * s, d[..., 0] * s + d[..., 1] * k], -1)
class Peca:
    def __init__(s, img, passo=14):
        a = img[..., 3]; ys, xs = np.where(a > 4); s.x0, s.y0, x1, y1 = xs.min() - 2, ys.min() - 2, xs.max() + 3, ys.max() + 3; q = img[s.y0:y1, s.x0:x1].astype(f32); q[..., :3] *= q[..., 3:] / 255
        s.im = skia.Image.fromarray(q.clip(0, 255).astype(np.uint8).copy(), colorType=skia.kBGRA_8888_ColorType, alphaType=skia.kPremul_AlphaType) if False else skia.Image.fromarray(np.ascontiguousarray(q.clip(0, 255).astype(np.uint8)), skia.kBGRA_8888_ColorType)
        w, h = x1 - s.x0, y1 - s.y0; nx, ny = max(w // passo, 2), max(h // passo, 2); X, Y = np.meshgrid(np.linspace(0, w, nx + 1), np.linspace(0, h, ny + 1)); s.uv = np.stack([X, Y], -1).reshape(-1, 2); s.p = s.uv + [s.x0, s.y0]
        i = np.arange((nx + 1) * (ny + 1)).reshape(ny + 1, nx + 1); a_, b, c, d = i[:-1, :-1].ravel(), i[:-1, 1:].ravel(), i[1:, :-1].ravel(), i[1:, 1:].ravel(); s.tri = np.stack([a_, b, c, b, d, c], -1).ravel().tolist(); s.pts = [skia.Point(*map(float, v)) for v in s.uv]
        s.tinta = skia.Paint(AntiAlias=True, Shader=s.im.makeShader(skia.TileMode.kDecal, skia.TileMode.kDecal, skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear)))
    def desenha(s, cv, P): cv.drawVertices(skia.Vertices(skia.Vertices.kTriangles_VertexMode, [skia.Point(float(x), float(y)) for x, y in P], s.pts, None, s.tri), s.tinta, skia.BlendMode.kSrcOver)
def membro(p, a, b, c, ga, gb, gc, m1, m2):   # tres juntas em cadeia: a ponta primeiro
    eixo = lambda q, d, m: sm(-m, m, ((q - J[d[0]]) * (J[d[2]] - J[d[1]])).sum(-1) / np.linalg.norm(J[d[2]] - J[d[1]])); wc = eixo(p, (c, b, c), m2); wb = eixo(p, (b, a, c), m1); return giro(giro(giro(p, J[c], gc * wc), J[b], gb * wb), J[a], ga)
class Modelo:
    def __init__(s): G = np.load(A / 'frente34.npz'); s.P = {k: Peca(G[k]) for k in G.files}
    def pose(s, a):
        """a: angulos (graus) por junta + molas. Devolve cada peca e cada osso no lugar."""
        g = lambda k: a.get(k, 0.); alto = lambda p: giro(p, J['cintura'], g('tronco') * sm(690, 560, p[..., 1])); peito = lambda p: giro(p, J['cintura'], g('tronco')); res = g('respira')
        bra = lambda l: lambda p: peito(membro(p, 'ombro' + l, 'cotovelo' + l, 'pulso' + l, g('ombro' + l), g('cotovelo' + l), g('pulso' + l), 42, 13) + [0, -res * .8]); per = lambda l: lambda p: membro(p, 'quadril' + l, 'joelho' + l, 'torno' + l, g('quadril' + l), g('joelho' + l), g('torno' + l), 46, 20)
        def cab(p, f=0., solto=None):
            q = p.copy()
            if solto is not None: q[..., 0] += solto
            q[..., 0] += g('vira') * 9 * np.exp(-((p[..., 1] - 230) / 150) ** 2) * f; q = giro(q, J['cabeca'], g('cabeca')); q = giro(q, J['pescoco'], g('pescoco')); return peito(q + [0, -res])
        def pesc(p): w = sm(425, 345, p[..., 1]); q = giro(p, J['cabeca'], g('cabeca') * w * .6); return peito(giro(q, J['pescoco'], g('pescoco') * w) + [0, -res * .9])
        fio = lambda p, y0, y1: (sm(y0, y1, p[..., 1]) ** 1.3)
        cost = lambda p: cab(p, .2, fio(p, 250, 620) * (g('cabelo') * 1.0 + 3.0 * np.sin(g('t') * 1.7 + p[..., 0] / 60 + p[..., 1] / 110))); fren = lambda p: cab(p, 1., fio(p, 330, 500) * (g('mecha') * .55 + 1.5 * np.sin(g('t') * 1.9 + p[..., 0] / 70)))
        def saia(p):
            y = p[..., 1]; w = sm(690, 930, y); u = sm(640, 930, p[..., 0]); b = np.array([[716, 920.], [836, 920.]]); d = [per(l)(b[i]) - b[i] for i, l in enumerate('ED')]; return p + w[..., None] * ((1 - u)[..., None] * d[0] + u[..., None] * d[1]) * [.62, .5] + np.stack([w * (g('saia') + 1.2 * np.sin(g('t') * 2 + p[..., 0] / 50)), 0 * w], -1)
        tr = lambda p: alto(p) + (np.stack([0 * p[..., 0], -res * sm(640, 470, p[..., 1])], -1)); F = dict(costas=cost, bracoE=bra('E'), pernaE=per('E'), pernaD=per('D'), saia=saia, gola=tr, pescoco=pesc, tronco=tr, bracoD=bra('D'), cabeca=fren, fecha=fren); return F, per
    def desenha(s, cv, a, F, onde, alfa=1.):
        cv.save(); cv.translate(*onde)
        for k in ('costas', 'bracoE', 'pernaE', 'pernaD', 'saia', 'gola', 'pescoco', 'tronco', 'bracoD', 'fecha' if a.get('pisca', 0) > .5 else 'cabeca'): s.P[k].desenha(cv, F[k](s.P[k].p))
        cv.restore()
LIGA = [('bacia', 'cintura', 'tronco'), ('cintura', 'pescoco', 'tronco'), ('pescoco', 'cabeca', 'pescoco'), ('ombroD', 'cotoveloD', 'bracoD'), ('cotoveloD', 'pulsoD', 'bracoD'), ('pulsoD', 'pontaD', 'bracoD'), ('ombroE', 'cotoveloE', 'bracoE'), ('cotoveloE', 'pulsoE', 'bracoE'), ('pulsoE', 'pontaE', 'bracoE')] + [(x + l, y + l, 'perna' + l) for l in 'ED' for x, y in (('quadril', 'joelho'), ('joelho', 'torno'), ('torno', 'dedos'))]
def anda(fi, f):   # f: forca do passo (0 parada, 1 andando). O joelho dobra para a perna passar; o pe chega de calcanhar e sai de ponta
    o = {}
    for l, p in (('D', fi), ('E', fi + math.pi)):
        s_, c_ = math.sin(p), math.cos(p); q = 15 * s_; k = -(5 + 40 * max(c_, 0) ** 1.6) if c_ > 0 else -(5 + 7 * max(-c_, 0) * (1 if s_ > 0 else .4)); o['quadril' + l] = (q + 3) * f; o['joelho' + l] = k * f; o['torno' + l] = -(q + 3 + k) * f * .85 + 5 * f * max(s_, 0) * (c_ < 0)
        o['ombro' + ('E' if l == 'D' else 'D')] = (8 if l == 'D' else 12) * s_ * f; o['cotovelo' + ('E' if l == 'D' else 'D')] = ((4 if l == 'D' else 9) + 6 * s_) * f
    return o
D = 13.; FPS = 60
def roteiro(t):   # so a VONTADE: o que ela quer em cada hora
    v = sm(0, .7, t) * (1 - sm(4.3, 5.1, t)); ac = sm(5.9, 6.7, t) * (1 - sm(8.6, 9.5, t)); ba = sm(9.7, 10.5, t) * (1 - sm(11.6, 12.5, t)); return v, ac, ba
def filme(sai, fotos=None):
    m = Modelo(); W, H = 1920, 1080; e = .66; sup = skia.Surface(W, H); n = int(D * FPS); fi = 0.; x = 0.; est = dict(cabelo=[0., 0.], mecha=[0., 0.], saia=[0., 0.]); cx0 = None; quadros = []; v0 = 0.; ant = {}
    for i in range(n):   # primeiro a conta do corpo inteiro; depois os quadros
        t = i / FPS; v, ac, ba = roteiro(t); fi += 2 * math.pi * 1.02 * (.25 + .75 * v) / FPS * (v > .001); a = anda(fi, v); a['t'] = t; res = 2.2 * (1 - math.cos(2 * math.pi * t / 3.4)) / 2; a['respira'] = res
        a['tronco'] = 2.0 * v + 1.2 * math.sin(fi) * v - 2.5 * ac + 5 * ba; on = math.sin(2 * math.pi * 1.7 * (t - 6.5)) * sm(6.5, 6.8, t) * (1 - sm(8.4, 8.8, t))
        a['ombroD'] = a.get('ombroD', 0) * (1 - ac) - 58 * ac - 3 * on; a['cotoveloD'] = a.get('cotoveloD', 0) * (1 - ac) - 92 * sm(.15, 1, ac) - 15 * on; a['pulsoD'] = -10 * ac - 14 * math.sin(2 * math.pi * 1.7 * (t - 6.5) - .9) * sm(6.5, 6.8, t) * (1 - sm(8.4, 8.8, t)); a['ombroE'] = a.get('ombroE', 0) + 24 * ba; a['cotoveloE'] = a.get('cotoveloE', 0) + 4 + 34 * ba; a['pulsoE'] = 8 * ba
        a['pescoco'] = -1.2 * math.sin(fi) * v + 5 * ac + 7 * ba; a['cabeca'] = 6.5 * ac + 9 * ba + .8 * math.sin(t * 1.1); a['vira'] = -1.0 * v * .4 + .8 * ac - .9 * ba; a['pisca'] = 1. if any(0 <= t - b < .12 for b in (1.6, 4.9, 7.2, 9.75, 12.6)) else 0.
        F, per = m.pose(a); P = {l: per(l)(np.array(SOLA[l], float)) for l in 'ED'}; piso = dict(E=1458., D=1482.); fundo = {l: P[l][:, 1].max() - piso[l] for l in 'ED'}; y = -max(fundo.values())   # o chao segura o pe mais baixo
        ap = 'E' if fundo['E'] > fundo['D'] else 'D'; k = int(np.argmax(P[ap][:, 1]))
        if (ap, k) in ant: dx = -(P[ap][k, 0] - ant[(ap, k)]); x += dx * 1.0
        ant = {(l, j): P[l][j, 0] for l in 'ED' for j in (0, 1)}; quadros.append([t, a, x, y])
    X = np.array([q[2] for q in quadros]); X -= X[-1]; vel = cv2.GaussianBlur((np.gradient(X) * FPS).reshape(1, -1), (0, 0), 4).ravel()
    for i, q in enumerate(quadros):   # cabelo e saia: mola com peso, empurrada pela arrancada do corpo e pelo giro da cabeca
        gir = q[1]['cabeca'] + q[1]['pescoco'] + q[1]['tronco'];
        for k, (fr, am, emp, gg) in dict(cabelo=(1.15, .32, .03, 2.6), mecha=(1.7, .3, .02, 2.2), saia=(2.1, .35, .012, 0)).items():
            s_ = est[k]; w = 2 * math.pi * fr; alvo = -vel[i] * emp - gg * gir * .9; s_[1] += (w * w * (alvo - s_[0]) - 2 * am * w * s_[1]) / FPS; s_[0] += s_[1] / FPS; q[1][k] = s_[0]
        q[2] = X[i]
    print('andou', round(X[0] - X[-1]), 'pontos em', D, 's')
    fundo = np.zeros((H, W, 3), f32); yy, xx = np.mgrid[:H, :W].astype(f32); fundo[:] = np.array([74, 58, 42]) * (1 - .35 * (yy / H))[..., None]; chao = sm(700, 760, yy)[..., None]; fundo = fundo * (1 - chao) + np.array([62, 74, 96]) * (1 - .35 * np.abs(xx / W - .4))[..., None] * chao; fundo = cv2.GaussianBlur(fundo.astype(f32), (0, 0), 5); B = skia.Image.fromarray(np.ascontiguousarray(np.dstack([fundo.clip(0, 255), np.full((H, W), 255, f32)]).astype(np.uint8)), skia.kBGRA_8888_ColorType)
    ff = None if fotos else subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgra', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-crf', '17', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', sai], stdin=subprocess.PIPE); saem = []
    for i in ([int(t * FPS) for t in fotos] if fotos else range(n)):
        t, a, x, y = quadros[i]; F, per = m.pose(a); cv = sup.getCanvas(); cv.drawImage(B, 0, 0)
        for lado, (ox, so_osso) in enumerate(((600, 0), (1440, 1))):
            cv.save(); cv.translate(ox, 0)
            if lado: cv.clipRect(skia.Rect.MakeLTRB(-190, 0, 480, H)); cv.drawRect(skia.Rect.MakeLTRB(-190, 0, 480, H), skia.Paint(Color=skia.Color(18, 22, 34, 150)))
            cv.scale(e, e); xo = x if not lado else 0
            for l in 'ED': q = per(l)(np.array(SOLA[l], float)).mean(0); alt = max(0, (1458 if l == 'E' else 1482) - (q[1] + y) - 10); cv.drawOval(skia.Rect.MakeXYWH(float(q[0] - 780 + xo - 85), float((1452 if l == 'E' else 1476) + 60 - 15), 170, 30), skia.Paint(Color=skia.Color(10, 10, 20, int(120 / (1 + alt / 25))), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 9)))
            if lado: cv.saveLayerAlpha(None, 85)
            m.desenha(cv, a, F, (xo - 780, y + 60))
            if lado:
                cv.restore(); cv.translate(-780, y + 60); L = lambda k, f: F[f](J[k][None])[0]
                for p, q, f in LIGA: u, w = L(p, f), L(q, f); cv.drawLine(*map(float, (*u, *w)), skia.Paint(AntiAlias=True, Color=skia.Color(120, 225, 255), StrokeWidth=7, StrokeCap=skia.Paint.kRound_Cap)); [cv.drawCircle(float(r[0]), float(r[1]), 11, skia.Paint(AntiAlias=True, Color=skia.Color(255, 190, 90))) for r in (u, w)]
            cv.restore()
        im = np.asarray(sup.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType))
        if ff: ff.stdin.write(im.tobytes())
        else: saem.append(cv2.resize(im[..., :3], (960, 540), interpolation=cv2.INTER_AREA))
    if ff: ff.stdin.close(); ff.wait()
    else:
        while len(saem) % 2: saem.append(np.zeros_like(saem[0]))
        cv2.imwrite(sai, np.vstack([np.hstack(saem[j:j + 2]) for j in range(0, len(saem), 2)]))
if __name__ == '__main__': filme(sys.argv[1], [float(v) for v in sys.argv[2].split(',')] if len(sys.argv) > 2 else None)
