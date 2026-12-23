"""A STELLA DE COSTAS, EM PECAS, NO QUARTO (dono 23/12 10:10: "Pq nao usou a Stella?"). O esqueleto gravado e solido (hitbox.py) manda; as partes pintadas dela acompanham, na camera do quarto.
As partes sao do Flow, inteiras: costas34d-partes.png (corpo) e costas-cabecas.png (cabeca com o cabelo, dos dois lados; a lua so existe no lado esquerdo dela). O corpo virado para a esquerda e o mesmo desenho espelhado.
   python3 costas.py gravacoes/janela-solida.npz saida.mp4 [quadros,separados,por,virgula -> .png]"""
import sys, pathlib, math, cv2, numpy as np, skia
A = pathlib.Path(__file__).resolve().parent; sys.path[:0] = [str(A.parent / 'isola'), str(A)]
import partes as PA, sala as S, boneco as BO; from ossos_modelo import Peca, sm; from pontas import M, C, f as FOCO
U = .518 / 1.45; un = lambda v: v / max(np.linalg.norm(v), 1e-9); f32 = np.float32
NOMES = ['cabelo curto', 'cabelo solto', 'tronco', 'bracoE', 'bracoD', 'saia', 'pernaE', 'pernaD']   # a ordem na folha; os dois primeiros nao se usam: a cabeca vem inteira da outra folha
JUNTAS = dict(tronco=dict(ombroE=(35, 85), ombroD=(222, 82), cintE=(50, 292), cintD=(254, 292)), bracoE=[(145, 50), (100, 210), (55, 402), (35, 490)], bracoD=[(44, 50), (81, 225), (116, 422), (136, 515)], pernaE=[(72, 60), (62, 325), (54, 558), (134, 587)], pernaD=[(77, 60), (57, 335), (49, 578), (130, 606)])
PX = dict(tronco=.00095, braco=.00112, perna=.00112, saia=.00108, cabeca=.259 / 658)   # quantos metros dela vale um ponto de cada desenho (medido na figura inteira aprovada)
OSSOS = dict(bracoE=(12, 13, 14, 24), bracoD=(40, 41, 42, 52), pernaE=(67, 68, 69, 70), pernaD=(72, 73, 74, 75))
def carrega():   # as pecas dos dois lados: 'D' = virada para a direita (como na folha), 'E' = espelhada
    f = cv2.resize(cv2.imread(str(A / 'costas34d-partes.png')), None, fx=1.7, fy=1.7, interpolation=cv2.INTER_CUBIC); im = lambda c, a: np.dstack([c, a * 255]).clip(0, 255).astype(np.uint8); L = dict(zip(NOMES, [im(c, a) for *_, c, a in PA.recorta(f, 8)])); cab = [im(c, a) for *_, c, a in PA.recorta(cv2.resize(cv2.imread(str(A / 'costas-cabecas.png')), None, fx=2, fy=2, interpolation=cv2.INTER_CUBIC), 2)]; o = {}; t = L['tronco']; m = np.zeros(t.shape[:2], np.uint8); cv2.ellipse(m, (219, 110), (32, 74), -4, 0, 360, 1, -1); m[:, 250:] = 0; dentro = cv2.erode((t[..., 3] > 250).astype(np.uint8), np.ones((9, 9))); t[..., :3] = cv2.inpaint(t[..., :3].copy(), m * dentro, 5, cv2.INPAINT_TELEA)   # a cava da manga vira pano: quando o braco sai do lugar nao aparece buraco
    for n in ('pernaE', 'pernaD'): L[n][..., 3] = (L[n][..., 3] * np.clip((np.arange(L[n].shape[0]) - 70) / 30, 0, 1)[:, None]).astype(np.uint8)   # o corte de cima da coxa fica sempre dentro da saia
    for lado in 'DE':
        for n in NOMES[2:]:
            i = L[n]; w = i.shape[1]; j = JUNTAS.get(n); nn = n
            if lado == 'E':
                i = i[:, ::-1].copy(); troca = lambda k: k[:-1] + dict(D='E', E='D')[k[-1]] if k[-1] in 'DE' else k; nn = troca(n); j = {troca(k): (w - 1 - x, y) for k, (x, y) in j.items()} if isinstance(j, dict) else [(w - 1 - x, y) for x, y in j] if j else None
            p = margem(i); o[lado, nn] = (p, j if j is None or isinstance(j, dict) else np.array(j, float), w)
        o[lado, 'cabeca'] = (margem(cab[lado == 'E'], 24), np.array([(533, 650) if lado == 'D' else (367, 650)], float), cab[lado == 'E'].shape[1])
    o['E', 'bracoD'] = o['D', 'bracoD']   # virada para a mesa, as duas maos apoiam com o dorso para cima
    return o
def margem(i, passo=12): q = np.zeros((i.shape[0] + 8, i.shape[1] + 8, 4), np.uint8); q[4:-4, 4:-4] = i; p = Peca(q, passo); p.p = p.p - 4; return p
def tela(P): q = (np.asarray(P, float) - [0, 1, 0]) @ M; return np.stack([C[0] + FOCO * q[..., 0] / -q[..., 2], C[1] - FOCO * q[..., 1] / -q[..., 2]], -1)
def cadeia(p, J, Q, larg, mole=.22):   # uma peca comprida segue uma fila de juntas: cada osso gira e encurta sozinho; perto da junta ela se dobra num pedaco macio
    r = None; passou = 1.   # so vale o osso seguinte para quem ja passou de todas as juntas de antes
    for i in range(len(J) - 1):
        a, b, qa, qb = J[i], J[i + 1], Q[i], Q[i + 1]; L = np.linalg.norm(b - a); u, v = (b - a) / L, un(qb - qa); d = p - a; al, tr = d @ u / L, d @ [-u[1], u[0]]; o = qa + np.outer(al, qb - qa) + np.outer(tr * larg, [-v[1], v[0]])
        if r is None: r = o
        else: passou = passou * sm(-mole * 90, mole * 90, (p - a) @ un(a - J[i - 1]))[:, None]; r = r * (1 - passou) + o * passou
    return r
def ponta(Q, J, e, menos): m = np.linalg.norm(J[3] - J[2]) * e; v = Q[3] - Q[2]; return Q[2] + un(v) * np.clip(np.linalg.norm(v) * 1.35, menos * m, 1.05 * m)   # a mao e o pe tem tamanho certo: encurtam um pouco, nunca amassam
class Stella:
    def __init__(s): s.P = carrega(); s.cam = np.array([0, 1., 0])
    def junta(s, P, G):   # tudo o que o desenho precisa de um quadro da gravacao
        hq = (P[67] + P[72]) / 2; foge = lambda p: math.atan2(p[0], p[2]); rel = lambda v, p: (math.degrees(math.atan2(v[0], v[2]) - foge(p)) + 180) % 360 - 180; ex = P[67] - P[72] + P[12] - P[40]; frente = np.cross(ex, [0, 1., 0]); return hq, rel(frente, hq), rel(G[6] @ np.array([0, 0, 1.]), P[6])
    def pinta(s, P, G, na, k, lados, mola, baixo):   # devolve duas camadas: o que esta debaixo do tampo e o resto. k = pontos da imagem por ponto do quarto
        hq = (P[67] + P[72]) / 2; T = lambda p: na(p); px = lambda p: FOCO / np.linalg.norm(np.asarray(p) - s.cam) * k * U; corpo, cab = lados; pega = lambda n: s.P[corpo, n]; F = []; dist = lambda p: np.linalg.norm(p - s.cam)
        eixo = un(P[67] - P[72]); cint = hq * .52 + P[3] * .48; pe, J, w = pega('tronco'); A3 = {'ombroE': P[12], 'ombroD': P[40], 'cintE': cint + eixo * .092 * U, 'cintD': cint - eixo * .092 * U}; e = px(cint) * PX['tronco']
        a = np.array([[*J[n], 1] for n in A3]); b = np.array([T(q) for q in A3.values()]); meio = a.mean(0); R = np.linalg.lstsq(a, b, rcond=None)[0]; tronco = lambda p: np.c_[p, np.ones(len(p))] @ R
        # a largura do tronco e a do desenho: a vista ja e a de tres quartos
        ux = R[0] / np.linalg.norm(R[0]); R[0] = ux * (.35 * np.linalg.norm(R[0]) + .65 * e); R[2] = b.mean(0) - meio[0] * R[0] - meio[1] * R[1]
        pecas = {}
        for l in 'ED':
            i = OSSOS['perna' + l]; pe, J, _ = pega('perna' + l); Q = np.array([T(P[x]) for x in i]); Q[3] = ponta(Q, J, px(P[i[2]]) * PX['perna'], .7); pecas['perna' + l] = (pe, cadeia(pe.p, J, Q, px(P[i[1]]) * PX['perna']))
            i = OSSOS['braco' + l]; pe, J, _ = pega('braco' + l); Q = np.array([T(P[x]) for x in i]); Q[3] = ponta(Q, J, px(P[i[2]]) * PX['braco'], .8); Q[0] = Q[0] * .4 + tronco(np.array([pega('tronco')[1]['ombro' + l]], float))[0] * .6; pecas['braco' + l] = (pe, cadeia(pe.p, J, Q, px(P[i[1]]) * PX['braco']))
        # a saia: presa na cintura, cai pela bacia e segue as coxas; o quanto segue cresce quando ela dobra o quadril
        pe, _, w = pega('saia'); x, y = pe.p[:, 0], pe.p[:, 1]; u = (y - 30) / 325; lat = (x - w / 2) * PX['saia']; r = sm(-.10, .10, lat)[:, None]; d = np.maximum(u, 0) * .345 * U; ate = .115 * U; c3 = cint + (cint - hq) * .02; desce = un(hq - cint); cam = {}
        for l, (h, j) in dict(E=(67, 68), D=(72, 73)).items(): t = un(P[j] - P[h]); fl = sm(.95, .35, -t[1]); dr = un(np.array([0, -1., 0]) * (1 - (.55 + .45 * fl)) + t * (.55 + .45 * fl)); cam[l] = c3 + np.outer(np.minimum(d, ate), desce) + np.outer(np.maximum(d - ate, 0), dr) - np.outer(np.maximum(-u, 0) * .345 * U, desce)
        c = tela(cam['E']) * (1 - r) + tela(cam['D']) * r; c0 = tela(np.zeros(3)); zero = T(np.zeros(3)); fl2 = np.array([c[:, 0] * k, c[:, 1] * k]).T + (zero - c0 * k); larg = px(cint); tan = tela(cam['E'] + 0) * 0
        for l, peso in (('E', 1 - r), ('D', r)):   # a largura e sempre atravessada ao pano: em pe, para os lados; sentada, por cima da coxa
            o_ = np.argsort(u); c_ = tela(cam[l]); a_ = np.array([np.interp(np.clip(u + s_, -.09, 1.), u[o_], c_[o_, z]) for s_ in (.16, -.16) for z in (0, 1)]).T; v_ = a_[:, :2] - a_[:, 2:]; tan = tan + peso * v_ / np.linalg.norm(v_, axis=1, keepdims=True).clip(1e-6)
        tan = tan / np.linalg.norm(tan, axis=1, keepdims=True).clip(1e-6); pecas['saia'] = (pe, fl2 + np.stack([lat * larg * tan[:, 1] + sm(.2, 1, u) * mola[1] * k, -lat * larg * tan[:, 0]], 1))
        pe, J, _ = pega('tronco'); pecas['tronco'] = (pe, tronco(pe.p))
        # a cabeca: gira com o pescoco; o cabelo comprido cai para o chao e chega depois
        pe, J, _ = s.P[cab, 'cabeca']; e = px(P[6]) * PX['cabeca'] * 1.02; o = T(P[6]); c = T(P[6] + G[6] @ np.array([0, .12, 0]) * U) - o; th = math.atan2(c[0], -c[1]) * .85; d = pe.p - J[0]; w = sm(-180, 420, d[:, 1]) ; an = th * (1 - w * .85); pecas['cabeca'] = (pe, o + e * np.stack([d[:, 0] * np.cos(an) - d[:, 1] * np.sin(an), d[:, 0] * np.sin(an) + d[:, 1] * np.cos(an)], 1) + np.stack([w ** 1.5 * mola[0], 0 * w], 1) * k)
        peito = dist((P[12] + P[40]) / 2); atras = [l for l in 'ED' if dist(P[OSSOS['braco' + l][1]]) * .5 + dist(P[OSSOS['braco' + l][2]]) * .5 > peito + .01 * U]; ord_ = sorted('ED', key=lambda l: -dist(P[OSSOS['perna' + l][1]])); mesa = [l for l in 'ED' if baixo(P[OSSOS['perna' + l][1]])]
        f1 = ['perna' + l for l in ord_ if l in mesa] + (['saia'] if mesa else []); f2 = ['perna' + l for l in ord_ if l not in mesa]; tr = ['braco' + l for l in atras]; f2 = (tr + f2 if not mesa else f2) + ([] if mesa else ['saia']); f2 = (f2 if not mesa else f2 + tr) + ['tronco'] + ['braco' + l for l in 'ED' if l not in atras] + ['cabeca']; return [[pecas[n] for n in q] for q in (f1, f2)]
LUZ = np.array([.93, .95, .97])   # a luz do quarto, em BGR
def filme(arq, sai, quais=None, r=(444, 250, 1604, 902), fim=45):
    import subprocess; g = np.load(arq); P, G, cad = g['P'], g['G'], g['cad']; n = len(P); s = Stella(); q = S.Quarto(); q.acomoda('copo', 'Stella', 'as cores para desenhar', na_mesa=True); ve, guarda = q.ve, {}
    def visto():
        z = round(q.e['cadeira']['z'], 5)
        if z not in guarda: guarda.clear(); guarda[z] = ve()
        return guarda[z]
    q.ve = visto; L = [s.junta(P[i], G[i])[1:] for i in range(n)]; lado = lambda v: 'E' if v > 0 else 'D'; larg, alto = (r[2] - r[0]), (r[3] - r[1]); K = BO.K
    cabx = tela(P[:, 6])[:, 0]; bacx = tela((P[:, 67] + P[:, 72]) / 2)[:, 0]; mola = np.zeros((n, 2))
    for c, (x, fr, am, gan) in enumerate(((cabx, 1.3, .3, -3.2), (bacx, 2., .35, -1.6))):   # o cabelo e a saia chegam depois do corpo
        v = np.gradient(x); a = b = 0.; w = 2 * math.pi * fr
        for i in range(n):
            for _ in range(4): b += (w * w * (gan * v[i] - a) - 2 * am * w * b) / 120; a += b / 120
            mola[i, c] = a
    ff = None if quais else subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s {larg}x{alto} -r 30 -i - -c:v libx264 -crf 15 -preset veryfast -pix_fmt yuv420p -movflags +faststart {sai}'.split(), stdin=subprocess.PIPE); fotos = []
    for i in quais or range(n):
        q.e['cadeira']['z'] = float(cad[i]); f, mesa, enc, na, baixo = BO.palco(P[i], q, r); H, W = f.shape[:2]
        for nivel, pecas in enumerate(s.pinta(P[i], G[i], na, K, (lado(L[i][0]), lado(L[i][1])), mola[i], baixo)):
            if not pecas: continue
            sup = skia.Surface(W, H); cv = sup.getCanvas(); cv.clear(0); [p.desenha(cv, pt) for p, pt in pecas]; im = sup.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType, alphaType=skia.kPremul_AlphaType).astype(f32); v = 1 - enc if nivel else (1 - mesa) * (1 - enc); f = f * (1 - im[..., 3:] / 255 * v) + im[..., :3] * f32(LUZ) * v
        o = cv2.resize(f.clip(0, 255).astype(np.uint8), (larg, alto), interpolation=cv2.INTER_AREA)
        if ff: ff.stdin.write(o.tobytes()); ultimo = o
        else: fotos.append(o)
    if ff: [ff.stdin.write(ultimo.tobytes()) for _ in range(fim)]; ff.stdin.close(); ff.wait()
    else: cv2.imwrite(sai, np.vstack([np.hstack((fotos + [fotos[0] * 0] * 3)[j:j + 3]) for j in range(0, len(fotos), 3)]))
if __name__ == '__main__': filme(sys.argv[1], sys.argv[2], [int(v) for v in sys.argv[3].split(',')] if len(sys.argv) > 3 else None)
