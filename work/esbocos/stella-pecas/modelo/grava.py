"""A GRAVACAO UNICA (dono 22/12 23:02: "uma gravacao so... nao precisariamos mais do motor"). O Kimodo (NVIDIA, codigo Apache-2.0, pesos NVIDIA Open Model) devolve o esqueleto se mexendo; aqui se guarda so ele.
Sem frase escrita: o pedido e o CAMINHO no chao e para onde o corpo aponta. (Com frase, precisa do leitor de texto, que e da Meta e pede o aceite do dono.)
   python3 grava.py reto saida.npz [semente]"""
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
if __name__ == '__main__':
    nome, sai = sys.argv[1:3]; semente = int(sys.argv[3]) if len(sys.argv) > 3 else 7; torch.manual_seed(semente); np.random.seed(semente); torch.set_num_threads(2)
    p, a = caminho(FALAS[nome]); p -= p[0]; n = len(p); i = list(range(n)); m = load_model('Kimodo-SOMA-RP-v1.2', device='cpu', text_encoder=Vazio()); print('quadros', n, 'juntas', len(m.skeleton.bone_order_names))
    c = load_constraints_lst([dict(type='root2d', frame_indices=i, smooth_root_2d=p.tolist(), global_root_heading=np.stack([np.cos(a), np.sin(a)], 1).tolist())], m.skeleton)
    o = m([''], [n], constraint_lst=c, num_denoising_steps=100, num_samples=1, multi_prompt=True, post_processing=True, return_numpy=True); np.savez_compressed(sai, caminho=p, rumo=a, **{k: v[0] for k, v in o.items() if hasattr(v, 'shape')}); print({k: v.shape for k, v in o.items() if hasattr(v, 'shape')})
