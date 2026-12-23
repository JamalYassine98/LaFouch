"""A PELE DA MAO DELA: uma malha so, do corpo solido medido no desenho dos 8 lados (as capsulas de oficina/mao.js, com as juntas da mao articulada de 22/12, na mao aberta), com o quanto cada ponto segue cada osso.
   Grava oficina/mao.json: v = pontos (x, y, z), n = normais, o = 3 ossos por ponto, w = pesos, f = triangulos."""
import json, base64, pathlib, subprocess, numpy as np
from skimage.measure import marching_cubes
O = pathlib.Path(__file__).resolve().parent / 'oficina'
C = json.loads(subprocess.run(['node', '-e', f"require('{O}/braco.js');require('{O}/mao.js');console.log(JSON.stringify(MaoOssos.casa()))"], capture_output=True, text=True, check=True).stdout)
def seg(p, c): a, b = np.array(c[0], float), np.array(c[1], float); d = b - a; t = np.clip(((p - a) @ d) / (d @ d), 0, 1); return np.linalg.norm(p - a - t[..., None] * d, axis=-1) - (c[2] + (c[3] - c[2]) * t)
def sm(x, y, k): h = np.maximum(k - np.abs(x - y), 0); return np.minimum(x, y) - h * h / (4 * k)
def forma(p):   # cada dedo entra macio na palma; entre si, so encostam
    g = {}
    for c in C: d = seg(p, c); g[c[5]] = sm(g[c[5]], d, c[4]) if c[5] in g else d
    u = sm(g[1], g[0], 14); m = None
    for j in range(2, 7): e = sm(u, g[j], 14 if j == 6 else 7); m = e if m is None else np.minimum(m, e)
    return m
P = 3.6; lo, hi = np.array([-58, -60, -110.]), np.array([62, 290, 150.]); ax = [np.arange(a, b, P) for a, b in zip(lo, hi)]; V = forma(np.stack(np.meshgrid(*ax, indexing='ij'), -1)); v, f, _, _ = marching_cubes(V, 0, spacing=(P,) * 3); v = v + lo
for _ in range(6):   # junta os pontos colados: triangulo minusculo vira do avesso e risca a linha
    e = np.vstack([f[:, [0, 1]], f[:, [1, 2]], f[:, [2, 0]]]); c = np.linalg.norm(v[e[:, 0]] - v[e[:, 1]], axis=1); e = e[c < .5 * P]; c = c[c < .5 * P]
    if not len(e): break
    para = np.arange(len(v)); usado = np.zeros(len(v), bool)
    for a, b in e[np.argsort(c)]:
        if usado[a] or usado[b] or a == b: continue
        v[a] = (v[a] + v[b]) / 2; para[b] = a; usado[a] = usado[b] = True
    f = para[f]; f = f[(f[:, 0] != f[:, 1]) & (f[:, 1] != f[:, 2]) & (f[:, 0] != f[:, 2])]; u, k = np.unique(f, return_inverse=True); v = v[u]; f = k.reshape(-1, 3)
for _ in range(3): e = .8; n = np.stack([forma(v + e * u) - forma(v - e * u) for u in np.eye(3)], -1); n /= np.linalg.norm(n, axis=1, keepdims=True); v = v - n * forma(v)[:, None]
osso = np.array([c[6] for c in C]); d = np.stack([seg(v, c) for c in C], 1); D = np.stack([d[:, osso == k].min(1) for k in range(16)], 1); W = np.exp(-(D - D.min(1, keepdims=True)) / 4.)
perto = D.argmin(1); dedo = lambda k: -1 if k == 0 else (k - 1) // 3
for k in range(16):   # um dedo nunca puxa o vizinho
    for q in range(16):
        if dedo(k) >= 0 and dedo(q) >= 0 and dedo(k) != dedo(q): W[perto == k, q] = 0
i = np.argsort(-W, 1)[:, :3]; w = np.take_along_axis(W, i, 1); w /= w.sum(1, keepdims=True); b = lambda a, t: base64.b64encode(np.ascontiguousarray(a).astype(t).tobytes()).decode()
if np.einsum('ij,ij->i', np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]), n[f[:, 0]]).mean() < 0: f = f[:, ::-1]
fn = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); boa = (np.stack([np.einsum('ij,ij->i', fn, n[f[:, k]]) for k in range(3)]).min(0) > .25 * np.linalg.norm(fn, axis=1)) & (np.linalg.norm(fn, axis=1) > .4); f = np.vstack([f[boa], f[~boa]])   # os triangulos minusculos que viraram vao para o fim: tem cor, nao tem linha
(O / 'mao.json').write_text(json.dumps(dict(v=b((v * 64).round(), '<i2'), n=b((n * 127).round(), 'i1'), o=b(i, 'u1'), w=b((w * 255).round(), 'u1'), f=b(f, '<u2'), linha=int(boa.sum()) * 3))); print(len(v), 'pontos', len(f), 'triangulos', (O / 'mao.json').stat().st_size // 1024, 'KB')
