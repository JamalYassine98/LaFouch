"""ELA SE LEVANTA DA CADEIRA, SO ISSO (dono 23/12 11:32). O corpo e o de ela.py, no quarto de verdade (isola/sala.py), em metros dela; quem leva maos e pes ate o lugar, dentro dos ligamentos e sem bater, e o Mink.
Fica de frente para a mesa o tempo todo: empurra a mesa, a cadeira recua com ela em cima; os pes vem para debaixo do corpo; inclina; o peso passa para os pes; sobe; as pernas acabam de empurrar a cadeira; as maos largam a mesa; equilibra.
   python3 levantar.py -> levantar.npz (o corpo quadro a quadro) e a conferencia"""
import sys, pathlib, numpy as np, mujoco, mink
A = pathlib.Path(__file__).resolve().parent; sys.path[:0] = [str(A), str(A.parent / 'isola')]
import ela, sala as S; from fisica import menor_esforco as macio
U = .518 / 1.45; FPS = 30; TAMPO, ASSENTO, ENCOSTO = (.205 / U, .24 / U), .135 / U, .305 / U
def moveis(q):   # a mesa e a cadeira do quarto, como estao agora
    f = lambda *v: ' '.join('%.4f' % x for x in v); m = np.array(q.mesa()) / U; c = np.array(q.cadeira()) / U; (x0, z0), (x1, z1) = m.min(0), m.max(0); (a0, b0), (a1, b1) = c.min(0), c.max(0); g = 'contype="1" conaffinity="3"'; cx, cz = (a0 + a1) / 2, (b0 + b1) / 2; lx, lz = (a1 - a0) / 2, (b1 - b0) / 2
    mesa = f'<geom name="tampo" type="box" {g} pos="{f((x0 + x1) / 2, sum(TAMPO) / 2, (z0 + z1) / 2)}" size="{f((x1 - x0) / 2, (TAMPO[1] - TAMPO[0]) / 2, (z1 - z0) / 2)}" rgba=".5 .35 .25 1"/>' + ''.join(f'<geom name="pe-mesa{i}" type="capsule" {g} size=".015" fromto="{f(x, .015, z)} {f(x, TAMPO[0], z)}" rgba=".2 .2 .2 1"/>' for i, (x, z) in enumerate(((x0 + .02, z0 + .02), (x1 - .02, z0 + .02), (x1 - .02, z1 - .02), (x0 + .02, z1 - .02))))
    cad = f'<body name="cadeira" pos="{f(cx, 0, cz)}"><joint name="cadeira" type="slide" axis="0 0 1" damping="60"/><geom name="assento" type="box" {g} pos="0 {f(ASSENTO - .014)} 0" size="{f(lx, .014, lz)}" mass="4" rgba=".15 .15 .15 1"/><geom name="encosto" type="box" {g} pos="0 {f((ASSENTO + ENCOSTO) / 2 + .04)} {f(lz + .012)}" size="{f(lx, (ENCOSTO - ASSENTO) / 2 - .04, .012)}" mass="1.5" rgba=".15 .15 .15 1"/>' + ''.join(f'<geom name="pe-cadeira{i}" type="capsule" {g} size=".01" fromto="{f(sx * (lx - .012), .012, sz * (lz - .012))} {f(sx * (lx - .012), ASSENTO - .03, sz * (lz - .012))}" mass=".2" rgba=".15 .15 .15 1"/>' for i, (sx, sz) in enumerate(((-1, -1), (1, -1), (1, 1), (-1, 1)))) + '</body>'
    return mesa + cad, dict(x=cx, frente=b0, borda=z1)
RY = lambda g: np.array([np.cos(np.radians(g) / 2), 0, np.sin(np.radians(g) / 2), 0]); RX = lambda g: np.array([np.cos(np.radians(g) / 2), np.sin(np.radians(g) / 2), 0, 0])
def quat(*q):
    o = np.array([1., 0, 0, 0])
    for p in q: r = np.zeros(4); mujoco.mju_mulQuat(r, o, p); o = r
    return o
class Corpo:
    def __init__(s, q):
        mundo, s.L = moveis(q); s.m = mujoco.MjModel.from_xml_string(ela.xml(mundo)); s.c = mink.Configuration(s.m); s.adr = {s.m.joint(i).name: s.m.jnt_qposadr[i] for i in range(s.m.njnt)}; m = s.m; J = ela.J; s.alto = J['bacia'][1]; s.pe0 = J['tornoE'][1]
        F = lambda n, p, o, t='body', g=1.: mink.FrameTask(n, t, position_cost=p, orientation_cost=o, gain=g, lm_damping=1e-3); s.bacia = F('bacia', [6, 20, 6], [2, 6, 6]); s.pes = {l: F('pe' + l, 60, 12) for l in 'ED'}; s.maos = {l: F('ponta' + l, 6, 0, 'site') for l in 'ED'}; s.punho = {l: F('mao' + l, 0, .25) for l in 'ED'}; s.cab = F('cabeca', 0, [1., 1.2, 1.2]); s.peito = F('peito', 0, [2., 2., 2.]); custo = np.full(m.nv, .12); custo[:6] = 0
        for i in range(m.njnt):
            n = m.joint(i).name
            if n.split('.')[0].rstrip('ED') in ('clavicula', 'bola'): custo[m.jnt_dofadr[i]] = 1.5
            if n.split('.')[0] in ('lombar', 'cintura', 'pescoco') or n[-5:] == '.abre': custo[m.jnt_dofadr[i]] = .5   # os cotovelos abrem para o lado, nao se cruzam na frente
            if n == 'cadeira': custo[m.jnt_dofadr[i]] = 200
        s.postura = mink.PostureTask(m, cost=custo); s.tarefas = [s.bacia, s.cab, s.peito, s.postura, *s.pes.values(), *s.maos.values(), *s.punho.values()]
        g = lambda *n: [m.geom(x).id for x in n]; moveis_ = g('tampo', 'pe-mesa0', 'pe-mesa1', 'pe-mesa2', 'pe-mesa3', 'assento', 'encosto', 'pe-cadeira0', 'pe-cadeira1', 'pe-cadeira2', 'pe-cadeira3'); partes = lambda *n: g(*[x + l for x in n for l in 'ED'])
        s.limites = [mink.ConfigurationLimit(m), mink.CollisionAvoidanceLimit(m, [(partes('mao', 'antebraco', 'braco', 'canela', 'pe', 'dedos') + g('barriga', 'costelas', 'peito'), moveis_), (partes('coxa'), [i for i in moveis_ if m.geom(i).name != 'assento']), (partes('mao', 'antebraco'), partes('coxa', 'canela') + g('barriga', 'costelas', 'bacia', 'peito')), (g('canelaE', 'peE', 'coxaE', 'maoE', 'antebracoE'), g('canelaD', 'peD', 'coxaD', 'maoD', 'antebracoD'))], minimum_distance_from_collisions=.001, collision_detection_distance=.06)]
    def poe(s, t, p, q=None): t.set_target(mink.SE3.from_rotation_and_translation(mink.SO3(np.asarray(q if q is not None else [1., 0, 0, 0], float)), np.asarray(p, float)))
    def anda(s, n=8, dt=.05):
        for _ in range(n):
            v = mink.solve_ik(s.c, s.tarefas, dt, solver='daqp', damping=1e-3, limits=s.limites); s.c.integrate_inplace(v, dt)
def interp(t, K):   # entre duas marcas o corpo arranca macio e freia macio
    K = [(a, np.asarray(b, float)) for a, b in K]
    if t <= K[0][0]: return K[0][1]
    for (a, x), (b, y) in zip(K, K[1:]):
        if t <= b: return x + (y - x) * macio(t, a, b)
    return K[-1][1]
FIM = 4.4
def roteiro(s):   # cada linha: quando cada coisa esta pronta (segundos). Uma acao so comeca quando a anterior ja deu o que ela precisa; as que se encostam no tempo sao as que o corpo faz junto
    x, fr, bo = s.L['x'], s.L['frente'], s.L['borda']; sen = ASSENTO + .094;   # a carne da coxa cede uns 2 cm no assento
    em_pe = s.alto; z0 = fr + .195; REC = .24; zf = bo + .185
    return dict(recuo=[(.6, 0), (1.25, REC), (1.95, REC), (2.42, .345)],   # primeiro ela empurra a mesa com as maos; depois, ao esticar, a parte de tras dos joelhos empurra o resto
                bacia=[(0, (sen, z0)), (.6, (sen, z0)), (1.25, (sen, z0 + REC)), (1.62, (sen + .004, z0 + REC - .035)), (1.80, (sen + .03, z0 + REC - .075)), (2.45, (em_pe + .0, zf)), (FIM, (em_pe, zf))],
                inclina=[(.2, 6), (.6, 9), (1.2, 6), (1.72, 34), (1.95, 32), (2.55, 1), (FIM, 0)], tronco=[(.3, 14), (.6, 16), (1.2, 10), (1.72, 44), (1.95, 42), (2.62, 3), (2.9, 0)], cabeca=[(.5, 24), (1.2, 10), (1.72, 26), (2.0, 24), (2.7, 4), (3.1, 2), (FIM, 0)],
                peE=[(0, fr - .085), (.70, fr - .085), (1.02, zf - .035)], peD=[(0, fr - .06), (.98, fr - .06), (1.30, zf - .005)], salto=[(.55, 0), (1.05, 24), (1.8, 20), (2.25, 0)],   # os pes entram debaixo do corpo com o calcanhar erguido; ele desce quando o peso chega
                levE=[(.70, 0), (.86, .035), (1.02, 0)], levD=[(.98, 0), (1.14, .035), (1.30, 0)],
                mao=[(.1, (.16, TAMPO[1] + .034, bo - .20)), (.6, (.18, TAMPO[1] + .034, bo - .11)), (2.05, (.18, TAMPO[1] + .034, bo - .11)), (2.35, (.25, TAMPO[1] + .07, bo + .03)), (2.85, (.205, .515, zf - .03)), (FIM, (.205, .515, zf - .03))], solta=[(2.05, 1), (2.6, .15), (3., .05)], sentada=[(1.5, 1), (2.45, 0)])
def grava():
    q = S.Quarto(); q.acomoda('copo', 'Stella', 'as cores para desenhar', na_mesa=True); s = Corpo(q); R = roteiro(s); m = s.m; x = s.L['x']; base = m.qpos0.copy(); sent = base.copy(); r = np.radians
    for l in 'ED':
        for n, v in {'quadril%s.flexao': -84, 'joelho%s.dobra': 80, 'ombro%s.frente': -42, 'cotovelo%s.dobra': -58, 'ombro%s.abre': 24}.items(): sent[s.adr[n % l]] = r(v)
    q0 = sent.copy(); [q0.__setitem__(s.adr['ombro%s.%s' % (l, n)], r(v)) for l in 'ED' for n, v in (('frente', -75), ('abre', 30))]; a = s.adr['raiz']; q0[a:a + 3] = [x, R['bacia'][0][1][0], R['bacia'][0][1][1]]; q0[a + 3:a + 7] = RY(180); s.c.update(q0); Q, folga = [], []; quads = int(FIM * FPS) + 1; vai = 0.
    for i in range(quads):
        t = i / FPS; y, z = interp(t, R['bacia']); w = float(interp(t, R['sentada'])); alvo = base * (1 - w) + sent * w
        jo = max(s.c.data.xpos[m.body('canela' + l).id][2] for l in 'ED'); perna = jo + .058 - s.L['frente'] if t > 1.7 else 0.; vai = max(vai, float(interp(t, R['recuo'])), perna); s.c.data.qpos[s.adr['cadeira']] = vai; alvo[s.adr['cadeira']] = vai; qq = s.c.q.copy(); qq[s.adr['cadeira']] = vai; s.c.update(qq); alvo[a:a + 7] = qq[a:a + 7]; 
        s.poe(s.bacia, (x, y, z), quat(RY(180), RX(float(interp(t, R['inclina']))))); s.poe(s.peito, (0, 0, 0), quat(RY(180), RX(float(interp(t, R['tronco']))))); s.poe(s.cab, (0, 0, 0), quat(RY(180), RX(float(interp(t, R['cabeca'])))))
        for l, sg in (('E', -1), ('D', 1)):   # de costas para nos, a esquerda dela fica do nosso lado esquerdo
            h = float(interp(t, R['lev' + l])); g = float(interp(t, R['salto'])); b = ela.J['bolaE'] - ela.J['tornoE']; c, n = np.cos(r(g)), np.sin(r(g)); s.poe(s.pes[l], (x + sg * ela.J['tornoE'][0], s.pe0 + h + b[1] - (b[1] * c - b[2] * n), float(interp(t, R['pe' + l])) - b[2] + (b[2] * c + b[1] * n)), quat(RY(180), RX(g + h * 300))); alvo[s.adr['bola%s.dobra' % l]] = -r(g)
            mx, my, mz = interp(t, R['mao']); s.poe(s.maos[l], (x + sg * mx, my, mz)); k = float(interp(t, R['solta'])); s.maos[l].set_position_cost(6 * k + .8 * (1 - k)); s.punho[l].set_orientation_cost(.25 * k); s.poe(s.punho[l], (0, 0, 0), quat(RY(180), RX(-82)))
        s.postura.set_target(alvo)
        if i == 0:   # as maos descem de cima da mesa: nunca comecam dentro dela
            for k in np.linspace(.22, 0, 30): [s.poe(s.maos[l], (x + sg * mx, my + k, mz)) for l, sg in (('E', -1), ('D', 1))]; s.anda(6)
        s.anda(10); Q.append(s.c.q.copy())
    return s, np.array(Q)
def confere(s, Q):
    m = s.m; d = mujoco.MjData(m); nome = lambda i: m.geom(i).name; pior = {}; com = []
    for i, q in enumerate(Q):
        d.qpos[:] = q; mujoco.mj_forward(m, d); com.append(d.subtree_com[m.body('bacia').id].copy())
        for c in d.contact:
            if c.dist < -.002: k = tuple(sorted((nome(c.geom1), nome(c.geom2)))); pior[k] = min(pior.get(k, (0, 0)), (round(c.dist * 100, 1), i))
    lim = max(max(m.jnt_range[j][0] - Q[:, m.jnt_qposadr[j]].min(), Q[:, m.jnt_qposadr[j]].max() - m.jnt_range[j][1]) for j in range(m.njnt) if m.jnt_limited[j]); print('entra (cm, quadro):', dict(sorted(pior.items(), key=lambda x: x[1])[:14]) or 'nada'); print('limite passado: %.1f graus' % np.degrees(max(lim, 0))); return np.array(com)
if __name__ == '__main__':
    s, Q = grava(); com = confere(s, Q); np.savez_compressed(A / 'gravacoes/levantar.npz', Q=Q, cadeira=Q[:, s.adr['cadeira']]); print('quadros', len(Q), 'cadeira recua %.0f cm' % (Q[-1, s.adr['cadeira']] * 100)); a = s.adr; g = np.degrees
    for i in (0, 18, 37, 48, 54, 62, 70, 80, 100, 131): print(i, 'bacia y %.2f z %.2f' % tuple(Q[i, [1, 2]] if a['raiz'] == 0 else Q[i, [a['raiz'] + 1, a['raiz'] + 2]]), 'quadril %.0f joelho %.0f torno %.0f ombro %.0f cotovelo %.0f lombar %.0f' % tuple(g(Q[i, a[n]]) for n in ('quadrilE.flexao', 'joelhoE.dobra', 'tornoE.dobra', 'ombroE.frente', 'cotoveloE.dobra', 'lombar.frente')), 'peso z %.2f' % com[i][2])
