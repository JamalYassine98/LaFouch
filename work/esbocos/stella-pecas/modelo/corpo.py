"""O CORPO DELA E UMA HITBOX (dono 23/12 00:02: "considere as fisicas e as colisoes tambem, assim evita de ver a mao dela soltando ou atravessando objeto" · 00:03: "se o corpo dela for uma propia hitbox, teoricamente nao vai atravessar").
Tronco, saia, cabeca e cabelo sao volumes no quarto, presos aos ossos; braco e mao sao bolas ao longo do osso. Quem entra e empurrado para fora ANTES de ser desenhado; os ossos guardam a medida, o cotovelo se reajusta e a mao vai junto com o pulso.
(Os objetos do quarto sao os de ../corpos.py; aqui e so o corpo dela.)"""
import numpy as np
un = lambda v: v / np.maximum(np.linalg.norm(v, axis=-1, keepdims=True), 1e-9)
def volumes(q, f):   # cada um: ponta de baixo, ponta de cima, meia largura e meia fundura em cada ponta
    b, l, c, p, n, k, t = (q[x][f] for x in ('bacia', 'lombar', 'cintura', 'peito', 'pescoco', 'cabeca', 'topo')); y = np.array([0, 1., 0]); cima = un(t - k)
    return dict(saia=(b - 192 * y, b - 12 * y, (150, 128), (92, 72)), tronco=(b - 12 * y, p, (92, 66), (102, 72)), ombros=(p, n, (102, 72), (52, 44)), cabeca=(k + cima * 50, k + cima * 140, (118, 104), (118, 104)))
def fundo(p, r, vol, lado, frente):   # o quanto a bola (centro p, raio r) entrou no volume, e para onde sair
    a, b, ra, rb = vol; ax = b - a; s = np.clip((p - a) @ ax / (ax @ ax), 0, 1); d = p - (a + ax * s); w, z = np.array(ra) * (1 - s) + np.array(rb) * s; x, zz = d @ lado, d @ frente; y = d[1]; al = max(w, z) if s in (0, 1) and vol[2] == vol[3] else 1e9 if 0 < s < 1 else 20.; g = np.sqrt((x / w) ** 2 + (zz / z) ** 2 + (y / al) ** 2)
    if g < 1e-6: return 0., frente
    raio = np.linalg.norm(d) / g; n = un(lado * x / w ** 2 + frente * zz / z ** 2 + np.array([0, 1., 0]) * y / al ** 2); return r + raio - np.linalg.norm(d), n
BOLAS = [('cotovelo', 'pulso', .0, 34), ('cotovelo', 'pulso', .35, 36), ('cotovelo', 'pulso', .7, 36), ('cotovelo', 'pulso', 1., 28), ('pulso', 'ponta', .5, 26), ('pulso', 'ponta', 1., 18)]
def mede(q, f, l, rumo):   # a maior entrada de cada bola neste quadro
    lado, frente = np.array([np.cos(rumo), 0, -np.sin(rumo)]), np.array([np.sin(rumo), 0, np.cos(rumo)]); V = volumes(q, f); o = []
    for a, b, t, r in BOLAS: p = q[a + l][f] * (1 - t) + q[b + l][f] * t; o.append(max((fundo(p, r, v, lado, frente) for v in V.values()), key=lambda z: z[0]))
    return o
def bate(q, rumo, liso, par=10, voltas=14):
    n = len(q['bacia']); antes = depois = 0.; toque = {}
    for l in 'DE':
        med = {(a, b): np.linalg.norm(q[b + l][0] - q[a + l][0]) for a, b in (('ombro', 'cotovelo'), ('cotovelo', 'pulso'), ('pulso', 'ponta'))}; M = [mede(q, f, l, rumo[f]) for f in range(n)]
        folga = np.maximum(np.max([[x[0] for x in M[f]] for f in range(par)], 0), 0) + 1.; antes = max(antes, max(max(x[0] - g for x, g in zip(m, folga)) for m in M))   # o encosto que o proprio desenho dela tem parada
        for v in range(voltas):
            em = np.zeros((n, 3)); em_c = np.zeros((n, 3)); em_m = np.zeros((n, 3)); pior = 0.
            for f in range(n):
                for i, (d, nn) in enumerate(mede(q, f, l, rumo[f])):
                    d -= folga[i]
                    if d > .3:
                        pior = max(pior, d); e = nn * d
                        if i < 2 and d > np.linalg.norm(em_c[f]): em_c[f] = e
                        if 1 <= i and d > np.linalg.norm(em[f]): em[f] = e
                        if i > 3 and d > np.linalg.norm(em_m[f]): em_m[f] = e
            if pior < .5: break
            k = 1 if v < voltas - 5 else 0   # as primeiras voltas empurram com suavidade no tempo; as ultimas so garantem que nada ficou dentro
            if k: em, em_c, em_m = (np.maximum(np.abs(liso(x, 3)), 0) * np.sign(liso(x, 3)) * 1.15 for x in (em, em_c, em_m))
            o, c, p, h = (q[x + l] for x in ('ombro', 'cotovelo', 'pulso', 'ponta')); mao = un(h - p + em_m * .5); A, B = med['ombro', 'cotovelo'], med['cotovelo', 'pulso']; p2 = p + em; r = p2 - o; D = np.linalg.norm(r, axis=1).clip(abs(A - B) + 5, A + B - 1); u = un(r); pol = (c + em_c * 1.5) - o; pol = un(pol - (pol * u).sum(1, keepdims=True) * u); co = ((A * A + D * D - B * B) / (2 * A * D)).clip(-1, 1)
            mexe = (np.linalg.norm(em, axis=1) + np.linalg.norm(em_c, axis=1) + np.linalg.norm(em_m, axis=1) > 1e-6)[:, None]; c2 = o + u * (A * co)[:, None] + pol * (A * np.sqrt(1 - co ** 2))[:, None]; c2 = np.where(mexe, c2, c); p2 = np.where(mexe, o + u * D[:, None], p); q['cotovelo' + l], q['pulso' + l], q['ponta' + l] = c2, p2, np.where(mexe, p2 + mao * med['pulso', 'ponta'], h)
        M = np.array([[x[0] - g for x, g in zip(mede(q, f, l, rumo[f]), folga)] for f in range(n)]); depois = max(depois, M.max()); toque[l] = M.max(1) > -6
    return antes, depois, toque
def aros(q, f, rumo):   # o desenho das hitboxes, para o painel
    lado, frente = np.array([np.cos(rumo), 0, -np.sin(rumo)]), np.array([np.sin(rumo), 0, np.cos(rumo)]); g = np.linspace(0, 2 * np.pi, 25); o = []
    for k, (a, b, ra, rb) in volumes(q, f).items():
        if k == 'cabeca':
            m, w = (a + b) / 2, ra[0]
            for h in np.radians([-60, -30, 0, 30, 60]): o.append((k, m + np.array([0, 1., 0]) * np.sin(h) * (w + 40) + (np.outer(np.cos(g), lado) * ra[0] + np.outer(np.sin(g), frente) * ra[1]) * np.cos(h)))
        else:
            for s in np.linspace(0, 1, 4): w, z = np.array(ra) * (1 - s) + np.array(rb) * s; o.append((k, a * (1 - s) + b * s + np.outer(np.cos(g), lado) * w + np.outer(np.sin(g), frente) * z))
    for l in 'DE':
        for a, b, t, r in BOLAS: e = un(q[b + l][f] - q[a + l][f]); x = un(np.cross(e, [.3, .2, 1.])); y = np.cross(e, x); o.append(('braco' + l, q[a + l][f] * (1 - t) + q[b + l][f] * t + r * (np.outer(np.cos(g), x) + np.outer(np.sin(g), y))))
    return o
