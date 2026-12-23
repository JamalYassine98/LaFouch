"""A GRAVACAO UNICA (dono 22/12 23:02: "uma gravacao so... nao precisariamos mais do motor"). O Kimodo (NVIDIA, codigo Apache-2.0, pesos NVIDIA Open Model) devolve o esqueleto se mexendo; aqui se guarda so ele.
Sem frase escrita: o pedido e o CAMINHO no chao e para onde o corpo aponta. (Com frase, precisa do leitor de texto, que e da Meta e pede o aceite do dono.)
   python3 grava.py reto|curva|oi saida.npz [semente]"""
import sys, math, os, numpy as np, torch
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
FALAS = dict(reto=[(.8, 0, 0), (3.4, .95, 0), (1.8, 0, 0)], curva=[(.7, 0, 0), (2.6, 1.0, 0), (1.6, .85, 75), (2.0, 1.0, 0), (1.6, 0, 0)])
def giro(eixo, g): eixo = eixo / np.linalg.norm(eixo); K = np.array([[0, -eixo[2], eixo[1]], [eixo[2], 0, -eixo[0]], [-eixo[1], eixo[0], 0]]); return np.eye(3) + math.sin(g) * K + (1 - math.cos(g)) * K @ K
def leva_a(a, b): a, b = a / np.linalg.norm(a), b / np.linalg.norm(b); v = np.cross(a, b); return giro(v, math.atan2(np.linalg.norm(v), a @ b)) if np.linalg.norm(v) > 1e-6 else np.eye(3)
def braco(G, P, pai, braco_, ante, frente):   # poe o braco esquerdo numa pose: para onde vai o osso de cima, o de baixo, e para onde olha a palma. Devolve os giros de todas as juntas
    G = G.copy(); P = P.copy(); filhos = lambda j: [i for i in range(len(pai)) if i == j or any(i == k or 0 for k in ()) or (lambda q: j in q)((lambda f: f(f, i))(lambda f, x: [] if pai[x] < 0 else [pai[x]] + f(f, pai[x])))]
    def gira(j, R): c = P[j].copy(); f = filhos(j); P[f] = (P[f] - c) @ R.T + c; G[f] = R @ G[f]
    un = lambda v: np.array(v, float) / np.linalg.norm(v); gira(12, leva_a(P[13] - P[12], un(braco_))); gira(13, leva_a(P[14] - P[13], un(ante))); gira(14, leva_a(P[24] - P[14], un(ante) * .97 + un(braco_) * .03)); e = un(ante); n = np.cross(P[34] - P[14], P[19] - P[14]); n = n - (n @ e) * e; f = np.array(frente, float); f = f - (f @ e) * e; g = math.atan2(np.cross(n, f) @ e, n @ f); gira(14, giro(e, g)); return G, P
VISTA = [math.sin(math.radians(34)), 0, math.cos(math.radians(34))]   # onde o dono esta
DENTRO = [-1., 0, .15]   # a palma virada para o proprio corpo: e assim que a mao sobe e desce; so se abre para o dono la em cima, com o antebraco em pe
C_, SOBE = (.80, -.46, .38), [((.25, -.95, .15), (.12, -.15, .98), DENTRO), ((.48, -.80, .30), (.15, .55, .82), DENTRO), ((.70, -.60, .36), (.22, .92, .32), [-.55, 0, .83])]
OI = [(f, *p) for f, p in zip((13, 19, 25), SOBE)] + [(f, C_, a, VISTA) for f, a in ((32, (.2, .97, .12)), (40, (.45, .88, .12)), (50, (-.05, .99, .12)), (60, (.45, .88, .12)), (70, (-.05, .99, .12)), (80, (.45, .88, .12)), (88, (.2, .97, .12)))] + [(f, *p) for f, p in zip((95, 101, 107), SOBE[::-1])]   # quadro, osso de cima, osso de baixo, para onde olha a palma (x = a esquerda dela, y = para cima, z = para a frente)
if __name__ == '__main__':
    nome, sai = sys.argv[1:3]; semente = int(sys.argv[3]) if len(sys.argv) > 3 else 7; torch.manual_seed(semente); np.random.seed(semente); torch.set_num_threads(2)
    m = load_model('Kimodo-SOMA-RP-v1.2', device='cpu', text_encoder=Vazio())
    if nome == 'oi':   # so onde a mao passa; o ombro, o cotovelo e o pulso quem resolve e a gravacao
        from kimodo.skeleton import SOMASkeleton77, global_rots_to_local_rots; from kimodo.geometry import matrix_to_axis_angle
        S = SOMASkeleton77(); pai = [int(v) for v in S.joint_parents]; d = np.load('gravacoes/reto.npz'); G0, P0 = d['global_rot_mats'][-1].astype(float), d['posed_joints'][-1].astype(float); P0 = P0 - P0[0] * [1, 0, 1]; n = 142; K = {0: (G0, P0), 124: (G0, P0), n - 1: (G0, P0)}
        for f, b, a, pa in OI: K[f] = braco(G0, P0, pai, b, a, pa)
        ax = {f: matrix_to_axis_angle(global_rots_to_local_rots(torch.tensor(g, dtype=torch.float32)[None], S))[0].numpy().tolist() for f, (g, p) in K.items()}; raiz = {f: p[0].tolist() for f, (g, p) in K.items()}; parado = [0, 124, n - 1]; mao = [k[0] for k in OI]
        c = load_constraints_lst([dict(type='root2d', frame_indices=list(range(n)), smooth_root_2d=[[0., 0.]] * n), dict(type='fullbody', frame_indices=parado, local_joints_rot=[ax[f] for f in parado], root_positions=[raiz[f] for f in parado]), dict(type='right-hand', frame_indices=list(range(8, 116, 9)), local_joints_rot=[ax[0]] * 12, root_positions=[raiz[0]] * 12), dict(type='left-hand', frame_indices=mao, local_joints_rot=[ax[f] for f in mao], root_positions=[raiz[f] for f in mao])], m.skeleton); p, a = np.zeros((n, 2)), np.zeros(n)
    else:
        p, a = caminho(FALAS[nome]); p -= p[0]; n = len(p); c = load_constraints_lst([dict(type='root2d', frame_indices=list(range(n)), smooth_root_2d=p.tolist(), global_root_heading=np.stack([np.cos(a), np.sin(a)], 1).tolist())], m.skeleton)
    print('quadros', n)
    o = m([''], [n], constraint_lst=c, num_denoising_steps=100, num_samples=1, multi_prompt=True, post_processing=True, return_numpy=True); np.savez_compressed(sai, caminho=p, rumo=a, **{k: v[0] for k, v in o.items() if hasattr(v, 'shape')}); print({k: v.shape for k, v in o.items() if hasattr(v, 'shape')})
