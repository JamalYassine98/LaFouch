"""A VISÃO · O CANTO DO OLHO (visao.canto, visao.viu): assiste ao filme de uma tela, quadro a quadro, em tamanho real, e conta o que aconteceu, onde, e em que instante. Não usa IA.

    v = Visao(largura, altura); v.assiste(página)        ou, de outra fonte: v.quadro(png, instante), um por um
    v.marca('toquei em Despesas') → o dedo toca → v.assenta() → v.viu() → [Visto]

PISCOU: estava parado, mudou, e voltou ao que era em menos de 0,3 s · TRAVOU: 3 s depois do gesto, a tela é a mesma · APAGOU: o quadro inteiro ficou de uma cor só · PULOU: uma peça que estava parada aparece noutro lugar
de um quadro para o outro, sem gesto que o peça · NÃO PAROU: o movimento não acabou no tempo que se esperou. O que só passa por um lugar não piscou; o que acende debaixo do dedo é a resposta do botão; e o que se mexe
sem fim porque assim foi feito é enfeite: quem diz é o próprio navegador (a animação declarada sem fim, o vídeo que toca)."""
import base64, collections, io, time
from PIL import Image, ImageChops, ImageDraw, ImageStat

Visto = collections.namedtuple('Visto', 'o_que onde quando durou antes durante depois de demora')      # de = o gesto de antes dele · demora = quantos segundos depois do gesto
VOLTA, PARADA = .3, 3.0          # segundos: voltou antes disso, piscou · parada mais que isso depois do gesto, travou
QUIETO, REPOUSO = .15, .05       # sem mudar por este tempo, o movimento acabou (o mesmo de js/base.js: parou) · o que pisca estava parado antes, e fica depois
PEDIDO = .5                      # até aqui, o que muda de lugar ainda é resposta ao gesto (a medida do navegador para "sem ninguém pedir", o CLS, usa o mesmo)
TARDE = .5                       # o mais que se espera por um quadro atrasado: o Chrome comprime vários ao mesmo tempo, e um leve passa à frente (medido em 01/01: até 0,33)
GUARDA = 1.2                     # segundos de filme à mão
NOTA, COR = 3, 12                # níveis de cor (de 255): num ponto só, menos que isso é arredondamento do navegador (no filme comprimido, que mexe um pouco em tudo, 10: medido em 01/01) · uma casa que se distingue das vizinhas
_tabela = lambda f: [255 if f(v) else 0 for v in range(256)]
_TEM = _tabela(bool)
DEDO = """()=>{if(window.__visaoDedo)return;const D=window.__visaoDedo=[];addEventListener('pointerdown',e=>{const p=e.target.closest&&e.target.closest('button,a,label,summary,input,select,textarea,[role],[tabindex],[data-act]')||e.target,
  r=p.getBoundingClientRect?p.getBoundingClientRect():{left:0,top:0,width:0,height:0};D.push([(performance.timeOrigin+e.timeStamp)/1000,r.left,r.top,r.width,r.height]);if(D.length>20)D.shift()},{capture:true,passive:true})}"""
POR_DENTRO = """(longa)=>{const V=[];let corre=0;const poe=e=>{const r=e.getBoundingClientRect();if(r.width&&r.height&&r.bottom>0&&r.top<innerHeight)V.push([r.left,r.top,r.width,r.height])};
  const caminho=(a,f,t)=>{const c=a.__visao;if(c&&c.y===scrollY){V.push(...c.R);return}const s=a.startTime,R=[];let u=null;      // por onde ele passa, numa volta inteira: avança e devolve o relógio dele no mesmo instante, sem nada ser desenhado
    for(let k=0;k<=12;k++){a.currentTime=t.delay+(t.duration||0)*Math.min(.999,k/12);const r=f.target.getBoundingClientRect();if(u){const x=Math.min(u.left,r.left),y=Math.min(u.top,r.top);R.push([x,y,Math.max(u.right,r.right)-x,Math.max(u.bottom,r.bottom)-y])}u=r}
    a.startTime=s;a.__visao={y:scrollY,R};V.push(...R)};
  for(const a of document.getAnimations()){const f=a.effect,t=f&&f.getComputedTiming();if(!t||!f.target||a.playState!=='running')continue;if(t.endTime===Infinity&&a.startTime!==null)caminho(a,f,t);else if(t.endTime>longa)poe(f.target);else corre++}
  for(const v of document.querySelectorAll('video'))if(!v.paused&&!v.ended)poe(v);return {vivos:V,corre,dedos:window.__visaoDedo||[]}}"""


# ── A TELA EM CASAS ─────────────────────────────────────────────────────────────────────────────

class Grade:
    """casas de 8 pontos. Um conjunto de casas é um número só, um bit por casa: juntar, tirar e crescer são contas de número"""
    def __init__(s, w, h, escala, nota=NOTA):
        s.nota, s.ruidos = nota, collections.deque(maxlen=6); s.afina(nota, (nota + 1) // 2); s.w, s.h, s.escala, s.c = w, h, escala, max(1, min(16, round(8 * escala))); s.gw, s.gh = -(-w // s.c), -(-h // s.c); s.passo = (s.gw // 8 + 1) * 8; s.tela = s._bits(Image.new('L', (s.gw, s.gh), 255), 0, 0)

    def afina(s, forte, fraco): s.forte, s.fraco = _tabela(lambda v: v >= forte), _tabela(lambda v: v >= fraco)

    def ruido(s, a, b):
        """a mesma tela, comprimida duas vezes: o que difere é só ruído. A nota fica logo acima dele, e cada celular tem o seu"""
        d = _diferenca(a, b); s.ruidos.append((d.getextrema()[1], d.reduce(s.c).getextrema()[1])); s.afina(max(s.nota, max(r[0] for r in s.ruidos) + 3), max((s.nota + 1) // 2, max(r[1] for r in s.ruidos) + 2))

    def _bits(s, m, x, y): f = Image.new('L', (s.passo, s.gh)); f.paste(m, (x, y)); return int.from_bytes(f.convert('1', dither=Image.Dither.NONE).tobytes(), 'big')

    def muda(s, a, b, cx=None):
        """as casas em que a visão nota diferença: um ponto que se distingue, ou a casa inteira um pouquinho"""
        x, y = cx[:2] if cx else (0, 0); m = _diferenca(a.crop(cx), b.crop(cx)) if cx else _diferenca(a, b); q = m.getbbox(); c = s.c
        if not q: return 0
        q = (q[0] // c * c, q[1] // c * c, min(m.width, -(-q[2] // c) * c), min(m.height, -(-q[3] // c) * c)); m = m.crop(q)
        return s._bits(ImageChops.lighter(m.point(s.forte).reduce(c).point(_TEM), m.reduce(c).point(s.fraco)), (x + q[0]) // c, (y + q[1]) // c)

    def cresce(s, x, n=1):
        for _ in range(n): x |= x << 1 | x >> 1; x = (x | x << s.passo | x >> s.passo) & s.tela
        return x

    def ilhas(s, x, perto):
        """as casas separadas em grupos; até `perto` casas de distância são o mesmo"""
        R = []
        while x:
            b, n = 0, x & -x
            while n != b: b = n; n = s.cresce(b, perto) & x
            R.append(b); x &= ~b
        return R

    def caixa(s, x):
        """em pontos da imagem"""
        y0, y1, col, m = s.gh - 1 - (x.bit_length() - 1) // s.passo, s.gh - ((x & -x).bit_length() - 1) // s.passo, 0, (1 << s.passo) - 1
        for y in range(y0, y1): col |= x >> s.passo * (s.gh - 1 - y) & m
        return (s.passo - col.bit_length()) * s.c, y0 * s.c, min(s.w, (s.passo - (col & -col).bit_length() + 1) * s.c), min(s.h, y1 * s.c)

    def area(s, r, folga=1):
        """um lugar em pontos da tela → as casas dele"""
        x0, y0 = (max(0, int(v * s.escala // s.c)) for v in r[:2]); x1, y1 = min(s.gw, int((r[0] + r[2]) * s.escala // s.c) + 1), min(s.gh, int((r[1] + r[3]) * s.escala // s.c) + 1)
        return s.cresce(s._bits(Image.new('L', (x1 - x0, y1 - y0), 255), x0, y0) & s.tela, folga) if x1 > x0 and y1 > y0 else 0

    def mascara(s, x): return Image.frombytes('1', (s.passo, s.gh), x.to_bytes(s.passo // 8 * s.gh, 'big')).convert('L').crop((0, 0, s.gw, s.gh))


def _diferenca(a, b): r, g, z = ImageChops.difference(a, b).split(); return ImageChops.lighter(ImageChops.lighter(r, g), z)


def passos(a, b, cx):
    """QUANTO ANDOU, de um quadro para o outro: cada borda (uma fileira de pontos e a de cima dela) que está nos dois, em lugares diferentes, vota → [(dx, dy)], os dois mais votados"""
    R = collections.Counter(); T = Image.Transpose.TRANSPOSE
    for vira in (False, True):       # para cima e para baixo; para os lados
        A, B, (x0, y0, x1, y1) = (a.transpose(T), b.transpose(T), (cx[1], cx[0], cx[3], cx[2])) if vira else (a, b, cx)
        for x in range(x0, x1, 64):
            n = (min(x1, x + 64) - x) * 3; la, lb = ([t[k:k + n] for k in range(0, len(t), n)] for t in (i.crop((x, y0, min(x1, x + 64), y1)).tobytes() for i in (A, B))); onde = collections.defaultdict(list)
            for y in range(1, len(la)):
                if la[y] != la[y - 1]: onde[la[y - 1], la[y]].append(y)
            for y in range(1, len(lb)):
                if lb[y] != lb[y - 1] and (la[y - 1], la[y]) != (lb[y - 1], lb[y]):
                    for k in onde.get((lb[y - 1], lb[y]), ())[:6]: R[(y - k, 0) if vira else (0, y - k)] += 1
    return [d for d, n in R.most_common(2) if n > 1]


# ── A VISÃO ──────────────────────────────────────────────────────────────────────────────────

class Quadro:
    __slots__ = ('em', 'png', 'im', 'mudou', 'apagado', 'julgado')
    def __init__(q, em, png): q.em, q.png, q.im, q.mudou, q.julgado = em, png, Image.open(io.BytesIO(png)).convert('RGB'), 0, False; q.apagado = max(b - a for a, b in q.im.getextrema()) < 8


class Gesto:
    def __init__(g, o_que, quando, onde): g.o_que, g.quando, g.onde, g.antes = o_que, quando, onde, None      # antes: o último quadro de antes dele


class Visao:
    """uma visão aberta numa tela: assiste a cada quadro, e conta o que aconteceu"""
    def __init__(s, largura, altura, dpr=1, livro=None, nota=NOTA):
        s.largura, s.altura, s.livro = largura, altura, livro; s.grade = Grade(round(largura * dpr), round(altura * dpr), dpr, nota)      # (o filme pode vir noutro tamanho: a grade se refaz)
        s.pg, s._filme, s._espera, s._defasa, s._atraso = None, None, time.sleep, None, 0
        s._fila, s._F, s._mudou, s._gestos, s._dedos, s._vivos, s._vistos = collections.deque(), [], [], [], [], 0, []

    def assiste(s, pg):
        """a fonte é uma página do Playwright: o filme dela é um só, e o dono pode estar vendo o mesmo (central/video)"""
        import video
        s.fecha(); s.pg, s._defasa, s._espera = pg, 0, lambda seg: pg.wait_for_timeout(seg * 1000); pg.add_init_script('(%s)()' % DEDO); pg.evaluate(DEDO)
        s._filme = video.filme(pg); s._filme.olha(s._do_filme); comecou = time.time()
        while not s._fila and time.time() - comecou < 3: s._espera(.02)      # só está aberto depois do primeiro quadro: é o "antes" de tudo
        return s

    def _do_filme(s, b64, quando): s.quadro(base64.b64decode(b64), quando)

    def quadro(s, png, quando, repete=False):
        """um quadro, e o instante dele em segundos. Só guarda: quem olha é a vez de quem pergunta, e o filme nunca espera. repete = é a mesma tela do último, comprimida de novo: toma o lugar dele"""
        chegou = time.time() - quando
        if s._defasa is None or s.pg is None and chegou < s._defasa: s._defasa = chegou
        s._atraso = min(TARDE, max(s._atraso, chegou - s._defasa)); s._fila.append((quando, png, repete))

    def marca(s, o_que, quando=None, onde=None):
        """o instante de um gesto. quando e onde (a peça tocada: x, y, largura, altura) só para um filme que não é de uma página → o instante"""
        s._olha(); t = s._agora() if quando is None else quando; s._gestos.append(Gesto(o_que, t, onde)); s._mudou = [m for m in s._mudou if m[0] > t - 1]; s._vivos = 0; s._por_dentro(); return t

    def assenta(s, ate=4.0):
        """espera o movimento acabar → segundos desde o último gesto (0 = nada se mexeu). None = não acabou, ou ainda não respondeu, nesse tempo"""
        g = s._gestos[-1] if s._gestos else Gesto('', s._agora(), None)
        while True:
            s._olha(); agora = s._agora(); ultimo = max([t for t, m in s._mudou if t >= g.quando and m & ~s._vivos], default=None)
            if agora - max(ultimo or 0, g.quando) >= QUIETO + s._atraso:
                s._em_dia(); corre = s._por_dentro(); visto, ultimo = ultimo,  max([t for t, m in s._mudou if t >= g.quando and m & ~s._vivos], default=None)
                if ultimo == visto and not corre and (s._respondeu(g) or agora - g.quando >= PARADA): return max(0, (ultimo or g.quando) - g.quando)
            if agora - g.quando >= ate:
                s._por_dentro(); m = s._juntas(agora - QUIETO - s._atraso - .3, agora) & ~s._vivos
                if m and (agora - ultimo if ultimo else 9) < QUIETO + s._atraso: s._conta('não parou', m, g.quando, agora - g.quando, g.antes or s._F[0], s._F[-1], s._F[-1])
                return None
            if ultimo and agora - ultimo < QUIETO and agora - g.quando > PEDIDO: s._por_dentro()
            s._espera(.03)

    def viu(s, desde=None):
        """o que aconteceu desde o último gesto, ou desde aquele instante → [Visto], na ordem do tempo"""
        agora = s._agora(); s._olha()
        while any(f[0] <= agora for f in s._fila): s._espera(.02); s._olha()
        s._por_dentro(); s._julga(True); g = s._gestos[-1] if s._gestos else None
        if g and s._F: s._travou(g)
        corte = desde if desde is not None else g.quando if g else 0
        return sorted((v for v in s._vistos if v.quando >= corte), key=lambda v: v.quando)

    def vivos(s, areas):
        """o que se mexe sem fim, e de propósito, num filme que não é de uma página: quem filma é que diz onde"""
        s._olha(); s._vivos = 0
        for r in areas: s._vivos |= s.grade.area(r, 2)

    def fecha(s):
        if s._filme: s._filme.larga(s._do_filme); s._filme = None
        s._fila.clear(); s._F = []

    # ── por dentro ──

    def _agora(s): return time.time() - (s._defasa or 0)

    def _olha(s):
        """os quadros que já não podem ser passados para trás, na ordem em que aconteceram"""
        ate = s._agora() - s._atraso; novos = sorted(s._fila, key=lambda f: f[0]); s._fila.clear(); s._fila.extend(f for f in novos if f[0] > ate)
        for quando, png, repete in novos:
            if quando > ate: break
            u = s._F[-1] if s._F else None
            if u and png == u.png: continue
            q = Quadro(quando, png)
            if repete and u and u.im.size == q.im.size: s.grade.ruido(u.im, q.im); u.png, u.im = q.png, q.im; continue
            if not u or u.im.size != q.im.size: s.grade = Grade(*q.im.size, q.im.width / s.largura, s.grade.nota); s._F = []; s._vivos = 0      # a tela mudou de tamanho: começa de novo
            else: q.mudou = s.grade.muda(u.im, q.im)
            for g in s._gestos[-3:]:
                if g.antes is None and quando > g.quando: g.antes = u or q
            s._F.append(q); s._mudou.append((quando, q.mudou)) if q.mudou else None; s._julga(False)
            while len(s._F) > 2 and s._F[1].em < quando - GUARDA: s._F.pop(0)

    def _em_dia(s):
        """a máquina cheia engasga o filme, e engasgo não é calma: a página pinta mais dois quadros, e o que eles trouxerem é olhado"""
        if not s.pg: return
        try: s.pg.evaluate("()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(()=>r())))")
        except Exception: pass      # (trocando de página)
        s._espera(.03 + s._atraso); s._olha()

    def _por_dentro(s):
        """o que só a página sabe: o que nela se mexe sem fim, onde o dedo tocou, e quantas animações ainda correm → quantas"""
        if not s.pg: return 0
        try: d = s.pg.evaluate(POR_DENTRO, PARADA * 1000)
        except Exception: return 1      # (trocando de página)
        s._dedos = d['dedos']
        for r in d['vivos']: s._vivos |= s.grade.area(r, 2)
        return d['corre']

    def _juntas(s, a, b): r = 0; return [r := r | q.mudou for q in s._F if a < q.em < b] and r or 0
    def _respondeu(s, g, q=None): q = q or s._F[-1]; return bool(g.antes and g.antes.im.size == q.im.size and s.grade.muda(g.antes.im, q.im) & ~s._vivos)

    def _julga(s, fim):
        """cada quadro em que algo mudou é julgado uma vez, quando já se sabe o que veio depois dele"""
        for i, q in enumerate(s._F):
            if q.julgado or not i: continue
            maduro = s._F[-1].em - q.em > VOLTA + REPOUSO or fim and s._agora() - q.em > VOLTA + REPOUSO
            if not (maduro or fim): break
            s._por_cada(i, maduro)

    def _por_cada(s, i, maduro):
        q, a = s._F[i], s._F[i - 1]; q.julgado = maduro
        if q.apagado and not a.apagado: s._apagou(i); q.julgado = True; return
        novo = q.mudou & ~s._vivos
        if not novo or a.apagado: return
        voltou, L = s._piscou(i, novo)
        for c in s.grade.ilhas(L, 4): q.julgado = True; s._conta_piscada(i, c)
        if (maduro or s._agora() - q.em > QUIETO) and not L: s._pulou(i, novo & ~voltou)

    def _piscou(s, i, novo):
        """→ (o que mudou neste quadro e voltou, a parte disso que é piscada)"""
        F, q, G = s._F, s._F[i], s.grade; novo &= ~s._juntas(q.em - REPOUSO, q.em); voltou, L = 0, 0
        for j in range(i + 1, len(F)):
            if F[j].em - q.em >= VOLTA: break
            c = novo & ~voltou & F[j].mudou & ~s._juntas(F[j].em, F[j].em + REPOUSO)
            if c: voltou |= c & ~G.muda(F[i - 1].im, F[j].im, G.caixa(c))
        for c in G.ilhas(voltou, 2) if voltou else ():
            j = s._volta(i, c)
            if s._pediram(c, q.em, F[j].em) or F[s._auge(i, j, c)].apagado: continue
            outros = (s._juntas(q.em - 1e-4, F[j].em + 1e-4) & ~s._vivos) & ~G.cresce(c)
            if not outros or s._cor_de_fora(i, j, c) and not s._andou(i, c) and not s._andou(j, c): L |= c
        return voltou, L

    def _volta(s, i, c): return max(j for j in range(i + 1, len(s._F)) if s._F[j].mudou & c and s._F[j].em - s._F[i].em < VOLTA)

    def _auge(s, i, j, c):
        """o quadro em que aquilo esteve mais diferente do que era"""
        cx = s.grade.caixa(c); a = s._F[i - 1].im.crop(cx); return max(range(i, j), key=lambda k: sum(v * n for v, n in enumerate(_diferenca(a, s._F[k].im.crop(cx)).histogram())))

    def _pediram(s, c, a, b):
        """foi o gesto: o que acende debaixo do dedo, e o que voltou porque se tocou de novo"""
        D = [d for d in s._dedos] + [[g.quando, *g.onde] for g in s._gestos if g.onde]
        return any(-.05 < a - d[0] < VOLTA and not c & ~s.grade.area(d[1:]) for d in D) or any(a < g.quando < b for g in s._gestos)

    def _cor_de_fora(s, i, j, c):
        """o que apareceu (ou o que sumiu) tem uma cor que não existe ali ao lado: o que só passa por um lugar também está no vizinho"""
        G, F = s.grade, s._F; k = s._auge(i, j, c); dentro, perto = G.mascara(c), G.mascara(G.cresce(c, 4) & ~c)
        faixa = lambda q, m: [(h[0], h[-1]) for h in ([v for v, n in enumerate(b.histogram(m)) if n] or [0, 255] for b in q.im.reduce(G.c).split())]
        viz = [(min(a for a, _ in t), max(b for _, b in t)) for t in zip(*(faixa(F[q], perto) for q in (i - 1, k, j)))]
        return any(a - x >= COR or y - b >= COR for q in (k, i - 1) for (x, y), (a, b) in zip(faixa(F[q], dentro), viz))

    def _andou(s, k, c, minimo=.5):
        """é a mesma coisa noutro lugar: descontado o passo que a tela deu, não sobra diferença (o que saiu da tela também andou)"""
        a, b, G = s._F[k - 1].im, s._F[k].im, s.grade; cx = G.caixa(c); tinta = lambda x: sum(ImageStat.Stat(x.crop(cx)).stddev); chegou = tinta(b) >= tinta(a)      # há desenho agora: de onde veio? o desenho saiu: para onde foi?
        for dx, dy in passos(a, b, G.caixa(G.cresce(s._F[k].mudou & ~s._vivos or c))):
            x, y, d = (b, a, (dx, dy)) if chegou else (a, b, (-dx, -dy)); L = x.copy(); L.paste(y, d)
            if (c & ~G.muda(x, L)).bit_count() >= minimo * c.bit_count(): return dx, dy
        return None

    def _pulou(s, i, novo):
        """a tela já estava parada, a peça apareceu noutro lugar num quadro só, e lá ficou"""
        q = s._F[i]; c = 0 if s._juntas(q.em - VOLTA, q.em) & ~s._vivos else novo & ~s._juntas(q.em, q.em + QUIETO); g = next((g for g in reversed(s._gestos) if g.quando <= q.em), None)
        if not c or g and (q.em - g.quando < PEDIDO or not s._respondeu(g, s._F[i - 1])): return      # (ainda é a resposta ao gesto)
        if s._andou(i, c, .7): q.julgado = True; s._conta('pulou', c, q.em, 0, s._F[i - 1], q, s._F[-1])

    def _apagou(s, i):
        q = s._F[i]; v = next((x for x in s._F[i + 1:] if not x.apagado), None); s._conta('apagou', s.grade.tela, q.em, (v.em if v else s._agora()) - q.em, s._F[i - 1], q, v or q)

    def _travou(s, g):
        """a primeira mudança que ficou demorou mais de 3 s, ou nem veio"""
        u, agora = s._F[-1], s._agora(); g.antes = g.antes or u; ficou = s.grade.muda(g.antes.im, u.im) & ~s._vivos if g.antes.im.size == u.im.size else s.grade.tela
        t = next((t for t, m in s._mudou if t >= g.quando and m & ficou), None) or agora; s._vistos = [v for v in s._vistos if not (v.o_que == 'travou' and v.de == g.o_que and v.quando == g.quando)]
        if t - g.quando > PARADA: s._conta('travou', s.grade.tela, g.quando, t - g.quando, g.antes, g.antes, u)

    def _conta_piscada(s, i, c):
        """pisca e pisca de novo no mesmo lugar é uma coisa só"""
        F = s._F; j = s._volta(i, c); k = s._auge(i, j, c); x0, y0, x1, y1 = s.grade.caixa(c); e = s.grade.escala; f = next((v for v in s._vistos if v.o_que == 'piscou' and 0 <= F[i].em - v.quando - v.durou < VOLTA
            and v.onde[0] < x1 / e and v.onde[1] < y1 / e and v.onde[0] + v.onde[2] > x0 / e and v.onde[1] + v.onde[3] > y0 / e), None)
        if f: s._vistos[s._vistos.index(f)] = f._replace(durou=F[j].em - f.quando, depois=F[j].png)
        else: s._conta('piscou', c, F[i].em, F[j].em - F[i].em, F[i - 1], F[k], F[j])

    def _conta(s, o_que, c, quando, durou, antes, durante, depois):
        e = s.grade.escala; x, y, x1, y1 = s.grade.caixa(c)
        if o_que in ('piscou', 'pulou'): q = _diferenca(antes.im.crop((x, y, x1, y1)), durante.im.crop((x, y, x1, y1))).point(_tabela(lambda v: v >= 2)).getbbox(); x, y, x1, y1 = (x + q[0], y + q[1], x + q[2], y + q[3]) if q else (x, y, x1, y1)
        if o_que == 'piscou' and max(x1 - x, y1 - y) < 4 * e: return      # um grão desse tamanho ninguém vê
        g = next((g for g in reversed(s._gestos) if g.quando <= quando), None); s._vistos.append(Visto(o_que, (x / e, y / e, (x1 - x) / e, (y1 - y) / e), quando, durou, antes.png, durante.png, depois.png, g and g.o_que, quando - g.quando if g else 0))


# ── O QUE ELA VIU (visao.viu): uma resposta só, para quem pediu ──────────────────────────────────────────────────────────────────

def cada_uma(V):
    """cada coisa uma vez só: a mesma, no mesmo lugar, em vários gestos, é uma → [(o Visto, em quantos gestos)]"""
    D = {}
    for v in V: D.setdefault((v.o_que,) + tuple(round(x / 8) for x in v.onde), []).append(v)
    return [(L[0], len(L)) for L in D.values()]


def frase(v, vezes=1):
    """o que foi, o lugar e o instante, em palavras"""
    return (('%s em %d,%d · %d×%d' % (v.o_que, *v.onde)) + (', %.2f s depois do gesto' % v.demora if v.de else '') + (', por %.2f s' % v.durou if v.durou else '')).replace('.', ',') + (' (o mesmo em mais %d gestos)' % (vezes - 1) if vezes > 1 else '')


def tres_fotos(v, largura):
    """antes · na hora · depois, lado a lado, com o lugar marcado: a piscada que ninguém pegaria numa foto só → a imagem. largura = a da tela, em pontos"""
    F = [Image.open(io.BytesIO(x)).convert('RGB') for x in (v.antes, v.durante, v.depois)]; o = Image.new('RGB', (sum(f.width + 16 for f in F) - 16, max(f.height for f in F)), (24, 26, 32)); x = 0
    for f in F: e = f.width / largura; X, Y, L, H = (n * e for n in v.onde); ImageDraw.Draw(f).rectangle([X - 3, Y - 3, X + L + 3, Y + H + 3], outline=(220, 40, 60), width=3); o.paste(f, (x, 0)); x += f.width + 16
    return o
