"""O QUARTO DELA, DE VERDADE (dono 23/12 08:44: "As coisas tem memoria: O caderno como ela deixou, os livros onde ela guardou, a cadeira e a mesa na posicao que ela deixou, literalmente como um quarto de verdade").
UM lugar so para como o quarto ESTA. Nada volta sozinho: so muda quando alguem mexe, e fica escrito quem, quando e por que. Daqui leem todos: o desenho (`ve`), a hitbox (`corpos`) e os jeitos do corpo (modelo/jeitos.py).
Uma mudanca que o quarto nao deixa (dois corpos no mesmo lugar, coisa no ar) e recusada.
As coisas em outro estado (cama aberta, caderno fechado, cadeira virada...) sao pinturas do Flow encaixadas no quarto: desenhos/quarto/estados/encaixa.py.
   python3 sala.py saida.jpg [quarto.json]      -> o quarto como esta"""
import sys, json, time, copy, pathlib, cv2, numpy as np
A = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(A))
from pontas import tela, D, M, f as FOCO
import estante as ES
from fisica import FIXOS
from corpos import CORPOS
f32 = np.float32; H, W = 902, 1604; Z = np.load(D / 'quarto/pecas.npz')
# ---- a sala: tudo no lugar menos a cadeira e o lapis, que sao pecas
def peca(T, n, d=None, tudo=True):
    a = Z[n + '.a'].astype(f32)[..., None]; c, s = Z[n + '.cor'].astype(f32), Z[n + '.s'].astype(f32); x, y = int(Z[n + '.x']), int(Z[n + '.y']); h, w = a.shape[:2]
    if d is None: r = np.s_[y:y + h, x:x + w]; T[r] = T[r] * s * (1 - a) + c * a; return a
    I = np.zeros((H, W, 4), f32); Q = np.ones((H, W, 3), f32); I[y:y + h, x:x + w] = np.dstack([c * a, a]); Q[y:y + h, x:x + w] = s; q = cv2.warpAffine(I, f32(d), (W, H), flags=cv2.INTER_LINEAR); Q = cv2.warpAffine(Q, f32(d), (W, H), borderValue=(1, 1, 1)); T *= Q * (1 - q[..., 3:]); T += q[..., :3]; return q[..., 3]
T0 = Z['fundo'].astype(f32).copy()
for n in Z['nomes']:
    if n not in ('sentada', 'copo', 'cadeira', 'lapis'): peca(T0, n)
R = cv2.imread(str(A / 'R.png')).astype(f32); k = np.zeros((H, W), np.uint8)
for n in ('cadeira', 'lapis'): x, y = int(Z[n + '.x']), int(Z[n + '.y']); h, w = Z[n + '.a'].shape; k[y:y + h, x:x + w] = 1
k = cv2.GaussianBlur(cv2.dilate(k, np.ones((9, 9))).astype(f32), (0, 0), 3)[..., None]; T0 = R * (1 - k) + T0 * k   # so onde elas estavam aparece o que ha atras
def cor_do_tapete(T):   # o tapete que a cadeira escondia veio com manchas coloridas: guarda o claro e o escuro dele e pega a cor do tapete a vista
    t = np.zeros((H, W), np.uint8); cv2.fillPoly(t, [np.int32(CORPOS['tapete'][1])], 1); x, y = int(Z['mesa.x']), int(Z['mesa.y']); h, w = Z['mesa.a'].shape; t[y:y + h, x:x + w][Z['mesa.a'][:min(h, H - y)] > .02] = 0; L = cv2.cvtColor((T / 255).clip(0, 1).astype(f32), cv2.COLOR_BGR2LAB); fora, dentro = (t > 0) & (k[..., 0] < .02), (t > 0) & (k[..., 0] >= .02)
    m = cv2.GaussianBlur(dentro.astype(f32), (0, 0), 1.2)[..., None]; N = L.copy(); [N.__setitem__((..., c), np.polyval(np.polyfit(L[..., 0][fora], L[..., c][fora], 2), L[..., 0]).astype(f32)) for c in (1, 2)]; return T * (1 - m) + cv2.cvtColor(N, cv2.COLOR_LAB2BGR) * 255 * m
T0 = cor_do_tapete(T0)
c0 = np.array([.80, 0, -.70])
def onde_cadeira(d, dx=0.):   # para tras no chao = para baixo e para a direita na tela, e um tico maior
    a, b = tela(c0), tela(c0 + [dx, 0, d]); e = (tela(c0 + [dx + .1, 0, d])[0] - b[0]) / (tela(c0 + [.1, 0, 0])[0] - a[0]); return [[e, 0, b[0] - e * a[0]], [0, e, b[1] - e * a[1]]]
def lapis():   # onde ela o largou, atras do caderno
    x, y = 917 - 0, 756; a, e = np.deg2rad(43), .74; c, s = np.cos(a) * e, np.sin(a) * e; u, v = 922., 736.; return [[c, -s, 974 - c * u + s * v], [s, c, 660 - s * u - c * v]]
_l = Z['lapis.cor'].astype(f32); _p = ((_l[..., 2] > _l[..., 0] * 1.5) & (_l[..., 2] > 70) & (Z['lapis.a'] > .5)).astype(np.uint8); _p = cv2.morphologyEx(cv2.morphologyEx(_p, cv2.MORPH_OPEN, np.ones((3, 3))), cv2.MORPH_CLOSE, np.ones((7, 7))); _q, _r, _t, _ = cv2.connectedComponentsWithStats(_p); _p = cv2.dilate((_r == 1 + _t[1:, 4].argmax()).astype(np.uint8), np.ones((5, 5)))
Z = dict(Z); Z['lapis.a'] = Z['lapis.a'] * cv2.GaussianBlur(_p.astype(f32), (0, 0), .7); Z['lapis.s'] = np.ones_like(Z['lapis.s'])   # so o lapis, sem o risco do caderno que veio junto
_e = np.array([(888, 842), (894, 836.5), (984, 794.5), (992, 792.5), (1006, 793), (1009, 783), (1015.5, 770.5), (1023, 764.5), (1050, 754), (1078, 741), (1100, 729), (1117, 714.8), (1122, 713.5), (1126.5, 717), (1126, 731), (1115, 765), (1106.5, 805), (1100, 848), (1094, 859), (1087.5, 867), (1094, 904), (1083, 904), (1077.5, 877.5), (1050, 886.5), (1008, 904), (978, 904), (940, 884), (927, 874), (914, 873), (903, 869), (899, 880), (896, 904), (882.5, 904), (885, 880), (889.5, 857), (886.5, 850)]) - [int(Z['cadeira.x']), int(Z['cadeira.y'])]
_g = np.zeros((4 * Z['cadeira.a'].shape[0], 4 * Z['cadeira.a'].shape[1]), np.uint8); cv2.fillPoly(_g, [np.round(_e * 4).astype(np.int32)], 255); _g = cv2.resize(cv2.GaussianBlur(_g, (0, 0), 2.4), Z['cadeira.a'].shape[::-1], interpolation=cv2.INTER_AREA).astype(f32) / 255
_k = cv2.inpaint(Z['cadeira.cor'].clip(0, 255).astype(np.uint8), (cv2.erode((Z['cadeira.a'] > .9).astype(np.uint8) * (_g > .98).astype(np.uint8), np.ones((3, 3))) == 0).astype(np.uint8), 3, cv2.INPAINT_TELEA); Z['cadeira.cor'] = _k.astype(f32); Z['cadeira.a'] = _g   # o contorno dela desenhado liso, sem os farrapos da pintura

# ---- as pecas em outro estado, e os lugares onde se poe alguma coisa
EST = np.load(D / 'quarto/estados.npz'); E_ = .518 / 1.45   # um metro dela, no quarto
LUGARES = {'na mesa': (.24, (.53, .83), (-1., -.80)), 'na cama': (.125, (.10, .46), (-1.41, -1.22)), 'no chao': (0., (.2, 1.33), (-1.45, -.60)), 'em cima da estante': (ES.TOPO, (ES.FRENTE - .02, ES.FUNDO), (ES.ESQ, ES.DIR))}   # altura, de onde a onde (x), de onde a onde (z), medidos na pintura
PAGINAS = [f32([(777, 695), (840.6, 668.5), (897, 717.4), (836, 749.4)]), f32([(840.6, 668.5), (893.5, 644.8), (955.4, 690.4), (897, 717.4)])]   # os cantos das duas paginas do caderno aberto: em cima esq, em cima dir, embaixo dir, embaixo esq (como ELA le)
PES_VIRADA = [(.925, -.83), (1.073, -.835), (1.1, -.73), (.941, -.714)]
def chapa(P, y): r = np.array([(P[0] - 802) / FOCO, -(P[1] - 451.) / FOCO, -1]) @ M.T; return (np.array([0, 1., 0]) + r * ((y - 1) / r[1]))
def anda(c, dx, dz, y=0.):   # leva um desenho pelo quarto: do ponto c para c + (dx, dz), do tamanho que a distancia pede
    c = np.array([c[0], y, c[1]]); a, b = tela(c), tela(c + [dx, 0, dz]); e = (tela(c + [dx + .1, 0, dz])[0] - b[0]) / (tela(c + [.1, 0, 0])[0] - a[0]); return f32([[e, 0, b[0] - e * a[0]], [0, e, b[1] - e * a[1]]])
def poe(T, F, n, d=None):   # poe a peca n (do arquivo F) em cima do que ja esta: a sombra dela escurece, a cor dela cobre
    a, c, s = F[n + '.a'].astype(f32)[..., None], F[n + '.cor'].astype(f32), F[n + '.s'].astype(f32); x, y = int(F[n + '.x']), int(F[n + '.y']); h, w = a.shape[:2]
    if d is None: r = np.s_[y:y + h, x:x + w]; T[r] = T[r] * s * (1 - a) + c * a; return
    I, Q = np.zeros((H, W, 4), f32), np.ones((H, W, 3), f32); I[y:y + h, x:x + w] = np.dstack([c * a, a]); Q[y:y + h, x:x + w] = s; q = cv2.warpAffine(I, d, (W, H)); T *= cv2.warpAffine(Q, d, (W, H), borderValue=(1, 1, 1)) * (1 - q[..., 3:]); T += q[..., :3]
def camada(faz):   # qualquer coisa desenhada por cima vira uma peca so: o quanto deixa passar e o que acrescenta
    a, b = np.zeros((H, W, 3), f32), np.full((H, W, 3), 255., f32); faz(a); faz(b); return (b - a) / 255, a
# o quarto sem o que se mexe; a cama feita, a mesa e a estante entram como estao
VAZIO = Z['fundo'].astype(f32).copy(); [poe(VAZIO, Z, n) for n in ('planta', 'livros-esquerda', 'pilha-vermelha', 'livros-direita', 'caixa', 'livros-de-pe', 'pilha-verde', 'plantinha')]
_c = Z['mesa.a'].shape
def completa():   # as pecas foram recortadas com furinhos: onde o quarto montado nao da a pintura, a peca daquele lugar ganha o pedaco que falta
    T = VAZIO.copy(); poe(T, Z, 'cama'); poe(T, Z, 'mesa'); poe(T, Z, 'caderno'); d = (np.abs(cv2.GaussianBlur(T, (0, 0), .8) - cv2.GaussianBlur(T0, (0, 0), .8)).max(2) > 12).astype(np.uint8); d = cv2.dilate(cv2.morphologyEx(d, cv2.MORPH_OPEN, np.ones((2, 2))), np.ones((5, 5))); cv2.fillConvexPoly(d, np.int32([(712, 690), (965, 597), (1093, 684), (831, 803)]), 0); m = cv2.GaussianBlur(d.astype(f32), (0, 0), .7)
    for n in ('cama', 'mesa'):
        x, y = int(Z[n + '.x']), int(Z[n + '.y']); h, w = Z[n + '.a'].shape; r = np.s_[y:y + h, x:x + w]; k = m[r][..., None]; a = Z[n + '.a'][..., None]; na = a + k * (1 - a); Z[n + '.cor'] = np.where(na > .01, (Z[n + '.cor'] * a * (1 - k) + T0[r] * k) / np.maximum(a * (1 - k) + k, .01), Z[n + '.cor']).astype(f32); Z[n + '.a'] = np.where(k > .001, a * (1 - k) + k, a)[..., 0].astype(f32); m[r] = 0
    VAZIO[:] = VAZIO * (1 - m[..., None]) + T0 * m[..., None]
completa()
def firmes():   # o que esta em cima da estante e nao sai do lugar: os dois aparadores e o vaso da plantinha (de onde a onde, na largura da estante)
    L = ES.mede(); z = lambda n: np.array([L[n].ponto(u) for u in ES.UN])[:, 2]; v = ES.em(1463, 598, 1, ES.TOPO)[2]; return {'o aparador da esquerda': (ES.ESQ, z('vermelho-alto').min() - .001), 'o aparador da direita': (z('rosa').max() + .001, ES.em(1307, 510, 1, ES.TOPO)[2]), 'a plantinha': (v - .035, v + .035)}
FIRMES = firmes()
def pagina_limpa():   # as duas paginas sem os risquinhos da pintura: o que esta escrito vem do caderno dela
    c = Z['caderno.cor'].astype(np.uint8).copy(); x, y = int(Z['caderno.x']), int(Z['caderno.y']); m = np.zeros(c.shape[:2], np.uint8)
    for q in PAGINAS: k = q - [x, y]; cv2.fillConvexPoly(m, np.int32(k.mean(0) + (k - k.mean(0)) * .82), 1)
    g = cv2.cvtColor(c, 6).astype(f32); r = ((cv2.GaussianBlur(g, (0, 0), 7) - g > 1.5) & (m > 0)).astype(np.uint8); return cv2.inpaint(c, cv2.dilate(r, np.ones((3, 3))), 4, cv2.INPAINT_TELEA)
CADERNO = {'caderno.x': Z['caderno.x'], 'caderno.y': Z['caderno.y'], 'caderno.a': Z['caderno.a'], 'caderno.s': Z['caderno.s'], 'caderno.cor': pagina_limpa()}
def contorno(F, n): c = cv2.convexHull(np.vstack(cv2.findContours((F[n + '.a'] > .5).astype(np.uint8), 0, 2)[0]))[:, 0] + [int(F[n + '.x']), int(F[n + '.y'])]; return [tuple(map(float, p)) for p in cv2.approxPolyDP(np.int32(c), 1.5, True)[:, 0]]
CONTORNO = {True: contorno(Z, 'caderno'), False: contorno(EST, 'caderno-fechado')}   # o caderno inteiro, com a capa e a grossura
def escreve(T, folha, q, d):   # o que ela escreveu ou desenhou (uma folha RGBA) deitado na pagina
    h, w = folha.shape[:2]; k = 4; H_ = cv2.getPerspectiveTransform(f32([(0, 0), (w, 0), (w, h), (0, h)]), f32(cv2.transform((q.mean(0) + (q - q.mean(0)) * .9)[None], d)[0]) * k); x0, y0 = np.floor(cv2.transform(q[None], d)[0].min(0)).astype(int) - 2; S = f32([[1, 0, -x0 * k], [0, 1, -y0 * k], [0, 0, 1]]); g = cv2.warpPerspective(f32(np.dstack([folha[..., :3] * (folha[..., 3:] / 255.), folha[..., 3] / 255.])), S @ H_, (150 * k, 130 * k), flags=cv2.INTER_AREA); g = cv2.resize(g, (150, 130), interpolation=cv2.INTER_AREA)
    r = np.s_[y0:y0 + 130, x0:x0 + 150]; T[r] = T[r] * (1 - g[..., 3:] * .92) + T[r] / 255 * g[..., :3] * .92
DEITADOS = {'vermelho': ((940, 653), (1002, 702)), 'laranja': ((952, 649), (1015, 697)), 'amarelo': ((963, 644), (1026, 691)), 'verde': ((974, 640), (1037, 687)), 'turquesa': ((984, 635), (1049, 682)), 'roxo': ((996, 630), (1060, 676))}   # onde cada lapis de cor fica deitado (quarto.py)
ENCOSTA = {'verde': -1, 'canela': 1}   # os livros inclinados da estante e para que lado se apoiam
# ---- a memoria
COMO_NASCEU = dict(mesa=dict(x=0., z=0.), cadeira=dict(x=0., z=0., para='a mesa'), cama=dict(esta='feita'), lapis=dict(onde='na mesa', x=0., z=0.), caderno=dict(aberto=True, x=0., z=0., pagina=1, folhas={}), copo=dict(na_mesa=False, x=0., z=0., fora={}), livros={}, noite=0., ela=dict(onde='sentada', x=.685, z=-.755), historia=[])
# mesa e cadeira: quanto sairam do lugar da pintura (x para a direita, z para nos) - o que esta na mesa vai junto com ela - cama: feita, aberta (ela acordou) ou sem nada (o cobertor foi lavar) - caderno.folhas: numero da pagina -> o desenho dela - x, z do lapis, do copo e de cada lapis de cor (copo.fora): quanto ela o tirou do lugar de costume
class Quarto:
    def __init__(s, arq=None):
        s.arq = pathlib.Path(arq) if arq else None; s.e = copy.deepcopy(COMO_NASCEU); s._est = None
        if s.arq and s.arq.exists(): [s.e.update({k: ({**s.e[k], **v} if isinstance(v, dict) and k != 'livros' else v)}) for k, v in json.loads(s.arq.read_text()).items()]
    def guarda(s):
        if s.arq: s.arq.write_text(json.dumps(s.e, ensure_ascii=False, indent=1))
    def muda(s, coisa, quem, porque, **novo):   # a unica porta: confere com as hitboxes, muda, escreve na historia e guarda
        antes = copy.deepcopy(s.e)
        if coisa.startswith('livro '): s.e['livros'][coisa[6:]] = novo if novo.get('onde') != 'no lugar dele' else None; s.e['livros'] = {k: v for k, v in s.e['livros'].items() if v}
        elif coisa == 'noite': s.e['noite'] = float(novo['quanto'])
        else: s.e[coisa].update(novo)
        nao = s.confere()
        if nao: s.e = antes; raise ValueError('o quarto nao deixa: ' + nao)
        s.e['historia'].append(dict(em=time.strftime('%Y-%m-%dT%H:%M:%S'), quem=quem, coisa=coisa, novo={k: v for k, v in novo.items() if k != 'folhas'}, porque=porque)); s.guarda(); return s
    def acomoda(s, coisa, quem, porque, **novo):   # ela quer por ali; se esta ocupado, poe no lugar livre mais perto (so quando nao cabe em lugar nenhum e que desiste)
        dono, qual = ('copo', coisa[6:]) if coisa.startswith('lapis ') else (coisa, None); por_que = None
        for r in np.arange(0, .16, .006):
            for a in np.linspace(0, 2 * np.pi, 1 if r == 0 else 20, False):
                v = dict(novo, x=float(novo.get('x', 0.) + r * np.cos(a)), z=float(novo.get('z', 0.) + r * np.sin(a)))
                try: s.muda(dono, quem, porque, **(dict(fora={**s.e['copo']['fora'], qual: v}) if qual else v)); return r
                except ValueError as x: por_que = por_que or x
        raise por_que
    # ---- os corpos, como estao agora
    def mesa(s): m = s.e['mesa']; return [(x + m['x'], z + m['z']) for x, z in ((.53, -1.), (.83, -1.), (.83, -.80), (.53, -.80))]
    def cadeira(s): c = s.e['cadeira']; return [(x + c['x'], z + c['z']) for x, z in (PES_VIRADA if c['para'] == 'a janela' else ((.606, -.823), (.742, -.823), (.742, -.69), (.606, -.69)))]
    def corpos(s): return {'cadeira': f32(s.cadeira()), 'mesa': f32(s.mesa())}   # os que se mexem, do jeito que a fisica pede (`soltos`)
    def na_mesa(s, L=None):   # tudo o que esta em cima da mesa e o pedaco de tampo que cada coisa ocupa (sem contar quanto a mesa andou)
        p2 = lambda *P: [chapa(p, .24)[[0, 2]] for p in P]; risco = lambda a, b, g=3: p2((a[0], a[1] - g), (a[0], a[1] + g), (b[0], b[1] - g), (b[0], b[1] + g)); vai = lambda P, v: f32([p + [v.get('x', 0.), v.get('z', 0.)] for p in P]); c, l, k = s.e['caderno'], s.e['lapis'], s.e['copo']
        o = {'o caderno': vai(p2(*CONTORNO[c['aberto']]), c)}
        if l['onde'] != 'na mao': o['o lapis'] = vai(risco((888, 751), (956, 719)) if l['onde'] == 'na mesa' else risco((947, 648), (1000, 672)), l)
        if k['na_mesa']: m = chapa((853.7, 650), .24)[[0, 2]]; r = abs(chapa((873, 650), .24)[0] - m[0]); o['o copo'] = vai([m + r * np.array([np.cos(a), np.sin(a)]) for a in np.linspace(0, 2 * np.pi, 12, False)], k); o.update({'o lapis ' + n: vai(risco(*DEITADOS[n]), v) for n, v in k['fora'].items()})
        for n, v in s.e['livros'].items():
            if v['onde'] == 'na mesa': B = s.livro(n, L, False); o['o livro ' + n] = f32([B.ponto(u)[[0, 2]] for u in ES.UN])
        return o
    def livro(s, n, L=None, com_mesa=True):   # a caixa do livro n onde ela o deixou (None = esta na mao dela)
        L = L or (s._est.L if s._est else ES.mede()); B = L[n]; v = s.e['livros'].get(n)
        if not v:
            if n in ENCOSTA and s.e['livros']:   # o apoio saiu: ele escorrega ate encostar no proximo
                for k in range(60):
                    q = B.outro((0, 0, ENCOSTA[n] * .0015)); a = np.array([q.ponto(u) for u in ES.UN])
                    if a[:, 2].min() < ES.L1 or a[:, 2].max() > ES.L2 or any(m != n and m not in s.e['livros'] and ES.bate(q, C) for m, C in L.items()): break
                    B = q
            return B
        if v['onde'] == 'na mao': return None
        y = LUGARES[v['onde']][0]; q = B.outro(inclina=v.get('inclina', 0.) - (B.inclina if 'inclina' not in v else 0), vira=v.get('vira', 0.)); k = np.array([q.ponto(u) for u in ES.UN]); m = s.e['mesa'] if v['onde'] == 'na mesa' and com_mesa else dict(x=0., z=0.); meio = (k.min(0) + k.max(0)) / 2; q.p = q.p + [v['x'] + m['x'] - meio[0], y - k[:, 1].min(), v['z'] + m['z'] - meio[2]]; return q
    def confere(s):   # '' = pode; senao, por que nao
        cruza = lambda A_, B_: cv2.intersectConvexConvex(f32(cv2.convexHull(f32(A_)))[:, 0] * 1000, f32(cv2.convexHull(f32(B_)))[:, 0] * 1000)[0] > 12.   # em mil: um encostar de nada nao conta
        mz, cd = s.mesa(), s.cadeira(); fixo = {n: P for n, P in FIXOS.items() if n not in ('mesa', 'cadeira')}
        if not s.e['cadeira']['para'] in ('a mesa', 'a janela') or s.e['cama']['esta'] not in ('feita', 'aberta', 'sem nada'): return 'nao existe esse jeito'
        for n, P in fixo.items():
            for q, A_ in (('a mesa', mz), ('a cadeira', cd)):
                if cruza(A_, P): return '%s bateria em: %s' % (q, n)
        if any(x < .17 or x > 1.42 or z < -1.49 for x, z in mz + cd): return 'nao ha chao ali'
        if s.e['cadeira']['para'] == 'a mesa' and cd[0][1] < mz[2][1] - .05 and cd[0][0] < mz[1][0] and cd[1][0] > mz[0][0]: return 'a cadeira entraria na mesa'
        if s.e['cadeira']['para'] == 'a janela' and cruza(cd, mz): return 'a cadeira entraria na mesa'
        L = ES.mede() if s._est is None else s._est.L; T_ = {n: s.livro(n, L) for n in L}; mm = np.array([s.e['mesa']['x'], s.e['mesa']['z']]); nm = s.na_mesa(L); y, (x0, x1), (z0, z1) = LUGARES['na mesa']; k_ = list(nm)
        for a, A_ in nm.items():
            g = .014 if a == 'o copo' else -.012   # o que pode tombar fica 4 cm para dentro da beirada (dono 22/12 05:48: "o copo ta na borda quase caindo da mesa")
            if A_[:, 0].min() < x0 + g or A_[:, 0].max() > x1 - g or A_[:, 1].min() < z0 + g or A_[:, 1].max() > z1 - g: return a + ' cairia da mesa'
            for b in k_[k_.index(a) + 1:]:
                if cruza(A_, nm[b]): return '%s ficaria em cima de: %s' % (a, b)
        for n in [n for n in s.e['livros'] if T_[n] is not None]:
            v = s.e['livros'][n]; k = np.array([T_[n].ponto(u) for u in ES.UN]); pe = k[:, [0, 2]]; y, (x0, x1), (z0, z1) = LUGARES[v['onde']]; d = mm if v['onde'] == 'na mesa' else 0
            meio = (pe.min(0) + pe.max(0)) / 2 - d; fora = (pe - d)
            if v['onde'] == 'no chao':
                if any(cruza(pe, P) for P in list(fixo.values()) + [cd]): return 'o livro %s bateria num movel' % n
            elif fora[:, 0].min() < x0 - .012 or fora[:, 0].max() > x1 + .012 or fora[:, 1].min() < z0 - .012 or fora[:, 1].max() > z1 + .012: return 'o livro %s cairia dali' % n
            if v['onde'] == 'em cima da estante':
                for f_, (a, b) in FIRMES.items():
                    if k[:, 2].min() < b and k[:, 2].max() > a: return 'o livro %s atravessaria %s' % (n, f_)
            for m, B in T_.items():
                if m != n and B is not None and ES.bate(T_[n], B): return 'o livro %s ficaria dentro do livro %s' % (n, m)
        return ''
    # ---- o desenho, como esta agora
    def ve(s):   # devolve (o quarto, o que a mesa e a cadeira tapam)
        e = s.e
        if s._est is None: s._est = ES.Estante(T0, x0=90)
        fora = {n: v['onde'] for n, v in e['livros'].items() if v['onde'] != 'em cima da estante'}; na_est = s._est.quadro({**{n: (None if n in fora else s.livro(n), 1.) for n in e['livros']}, **{n: (B, 1.) for n in ENCOSTA if n not in e['livros'] for B in (s.livro(n),) if np.abs(B.p - s._est.L[n].p).max() > .001}}).astype(f32); T = VAZIO.copy(); k = cv2.GaussianBlur((np.abs(na_est - T0).max(2) > .01).astype(f32), (0, 0), .6)[..., None]; T = T * (1 - k) + na_est * k
        poe(T, Z, 'cama')
        if e['cama']['esta'] != 'feita': poe(T, EST, 'cama-aberta' if e['cama']['esta'] == 'aberta' else 'cama-sem-nada')
        LUZ_ = {'na mesa': 1., 'na cama': .92, 'no chao': .86}
        def livros(T, onde, so_este=None):
            q = {n: (s.livro(n, None, so_este is None), LUZ_[onde]) for n, o in fora.items() if o == onde and so_este in (None, n)}
            if not q: return
            g = s._est.solto(q); so = np.zeros((H, W), f32)
            for B, _ in q.values(): p = np.array([B.ponto(u) for u in ES.UN]); p[:, 1] = p[:, 1].min(); h_ = cv2.convexHull(f32([tela(u + [-.012, 0, .004]) for u in p])); cv2.fillConvexPoly(so, np.int32(h_[:, 0] * 8), 1., cv2.LINE_AA, 3)
            T *= 1 - (cv2.GaussianBlur(so, (0, 0), 3.2) * .5 * (1 - g[..., 3]))[..., None]; T *= 1 - g[..., 3:]; T += g[..., :3]
        livros(T, 'na cama'); livros(T, 'no chao'); m = e['mesa']; dm = anda((.68, -.9), m['x'], m['z']); I = f32([[1, 0, 0], [0, 1, 0]])
        def a_mesa(T):   # do que esta longe para o que esta perto: o copo tapa o que fica atras dele
            poe(T, Z, 'mesa'); poe(T, EST, 'tampo'); c, l, p = e['caderno'], e['lapis'], e['copo']; nm = s.na_mesa()
            for n in sorted(nm, key=lambda n: -np.linalg.norm(nm[n].max(0) * [0, 1] + nm[n].mean(0) * [1, 0])):
                if n == 'o caderno':
                    d = anda((.68, -.9), c['x'], c['z'], .24); poe(T, CADERNO, 'caderno', d) if c['aberto'] else poe(T, EST, 'caderno-fechado', d)
                    for k, q in zip((c['pagina'] * 2 - 1, c['pagina'] * 2), PAGINAS):
                        if c['aberto'] and str(k) in c['folhas']: escreve(T, cv2.imread(str((s.arq.parent if s.arq else A) / c['folhas'][str(k)]), -1), q, d)
                elif n == 'o lapis': d = np.vstack([anda((.72, -.85), l['x'], l['z'], .24), [0, 0, 1]]); peca(T, 'lapis', (d @ (np.eye(3) if l['onde'] == 'na mesa' else np.vstack([lapis(), [0, 0, 1]])))[:2])
                elif n == 'o copo': o_copo(T, p, None)
                elif n.startswith('o lapis '): o_copo(T, p, n[8:])
                else: livros(T, 'na mesa', n[8:])
        if m['x'] or m['z']: k, a = camada(a_mesa); T = T * cv2.warpAffine(k, dm, (W, H), borderValue=(1, 1, 1)) + cv2.warpAffine(a, dm, (W, H))
        else: a_mesa(T)
        o = np.zeros((H, W), f32); o[int(Z['mesa.y']):int(Z['mesa.y']) + _c[0], int(Z['mesa.x']):int(Z['mesa.x']) + _c[1]] = Z['mesa.a']; oc = cv2.warpAffine(o, dm, (W, H)); c = e['cadeira']
        if c['para'] == 'a janela':
            d = anda((1.01, -.77), c['x'], c['z']); so = np.zeros((H, W), f32); cv2.fillConvexPoly(so, np.int32([tela([x + c['x'] - .03, 0, z + c['z'] + .01]) for x, z in PES_VIRADA]), 1.); T *= 1 - (cv2.GaussianBlur(so, (0, 0), 9) * .42)[..., None]; poe(T, EST, 'cadeira-virada', d)
        else: peca(T, 'cadeira', onde_cadeira(c['z'], c['x']))
        return (T * (1 - e['noite'] + e['noite'] * NOITE) if e['noite'] else T).clip(0, 255), oc
NOITE = cv2.GaussianBlur(cv2.medianBlur(cv2.resize(Z['noite'].astype(f32), (W // 4, H // 4), interpolation=cv2.INTER_AREA), 5), (0, 0), 9); NOITE = cv2.resize(NOITE, (W, H), interpolation=cv2.INTER_CUBIC)   # a noite e so luz: o contorno dos moveis, que vinha junto da pintura, sai
def o_copo(T, p, qual):   # o copo com os lapis de cor que estao nele (qual=None), ou um que ela deixou deitado; as pinturas sao as de quarto.py
    import os; antes = os.getcwd(); os.chdir(A.parent); sys.path.insert(0, str(A.parent))
    try: import quarto as QT
    finally: os.chdir(antes)
    anda2 = lambda px, v: tela(chapa(px, .24) + [v.get('x', 0.), 0, v.get('z', 0.)]) - px
    if qual is None: d = anda2(np.array([853.7, 648.]), p); QT.copo(T, -98 + d[0], 30 + d[1], 1., {}, [n for n in QT.LAPIS if n not in p['fora']])
    else: g, ag = QT.LAPIS[qual][4:6]; g = np.array(g, float); x, y = g + anda2(g, p['fora'][qual]); QT.poe_som(T, qual, x - .8, y + 2.6, ag, .42, 1.); QT.poe_lapis(T, qual, x, y, ag, 1.)
if __name__ == '__main__': cv2.imwrite(sys.argv[1], Quarto(sys.argv[2] if len(sys.argv) > 2 else None).ve()[0].clip(0, 255).astype(np.uint8), [1, 94])
