"""O PASSO E A CORRIDA DELA (dono 23/12 20:57: "Agora vamos experimentar ela caminhando e correndo"). Das gravacoes do Kimodo (gravacoes/reto.npz, o andar que ele aprovou; gravacoes/corre.npz) tira UM ciclo de cada, media de todos os passos dos dois lados.
   Grava oficina/passos.json. Tudo no tamanho da perna (quadril ao tornozelo = 1) e em radianos; o pe pisa em u = 0..1 (do toque ate sair do chao) e voa em s = 0..1."""
import numpy as np, json, pathlib
A = pathlib.Path(__file__).resolve().parent; NP, NV, NC = 13, 17, 24
def ciclo(arq, vmin):
    d = np.load(A / 'gravacoes' / arq); P, c = d['posed_joints'].astype(float), d['foot_contacts'].astype(bool); FPS = 30; v = np.gradient(P[:, 0, 2]) * FPS; P0 = P[0]; perna = np.linalg.norm(P0[67] - P0[68]) + np.linalg.norm(P0[68] - P0[69]); at = np.arctan2; peso = lambda a, b: at(P[:, b, 1] - P[:, a, 1], P[:, b, 2] - P[:, a, 2]); chato, chato2 = [float(at(*(P0[b] - P0[a])[[1, 2]])) for a, b in ((69, 70), (70, 71))]
    o = dict(pisa=[], voa=[], corpo=[]); med = []
    for h, k, a, b, t, ss, e, w, F, X in ((67, 68, 69, 70, 71, 40, 41, 42, c[:, :3], 1), (72, 73, 74, 75, 76, 12, 13, 14, c[:, 3:], -1)):   # o braco e o do outro lado: vai junto com a perna
        th = peso(a, b) - chato; calc = P[:, a] + np.stack([th * 0, -P0[a, 1] * np.cos(th) - .05 * np.sin(th), P0[a, 1] * np.sin(th) - .05 * np.cos(th)], 1)   # o calcanhar nao vem na gravacao: sai do tornozelo e da sola
        chao = F.any(1) | np.stack([(np.linalg.norm(np.gradient(q, axis=0), axis=1) * FPS < .16) & (q[:, 1] < y0 + .035) for q, y0 in ((P[:, b], P0[b, 1]), (P[:, t], P0[t, 1]), (calc, 0.))], 1).any(1); chao = np.convolve(np.pad(chao.astype(int), 1, mode='edge'), np.ones(3), 'valid') > 1; toca = np.where(chao[1:] & ~chao[:-1])[0] + 1; sola, ponta = peso(a, b) - chato, peso(b, t) - chato2 - (peso(a, b) - chato)
        for t0, t2 in zip(toca[:-1], toca[1:]):
            if v[t0:t2].min() < vmin: continue
            t1 = t0 + int(np.argmin(chao[t0:t2 + 1])); V = (P[t2, 0, 2] - P[t0, 0, 2]) / (t2 - t0) * FPS; T = np.arange(len(P)); pega = lambda q, x: np.interp(x, T, q); u, s, f = np.linspace(t0, t1, NP), np.linspace(t1, t2, NV), np.linspace(t0, t2, NC + 1); q = P[:, a, 2]; x0, x1 = pega(q, t1), pega(q, t2)
            med.append((V / perna, (t2 - t0) / FPS, (t1 - t0) / (t2 - t0), (P[t0, a, 2] - P[t0, 0, 2]) / perna)); o['pisa'].append(np.stack([pega(sola, u), pega(ponta, u)])); o['voa'].append(np.stack([pega(sola, s), pega(ponta, s), (pega(q, s) - x0) / (x1 - x0), (pega(P[:, a, 1], s) - P0[a, 1]) / perna]))
            br, an = P[:, e] - P[:, ss], P[:, w] - P[:, e]; bac = P[:, 67] - P[:, 72]; omb = P[:, 12] - P[:, 40]; tr = P[:, 4] - P[:, 1]
            o['corpo'].append(np.stack([(pega(P[:, 0, 1], f) - P0[0, 1]) / perna, X * (pega(P[:, 0, 0] - np.polyval(np.polyfit(T[t0:t2], P[t0:t2, 0, 0], 1), T), f)) / perna, pega(at(br[:, 2], -br[:, 1]), f), pega(np.arccos((br * an).sum(1) / np.linalg.norm(br, axis=1) / np.linalg.norm(an, axis=1)), f), X * pega(at(bac[:, 2], bac[:, 0]), f), X * pega(at(omb[:, 2], omb[:, 0]), f), pega(at(tr[:, 2], tr[:, 1]), f), pega(at((P[:, 6] - P[:, 5])[:, 2], (P[:, 6] - P[:, 5])[:, 1]) - at((P0[6] - P0[5])[2], (P0[6] - P0[5])[1]), f)]))
    def volta(q):   # o ciclo acaba EXATAMENTE onde comecou (dono 21:27, 'rollbacks'): tira o que a pessoa derivou de um passo ao outro e fica so com o balanco que se repete
        q = np.mean(q, 0); q = q[:, :-1] - (q[:, -1:] - q[:, :1]) * (np.arange(NC) / NC - .5); F = np.fft.rfft(q, axis=1); F[:, 6:] = 0; return np.round(np.fft.irfft(F, NC, axis=1), 4).tolist()
    m = np.mean(med, 0); print(arq, len(med), 'passos | velocidade', m[0].round(2), 'pernas/s | ciclo', m[1].round(3), 's | no chao', m[2].round(2), '| toca a frente', m[3].round(2)); r = lambda q: np.round(np.mean(q, 0), 4).tolist()
    return dict(vel=round(m[0], 4), ciclo=round(m[1], 4), chao=round(m[2], 4), toca=round(m[3], 4), pisa=r(o['pisa']), voa=r(o['voa']), corpo=volta(o['corpo']))
if __name__ == '__main__': (A / 'oficina/passos.json').write_text(json.dumps(dict(anda=ciclo('reto.npz', .7), corre=ciclo('corre.npz', 2.2)), separators=(',', ':')))
