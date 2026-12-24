"""A GRAVACAO UNICA (dono 22/12 23:02: "uma gravacao so... nao precisariamos mais do motor"). O Kimodo (NVIDIA, codigo Apache-2.0, pesos NVIDIA Open Model) devolve o esqueleto se mexendo; aqui se guarda so ele.
Sem frase escrita: o pedido e o CAMINHO no chao e para onde o corpo aponta. (Com frase, precisa do leitor de texto, que e da Meta e pede o aceite do dono.)
   python3 grava.py reto|curva|corre|oi saida.npz [semente]"""
import sys, math, os, numpy as np, torch; sys.path.insert(0, '/home/claude/ferramentas/kimodo')
os.environ['CHECKPOINT_DIR'] = '/home/claude/ferramentas/kimodo/pesos-por-nome'
if not hasattr(torch.jit, 'script'): torch.jit.script = lambda f=None, *a, **k: f if f else (lambda g: g)   # o torch novo ja nao tem
from kimodo.model.load_model import load_model
from kimodo.constraints import load_constraints_lst
FPS = 30
class Vazio:   # o leitor de texto, quando nao ha frase
    def __call__(s, t): return torch.zeros(len(t), 1, 4096), [1] * len(t)
    def to(s, *a): return s
    def eval(s): return s
def caminho(trechos):   # (segundos, metros por segundo, graus que vira) -> onde esta e para onde aponta em cada quadro, arrancando e freando com suavidade
    v = np.concatenate([np.full(int(s * FPS), float(m)) for s, m, g in trechos]); w = np.concatenate([np.full(int(s * FPS), math.radians(g) / s) for s, m, g in trechos]); k = np.hanning(21); k /= k.sum(); f = lambda q: np.convolve(np.pad(q, 10, mode='edge'), k, 'valid'); v, w = f(v), f(w); a = np.cumsum(w) / FPS; a -= a[0]
    return np.stack([np.cumsum(v * np.sin(a)), np.cumsum(v * np.cos(a))], 1) / FPS, a
FALAS = dict(corre=[(.5, 0, 0), (3.4, 2.9, 0), (1.4, 0, 0)], reto=[(.8, 0, 0), (3.4, .95, 0), (1.8, 0, 0)], curva=[(.7, 0, 0), (2.6, 1.0, 0), (1.6, .85, 75), (2.0, 1.0, 0), (1.6, 0, 0)])
def giro(eixo, g): eixo = eixo / np.linalg.norm(eixo); K = np.array([[0, -eixo[2], eixo[1]], [eixo[2], 0, -eixo[0]], [-eixo[1], eixo[0], 0]]); return np.eye(3) + math.sin(g) * K + (1 - math.cos(g)) * K @ K
def leva_a(a, b): a, b = a / np.linalg.norm(a), b / np.linalg.norm(b); v = np.cross(a, b); return giro(v, math.atan2(np.linalg.norm(v), a @ b)) if np.linalg.norm(v) > 1e-6 else np.eye(3)
def braco(G, P, pai, braco_, ante, frente):   # poe o braco esquerdo numa pose: para onde vai o osso de cima, o de baixo, e para onde olha a palma. Devolve os giros de todas as juntas
    G = G.copy(); P = P.copy(); filhos = lambda j: [i for i in range(len(pai)) if i == j or any(i == k or 0 for k in ()) or (lambda q: j in q)((lambda f: f(f, i))(lambda f, x: [] if pai[x] < 0 else [pai[x]] + f(f, pai[x])))]
    def gira(j, R): c = P[j].copy(); f = filhos(j); P[f] = (P[f] - c) @ R.T + c; G[f] = R @ G[f]
    un = lambda v: np.array(v, float) / np.linalg.norm(v); gira(12, leva_a(P[13] - P[12], un(braco_))); gira(13, leva_a(P[14] - P[13], un(ante))); gira(14, leva_a(P[24] - P[14], un(ante) * .97 + un(braco_) * .03)); e = un(ante); n = np.cross(P[34] - P[14], P[19] - P[14]); n = n - (n @ e) * e; f = np.array(frente, float); f = f - (f @ e) * e; g = math.atan2(np.cross(n, f) @ e, n @ f); gira(14, giro(e, g)); return G, P
QUARTO = .518 / 1.45 * .73   # um metro da gravacao (gente grande) no quarto, no corpo dela
def gira_junta(G, P, pai, j, R):   # gira uma junta e tudo o que vem depois dela
    f = []
    for i in range(len(pai)):
        x = i
        while x >= 0 and x != j: x = pai[x]
        if x == j: f.append(i)
    c = P[j].copy(); P[f] = (P[f] - c) @ R.T + c; G[f] = R @ G[f]
def dois_ossos(G, P, pai, a, b, c, alvo, dobra):   # dois ossos ate o alvo, com a dobra para o lado pedido
    un = lambda v: np.array(v, float) / np.linalg.norm(v); vai = lambda a, b, d: gira_junta(G, P, pai, a, leva_a(P[b] - P[a], un(d))); r = alvo - P[a]; A, B = np.linalg.norm(P[b] - P[a]), np.linalg.norm(P[c] - P[b]); D = float(np.clip(np.linalg.norm(r), abs(A - B) + .02, (A + B) * .995)); e = un(r); q = np.array(dobra, float); q = un(q - (q @ e) * e); k = (A * A + D * D - B * B) / (2 * A * D); m = P[a] + e * A * k + q * A * math.sqrt(max(1 - k * k, 0)); vai(a, b, m - P[a]); vai(b, c, P[a] + e * D - P[b])
def pose(G, P, pai, onde, rumo, alto, pes, curva=0., maos=None, olha=0., vira=0.):   # o corpo apoiado: a altura do quadril, quanto os pes estao a frente dele, a curva do tronco e onde as maos encostam (a frente, altura). Olhando para +z e depois virado para o rumo
    G, P = G.copy(), P.copy(); un = lambda v: np.array(v, float) / np.linalg.norm(v); X = np.array([1., 0, 0]); tor = P[69, 1]; vai = lambda a, b, d: gira_junta(G, P, pai, a, leva_a(P[b] - P[a], un(d)))
    dois = lambda *a: dois_ossos(G, P, pai, *a)
    P[:] += [0, alto - (P[67, 1] + P[72, 1]) / 2, 0] - (P[67] + P[72]) / 2 * [1, 0, 1]
    for t_ in (1, 2, 3): gira_junta(G, P, pai, t_, giro(X, math.radians(curva / 3)))
    gira_junta(G, P, pai, 4, giro(X, math.radians(olha - curva * .55)))
    [gira_junta(G, P, pai, t_, giro(np.array([0, 1., 0]), math.radians(vira) * w)) for t_, w in ((3, .2), (4, .3), (5, .2), (6, .3))]
    for h, k, t, sg in ((67, 68, 69, 1), (72, 73, 74, -1)): pe = G[t].copy(); dois(h, k, t, np.array([P[h, 0] + sg * .02, tor, pes]), (sg * .12, .1, 1)); gira_junta(G, P, pai, t, pe @ G[t].T)
    if maos:
        for o, c, p, m, sg in ((12, 13, 14, 24, 1), (40, 41, 42, 52, -1)): dois(o, c, p, np.array([sg * .20, maos[1], maos[0]]), (sg * 1., -.12, -.5) if maos[1] > .8 and alto < .65 else (sg * .7, -1, -.35)); vai(p, m, (-sg * .1, -.12, 1))   # na mesa o cotovelo abre para o lado: o antebraco fica em cima do tampo
    R = giro(np.array([0, 1., 0]), rumo); return R @ G, P @ R.T + [onde[0], 0, onde[1]]
def rota(pontos, n):   # uma curva macia por pontos (quadro, x, z, para onde o corpo olha em graus)
    from scipy.interpolate import PchipInterpolator as C; q = np.array(pontos, float); t = np.arange(n); return np.stack([C(q[:, 0], q[:, k])(t.clip(q[0, 0], q[-1, 0])) for k in (1, 2)], 1), np.radians(C(q[:, 0], q[:, 3])(t.clip(q[0, 0], q[-1, 0])))
def apoios(LEV, p, a, G0, P0, pai):   # enquanto a mao esta na mesa e o pe no chao, eles ESTAO encostados em todo o caminho, nao so nas poses marcadas. Ao soltar, a mao primeiro levanta e volta, depois desce
    from scipy.interpolate import PchipInterpolator as C; import jeitos as JE; q = [f for f, _ in LEV]; solta = max(f for f, x in LEV if x[8] and x[8][1] == JE.T); gira = q[q.index(solta) + 1]; v = lambda k: (lambda t: float(C(q, [x[k] for _, x in LEV])(min(max(t, q[0]), q[-1]))))
    m = [(f, *x[8]) for f, x in LEV if x[8]]; d = gira - solta; m += [(solta + d * .3, m[[k[0] for k in m].index(solta)][1] - .10, JE.T + .06), (solta + d * .65, .24, JE.T + .02)]; m = np.array(sorted(m)); mao = lambda f: [float(C(m[:, 0], m[:, k])(min(max(f, m[0, 0]), m[-1, 0]))) for k in (1, 2)]
    faz = lambda f: pose(G0, P0, pai, p[f] / QUARTO, a[f], v(4)(f), v(6)(f), v(7)(f), mao(f), v(9)(f), v(10)(f)); fora = lambda I: {f: faz(f) for f in I if f not in q and f}
    return fora(range(0, max(f for f, x in LEV if x[8] and x[8][1] == JE.JO), 2)), fora(range(0, solta, 2))   # depois as maos vao apoiadas nos joelhos ate ela inclinar
VISTA = [math.sin(math.radians(34)), 0, math.cos(math.radians(34))]   # onde o dono esta
DENTRO = [-1., 0, .15]   # a palma virada para o proprio corpo: e assim que a mao sobe e desce; so se abre para o dono la em cima, com o antebraco em pe
C_, SOBE = (.80, -.46, .38), [((.25, -.95, .15), (.12, -.15, .98), DENTRO), ((.50, -.78, .30), (.30, .60, .74), DENTRO), ((.72, -.56, .36), (.48, .86, .16), [-.8, 0, .6])]
OI = [(f, *p) for f, p in zip((13, 19, 25), SOBE)] + [(f, C_, a, VISTA) for f, a in ((32, (.55, .83, .10)), (40, (.78, .62, .10)), (50, (.34, .93, .10)), (60, (.78, .62, .10)), (70, (.34, .93, .10)), (80, (.78, .62, .10)), (88, (.55, .83, .10)))] + [(f, *p) for f, p in zip((95, 101, 107), SOBE[::-1])]   # quadro, osso de cima, osso de baixo, para onde olha a palma (x = a esquerda dela, y = para cima, z = para a frente)
if __name__ == '__main__':
    nome, sai = sys.argv[1:3]; semente = int(sys.argv[3]) if len(sys.argv) > 3 else 7; torch.manual_seed(semente); np.random.seed(semente); torch.set_num_threads(2)
    m = load_model('Kimodo-SOMA-RP-v1.2', device='cpu', text_encoder=Vazio())
    if nome == 'oi':   # so onde a mao passa; o ombro, o cotovelo e o pulso quem resolve e a gravacao
        from kimodo.skeleton import SOMASkeleton77, global_rots_to_local_rots; from kimodo.geometry import matrix_to_axis_angle
        S = SOMASkeleton77(); pai = [int(v) for v in S.joint_parents]; d = np.load('gravacoes/reto.npz'); G0, P0 = d['global_rot_mats'][-1].astype(float), d['posed_joints'][-1].astype(float); P0 = P0 - P0[0] * [1, 0, 1]; n = 142; K = {0: (G0, P0), 124: (G0, P0), n - 1: (G0, P0)}
        for f, b, a, pa in OI: K[f] = braco(G0, P0, pai, b, a, pa)
        ax = {f: matrix_to_axis_angle(global_rots_to_local_rots(torch.tensor(g, dtype=torch.float32)[None], S))[0].numpy().tolist() for f, (g, p) in K.items()}; raiz = {f: p[0].tolist() for f, (g, p) in K.items()}; parado = [0, 124, n - 1]; mao = [k[0] for k in OI]
        c = load_constraints_lst([dict(type='root2d', frame_indices=list(range(n)), smooth_root_2d=[[0., 0.]] * n), dict(type='fullbody', frame_indices=parado, local_joints_rot=[ax[f] for f in parado], root_positions=[raiz[f] for f in parado]), dict(type='right-hand', frame_indices=list(range(8, 116, 9)), local_joints_rot=[ax[0]] * 12, root_positions=[raiz[0]] * 12), dict(type='left-hand', frame_indices=mao, local_joints_rot=[ax[f] for f in mao], root_positions=[raiz[f] for f in mao])], m.skeleton); p, a = np.zeros((n, 2)), np.zeros(n)
    elif nome == 'janela':
        from kimodo.skeleton import SOMASkeleton77, global_rots_to_local_rots; from kimodo.geometry import matrix_to_axis_angle
        S = SOMASkeleton77(); pai = [int(v) for v in S.joint_parents]; d = np.load('gravacoes/reto.npz'); G0, P0 = d['global_rot_mats'][-1].astype(float), d['posed_joints'][-1].astype(float); import jeitos as JE; F0, QT_, RECUA = JE.fila(); n = F0[-1][0] + 1; q = lambda x, z: (x / QUARTO, z / QUARTO); LEV = F0[:QT_]
        JANELA = [(0, *LEV[0][1][2:4], LEV[0][1][5])] + [(f, a[2], a[3], a[5]) for f, a in LEV[1:]] + [(f, *a[2:5]) for f, a in F0[len(LEV):]]
        K = {f: pose(G0, P0, pai, q(a[2], a[3]), math.radians(a[5]), a[4], a[6], a[7], a[8], a[9], a[10]) for f, a in LEV}
        Gf, Pf = G0.copy(), P0.copy(); [gira_junta(Gf, Pf, pai, j, giro(np.array([1., 0, 0]), -math.radians(g))) for j, g in ((3, 3), (4, 8), (5, 8), (6, 8))]; R = giro(np.array([0, 1., 0]), math.pi / 2); Pf = (Pf - Pf[0] * [1, 0, 1]) @ R.T + [q(*JANELA[-1][1:3])[0], 0, q(*JANELA[-1][1:3])[1]]; Gf = R @ Gf   # parada, a cabeca para cima: as estrelas
        K.update({f: (Gf, Pf) for f in (n - 48, n - 24, n - 1)}); K[0] = K[LEV[0][0]]; p, a = rota(JANELA, n); MAO, PE = apoios(LEV, p, a, G0, P0, pai); ax = {f: matrix_to_axis_angle(global_rots_to_local_rots(torch.tensor(g, dtype=torch.float32)[None], S))[0].numpy().tolist() for f, (g, _) in K.items()}; F_ = sorted(K)
        p = p / QUARTO; f = [i for i in range(0, n - 72) if i not in K and i not in MAO and i not in PE]; toca = lambda t, A: dict(type=t, frame_indices=sorted(A), local_joints_rot=[matrix_to_axis_angle(global_rots_to_local_rots(torch.tensor(A[k][0], dtype=torch.float32)[None], S))[0].numpy().tolist() for k in sorted(A)], root_positions=[A[k][1][0].tolist() for k in sorted(A)])
        c = load_constraints_lst([toca('left-hand', MAO), toca('right-hand', MAO), toca('left-foot', PE), toca('right-foot', PE),dict(type='fullbody', frame_indices=F_, local_joints_rot=[ax[k] for k in F_], root_positions=[K[k][1][0].tolist() for k in F_]), dict(type='root2d', frame_indices=f, smooth_root_2d=p[f].tolist(), global_root_heading=np.stack([np.cos(a[f]), np.sin(a[f])], 1).tolist())], m.skeleton); np.savez('/tmp/poses.npz', q=F_, P=np.stack([K[k][1] for k in F_]), G=np.stack([K[k][0][6] for k in F_]), acoes=[a[0] for f, a in F0], quadros=[f for f, a in F0], recua=RECUA)
    elif nome == 'senta':   # chega, da as costas, senta, poe as pernas embaixo da mesa e se aproxima (jeitos.senta)
        from kimodo.skeleton import SOMASkeleton77, global_rots_to_local_rots; from kimodo.geometry import matrix_to_axis_angle
        S = SOMASkeleton77(); pai = [int(v) for v in S.joint_parents]; d = np.load('gravacoes/reto.npz'); G0, P0 = d['global_rot_mats'][-1].astype(float), d['posed_joints'][-1].astype(float); import jeitos as JE; F0, NV_, RECUA = JE.senta(); n = F0[-1][0] + 1; LEV = F0[NV_:]
        K = {f: pose(G0, P0, pai, (a[2] / QUARTO, a[3] / QUARTO), math.radians(a[5]), a[4], a[6], a[7], a[8], a[9], a[10]) for f, a in LEV}
        p, a = rota([(0, *F0[0][1][2:5])] + [(f, *x[2:5]) for f, x in F0[1:NV_]] + [(f, x[2], x[3], x[5]) for f, x in LEV], n)
        from scipy.interpolate import PchipInterpolator as C; q = [f for f, _ in LEV]; v = lambda k, t: float(C(q, [x[k] for _, x in LEV])(t)); mesa = [f for f, x in LEV if x[8] and x[8][1] == JE.T]; mao = lambda t: [float(C(mesa, [dict(LEV)[f][8][k] for f in mesa])(t)) for k in (0, 1)]
        for f in range(mesa[0] + 3, mesa[-1], 3):
            if f not in K: K[f] = pose(G0, P0, pai, p[f] / QUARTO, a[f], v(4, f), v(6, f), v(7, f), mao(f), v(9, f), v(10, f))
        F_ = sorted(K); ax = {f: matrix_to_axis_angle(global_rots_to_local_rots(torch.tensor(g, dtype=torch.float32)[None], S))[0].numpy().tolist() for f, (g, _) in K.items()}; p = p / QUARTO; f = [i for i in range(n) if i not in K]
        c = load_constraints_lst([dict(type='fullbody', frame_indices=F_, local_joints_rot=[ax[k] for k in F_], root_positions=[K[k][1][0].tolist() for k in F_]), dict(type='root2d', frame_indices=f, smooth_root_2d=p[f].tolist(), global_root_heading=np.stack([np.cos(a[f]), np.sin(a[f])], 1).tolist())], m.skeleton); print([(f, x[0]) for f, x in F0], 'recua', RECUA)
    elif nome == 'puxa':   # de pe do lado da cadeira, a mao esquerda no canto do encosto, puxa, e acaba na pose em que a gravacao 'senta' da as costas (jeitos.puxa)
        from kimodo.skeleton import SOMASkeleton77, global_rots_to_local_rots; from kimodo.geometry import matrix_to_axis_angle; from scipy.interpolate import PchipInterpolator as C
        S = SOMASkeleton77(); pai = [int(v) for v in S.joint_parents]; d = np.load('gravacoes/reto.npz'); G0, P0 = d['global_rot_mats'][-1].astype(float), d['posed_joints'][-1].astype(float); import jeitos as JE; F0, (pega, solta), canto, fim = JE.puxa(); d = np.load('gravacoes/senta.npz'); n0 = F0[-1][0]; n = n0 + 12
        q = [f for f, _ in F0]; v = lambda k, t: float(C(q, [x[k] for _, x in F0])(t)); corpo = lambda f: pose(G0, P0, pai, (v(2, f) / QUARTO, v(3, f) / QUARTO), math.radians(v(5, f)), v(4, f), 0., v(6, f), None, v(7, f), v(8, f))
        def segura(f): G, P = corpo(f); dois_ossos(G, P, pai, 12, 13, 14, np.array(canto(f)) / QUARTO + [.05, -.02, 0], (.5, -1, .3)); gira_junta(G, P, pai, 14, leva_a(P[24] - P[14], np.array([-1., -.25, 0]))); return G, P
        K = {0: corpo(0), 5: corpo(5), pega: segura(pega), pega + 6: segura(pega + 6)}; K.update({n0 + i: (d['global_rot_mats'][fim + i].astype(float), d['posed_joints'][fim + i].astype(float)) for i in range(0, 12, 2)}); H = {f: segura(f) for f in range(pega, solta + 1, 2)}
        ax = lambda G: matrix_to_axis_angle(global_rots_to_local_rots(torch.tensor(G, dtype=torch.float32)[None], S))[0].numpy().tolist(); F_ = sorted(K); f = [i for i in range(n) if i not in K]; p = np.array([[v(2, min(i, n0)), v(3, min(i, n0))] for i in range(n)]) / QUARTO; a = np.radians([v(5, min(i, n0)) for i in range(n)])
        c = load_constraints_lst([dict(type='fullbody', frame_indices=F_, local_joints_rot=[ax(K[k][0]) for k in F_], root_positions=[K[k][1][0].tolist() for k in F_]), dict(type='left-hand', frame_indices=sorted(H), local_joints_rot=[ax(H[k][0]) for k in sorted(H)], root_positions=[H[k][1][0].tolist() for k in sorted(H)]), dict(type='root2d', frame_indices=f, smooth_root_2d=p[f].tolist(), global_root_heading=np.stack([np.cos(a[f]), np.sin(a[f])], 1).tolist())], m.skeleton); print([(f, x[0]) for f, x in F0])
    else:
        p, a = caminho(FALAS[nome]); p -= p[0]; n = len(p); c = load_constraints_lst([dict(type='root2d', frame_indices=list(range(n)), smooth_root_2d=p.tolist(), global_root_heading=np.stack([np.cos(a), np.sin(a)], 1).tolist())], m.skeleton)
    print('quadros', n)
    if os.environ.get('SO_POSES'): sys.exit()
    o = m([''], [n], constraint_lst=c, num_denoising_steps=int(os.environ.get('PASSOS', 100)), num_samples=1, multi_prompt=True, post_processing=True, return_numpy=True); np.savez_compressed(sai, caminho=p, rumo=a, **{k: v[0] for k, v in o.items() if hasattr(v, 'shape')}); print({k: v.shape for k, v in o.items() if hasattr(v, 'shape')})
