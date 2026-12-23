"""VESTE A GRAVACAO NA STELLA: o esqueleto gravado (77 juntas, em 3D) manda; as pecas pintadas acompanham. As medidas sao as DELA; da gravacao vem so a direcao de cada osso e o caminho no chao.
   python3 veste.py gravacao.npz saida.mp4 [tempos soltos -> .png]"""
import sys, math, subprocess, numpy as np, cv2, skia
from ossos_modelo import Modelo, J, sm, giro, f32, A
N = dict(Hips=0, Chest=3, Neck1=4, Head=6, HeadEnd=7); L = dict(D=dict(omb=12, cot=13, pul=14, mao=24, qua=67, joe=68, tor=69, ded=70), E=dict(omb=40, cot=41, pul=42, mao=52, qua=72, joe=73, tor=74, ded=75))   # o lado D da tela e a esquerda dela
VIRA, ALTO, LONGE = math.radians(34), math.radians(13), 5200.   # para onde o desenho olha, o quanto a camera olha de cima e a distancia dela
d_ = lambda a, b: np.linalg.norm(J[a] - J[b])
def camera(p):   # do quarto (x, y, z em pontos dela) para a tela; devolve tambem o tamanho naquela distancia
    x = p[..., 0] * math.cos(VIRA) - p[..., 2] * math.sin(VIRA); z = p[..., 0] * math.sin(VIRA) + p[..., 2] * math.cos(VIRA); y = p[..., 1] * math.cos(ALTO) - z * math.sin(ALTO); pr = z * math.cos(ALTO) + p[..., 1] * math.sin(ALTO); s = LONGE / (LONGE - pr); return np.stack([x * s, -y * s], -1), s
class Vestida(Modelo):
    def __init__(s, arq):
        super().__init__(); g = np.load(arq); P = g['posed_joints'].astype(float); s.n = len(P); s.R = g['root_positions'].astype(float); u = lambda v: v / np.linalg.norm(v, axis=-1, keepdims=True); v = lambda a, b: u(P[:, b] - P[:, a]); perna = np.linalg.norm(P[0, 67] - P[0, 68]) + np.linalg.norm(P[0, 68] - P[0, 69]); s.k = (d_('quadrilD', 'joelhoD') + d_('joelhoD', 'tornoD')) / perna
        c = math.cos(VIRA); q = {}; q['bacia'] = s.R * s.k; meia_q = 60 / c; meia_o = 101 / c; q['cintura'] = q['bacia'] + v(0, 2) * 200; q['pescoco'] = q['cintura'] + v(2, 4) * 246; q['cabeca'] = q['pescoco'] + v(4, 6) * 75; q['topo'] = q['cabeca'] + v(6, 7) * 260; eixo_o = P[:, 12] - P[:, 40]; eixo_q = P[:, 67] - P[:, 72]
        for l, sg in (('D', 1), ('E', -1)):
            i = L[l]; med = dict(b=d_('ombro' + l, 'cotovelo' + l), a=d_('cotovelo' + l, 'pulso' + l), m=d_('pulso' + l, 'ponta' + l), c=d_('quadril' + l, 'joelho' + l), p=d_('joelho' + l, 'torno' + l), f=d_('torno' + l, 'dedos' + l) * 1.12)
            o = q['pescoco'] + sg * u(eixo_o) * meia_o + [0, -34, 0] + (P[:, i['omb']] - (P[:, 12] + P[:, 40]) / 2 - sg * eixo_o / 2) * s.k; q['ombro' + l] = o; q['cotovelo' + l] = o + v(i['omb'], i['cot']) * med['b']; q['pulso' + l] = q['cotovelo' + l] + v(i['cot'], i['pul']) * med['a']; q['ponta' + l] = q['pulso' + l] + v(i['pul'], i['mao']) * med['m']
            h = q['bacia'] + sg * u(eixo_q) * meia_q + [0, -8, 0]; q['quadril' + l] = h; q['joelho' + l] = h + v(i['qua'], i['joe']) * med['c']; q['torno' + l] = q['joelho' + l] + v(i['joe'], i['tor']) * med['p']; q['dedos' + l] = q['torno' + l] + v(i['tor'], i['ded']) * med['f']
        baixo = np.minimum(q['dedosD'][:, 1], q['dedosE'][:, 1]); tor = np.minimum(q['tornoD'][:, 1], q['tornoE'][:, 1]) - 62; sobe = -np.minimum(baixo - 8, tor); sobe = np.convolve(np.pad(sobe, 3, mode='edge'), np.ones(7) / 7, 'valid')   # as pernas dela tem outra medida: o corpo desce ate o pe tocar no chao
        for k in q: q[k] = q[k] + np.stack([0 * sobe, sobe, 0 * sobe], 1)
        meio = q['bacia'].copy(); meio[:, 1] = 0; s.chao, s.tam = camera(meio); s.q = {k: (camera(x)[0]) for k, x in q.items()}; s.pes = {l: camera(q['torno' + l] * [1, 0, 1])[0] for l in 'DE'}; s.alto_pe = {l: np.minimum(q['torno' + l][:, 1] - 62, q['dedos' + l][:, 1] - 8) for l in 'DE'}
        an = lambda a, b: np.degrees(np.arctan2((s.q[b] - s.q[a])[:, 0], -(s.q[b] - s.q[a])[:, 1])); z = lambda x: x - np.median(np.r_[x[:8], x[-8:]]); s.tronco = z(an('bacia', 'pescoco')); s.cab = z(an('cabeca', 'topo')); s.lombar = z(an('bacia', 'cintura')); e = eixo_o; s.gira = z(np.degrees(np.arctan2(e[:, 2], e[:, 0])))
        # cabelo e saia: mola empurrada pelo que o corpo faz
        s.mola = {}; vx = np.gradient(s.q['pescoco'][:, 0]); vb = np.gradient(s.q['bacia'][:, 0]); vy = np.gradient(s.q['cabeca'][:, 1])
        for k, (fr, am, for_) in dict(cabelo=(1.1, .3, -4.2 * vx - 2.2 * s.cab), mecha=(1.6, .28, -2.6 * vx - 1.8 * s.cab), saia=(2., .33, -2.2 * vb), sobe=(1.5, .3, -1.6 * vy)).items():
            x = y = 0.; o = []; w = 2 * math.pi * fr
            for f in for_:
                for _ in range(4): y += (w * w * (f - x) - 2 * am * w * y) / 120; x += y / 120
                o.append(x)
            s.mola[k] = np.array(o)
    def quando(s, x, t): i = min(max(t * 30, 0), s.n - 1.001); a = int(i); return x[a] * (1 - (i - a)) + x[a + 1] * (i - a)
    def veste(s, t):
        Q = {k: s.quando(x, t) for k, x in s.q.items()}; e = s.quando(s.tam, t); w = lambda k: s.quando(s.mola[k], t); G = lambda x: s.quando(x, t)
        def osso(p, a, b, lim=(.62, 1.12)):   # leva a peca do osso parado para o osso gravado: gira, e encurta quando ele aponta para nos
            r0, r1 = J[b] - J[a], Q[b] - Q[a]; c = float(np.clip(np.hypot(*r1) / np.hypot(*r0) / e, *lim)); u0 = r0 / np.hypot(*r0); u1 = r1 / max(np.hypot(*r1), 1e-6); d = p - J[a]; al, tr = d @ u0, d @ [-u0[1], u0[0]]; return Q[a] + e * (np.outer(al * c, u1) + np.outer(tr, [-u1[1], u1[0]]))
        eixo = lambda p, a, b, m: sm(-m, m, (p - J[b]) @ ((J[b] - J[a]) / d_(a, b)))[:, None]
        def cadeia(p, a, b, c, d, m1, m2, l3): r = osso(p, a, b); w1, w2 = eixo(p, a, b, m1), eixo(p, b, c, m2); return (r * (1 - w1) + osso(p, b, c) * w1) * (1 - w2) + osso(p, c, d, l3) * w2
        tr_ = G(s.tronco); lo = G(s.lombar); gi = G(s.gira); base = Q['bacia']
        def corpo(p):   # a coluna em curva: a bacia fica, a cintura dobra, o peito dobra mais; e o peito gira um pouco para os lados
            y = p[..., 1]; h = sm(800, 430, y); q = giro(p, J['bacia'], lo * sm(860, 640, y) * .6); q = giro(q, J['cintura'], (tr_ - lo * .6) * h); q[..., 0] += gi * .55 * h * np.cos((q[..., 0] - 785) / 120); return base + e * (q - J['bacia'])
        c_ = G(s.cab)
        def cab(p, f=0., so=0.): q = p.copy(); q[..., 0] += so; q[..., 0] += gi * .25 * np.exp(-((p[..., 1] - 230) / 150) ** 2) * f; q = giro(q, J['cabeca'], (c_ - tr_) * .75); q = giro(q, J['pescoco'], (c_ - tr_) * .25); g = J['pescoco']; b = corpo(np.stack([g, g + [0, -40]])); an = math.atan2(*(b[1] - b[0])); c, s_ = math.cos(an - math.pi), math.sin(an - math.pi); d = q - g; return b[0] + e * np.stack([d[..., 0] * c + d[..., 1] * s_, -d[..., 0] * s_ + d[..., 1] * c], -1)
        fio = lambda p, a, b: sm(a, b, p[..., 1]) ** 1.3; F = {}
        F['costas'] = lambda p: cab(p, .2, fio(p, 250, 620) * (w('cabelo') + 2.5 * np.sin(t * 1.9 + p[..., 0] / 60 + p[..., 1] / 110))) + [0, 1] * (fio(p, 300, 620) * w('sobe'))[..., None] * e; F['cabeca'] = F['fecha'] = lambda p: cab(p, 1., fio(p, 330, 500) * (w('mecha') * .7 + 1.2 * np.sin(t * 2 + p[..., 0] / 70)))
        F['tronco'] = F['gola'] = corpo; F['pescoco'] = lambda p: (lambda h: corpo(p) * (1 - h) + cab(p) * h)(sm(425, 345, p[..., 1])[..., None])
        for l in 'DE': F['braco' + l] = (lambda l: lambda p: cadeia(p, 'ombro' + l, 'cotovelo' + l, 'pulso' + l, 'ponta' + l, 40, 12, (.8, 1.08)))(l); F['perna' + l] = (lambda l: lambda p: cadeia(p, 'quadril' + l, 'joelho' + l, 'torno' + l, 'dedos' + l, 42, 20, (.8, 1.1)))(l)
        def saia(p):   # presa na bacia; a barra vai com as coxas
            y = p[..., 1]; h = sm(700, 935, y); u = sm(650, 920, p[..., 0]); m = {l: F['perna' + l](np.array([[J['quadril' + l][0], 925.]]))[0] - (base + e * (np.array([J['quadril' + l][0], 925.]) - J['bacia'])) for l in 'DE'}; b = base + e * (giro(p, J['bacia'], lo * .5 * sm(860, 660, y)) - J['bacia']); return b + (h * (1 - u))[..., None] * m['E'] * [.7, .55] + (h * u)[..., None] * m['D'] * [.7, .55] + np.stack([h * (w('saia') + 1.2 * np.sin(t * 2.2 + p[..., 0] / 50)), 0 * h], -1)
        F['saia'] = saia; return F, Q, e
ORD = ('costas', 'bracoE', 'pernaE', 'pernaD', 'saia', 'gola', 'pescoco', 'tronco', 'bracoD', 'cabeca')
LIG = [('bacia', 'cintura'), ('cintura', 'pescoco'), ('pescoco', 'cabeca'), ('pescoco', 'ombroD'), ('pescoco', 'ombroE'), ('bacia', 'quadrilD'), ('bacia', 'quadrilE')] + [(a + l, b + l) for l in 'DE' for a, b in (('ombro', 'cotovelo'), ('cotovelo', 'pulso'), ('pulso', 'ponta'), ('quadril', 'joelho'), ('joelho', 'torno'), ('torno', 'dedos'))]
def filme(arq, sai, fotos=None, FPS=60):
    m = Vestida(arq); W, H = 1920, 1080; z = .5; dur = (m.n - 1) / 30; n = int(dur * FPS); fim = m.chao[-1]; ox, oy = 400 - fim[0] * z, 1010 - fim[1] * z; yy, xx = np.mgrid[:H, :W].astype(f32); F0 = np.zeros((H, W, 3), f32); F0[:] = np.array([74, 58, 42]); hz = 470; ch = sm(hz - 12, hz + 12, yy)[..., None]; F0 = F0 * (1 - ch) + (np.array([58, 70, 92]) * (.55 + .5 * ((yy - hz) / (H - hz)).clip(0, 1))[..., None]) * ch
    F0 = F0.astype(np.uint8).copy()
    for i in range(-14, 15): a = np.array([[i * 260., 0, -3200.], [i * 260., 0, 1500.]]); b = np.array([[-3600., 0, i * 260.], [3600., 0, i * 260.]]); [cv2.line(F0, *[tuple(int(v * 16) for v in (p * z + [ox, oy])) for p in camera(l + [m.R[-1, 0] * m.k, 0, m.R[-1, 2] * m.k])[0]], (74, 88, 112), 1, cv2.LINE_AA, 4) for l in (a, b)]
    F0[:hz] = [74, 58, 42]; B = skia.Image.fromarray(np.ascontiguousarray(np.dstack([F0, np.full((H, W), 255, np.uint8)])), skia.kBGRA_8888_ColorType); sup = skia.Surface(W, H); saem = []; ff = None if fotos else subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgra', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-crf', '17', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', sai], stdin=subprocess.PIPE)
    for t in (fotos or [i / FPS for i in range(n)]):
        F, Q, e = m.veste(t); cv = sup.getCanvas(); cv.drawImage(B, 0, 0); c0 = m.quando(m.chao, t)
        for lado in (0, 1):
            cv.save()
            if lado: cv.clipRect(skia.Rect.MakeLTRB(1370, 0, W, H)); cv.drawRect(skia.Rect.MakeLTRB(1370, 0, W, H), skia.Paint(Color=skia.Color(18, 22, 34))); cv.translate(1645, 960); cv.scale(.6 / e, .6 / e); cv.translate(-float(c0[0]), -float(c0[1]))
            else: cv.translate(ox, oy); cv.scale(z, z)
            for l in 'DE': p = m.quando(m.pes[l], t); h = max(m.quando(m.alto_pe[l], t), 0); cv.drawOval(skia.Rect.MakeXYWH(float(p[0] - 125 * e), float(p[1] - 8 * e), 175 * e, 38 * e), skia.Paint(Color=skia.Color(8, 8, 16, int(125 / (1 + h / 22))), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 9)))
            if lado: cv.saveLayerAlpha(None, 80)
            for k in ORD: s_ = 'fecha' if k == 'cabeca' and any(0 <= t - b < .12 for b in (1.3, 4.6)) else k; m.P[s_].desenha(cv, F[s_](m.P[s_].p))
            if lado:
                cv.restore()
                for a, b in LIG: cv.drawLine(*map(float, (*Q[a], *Q[b])), skia.Paint(AntiAlias=True, Color=skia.Color(120, 225, 255), StrokeWidth=7, StrokeCap=skia.Paint.kRound_Cap)); [cv.drawCircle(float(q[0]), float(q[1]), 10, skia.Paint(AntiAlias=True, Color=skia.Color(255, 190, 90))) for q in (Q[a], Q[b])]
            cv.restore()
        im = np.asarray(sup.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType)); (ff.stdin.write(im.tobytes()) if ff else saem.append(cv2.resize(im[..., :3], (960, 540), interpolation=cv2.INTER_AREA)))
    if ff: ff.stdin.close(); ff.wait()
    else: saem += [np.zeros_like(saem[0])] * (len(saem) % 2); cv2.imwrite(sai, np.vstack([np.hstack(saem[j:j + 2]) for j in range(0, len(saem), 2)]))
if __name__ == '__main__': filme(sys.argv[1], sys.argv[2], [float(v) for v in sys.argv[3].split(',')] if len(sys.argv) > 3 else None)
