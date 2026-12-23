"""O QUARTO DELA, DE VERDADE (dono 23/12 08:44: "As coisas tem memoria: O caderno como ela deixou, os livros onde ela guardou, a cadeira e a mesa na posicao que ela deixou, literalmente como um quarto de verdade").
UM lugar so para como o quarto ESTA. Nada volta sozinho: so muda quando alguem mexe, e fica escrito quem, quando e por que. Daqui leem todos: o desenho (`ve`), a hitbox (`corpos`) e os jeitos do corpo (modelo/jeitos.py).
Uma mudanca que o quarto nao deixa (dois corpos no mesmo lugar, coisa no ar) e recusada.
   python3 sala.py saida.jpg [quarto.json]      -> o quarto como esta"""
import sys, json, time, copy, pathlib, cv2, numpy as np
A = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(A))
from pontas import tela, D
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

# ---- a memoria
E_ = .518 / 1.45   # um metro dela, no quarto
COMO_NASCEU = dict(cadeira=dict(x=0., z=0.), lapis=dict(onde='na mesa'), caderno=dict(onde='na mesa', aberto=True, pagina=1), livros={}, ela=dict(onde='sentada', x=.685, z=-.755), historia=[])   # cadeira: quanto saiu do lugar da pintura (x para a direita, z para nos) · livros: so os que ela tirou do lugar
MESA_Z = max(P[1] for P in FIXOS['mesa'])
def firmes():   # o que esta em cima da estante e nao sai do lugar: os dois aparadores e o vaso da plantinha (de onde a onde, na largura da estante)
    L = ES.mede(); z = lambda n: np.array([L[n].ponto(u) for u in ES.UN])[:, 2]; v = ES.em(1463, 598, 1, ES.TOPO)[2]; return {'o aparador da esquerda': (ES.ESQ, z('vermelho-alto').min() - .001), 'o aparador da direita': (z('rosa').max() + .001, ES.em(1307, 510, 1, ES.TOPO)[2]), 'a plantinha': (v - .035, v + .035)}
FIRMES = firmes()
class Quarto:
    def __init__(s, arq=None): s.arq = pathlib.Path(arq) if arq else None; s.e = json.loads(s.arq.read_text()) if s.arq and s.arq.exists() else copy.deepcopy(COMO_NASCEU); s._est = None
    def guarda(s):
        if s.arq: s.arq.write_text(json.dumps(s.e, ensure_ascii=False, indent=1))
    def muda(s, coisa, quem, porque, **novo):   # a unica porta: confere com as hitboxes, muda, escreve na historia e guarda
        antes = copy.deepcopy(s.e)
        if coisa.startswith('livro '): s.e['livros'][coisa[6:]] = novo if novo.get('onde') != 'no lugar dele' else None; s.e['livros'] = {k: v for k, v in s.e['livros'].items() if v}
        else: s.e[coisa].update(novo)
        nao = s.confere()
        if nao: s.e = antes; raise ValueError('o quarto nao deixa: ' + nao)
        s.e['historia'].append(dict(em=time.strftime('%Y-%m-%dT%H:%M:%S'), quem=quem, coisa=coisa, novo=novo, porque=porque)); s.guarda(); return s
    # ---- os corpos, como estao agora
    def cadeira(s): c = s.e['cadeira']; return [(x + c['x'], z + c['z']) for x, z in ((.606, -.823), (.742, -.823), (.742, -.69), (.606, -.69))]
    def corpos(s): return {'cadeira': s.cadeira()}   # os que se mexem, do jeito que a fisica pede (`soltos`)
    def livro(s, n):   # a caixa do livro n onde ela o deixou (None = nao esta na estante)
        B = ES.mede()[n] if s._est is None else s._est.L[n]; v = s.e['livros'].get(n)
        if not v: return B
        if v['onde'] == 'na mao': return None
        q = B.outro(inclina=v.get('inclina', 0.), vira=v.get('vira', 0.)); k = np.array([q.ponto(u) for u in ES.UN]); q.p = q.p + [v['x'] - k[:, 0].min(), v.get('y', ES.TOPO) - k[:, 1].min(), v['z'] - k[:, 2].min()]; return q
    def confere(s):
        c = s.e['cadeira']
        if s.cadeira()[0][1] < MESA_Z - .05: return 'a cadeira entraria na mesa'
        L = {n: s.livro(n) for n in (s._est.L if s._est else ES.mede())}; nome = [n for n in s.e['livros'] if L[n] is not None]
        for n in nome:
            k = np.array([L[n].ponto(u) for u in ES.UN])
            if k[:, 2].min() < ES.ESQ - .001 or k[:, 2].max() > ES.DIR + .001 or k[:, 0].min() < ES.FRENTE - .02: return 'o livro %s ficaria fora da estante' % n
            for f, (z0, z1) in FIRMES.items():
                if k[:, 1].max() > ES.TOPO + .002 and k[:, 2].min() < z1 and k[:, 2].max() > z0: return 'o livro %s atravessaria %s' % (n, f)
            for m, B in L.items():
                if m != n and B is not None and ES.bate(L[n], B): return 'o livro %s ficaria dentro do livro %s' % (n, m)
        return ''
    # ---- o desenho, como esta agora
    def ve(s):   # devolve (o quarto, o que a cadeira tapa)
        if s._est is None: s._est = ES.Estante(T0)
        T = s._est.quadro({n: (s.livro(n), 1.) for n in s.e['livros']}).astype(f32); l = s.e['lapis']['onde']
        if l == 'na mesa': peca(T, 'lapis')
        elif l == 'atras do caderno': peca(T, 'lapis', lapis())
        c = s.e['cadeira']; oc = peca(T, 'cadeira', onde_cadeira(c['z'], c['x'])); return T, oc
if __name__ == '__main__': cv2.imwrite(sys.argv[1], Quarto(sys.argv[2] if len(sys.argv) > 2 else None).ve()[0].clip(0, 255).astype(np.uint8), [1, 94])
