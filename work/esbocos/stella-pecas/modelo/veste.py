"""VESTE A GRAVACAO NA STELLA: o esqueleto gravado (77 juntas, em 3D) manda; as pecas pintadas acompanham. As medidas sao as DELA; da gravacao vem so a direcao de cada osso e o caminho no chao.
   python3 veste.py gravacao.npz[+outra.npz] saida.mp4 [tempos soltos -> .png]"""
import sys, math, subprocess, numpy as np, cv2, skia
from ossos_modelo import Modelo, Peca, J, METRO, sm, giro, f32, A
import maos as MA, braco as BR, corpo as CO
from rosto import Rosto
N = dict(Hips=0, Chest=3, Neck1=4, Head=6, HeadEnd=7); L = dict(D=dict(omb=12, cot=13, pul=14, mao=24, qua=67, joe=68, tor=69, ded=70), E=dict(omb=40, cot=41, pul=42, mao=52, qua=72, joe=73, tor=74, ded=75))   # o lado D da tela e a esquerda dela
VIRA, ALTO, LONGE = math.radians(34), math.radians(13), 5200.   # para onde o desenho olha, o quanto a camera olha de cima e a distancia dela
d_ = lambda a, b: np.linalg.norm(J[a] - J[b])
def camera(p):   # do quarto (x, y, z em pontos dela) para a tela; devolve tambem o tamanho naquela distancia
    x = p[..., 0] * math.cos(VIRA) - p[..., 2] * math.sin(VIRA); z = p[..., 0] * math.sin(VIRA) + p[..., 2] * math.cos(VIRA); y = p[..., 1] * math.cos(ALTO) - z * math.sin(ALTO); pr = z * math.cos(ALTO) + p[..., 1] * math.sin(ALTO); s = LONGE / (LONGE - pr); return np.stack([x * s, -y * s], -1), s
roda_y = lambda v, h: np.stack([v[..., 0] * np.cos(h) + v[..., 2] * np.sin(h), v[..., 1], -v[..., 0] * np.sin(h) + v[..., 2] * np.cos(h)], -1)
def leva_a(a, b):   # o giro que leva a direcao a para a direcao b
    a, b = a / np.linalg.norm(a), b / np.linalg.norm(b); v = np.cross(a, b); c = a @ b; K = np.array([[0, -v[2], v[1]], [v[2], 0, -v[0]], [-v[1], v[0], 0]]); return np.eye(3) + K + K @ K / (1 + c)
liso = lambda x, n: np.apply_along_axis(lambda c: np.convolve(np.pad(c, n, mode='edge'), np.hanning(2 * n + 3)[1:-1] / np.hanning(2 * n + 3).sum(), 'valid'), 0, x)
def emenda(arqs, liga=10):   # uma gravacao depois da outra: a seguinte comeca onde a anterior parou, e as duas se misturam um instante
    P = H = G = None
    for a in arqs.split('+'):
        g = np.load(a); p, h, r = g['posed_joints'].astype(float), g['global_root_heading'].astype(float), g['global_rot_mats'][:, 14].astype(float)
        if P is None: P, H, G = p, h, r; continue
        p = p + (P[-1, 0] - p[0, 0]) * [1, 0, 1]; w = sm(0, 1, (np.arange(liga) + 1) / (liga + 1)); P = np.concatenate([P[:-liga], P[-liga:] * (1 - w)[:, None, None] + p[:liga] * w[:, None, None], p[liga:]]); H = np.concatenate([H[:-liga], H[-liga:] * (1 - w)[:, None] + h[:liga] * w[:, None], h[liga:]]); G = np.concatenate([G[:-liga], r])
    return P, H, G
class Vestida(Modelo):
    def __init__(s, arq):
        super().__init__(); s.P.update({k: Peca(v, 14) for f in ('maos.npz', 'braco.npz') for k, v in np.load(A / f).items()}); s.dono = MA.dono(s.P['gira6'].p); s.rosto = Rosto(np.load(A / 'frente34.npz')['cabeca']); s.caras = {}; P, H, Gm = emenda(arq); s.n = len(P); s.R = P[:, 0].copy(); u = lambda v: v / np.linalg.norm(v, axis=-1, keepdims=True); v = lambda a, b: u(P[:, b] - P[:, a]); rumo = np.unwrap(np.arctan2(H[:, 1], H[:, 0])); par = slice(0, 10)
        perna = np.linalg.norm(P[0, 67] - P[0, 68]) + np.linalg.norm(P[0, 68] - P[0, 69]); s.k = (d_('quadrilD', 'joelhoD') + d_('joelhoD', 'tornoD')) / perna; s.fps = 30 / math.sqrt(s.k / METRO); c = math.cos(VIRA); meia_q, meia_o = 60 / c, 101 / c; q = {}; u3 = lambda t: np.array([t[0] * c, -t[1], -t[0] * math.sin(VIRA)])   # um osso do desenho, no quarto
        def dela(x, alvo, quanto=1.):   # o jeito DELA de ficar parada: a gravacao diz o quanto o osso sai do descanso; o descanso e o do desenho
            l = roda_y(x, -rumo); m = l[par].mean(0); G = leva_a(m, u(u3(alvo)) * quanto + m / np.linalg.norm(m) * (1 - quanto)); longe = np.degrees(np.arccos((u(l) @ u(m)).clip(-1, 1))); f = (1 - sm(18, 55, longe))[:, None]; return roda_y(u((l @ G.T) * f + l * (1 - f)), rumo)
        # as pernas: o pe fica onde a gravacao pisou; o quadril sobe ate a perna dela esticar; o joelho se acha sozinho
        pe = {l: P[:, L[l]['tor']] * s.k for l in 'DE'}; eixo_q = P[:, 67] - P[:, 72]; bac = s.R * s.k; quad = {l: bac + sg * u(eixo_q) * meia_q + [0, -8, 0] for l, sg in (('D', 1), ('E', -1))}; igual = lambda a, b: (d_(a + 'D', b + 'D') + d_(a + 'E', b + 'E')) / 2; com = {l: igual('quadril', 'joelho') + igual('joelho', 'torno') for l in 'DE'}   # as duas pernas tem a mesma medida; a da frente so parece maior no desenho
        cabe = []
        for l in 'DE': d = quad[l] - pe[l]; h = np.hypot(d[:, 0], d[:, 2]); cabe.append(np.sqrt(np.maximum((com[l] * .9985) ** 2 - h ** 2, 1)) - d[:, 1])
        teto = np.minimum(np.minimum(*cabe), 90); jan = lambda x, n, f: np.array([f(x[max(i - n, 0):i + n + 1]) for i in range(s.n)])
        # o quadril balanca o que a gravacao balanca, contado do ponto mais alto de cada passo; so desce mais onde a perna nao alcanca
        y = bac[:, 1]; topo = liso((jan(y + liso(jan(teto, 3, np.min)[:, None], 4)[:, 0], 9, np.max) - jan(y, 9, np.max))[:, None], 6)[:, 0]
        sobe = liso(jan(np.minimum(topo, teto), 3, np.min)[:, None], 3)[:, 0]; bac = bac + np.stack([0 * sobe, sobe, 0 * sobe], 1); q['bacia'] = bac
        for l, sg in (('D', 1), ('E', -1)):
            i = L[l]; A_, B_ = igual('quadril', 'joelho'), igual('joelho', 'torno'); a = bac + sg * u(eixo_q) * meia_q + [0, -8, 0]; b = pe[l]; r = b - a; D = np.linalg.norm(r, axis=1).clip(1, (A_ + B_) * .9995); e = u(r); k_ = P[:, i['joe']] - P[:, i['qua']]; pol = k_ - (k_ * e).sum(1, keepdims=True) * e; pol = liso(pol, 3); pol = u(pol - (pol * e).sum(1, keepdims=True) * e); co = ((A_ ** 2 + D ** 2 - B_ ** 2) / (2 * A_ * D)).clip(-1, 1)
            q['quadril' + l] = a; q['joelho' + l] = a + e * (A_ * co)[:, None] + pol * (A_ * np.sqrt(1 - co ** 2))[:, None]; q['torno' + l] = b; f = 1.12; q['bola' + l] = b + v(i['tor'], i['ded']) * d_('torno' + l, 'bola' + l) * f; q['dedos' + l] = q['bola' + l] + v(i['ded'], i['ded'] + 1) * d_('bola' + l, 'dedos' + l) * f
        # a coluna: quatro pedacos, cada um com a sua dobra; a clavicula leva o ombro
        for a, b, x, y in (('bacia', 'lombar', 0, 1), ('lombar', 'cintura', 1, 2), ('cintura', 'peito', 2, 3), ('peito', 'pescoco', 3, 4)): q[b] = q[a] + dela(v(x, y), J[b] - J[a], .8) * d_(a, b)
        q['cabeca'] = q['pescoco'] + dela(v(4, 6), J['cabeca'] - J['pescoco'], .7) * 75; q['topo'] = q['cabeca'] + v(6, 7) * 260; eixo_o = P[:, 12] - P[:, 40]
        for l, sg in (('D', 1), ('E', -1)):
            i = L[l]; w = roda_y(P[:, i['omb']] - P[:, 4], -rumo); w0 = w[par].mean(0); kk = meia_o / abs(w0[0]); al = np.array([sg * meia_o, -(J['ombro' + l][1] - J['pescoco'][1]) - 6., -8.]); q['ombro' + l] = q['pescoco'] + roda_y(al + (w - w0) * kk, rumo)
            cima, baixo = dela(v(i['omb'], i['cot']), J['cotovelo' + l] - J['ombro' + l], .85), dela(v(i['cot'], i['pul']), J['pulso' + l] - J['cotovelo' + l], .7); baixo = np.array([BR.limite(a, b) for a, b in zip(cima, baixo)]); mc, mb = (BR.CIMA, BR.BAIXO) if l == 'D' else (d_('ombroE', 'cotoveloE'), d_('cotoveloE', 'pulsoE')); q['cotovelo' + l] = q['ombro' + l] + cima * mc; q['pulso' + l] = q['cotovelo' + l] + baixo * mb
            mao = v(i['pul'], i['mao']) if l == 'D' else dela(v(i['pul'], i['mao']), J['pontaE'] - J['pulsoE'], .8); mao = u(mao + baixo * .5); q['ponta' + l] = q['pulso' + l] + mao * d_('pulso' + l, 'ponta' + l)
        pa = np.cross(P[:, 34] - P[:, 14], P[:, 19] - P[:, 14]); eixo = v(14, 24); olho = np.array([math.sin(VIRA), 0, c]); pa = u(pa - (pa * eixo).sum(1, keepdims=True) * eixo); ov = olho - (eixo @ olho)[:, None] * eixo; s.palma = np.degrees(np.arccos((pa * u(ov)).sum(1).clip(-1, 1)))   # 0 = a palma olha para o dono, 180 = o dorso
        s.palma = liso(s.palma[:, None], 2)[:, 0]; s.ergue = sm(-60, 40, (P[:, 14] - P[:, 13])[:, 1] * 400); s.antes = None
        s.rumo = rumo; s.bateu = CO.bate(q, rumo, liso); s.toque = s.bateu[2]   # o corpo dela e uma hitbox: nada atravessa
        s.q3 = q; meio = bac.copy(); meio[:, 1] = 0; s.chao, s.tam = camera(meio); s.q = {k: camera(x)[0] for k, x in q.items()}; s.pes = {l: camera(((q['torno' + l] + q['bola' + l]) / 2) * [1, 0, 1])[0] for l in 'DE'}; s.alto_pe = {l: np.minimum(q['torno' + l][:, 1] - pe[l][:, 1].min(), q['bola' + l][:, 1] - q['bola' + l][:, 1].min()) for l in 'DE'}
        an = lambda a, b: np.degrees(np.arctan2((s.q[b] - s.q[a])[:, 0], -(s.q[b] - s.q[a])[:, 1])); z = lambda x: x - np.median(np.r_[x[:8], x[-8:]]); s.dobras = [z(an(a, b)) for a, b in (('bacia', 'lombar'), ('lombar', 'cintura'), ('cintura', 'peito'), ('peito', 'pescoco'))]; s.tronco = s.dobras[3]; s.cab = z(an('cabeca', 'topo')); y_ = lambda e: np.degrees(np.unwrap(np.arctan2(-e[:, 2], e[:, 0])) - rumo); s.gira = z(y_(eixo_o)); s.gira_q = z(y_(eixo_q))
        # cabelo e saia: mola empurrada pelo que o corpo faz
        s.mola = {}; vx = np.gradient(s.q['pescoco'][:, 0]); vb = np.gradient(s.q['bacia'][:, 0]); vy = np.gradient(s.q['cabeca'][:, 1])
        for k, (fr, am, for_) in dict(cabelo=(1.1, .3, -4.2 * vx - 2.2 * s.cab), mecha=(1.6, .28, -2.6 * vx - 1.8 * s.cab), saia=(2., .33, -2.2 * vb), sobe=(1.5, .3, -1.6 * vy)).items():
            x = y = 0.; o = []; w = 2 * math.pi * fr
            for f in for_:
                for _ in range(4): y += (w * w * (f - x) - 2 * am * w * y) / (4 * s.fps); x += y / (4 * s.fps)
                o.append(x)
            s.mola[k] = np.array(o)
    def quando(s, x, t): i = min(max(t * s.fps, 0), s.n - 1.001); a = int(i); return x[a] * (1 - (i - a)) + x[a + 1] * (i - a)
    def cara(s, t):   # o olho desce e sobe pelos desenhos pintados; a boca diz o som da hora
        olho = 'aberto'
        for b in (1.3, 3.4, 4.7, 9.3):
            if 0 <= t - b < .2: olho = 'meio' if t - b < .05 or t - b > .13 else 'fecha'
        u = t - s.oi; f0, f1 = 1.62, 2.75; boca = 'o' if 1.02 < u < 1.2 else 'e' if 1.2 <= u < 1.42 else 'a' if 1.42 <= u < 1.5 else 'feliz' if 1.5 <= u < f1 + .15 else 'aberto'
        if f0 <= u < f1: olho = 'meio' if u < f0 + .05 or u > f1 - .06 else 'feliz'
        if (olho, boca) not in s.caras: s.caras[olho, boca] = Peca(s.rosto(olho, boca))
        return s.caras[olho, boca]
    def veste(s, t):
        q = {k: s.quando(x, t).copy() for k, x in s.q3.items()}; er = s.quando(s.ergue, t); s.gesto = er > .02; pa = sm(4.6, 5.2, t); res = pa * (1 - math.cos(2 * math.pi * (t - 4.6) / 3.2)) / 2
        for k in q:
            if k[:4] in ('peit', 'pesc', 'cabe', 'topo', 'ombr', 'coto', 'puls', 'pont'): q[k][1] += 2.6 * res
        Q = {k: camera(x)[0] for k, x in q.items()}; e = s.quando(s.tam, t); w = lambda k: s.quando(s.mola[k], t); G = lambda x: s.quando(x, t)
        def osso(p, a, b, lim=(.62, 1.12)):   # leva a peca do osso parado para o osso gravado: gira, e encurta quando ele aponta para nos
            r0, r1 = J[b] - J[a], Q[b] - Q[a]; c = float(np.clip(np.hypot(*r1) / np.hypot(*r0) / e, *lim)); u0 = r0 / np.hypot(*r0); u1 = r1 / max(np.hypot(*r1), 1e-6); d = p - J[a]; al, tr = d @ u0, d @ [-u0[1], u0[0]]; return Q[a] + e * (np.outer(al * c, u1) + np.outer(tr, [-u1[1], u1[0]]))
        eixo = lambda p, a, b, m: sm(-m, m, (p - J[b]) @ ((J[b] - J[a]) / d_(a, b)))[:, None]
        def cadeia(p, nos, mole, lim):   # a peca segue uma fila de juntas; em cada uma ela se dobra num pedaco macio
            r = osso(p, nos[0], nos[1], lim[0])
            for i in range(1, len(nos) - 1): w_ = eixo(p, nos[i - 1], nos[i], mole[i - 1]); r = r * (1 - w_) + osso(p, nos[i], nos[i + 1], lim[i]) * w_
            return r
        db = [G(x) for x in s.dobras]; tr_ = db[3]; gi, gq = G(s.gira), G(s.gira_q); base = Q['bacia']; alt = [(J[a][1] + 5, J[b][1], a) for a, b in (('bacia', 'lombar'), ('lombar', 'cintura'), ('cintura', 'peito'), ('peito', 'pescoco'))]
        def coluna(p):   # cada pedaco da coluna acrescenta a sua dobra a do pedaco de baixo; os ombros giram para um lado e a bacia para o outro
            q = p.astype(float).copy(); y = p[..., 1]
            for i in (3, 2, 1, 0): a, b, no = alt[i]; q = giro(q, J[no], (db[i] - (db[i - 1] if i else 0.)) * sm(a, b, y))
            h = sm(800, 430, y); return base + e * (q + np.stack([(gi * .6 * h + gq * .5 * (1 - h)) * np.cos((p[..., 0] - 785) / 120), 0 * y], -1) - J['bacia'])
        puxa = {l: Q['ombro' + l] - coluna(J['ombro' + l][None])[0] for l in 'DE'}
        def corpo(p):   # a clavicula: o pano do ombro vai com o ombro
            r = coluna(p)
            for l in 'DE': r = r + np.exp(-((p - J['ombro' + l]) ** 2).sum(-1) / 78 ** 2)[..., None] * puxa[l] * .9
            return r
        c_ = G(s.cab)
        def cab(p, f=0., so=0.): q = p.copy(); q[..., 0] += so; q[..., 0] += gi * .25 * np.exp(-((p[..., 1] - 230) / 150) ** 2) * f; q = giro(q, J['cabeca'], (c_ - tr_) * .75); q = giro(q, J['pescoco'], (c_ - tr_) * .25); g = J['pescoco']; b = corpo(np.stack([g, g + [0, -40]])); an = math.atan2(*(b[1] - b[0])); c, s_ = math.cos(an - math.pi), math.sin(an - math.pi); d = q - g; return b[0] + e * np.stack([d[..., 0] * c + d[..., 1] * s_, -d[..., 0] * s_ + d[..., 1] * c], -1)
        fio = lambda p, a, b: sm(a, b, p[..., 1]) ** 1.3; F = {}
        F['costas'] = lambda p: cab(p, .2, fio(p, 250, 620) * (w('cabelo') + 2.5 * np.sin(t * 1.9 + p[..., 0] / 60 + p[..., 1] / 110))) + [0, 1] * (fio(p, 300, 620) * w('sobe'))[..., None] * e; F['cabeca'] = lambda p: cab(p, 1., fio(p, 330, 500) * (w('mecha') * .7 + 1.2 * np.sin(t * 2 + p[..., 0] / 70)))
        F['tronco'] = F['gola'] = corpo; F['pescoco'] = lambda p: (lambda h: corpo(p) * (1 - h) + cab(p) * h)(sm(425, 345, p[..., 1])[..., None])
        for l in 'DE': F['braco' + l] = (lambda l: lambda p: cadeia(p, ['ombro' + l, 'cotovelo' + l, 'pulso' + l, 'ponta' + l], (40, 12), ((.62, 1.12), (.62, 1.12), (.8, 1.08))))(l); F['perna' + l] = (lambda l: lambda p: cadeia(p, ['quadril' + l, 'joelho' + l, 'torno' + l, 'bola' + l, 'dedos' + l], (42, 20, 9), ((.62, 1.06), (.62, 1.06), (.72, 1.12), (.7, 1.12))))(l)
        def saia(p):   # presa na bacia; a barra vai com as coxas
            y = p[..., 1]; h = sm(700, 935, y); u = sm(650, 920, p[..., 0]); m = {l: F['perna' + l](np.array([[J['quadril' + l][0], 925.]]))[0] - (base + e * (np.array([J['quadril' + l][0], 925.]) - J['bacia'])) for l in 'DE'}; b = base + e * (giro(p, J['bacia'], db[0] * .6 * sm(J['bacia'][1], 660, y)) - J['bacia']); return b + (h * (1 - u))[..., None] * m['E'] * [.7, .55] + (h * u)[..., None] * m['D'] * [.7, .55] + np.stack([h * (w('saia') + 1.2 * np.sin(t * 2.2 + p[..., 0] / 50)), 0 * h], -1)
        F['saia'] = saia
        c0, p0, h0 = (Q[k].copy() for k in ('cotoveloD', 'pulsoD', 'pontaD')); prende = lambda a, b, m: (lambda r, c: r / max(c, 1e-6) * np.clip(c, .6 * m, 1.08 * m))(b - a, np.hypot(*(b - a))); Q['cotoveloD'] = Q['ombroD'] + prende(Q['ombroD'], c0, BR.CIMA * e); Q['pulsoD'] = Q['cotoveloD'] + prende(c0, p0, BR.BAIXO * e); Q['pontaD'] = Q['pulsoD'] + h0 - p0   # o ligamento: manga e mao usam o MESMO pulso, a mao nunca solta
        g_ = BR.dobra(Q['cotoveloD'] - Q['ombroD'], Q['pulsoD'] - Q['cotoveloD']); s.antes = BR.qual(g_, s.antes); s.manga = f'manga{s.antes}'; F[s.manga], F['ante'] = ((lambda an_: lambda p: BR.manga(p, s.antes, Q['ombroD'], Q['cotoveloD'], Q['pulsoD'], e, an_))(k) for k in (False, True))
        an = Q['pulsoD'] - Q['cotoveloD']; m_ = Q['pontaD'] - Q['pulsoD']; dm = BR.dobra(an, m_); lim = float(np.clip(dm, -38, 38)); ru = math.atan2(an[0], -an[1]) + math.radians(lim); pt = Q['pulsoD'] + np.hypot(*m_) * np.array([math.sin(ru), -math.cos(ru)]); Q['pontaD'] = pt   # o ligamento do pulso
        dentro = Q['pulsoD'] - 7 * e * np.array([math.sin(ru), -math.cos(ru)]); F['maoD'] = lambda p: osso(p, 'pulsoD', 'pontaD', (.9, 1.05)) + dentro - Q['pulsoD'];   # a mao nasce de DENTRO do punho
        s.mao = 'maoD'
        # a mao TROCA de desenho e nunca para de perfil (vira lamina, os dedos somem): dorso solto -> tres quartos, de passagem -> palma solta, dedos curvos -> palma aberta
        cruza = abs(((math.degrees(ru) + 180) % 360) - 180) if math.sin(ru) < 0 else 0.; pg = max(G(s.palma), 150 * sm(8, 20, cruza));   # o ligamento do antebraco: cruzado na frente do corpo, a palma olha para o corpo, nunca para fora
        s.mao = 'maoD' if pg > 95 else 'gira5' if pg > 45 else 'gira6' if er > .93 and pg < 30 else 'solta'
        if s.mao != 'maoD':
            ang = lambda x: (lambda d: math.degrees(math.atan2(d[0], -d[1])))(s.quando(s.q['pulsoD'], x) - s.quando(s.q['cotoveloD'], x)); ag = ang(t); ab = sm(.93, 1., er)
            de = {k: (cu + (1 - ab) * .3, le * (1 - 1.6 * ab) + float(np.clip(.45 * (ang(t - at) - ag), -9, 9)) * ab) for k, cu, le, at in (('polegar', .05, 6, .05), ('indicador', .04, 3, .07), ('medio', .02, 0, .09), ('anelar', .12, -2, .11), ('minimo', .2, -5, .13))}   # o pulso puxa, os dedos chegam depois, um atras do outro
            F[s.mao] = (lambda p: MA.palma(p, dentro, ru, e, de, s.dono)) if s.mao == 'gira6' else (lambda p: MA.poe(p, 5 if s.mao == 'gira5' else 'solta', dentro, ru, e))
        return F, Q, e
ORD = ('costas', 'bracoE', 'pernaE', 'pernaD', 'saia', 'gola', 'pescoco', 'tronco', 'mao', 'manga', 'cabeca')
LIG = [('bacia', 'lombar'), ('lombar', 'cintura'), ('cintura', 'peito'), ('peito', 'pescoco'), ('pescoco', 'cabeca'), ('pescoco', 'ombroD'), ('pescoco', 'ombroE'), ('bacia', 'quadrilD'), ('bacia', 'quadrilE')] + [(a + l, b + l) for l in 'DE' for a, b in (('ombro', 'cotovelo'), ('cotovelo', 'pulso'), ('pulso', 'ponta'), ('quadril', 'joelho'), ('joelho', 'torno'), ('torno', 'bola'), ('bola', 'dedos'))]
def filme(arq, sai, fotos=None, FPS=60, oi=5.6, dur=None):
    m = Vestida(arq); m.oi = oi; W, H = 1920, 1080; z = .5; dur = dur or (m.n - 1) / m.fps; n = int(dur * FPS); fim = m.chao[-1]; ox, oy = 400 - fim[0] * z, 1010 - fim[1] * z; yy, xx = np.mgrid[:H, :W].astype(f32); F0 = np.zeros((H, W, 3), f32); F0[:] = np.array([74, 58, 42]); hz = 470; ch = sm(hz - 12, hz + 12, yy)[..., None]; F0 = F0 * (1 - ch) + (np.array([58, 70, 92]) * (.55 + .5 * ((yy - hz) / (H - hz)).clip(0, 1))[..., None]) * ch
    F0 = F0.astype(np.uint8).copy()
    for i in range(-14, 15): a = np.array([[i * 260., 0, -3200.], [i * 260., 0, 1500.]]); b = np.array([[-3600., 0, i * 260.], [3600., 0, i * 260.]]); [cv2.line(F0, *[tuple(int(v * 16) for v in (p * z + [ox, oy])) for p in camera(l + [m.R[-1, 0] * m.k, 0, m.R[-1, 2] * m.k])[0]], (74, 88, 112), 1, cv2.LINE_AA, 4) for l in (a, b)]
    F0[:hz] = [74, 58, 42]; B = skia.Image.fromarray(np.ascontiguousarray(np.dstack([F0, np.full((H, W), 255, np.uint8)])), skia.kBGRA_8888_ColorType); sup = skia.Surface(W, H); saem = []; ff = None if fotos else subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgra', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-crf', '17', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', sai], stdin=subprocess.PIPE)
    for t in (fotos or [i / FPS for i in range(n)]):
        F, Q, e = m.veste(t); cv = sup.getCanvas(); c0 = m.quando(m.chao, t); pe = sm(oi - 1., oi + .5, t) * (1 - sm(oi + 3.5, oi + 4.4, t)); zo = 1 + .85 * pe; fx, fy = ox + Q['cabeca'][0] * z + 60, oy + Q['cabeca'][1] * z + 90; cv.save(); cv.translate(fx + (640 - fx) * pe, fy + (470 - fy) * pe); cv.scale(zo, zo); cv.translate(-fx, -fy); cv.drawImage(B, 0, 0, skia.SamplingOptions(skia.FilterMode.kLinear))
        for lado in (0, 1):
            if lado: cv.restore()
            cv.save()
            if lado: cv.clipRect(skia.Rect.MakeLTRB(1370, 0, W, H)); cv.drawRect(skia.Rect.MakeLTRB(1370, 0, W, H), skia.Paint(Color=skia.Color(18, 22, 34))); cv.translate(1645, 960); cv.scale(.6 / e, .6 / e); cv.translate(-float(c0[0]), -float(c0[1]))
            else: cv.translate(ox, oy); cv.scale(z, z)
            for l in 'DE': p = m.quando(m.pes[l], t); h = max(m.quando(m.alto_pe[l], t), 0); cv.drawOval(skia.Rect.MakeXYWH(float(p[0] - 125 * e), float(p[1] - 8 * e), 175 * e, 38 * e), skia.Paint(Color=skia.Color(8, 8, 16, int(125 / (1 + h / 22))), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 9)))
            if lado: cv.saveLayerAlpha(None, 80)
            for k in (ORD if not m.gesto else [x for x in ORD if x not in ('mao', 'manga')] + ['manga', 'mao', 'ante']): s_ = m.mao if k == 'mao' else m.manga if k == 'manga' else k; pc = m.cara(t) if k == 'cabeca' else m.P[m.manga.replace('manga', 'ante') if k == 'ante' else s_]; pc.desenha(cv, F[s_](pc.p))
            if lado:
                cv.restore(); f_ = min(int(round(t * m.fps)), m.n - 1)
                for k, p in CO.aros(m.q3, f_, m.rumo[f_]): c_ = skia.Color(255, 210, 90, 235) if k[:5] == 'braco' and m.toque[k[5]][f_] else skia.Color(140, 255, 170, 150); pa_ = skia.Path(); pa_.addPoly([skia.Point(*map(float, x)) for x in camera(p)[0]], True); cv.drawPath(pa_, skia.Paint(AntiAlias=True, Color=c_, StrokeWidth=3, Style=skia.Paint.kStroke_Style))
                for a, b in LIG: cv.drawLine(*map(float, (*Q[a], *Q[b])), skia.Paint(AntiAlias=True, Color=skia.Color(120, 225, 255), StrokeWidth=7, StrokeCap=skia.Paint.kRound_Cap)); [cv.drawCircle(float(q[0]), float(q[1]), 10, skia.Paint(AntiAlias=True, Color=skia.Color(255, 190, 90))) for q in (Q[a], Q[b])]
            cv.restore()
        im = np.asarray(sup.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType)); (ff.stdin.write(im.tobytes()) if ff else saem.append(cv2.resize(im[..., :3], (960, 540), interpolation=cv2.INTER_AREA)))
    if ff: ff.stdin.close(); ff.wait()
    else: saem += [np.zeros_like(saem[0])] * (len(saem) % 2); cv2.imwrite(sai, np.vstack([np.hstack(saem[j:j + 2]) for j in range(0, len(saem), 2)]))
if __name__ == '__main__': filme(sys.argv[1], sys.argv[2], [float(v) for v in sys.argv[3].split(',')] if len(sys.argv) > 3 else None)
