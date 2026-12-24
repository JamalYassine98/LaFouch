"""O CORPO INTEIRO DELA E OS MOVEIS SAO SOLIDOS (dono 23/12 09:48: "se precisa corrigir e pq a hitbox nao esta funcionando, lembre-se o corpo inteiro dela tem hitbox alem dos objetos").
Aqui a hitbox AGE: em cada quadro da gravacao, tudo o que entra num movel, no chao ou nela mesma e empurrado para fora antes de o quadro existir. O osso guarda a medida: o cotovelo e o joelho se reajustam.
O corpo sao as bolas de boneco.corpo(); os moveis, as medidas de isola/fisica.py e do quarto como ele esta (isola/sala.py)."""
import sys, pathlib, numpy as np; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / 'isola')); import fisica as F
U = .518 / 1.45; un = lambda v: v / max(np.linalg.norm(v), 1e-9)
TAMPO, ASSENTO = (.205, .24), .135; ALTO = {'estante': .1463, 'cama': .12, 'vaso': .12}
def encosto(q): c = np.array(q.cadeira(), float); u = un(c[2] - c[1]); return poli([c[3], c[2], c[2] + u * .02, c[3] + u * .02]), ASSENTO, .305   # as costas da cadeira: uma tabua fina, do assento ate 85 cm (medida na pintura)
MEMBROS = {'mE': (12, 13, 14, 26), 'mD': (40, 41, 42, 54), 'pE': (67, 68, 69, 70), 'pD': (72, 73, 74, 75)}   # ombro, cotovelo, pulso, mao · quadril, joelho, tornozelo, ponta do pe
PARTES = {'braco': 0, 'antebraco': 1, 'mao': 2, 'coxa': 0, 'joelho': 0, 'canela': 1, 'meia': 1, 'pe': 2}
TRONCO = ('barriga', 'quadril', 'ombros', 'pescoco', 'cabelo', 'rosto')
def par(a, b):   # estas duas partes dela podem se encontrar? (as vizinhas de osso nao contam)
    A, B = a.split(), b.split()
    if len(A) == 1: return False
    if len(B) == 1: return A[0] in ('antebraco', 'mao') and b != 'nariz' or A[0] == 'braco' and b in ('barriga', 'quadril')
    if A[1] == B[1]: return A[0] in ('antebraco', 'mao') and B[0] in ('coxa', 'joelho', 'canela')
    return a < b or (A[0] in ('antebraco', 'mao') and B[0] in ('coxa', 'joelho', 'canela'))
def poli(o):   # um movel visto de cima: as beiradas, com o lado de fora
    o = np.array(o, float); c = o.mean(0); r = []
    for i in range(len(o)): d = np.roll(o, -1, 0)[i] - o[i]; n = un(np.array([d[1], -d[0]])); r.append((n if n @ (o[i] - c) > 0 else -n, o[i]))
    return r
def caixa(P, r, L, y0, y1):   # bolas (n,3) contra um movel: quanto cada uma entrou, e por onde sai mais perto
    s = np.stack([r - (P[:, [0, 2]] - o) @ n for n, o in L] + [y1 - P[:, 1] + r] + ([P[:, 1] + r - y0] if y0 > 0 else []), 1); i = s.argmin(1); D = np.array([[n[0], 0, n[1]] for n, _ in L] + [[0, 1., 0]] + ([[0, -1., 0]] if y0 > 0 else [])); return s[np.arange(len(P)), i], D[i]
def contatos(B, q, senta):   # tudo o que esta dentro de alguma coisa agora: (parte, com o que, quanto, para onde sai, onde no osso)
    N = {n: (np.array([b[0] for b in g[::4]]), np.array([b[1] for b in g[::4]])) for n, g in B.items() if n not in ('nariz', 'lua')}; o = []; m = q.mesa(); L = [('tampo da mesa', poli(m), *TAMPO)] + [(k, poli(F.FIXOS[k]), 0, h) for k, h in ALTO.items()] + [('cadeira', poli(q.cadeira()), 0, ASSENTO), ('encosto', *encosto(q))]
    def poe(n, com, d, D): i = int(np.argmax(d)); d[i] > 1e-5 and o.append((n, com, float(d[i]), D[i], i * 4 / 29))
    for n, (P, r) in N.items():
        for k, l, y0, y1 in L:
            if not (k == 'cadeira' and senta): poe(n, k, *caixa(P, r, l, y0, y1))
        poe(n, 'chao', r - .012 * U - P[:, 1], np.tile([0, 1., 0], (len(P), 1)))
        for p in m: e = P[:, [0, 2]] - p; w = np.linalg.norm(e, axis=1); poe(n, 'pe da mesa', np.where(P[:, 1] - r < TAMPO[0], r + .006 - w, -1), np.c_[e[:, 0], 0 * w, e[:, 1]] / w[:, None].clip(1e-6))
        for n2, (P2, r2) in N.items():
            if n != n2 and par(n, n2): e = P[:, None] - P2[None]; w = np.linalg.norm(e, axis=2); d = r[:, None] + r2[None] - w - (9. * (np.arange(len(P)) * 4 / 29 < .45)[:, None] if n[:4] == n2[:4] == 'coxa' else 0); j = d.argmax(1); k = np.arange(len(P)); poe(n, n2, d[k, j], e[k, j] / w[k, j][:, None].clip(1e-6))
    return o
def macio(x, s): k = np.exp(-.5 * (np.arange(-3 * s, 3 * s + 1) / s) ** 2); k /= k.sum(); return np.stack([np.convolve(np.pad(c, 3 * s, mode='edge'), k, 'valid') for c in x.T], 1)
def leva(a, b): a, b = un(a), un(b); v = np.cross(a, b); s = np.linalg.norm(v); k = v / max(s, 1e-9); K = np.array([[0, -k[2], k[1]], [k[2], 0, -k[0]], [-k[1], k[0], 0]]); return np.eye(3) + s * K + (1 - a @ b) * K @ K
LIMITE = dict(cotovelo=145., joelho=140., pulso=55., tornozelo=(55., 120.))   # ate onde cada junta de uma pessoa dobra
def liga(P, G, pai):   # os LIGAMENTOS: quem passa do limite volta para ele, e leva junto tudo o que vem depois
    P, G = P.copy(), G.copy(); n = len(P); conta = {}
    for k, (o, j, t, m) in MEMBROS.items():
        for nome, (a, b, c) in ((('cotovelo' if k[0] == 'm' else 'joelho'), (o, j, t)), (('pulso' if k[0] == 'm' else 'tornozelo'), (j, t, m))):
            f = ramo(pai, b)
            for i in range(n):
                u, v = un(P[i, b] - P[i, a]), un(P[i, c] - P[i, b]); g = np.degrees(np.arccos(np.clip(u @ v, -1, 1))); L = LIMITE[nome]; lo, hi = L if isinstance(L, tuple) else (0., L); q = min(max(g, lo), hi)
                if abs(q - g) < .1: continue
                conta[nome, k[1]] = max(conta.get((nome, k[1]), 0), round(abs(q - g))); e = un(np.cross(u, v)); r = np.radians(q); al = u * np.cos(r) + np.cross(e, u) * np.sin(r); R = leva(v, al); w = P[i, b].copy(); P[i, f] = (P[i, f] - w) @ R.T + w; G[i, f] = R @ G[i, f]
    for i in range(n):   # pescoco, ombro e quadril: um cone em volta do tronco
        hq = (P[i, 67] + P[i, 72]) / 2; cima = un(P[i, 3] - hq); tras = un(np.cross(P[i, 40] - P[i, 12], cima))
        for nome, b, c, jeito, lim in (('pescoco', 4, 6, 'dobra', 45.), ('ombro E', 12, 13, 'tras', 50.), ('ombro D', 40, 41, 'tras', 50.), ('quadril E', 67, 68, 'tras', 25.), ('quadril D', 72, 73, 'tras', 25.)):
            v = un(P[i, c] - P[i, b])
            if jeito == 'dobra': u = un(P[i, 4] - P[i, 3]); g = np.degrees(np.arccos(np.clip(u @ v, -1, 1))); e = un(np.cross(u, v)); al = u * np.cos(np.radians(lim)) + np.cross(e, u) * np.sin(np.radians(lim))
            else: g = np.degrees(np.arcsin(np.clip(v @ tras, -1, 1))); w = un(v - (v @ tras) * tras); al = w * np.cos(np.radians(lim)) + tras * np.sin(np.radians(lim))
            if g > lim + .1: conta[nome] = max(conta.get(nome, 0), round(g - lim)); R = leva(v, al); f = ramo(pai, b); w = P[i, b].copy(); P[i, f] = (P[i, f] - w) @ R.T + w; G[i, f] = R @ G[i, f]
    return P, G, conta
def ergue(P, G, pai, desde, para, quase=.997):   # em pe ela fica reta: o quadril sobe ate a perna que apoia quase esticar (a gravacao, de gente grande, anda de joelho mole); o pe fica onde pisou
    P, G = P.copy(), G.copy(); n = len(P); alto = np.full(n, 1.); e = np.clip((np.arange(n) - para) / 20., 0, 1); e = (e * e * (3 - 2 * e))[:, None]; hq = (P[:, 67] + P[:, 72]) / 2; fr = (P[:, 70] - P[:, 69] + P[:, 75] - P[:, 74]) / 2; vai = ((P[:, 69] + P[:, 74]) / 2 + fr * .3 - hq) * [1, 0, 1] * e   # parada, o peso fica em cima dos pes
    for i in range(n):
        if np.linalg.norm(vai[i]) < 1e-5: continue
        alvo = {k: P[i, m[2]].copy() for k, m in MEMBROS.items() if k[0] == 'p'}; P[i] += vai[i]; [dobra(P, G, pai, i, MEMBROS[k][:3], al, P[i, MEMBROS[k][1]]) for k, al in alvo.items()]
    for h, j, t in ((67, 68, 69), (72, 73, 74)): A, B = np.linalg.norm(P[0, j] - P[0, h]), np.linalg.norm(P[0, t] - P[0, j]); d = P[:, h] - P[:, t]; alto = np.minimum(alto, np.sqrt(np.maximum(((A + B) * quase) ** 2 - d[:, 0] ** 2 - d[:, 2] ** 2, 0)) - d[:, 1])
    alto = np.clip(alto, 0, .06 * U); alto = np.array([alto[max(i - 5, 0):i + 6].min() for i in range(n)]); e = np.clip((np.arange(n) - desde + 12) / 24., 0, 1); alto = macio((alto * e * e * (3 - 2 * e))[:, None], 4)[:, 0]
    for i in range(n):
        if alto[i] < 1e-5: continue
        alvo = {k: P[i, m[2]].copy() for k, m in MEMBROS.items() if k[0] == 'p'}; P[i, :, 1] += alto[i]
        for k, al in alvo.items(): o, j, t, _ = MEMBROS[k]; dobra(P, G, pai, i, (o, j, t), al, P[i, j])
    return P, G, alto
def ramo(pai, j, _g={}):
    if j not in _g: _g[j] = [i for i in range(len(pai)) if (lambda f, x: f(f, x))(lambda f, x: x == j or (pai[x] >= 0 and f(f, pai[x])), i)]
    return _g[j]
def dobra(P, G, pai, i, osso, alvo, meio):   # leva a ponta do braco ou da perna ate o alvo sem mudar o tamanho dos ossos; a mao e o pe guardam para onde apontam
    o, j, t = osso; A, B = np.linalg.norm(P[i, j] - P[i, o]), np.linalg.norm(P[i, t] - P[i, j]); r = alvo - P[i, o]; D = float(np.clip(np.linalg.norm(r), abs(A - B) + .003, (A + B) * .998)); e = un(r); q = meio - P[i, o]; q = un(q - (q @ e) * e); h = (A * A + D * D - B * B) / (2 * A * D); todo = np.eye(3)
    for x, y, z in ((o, j, P[i, o] + e * A * h + q * A * np.sqrt(max(1 - h * h, 0))), (j, t, P[i, o] + e * D)): R = leva(P[i, y] - P[i, x], z - P[i, x]); f = ramo(pai, x); w = P[i, x].copy(); P[i, f] = (P[i, f] - w) @ R.T + w; G[i, f] = R @ G[i, f]; todo = R @ todo
    f = ramo(pai, t); w = P[i, t].copy(); P[i, f] = (P[i, f] - w) @ todo + w; G[i, f] = todo.T @ G[i, f]
def age(P, G, pai, quarto, senta, toque, voltas=16):   # P (quadros, 77, 3) no quarto; quarto(i) = o quarto naquele quadro; senta(i); toque = o encosto normal do corpo dela, {(parte, com o que): quanto}
    import boneco as BO; P, G = P.copy(), G.copy(); n = len(P)
    folga = lambda a, b: toque.get((a, b), 0.) + .004 * U; mede = lambda i: [(a, b, d - folga(a, b), D, t) for a, b, d, D, t in contatos(BO.corpo(P[i], G[i, 6]), quarto(i), senta(i)) if d > folga(a, b)]; M = [mede(i) for i in range(n)]; conta = [resumo(M)]
    for v in range(voltas):
        if not any(M): break
        c, p, cen = {k: np.zeros((n, 3)) for k in MEMBROS}, {k: np.zeros((n, 3)) for k in MEMBROS}, np.zeros((n, 3)); maior = lambda V, i, e: V.__setitem__(i, e) if np.linalg.norm(e) > np.linalg.norm(V[i]) else None
        for i in range(n):
            for a, b, d, D, t in M[i]:
                w = a.split(); e = D * (d + .002 * U)
                if len(w) == 1 or (w[0] == 'coxa' and t < .3): maior(cen, i, e * [1, 0, 1]); continue   # o tronco sai inteiro; maos e pes ficam onde estao
                k = ('m' if w[0] in ('braco', 'antebraco', 'mao') else 'p') + w[1]; f = PARTES[w[0]]; dois = len(b.split()) > 1; e = e * (.6 if dois else 1.)
                if f == 0: maior(c[k], i, e / max(t, .5))
                else: maior(p[k], i, e); f == 1 and maior(c[k], i, e * (1 - t * .5))
        if v < voltas - 5: s = 3 if v < 6 else 1; lisa = lambda V: macio(V, s) * 1.3; cen = lisa(cen); c = {k: lisa(x) for k, x in c.items()}; p = {k: lisa(x) for k, x in p.items()}   # primeiro empurra com suavidade no tempo; no fim so garante
        mexe = np.linalg.norm(cen, axis=1)
        for i in range(n):
            alvo = {k: P[i, m[2]].copy() for k, m in MEMBROS.items()}; meio = {k: P[i, m[1]].copy() for k, m in MEMBROS.items()}; P[i] += cen[i]
            for k, (o, j, t, m) in MEMBROS.items():
                if mexe[i] + np.linalg.norm(c[k][i]) + np.linalg.norm(p[k][i]) < 1e-6: continue
                dobra(P, G, pai, i, (o, j, t), alvo[k] + p[k][i], meio[k] + c[k][i])
        M = [mede(i) for i in range(n)]; conta.append(resumo(M))
    return P, G, conta
def resumo(M):   # o pior de cada encontro, em cm dela
    o = {}
    for i, m in enumerate(M):
        for a, b, d, *_ in m:
            if d / U * 100 > o.get((a, b), (0,))[0]: o[a, b] = (round(d / U * 100, 1), i)
    return dict(sorted(o.items(), key=lambda x: -x[1][0]))
def solta(arq, sai):   # a gravacao inteira de levantar e ir a janela, com tudo solido: guarda juntas, giros e onde a cadeira esta em cada quadro
    import json, boneco as BO, sala as S, jeitos as J, pathlib; Q = U * .73; A = pathlib.Path(__file__).resolve().parent; pai = json.load(open(A / 'gravacoes/ossos-pai.json')); q = S.Quarto(); q.acomoda('copo', 'Stella', 'as cores para desenhar', na_mesa=True); r = np.load(A / 'gravacoes/reto.npz'); toque = {}
    for i in range(0, 24, 4):   # em pe, parada: o encosto que o corpo dela ja tem
        P = r['posed_joints'][i].astype(float); B = BO.corpo((P - P[0] * [1, 0, 1]) * Q + [1.02, 0, -.8], r['global_rot_mats'][i][6])
        for a, b, d, *_ in contatos(B, q, False):
            if b in B: toque[a, b] = max(toque.get((a, b), 0), d)
    g = np.load(arq); P, G = g['posed_joints'].astype(float) * Q, g['global_rot_mats'].astype(float); P[:3], G[:3] = P[3], G[3]; F_, n, rec = J.fila(); T = [f for f, _ in F_]; H = (P[:, 67] + P[:, 72]) / 2; sobe = T[n - 3]
    cad = np.maximum.accumulate(np.clip(H[:T[4] + 1, 2] - H[0, 2], 0, rec)); cad = np.r_[cad, np.full(len(P) - len(cad), rec)]   # a cadeira vai com ela enquanto empurra
    def quarto(i): q.e['cadeira']['z'] = float(cad[i]); return q
    toque.update({(a, b): d for a, b, d, *_ in contatos(BO.corpo(P[sobe], G[sobe, 6]), quarto(sobe), False) if b == 'cadeira'})   # o quanto ela afunda no assento sentada
    P, G, fora = liga(P, G, pai); print('passava do limite (graus):', fora or 'nada'); P, G, alto = ergue(P, G, pai, T[n - 1], T[-2] - 8); print('em pe subiu ate %.1f cm' % (alto.max() / U * 100)); P, G, conta = age(P, G, pai, quarto, lambda i: i <= sobe, toque); np.savez_compressed(sai, P=P, G=G, cad=cad); return conta
if __name__ == '__main__':
    c = solta(*sys.argv[1:3]); print('entrava:', c[0]); print('sobrou:', c[-1] or 'nada')
