"""⌂ A CASA DELA, NA NUVEM: os cadernos da memória, em páginas. É ela que vale: o PC e a máquina da nuvem leem e gravam os mesmos.

    um caderno = <coleção>/<documento>, <documento>-p2, <documento>-p3…: encheu uma página, segue na outra, e nada do que ela aprendeu cai
    OLHA   pergunta só a hora de cada página → ◇ mudou? baixa só essa; as outras vêm do que esta máquina já tem
    MANDA  só as páginas que mudaram, todas de uma vez: ou entram todas, ou nenhuma → ◇ alguma já não é a que eu li? OutroGravou

Quem decide quando ler e quando gravar é a porta (guarda.py). São passos das páginas "LÊ UM CADERNO DA MEMÓRIA" e "GRAVA UMA MUDANÇA NA MEMÓRIA" do circuito."""
import collections, io, itertools, json, threading, time, zlib, urllib.error, urllib.request
import casa, cracha, guarda_copia, valores

FS = casa.firestore(casa.CASA_NUVEM)
ROBO = 'argus'                   # com o crachá de quem ela entra na nuvem
PAGINA = 400000                  # bytes: a página fecha quando chega aqui (um documento da nuvem aceita ~900 mil letras), e o caderno segue na próxima
LEVA = 8000000                   # bytes: o que se manda de uma vez (a nuvem aceita um pedido de até 10 MB)
FRESCO = 3                       # s: o que se viu há menos tempo que isto ainda vale
NA_NUVEM = {}                    # (coleção, documento) → (quando olhou, as páginas, a HORA de cada uma e a da seguinte, a CONTA de cada uma quando foi lida). Nenhuma página = o caderno ainda não existe lá
NAO_EXISTE = ()                  # este documento não existe (≠ página vazia: o dono pode ter apagado tudo)


class OutroGravou(Exception):
    """a página mudou na nuvem depois de lida por quem ia gravar: ele lê de novo e refaz a mudança em cima do que está lá (guarda.muda)"""


# ── falar com a nuvem ────────────────────────────────────────────────────────────────────────

_IDAS = threading.local()        # quanto a conversa desta linha de execução passou indo à nuvem


def medida(zera=False):
    """(segundos, idas) que ESTA linha de execução passou indo à nuvem desde o último zera: quanto da espera de uma resposta é a memória conferindo com a nuvem"""
    if zera: _IDAS.m = [0.0, 0]
    return tuple(getattr(_IDAS, 'm', None) or (0.0, 0))


def _abre(r):
    t = time.time()
    try: return urllib.request.urlopen(r, timeout=15 + len(r.data or b'') // 200000)      # (o que é grande leva mais para subir)
    finally:
        m = getattr(_IDAS, 'm', None)
        if m: m[0] += time.time() - t; m[1] += 1


class Firestore:
    """a nuvem de verdade: <coleção>/<documento> {linhas: uma linha JSON por linha}, com o crachá do robô"""
    def _cab(s, **mais): return {'Authorization': 'Bearer ' + cracha.de(ROBO, casa.CASA_NUVEM), **mais}

    def le(s, col, doc):
        r = urllib.request.Request('%s/%s/%s' % (FS, col, doc), headers=s._cab())
        try: d = json.loads(_abre(r).read())
        except urllib.error.HTTPError as e:
            if e.code == 404: return NAO_EXISTE
            raise
        return valores.linhas(valores.do_documento(d).get('linhas') or '')

    def grava_juntas(s, col, paginas):
        """paginas = [(o documento, as linhas, a hora dele quando foi lido; None = não existia)]. A nuvem só as aceita se todas ainda estiverem assim: senão nenhuma entra, e OutroGravou → as horas novas"""
        nome = FS.split('/v1/', 1)[1]; R = []
        W = collections.deque(json.dumps({'update': {'name': '%s/%s/%s' % (nome, col, doc), 'fields': valores.campos({'robo': ROBO, 'linhas': b''.join(map(valores.linha, linhas)).decode().rstrip('\n')})},
                                          'updateMask': {'fieldPaths': ['robo', 'linhas']}, 'currentDocument': {'updateTime': hora} if hora else {'exists': False}}, ensure_ascii=False).encode() for doc, linhas, hora in paginas)
        while W:
            leva = [W.popleft()]
            while W and sum(map(len, leva)) + len(W[0]) < LEVA: leva.append(W.popleft())
            R += s._de_uma_vez(col, leva)
        return R

    def _de_uma_vez(s, col, leva):
        r = urllib.request.Request(FS + ':commit', data=b'{"writes":[%s]}' % b','.join(leva), method='POST', headers=s._cab(**{'Content-Type': 'application/json'}))
        try: return [x.get('updateTime') for x in json.loads(_abre(r).read())['writeResults']]
        except urllib.error.HTTPError as e:
            t = e.read() or b''; e.fp = io.BytesIO(t)      # o motivo continua legível para quem registra o erro (_motivo)
            if e.code in (400, 409, 412) and any(m in t for m in (b'FAILED_PRECONDITION', b'ABORTED', b'ALREADY_EXISTS')): raise OutroGravou(col)
            raise

    def horas(s, col, docs):
        """a hora em que a nuvem mudou cada página, numa pergunta só e sem o que está escrito (a máscara pede só o campo 'robo'). None = a página não existe"""
        base = FS.split('/v1/', 1)[1]
        corpo = {'documents': ['%s/%s/%s' % (base, col, d) for d in docs], 'mask': {'fieldPaths': ['robo']}}
        r = urllib.request.Request(FS + ':batchGet', data=json.dumps(corpo).encode(), method='POST', headers=s._cab(**{'Content-Type': 'application/json'}))
        H = {x['found']['name'].rsplit('/', 1)[1]: x['found'].get('updateTime') for x in json.loads(_abre(r).read()) if 'found' in x}
        return [H.get(d) for d in docs]


class SoCopia:
    """sem nuvem: a memória de uma PROVA nunca fala com a de verdade"""
    def le(s, col, doc): return None


def avisa(o_que, col, doc, arq, e=None):
    """O CÉREBRO NUNCA FALHA CALADO: todo erro com a nuvem fica no registro do corpo onde ele está. Só a coleção, o documento e o motivo"""
    guarda_copia.registra(arq, 'cérebro: não %s %s/%s na nuvem (%s) — sigo com a cópia%s' % (o_que, col, doc, _motivo(e), ', fica por mandar' if o_que == 'mandou' else ''))


def _motivo(e):
    """o porquê, sem o conteúdo nem o crachá: o código e a mensagem da nuvem, ou o erro da rede"""
    if e is None: return 'ela não respondeu'
    if isinstance(e, urllib.error.HTTPError):
        try: m = (json.loads(e.read() or b'{}').get('error') or {}).get('message', '')
        except Exception: m = ''
        return 'HTTP %d %s' % (e.code, (m or e.reason or '')[:160])
    if isinstance(e, urllib.error.URLError): return 'rede: %s' % str(e.reason)[:160]
    return '%s: %s' % (type(e).__name__, str(e)[:160])


# ── as páginas ────────────────────────────────────────────────────────────────────────────────

def _nome(doc, n): return doc if n == 1 else '%s-p%d' % (doc, n)      # a 1ª página é o documento sem número
def tamanho(pagina): return sum(len(valores.linha(x)) for x in pagina)


def reparte(linhas):
    """as linhas, na ordem, em páginas → (as páginas, a conta de cada uma): cada uma fecha quando chega a PAGINA, sempre contando do começo. Por isso só a ÚLTIMA pode não estar cheia (é assim que quem lê sabe onde o
    caderno acaba), e uma linha nova só mexe nela"""
    P, C, t = [[]], [0], 0
    for x in linhas:
        if t >= PAGINA: P.append([]); C.append(0); t = 0
        b = valores.linha(x); P[-1].append(x); C[-1] = zlib.crc32(b, C[-1]); t += len(b)
    return P, C


def _conta(pagina):
    """a conta de uma página que chegou da nuvem, a mesma de reparte: é por ela que se sabe se mudou. Comparar as linhas não serve: quem muda uma ficha a muda no lugar, e a lida muda junto"""
    c = 0
    for x in pagina: c = zlib.crc32(valores.linha(x), c)
    return c


# ── olhar o que ela tem ─────────────────────────────────────────────────────────────────────────

def olha(nv, col, doc, arq):
    """O QUE A NUVEM TEM AGORA → o que fica em NA_NUVEM. Pergunta só as horas, e baixa só a página que mudou: a que não mudou vem do que esta máquina já tem. None = sem nuvem"""
    v = NA_NUVEM.get((col, doc))
    if v and time.time() - v[0] < FRESCO: return v
    P, H, C = v[1:] if v else _da_copia(arq)
    N = horas(nv, col, doc, 0, max(len(P), 1) + 1)
    if N is None: return _inteiro(nv, col, doc)
    R, RH, RC, acabou = [], [], [], False
    for i in itertools.count():
        if i == len(N): N += horas(nv, col, doc, i, i + 4)
        RH.append(N[i])      # a última é a da página seguinte: a que ainda não existe, ou a que sobrou vazia de um caderno que encolheu
        if acabou or N[i] is None: break
        igual = i < len(P) and H[i] == N[i]; p = P[i] if igual else nv.le(col, _nome(doc, i + 1))
        if p is None: return None
        if p is NAO_EXISTE or not p and R: break
        R.append(p); RC.append(C[i] if igual else _conta(p))
        acabou = not (igual and i < len(P) - 1) and tamanho(p) < PAGINA      # (a do meio que não mudou estava cheia)
    v = NA_NUVEM[(col, doc)] = (time.time(), R, RH, RC); return v


def horas(nv, col, doc, de, ate):
    """a hora das páginas de..ate-1 (0 = a 1ª), numa pergunta só. None = esta nuvem não sabe dizer (a de mentira de uma prova)"""
    return list(nv.horas(col, [_nome(doc, i + 1) for i in range(de, ate)])) if hasattr(nv, 'horas') else None


def _da_copia(arq):
    """o que esta máquina guardou da nuvem da última vez → (as páginas, as horas, as contas). A hora só vale se a página guardada ainda for a mesma de quando foi anotada (a conta confere);
    senão None, e a página desce"""
    h = guarda_copia.horas(arq); L = None if h is None else guarda_copia.da_nuvem(arq)
    if L is None: return [], [], []
    P, C = reparte(L); H, K = h.get('horas') or [], h.get('contas') or []
    return P, [H[i] if i < len(H) and i < len(K) and K[i] == C[i] else None for i in range(len(P))], C


def _inteiro(nv, col, doc):
    """o caderno inteiro, página por página: para a nuvem que não diz as horas"""
    P = []
    while True:
        p = nv.le(col, _nome(doc, len(P) + 1))
        if p is None: return None
        if p is not NAO_EXISTE and (p or not P): P.append(list(p))
        if p is NAO_EXISTE or tamanho(p) < PAGINA: break
    v = NA_NUVEM[(col, doc)] = (time.time(), P, [], [_conta(p) for p in P]); return v


def sinal(la):
    """o sinal do caderno (la = o que a nuvem tem: olha, manda): o mesmo enquanto as horas de todas as páginas forem as mesmas"""
    _, P, H, _ = la; H = H[:len(P)]
    return ('nuvem', *H) if H and None not in H else ('lido', object())      # (só é igual a ele mesmo: sem as horas, conta como mudado)


# ── mandar o que mudou ─────────────────────────────────────────────────────────────────────────

def manda(nv, col, doc, linhas, arq, lido):
    """manda só as páginas que mudaram, de uma vez; a que sobrou de um caderno que encolheu fica vazia. lido = o que ela tinha quando quem vai gravar a leu (olha): cada página só é aceita se ainda estiver assim
    (senão OutroGravou) → ◇ ela recebeu? o que ela tem agora · None = não: o motivo fica no registro, e a mudança fica por mandar"""
    _, _, H, C = lido; NA_NUVEM.pop((col, doc), None)
    try:
        N, K = reparte(linhas); H = list(H)
        if len(H) < len(N): H += horas(nv, col, doc, len(H), len(N)) or [None] * (len(N) - len(H))
        K += [0] * (len(C) - len(N)); muda = [i for i, c in enumerate(K) if i >= len(C) or c != C[i]]      # (0 = a conta de uma página vazia)
        for i, h in zip(muda, _grava(nv, col, [(_nome(doc, i + 1), N[i] if i < len(N) else [], H[i] if i < len(H) else None) for i in muda])): H[i:i + 1] = [h if isinstance(h, str) else None]
        v = NA_NUVEM[(col, doc)] = (time.time(), N, H, K[:len(N)]); return v
    except OutroGravou: raise
    except Exception as e: avisa('mandou', col, doc, arq, e)


def _grava(nv, col, paginas):
    """→ a hora nova de cada uma. (A nuvem de mentira de uma prova recebe uma de cada vez)"""
    if not paginas or hasattr(nv, 'grava_juntas'): return paginas and nv.grava_juntas(col, paginas)
    return [nv.grava(col, doc, p, **({'se': h} if h else {})) for doc, p, h in paginas]
