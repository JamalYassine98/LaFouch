"""A ROUPA E O CABELO DELA SAO PANO (dono 23/12 11:31: "a saia podia ter fisica tambem, como um pedaco de roupa" · 11:34: "o cabelo tambem"). Tecido do MuJoCo: a saia presa so no cos, o cabelo preso so na cabeca; tem peso, atrasa, dobra, bate no corpo dela e nos moveis.
O corpo ja vem pronto (levantar.npz); aqui ele so carrega e empurra o pano. Antes de comecar, a cena passa de tras para a frente: ela SENTA, e o pano se arruma no colo sozinho."""
import sys, pathlib, numpy as np, mujoco
A = pathlib.Path(__file__).resolve().parent; sys.path[:0] = [str(A), str(A.parent / 'isola')]
import ela
f = lambda v: ' '.join('%.4f' % x for x in np.ravel(v))
def moldes():   # o corte da roupa e do cabelo, em pe, tirado da forma dela: (linhas, colunas, pontos, fecha a volta?, quantas linhas presas)
    s = ela.H['saia']; k = np.linspace(0, len(s) - 1, 8).round().astype(int); s = s[k][:, ::2].copy(); c = s.mean(1, keepdims=True); s[1:] = c[1:] + (s[1:] - c[1:]) * 1.03; saia = (s, True, 1)
    h, cb = ela.H['cabelo'], ela.H['cabeca']; y0 = cb[:, :, 1].mean(1); lin = np.linspace(1.26, .885, 9); ang = np.radians(np.linspace(-112, 112, 11)); o = []
    for y in lin:   # em volta da nuca, de uma orelha a outra; embaixo ele se junta nas costas
        i = np.argmin(abs(y0 - max(y, 1.17))); a = cb[i]; ce = a.mean(0); rx, rz = np.ptp(a[:, 0]) / 2, np.ptp(a[:, 2]) / 2; w = np.clip((1.17 - y) / .28, 0, 1); o.append(np.stack([ce[0] + np.sin(ang) * rx * (1 - .10 * w), np.full(11, y), ce[2] - np.cos(ang) * rz * (1 - .12 * w) - .004], 1))
    return dict(saia=saia, cabelo=(np.array(o), False, 2))
def tecido(n, P, fecha, massa, young, grosso, conta):
    L, C = P.shape[:2]; E = []
    for i in range(L - 1):
        for j in range(C if fecha else C - 1): a, b, c, d = i * C + j, i * C + (j + 1) % C, (i + 1) * C + j, (i + 1) * C + (j + 1) % C; E += [(a, b, c), (b, d, c)] if (i + j) % 2 else [(a, b, d), (a, d, c)]
    return f'<flexcomp name="{n}" type="direct" dim="2" radius=".004" mass="{massa}" point="{f(P)}" element="{" ".join(str(v) for e in E for v in e)}"><elasticity young="{young}" poisson=".1" thickness="{grosso}" damping=".004" elastic2d="both"/><contact contype="{conta}" conaffinity="{conta}" condim="3" friction=".5" selfcollide="none" solref=".006 1"/></flexcomp>'
DA_SAIA, DO_CABELO = ('coxaE', 'coxaD', 'bacia', 'barriga', 'canelaE', 'canelaD', 'maoE', 'maoD', 'antebracoE', 'antebracoD', 'tampo', 'assento'), ('peito', 'costelas', 'barriga', 'bracoE', 'bracoD', 'antebracoE', 'antebracoD', 'pescoco', 'encosto', 'tampo')
def veste(m, Q, fps, sub=16):   # m, Q: o corpo e o caminho dele -> {'saia': (quadros, linhas, colunas, 3), 'cabelo': ...}
    MO = moldes(); nomes = [m.geom(i).name for i in range(m.ngeom)]; usa = sorted(set(DA_SAIA + DO_CABELO)); d = mujoco.MjData(m); malhas, corpos = [], []
    for n in usa:
        g = nomes.index(n); cl = (4 if n in DA_SAIA else 0) | (8 if n in DO_CABELO else 0); tp = m.geom_type[g]; ct = f'contype="{cl}" conaffinity="{cl}"'
        if tp == 7: a = m.mesh_vertadr[m.geom_dataid[g]]; malhas.append(f'<mesh name="{n}" vertex="{f(m.mesh_vert[a:a + m.mesh_vertnum[m.geom_dataid[g]]])}"/>'); ge = f'<geom type="mesh" mesh="{n}" {ct}/>'
        else: ge = f'<geom type="{ {3: "capsule", 4: "ellipsoid", 6: "box"}[tp]}" size="{f(m.geom_size[g])}" {ct}/>'
        corpos.append(f'<body name="{n}" mocap="true">{ge}</body>')
    x = f'''<mujoco><option gravity="0 -9.81 0" timestep="{1 / fps / sub}" integrator="discrete" solver="CG" iterations="60" tolerance="1e-6"/><size memory="200M"/><asset>{''.join(malhas)}</asset><worldbody>{''.join(corpos)}{tecido('saia', MO['saia'][0], True, .16, 3e4, .0045, 4)}{tecido('cabelo', MO['cabelo'][0], False, .10, 6e3, .006, 8)}</worldbody></mujoco>'''
    p = mujoco.MjModel.from_xml_string(x); e = mujoco.MjData(p); mujoco.mj_forward(p, e); BV = p.flex_vertbodyid; ini = {n: p.flex_vertadr[mujoco.mj_name2id(p, mujoco.mjtObj.mjOBJ_FLEX, n)] for n in MO}; raiz = m.body('bacia').id, m.body('cabeca').id; rest = mujoco.MjData(m); rest.qpos[:] = m.qpos0; mujoco.mj_forward(m, rest); mi = {n: p.body_mocapid[p.body(n).id] for n in usa}; gi = {n: nomes.index(n) for n in usa}
    def corpo(q):   # onde cada parte do corpo e cada ponto preso do pano esta neste instante
        d.qpos[:] = q; mujoco.mj_forward(m, d); o = {}
        for n in usa:
            g = gi[n]; mm = np.zeros(4); mujoco.mju_mat2Quat(mm, d.geom_xmat[g]); ps = d.geom_xpos[g].copy(); ps[1] -= .055 if n == 'assento' else 0.; o[n] = ps, mm   # o assento cede: a carne dela afunda nele
        pr = {n: (MO[n][0].reshape(-1, 3) - rest.xpos[r]) @ rest.xmat[r].reshape(3, 3) @ d.xmat[r].reshape(3, 3).T + d.xpos[r] for n, r in zip(MO, raiz)}; return o, pr
    def mistura(a, b, w):
        q = a * (1 - w) + b * w; ad = m.jnt_qposadr[[i for i in range(m.njnt) if m.jnt_type[i] == 0][0]]; u, v = a[ad + 3:ad + 7], b[ad + 3:ad + 7]; v = v if u @ v > 0 else -v; r = u * (1 - w) + v * w; q[ad + 3:ad + 7] = r / np.linalg.norm(r); return q
    preso = {n: np.arange(MO[n][2] * MO[n][0].shape[1]) for n in MO}; jadr = lambda n, k: p.jnt_qposadr[p.body_jntadr[BV[ini[n] + k]]]
    def poe(o, pr, antes, dt, todos=False):
        for n in usa: e.mocap_pos[mi[n]], e.mocap_quat[mi[n]] = o[n]
        for n in MO:
            for k in (range(len(pr[n])) if todos else preso[n]): b = BV[ini[n] + k]; j = jadr(n, k); e.qpos[j:j + 3] = pr[n][k] - p.body_pos[b]; e.qvel[p.jnt_dofadr[p.body_jntadr[b]]:][:3] = 0 if antes is None else (pr[n][k] - antes[n][k]) / dt
    cena = [Q[-1]] * (fps // 2) + list(Q[::-1]) + [Q[0]] * (fps * 3 // 2); volta = len(cena); cena += list(Q); S_ = {n: [] for n in MO}; o, pr = corpo(cena[0]); poe(o, pr, None, 1, True); mujoco.mj_forward(p, e); antes = pr
    for i in range(1, len(cena) + 1):
        a, b = cena[i - 1], cena[min(i, len(cena) - 1)]
        if i - 1 >= volta: [S_[n].append(e.flexvert_xpos[ini[n]:ini[n] + MO[n][0].shape[0] * MO[n][0].shape[1]].reshape(MO[n][0].shape).copy()) for n in MO]
        for k in range(sub): o, pr = corpo(mistura(a, b, (k + 1) / sub)); poe(o, pr, antes, p.opt.timestep); antes = pr; mujoco.mj_step(p, e)
        if not np.isfinite(e.qpos).all() or abs(e.qvel).max() > 60: raise SystemExit('o pano estourou no quadro %d (vel %.0f)' % (i, abs(e.qvel).max()))
    return {n: np.array(v) for n, v in S_.items()}
if __name__ == '__main__':
    import time, levantar as LE, sala as S; t = time.time(); q = S.Quarto(); s = LE.Corpo(q); d = np.load(A / 'gravacoes/levantar.npz'); r = veste(s.m, d['Q'], LE.FPS); np.savez_compressed(A / 'gravacoes/levantar.npz', **{k: d[k] for k in ('Q', 'cadeira')}, **r); print({k: v.shape for k, v in r.items()}, 'em %.0f s' % (time.time() - t))
    for n, v in r.items(): e = np.linalg.norm(np.diff(v, axis=1), axis=-1); print(n, 'fio: menor %.1f maior %.1f cm; passo maximo por quadro %.1f cm' % (e.min() * 100, e.max() * 100, np.linalg.norm(np.diff(v, axis=0), axis=-1).max() * 100))
