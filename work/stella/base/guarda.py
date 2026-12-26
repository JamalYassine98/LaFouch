import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
sys.path[:0] = [casa.memoria(), casa.cerebro()]   # a memória mora em memoria/ (12/12, a casa arrumada); o cérebro ao lado
# A PORTA DE GUARDAR DO CÉREBRO DA STELLA (dono 07/12 04:47–05:04: "Stella é a colmeia, ela MORA na nuvem e fica mais forte com o PC; se o
# PC desligar ela enfraquece mas continua trabalhando"; "o cérebro é dela, o Argus é só um pedaço"). O que ela aprende (aprende.py) e
# lembra (memoria.py) passa SÓ por aqui. A casa é a CASA DA STELLA na nuvem (casa.CASA_NUVEM, 08/12; antes o teste) — Firestore:
# <coleção>/<documento> {linhas}, com o crachá do robô para a casa —
# o mesmo no PC e na nuvem. O CADERNO NÃO TEM TETO (dono 10/12: a Stella estuda sem parar e nada do que aprendeu pode cair): quando
# enche uma página (PAGINA), continua na seguinte — <documento>, <documento>-p2, <documento>-p3… —, e só a página que mudou é mandada. A máquina onde ela está guarda uma CÓPIA no arquivo de sempre: lê rápido e, se a internet cair, nada se
# perde (a cópia fica "por mandar" e sobe na próxima vez). A primeira vez, o que já estava no arquivo sobe para a nuvem.
# Desenho e estudo: work/esbocos/stella-cerebro-nuvem. Prova: work/stella/provas/prova_cerebro_nuvem.py.
import io, json, os, time, threading, itertools, zlib, urllib.request, urllib.error, urllib.parse
_TRAVA = threading.RLock()   # duas linhas ao mesmo tempo (a conversa e a conferência em segundo plano) não se atropelam

NUVEM = None          # None = a nuvem de verdade (Firestore); a prova troca por uma de mentira
PAGINA = 400000       # bytes: a página fecha quando chega aqui (um documento da nuvem aceita ~900 mil letras) e o caderno segue na próxima
FS = casa.firestore(casa.CASA_NUVEM)
_VISTO = {}           # (coleção, documento, arquivo) → (hora, linhas, SINAL): o sinal só muda quando o caderno muda (versao())
_NA_NUVEM = {}        # (coleção, documento) → (hora, páginas, as HORAS da nuvem de cada página, as CONTAS delas quando foram lidas): o que a nuvem tem — para baixar e mandar só a página que mudou
_CONTA = itertools.count(1)
FRESCO = 3            # segundos
NAO_EXISTE = ()       # a nuvem ainda não tem o documento (≠ documento vazio: o dono pode ter apagado tudo)


class OutroGravou(Exception):
    """a página mudou na nuvem depois de lida por quem ia gravar: ele lê de novo e refaz a mudança em cima do que está lá (muda)"""


_IDAS = threading.local()   # quanto a conversa desta linha de execução passou indo à nuvem (medida)


def medida(zera=False):
    """(segundos, idas) que ESTA linha de execução passou indo à nuvem desde o último zera — a linha "tempos" de cada fala (vigia.atende),
    para saber quanto da espera de uma resposta é a memória conferindo com a nuvem (21/12: 4 a 6 s sem o Intelecto trabalhar)"""
    if zera: _IDAS.m = [0.0, 0]
    return tuple(getattr(_IDAS, 'm', None) or (0.0, 0))


def _abre(r):
    t = time.time()
    try: return urllib.request.urlopen(r, timeout=15)
    finally:
        m = getattr(_IDAS, 'm', None)
        if m: m[0] += time.time() - t; m[1] += 1


class Firestore:
    """a nuvem de verdade: <coleção>/<documento> {linhas: uma linha JSON por linha}, com o crachá do robô (stellaPasse)"""
    def __init__(s, robo='argus'): s.robo = robo
    def _tok(s):
        if os.environ.get('STELLA_TRABALHO'):   # o corpo da NUVEM (central/lugar.py): o Google prova quem é a máquina
            sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'central')); import lugar
            return lugar.passe(s.robo, casa.CASA_NUVEM)
        sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'central')); import ponte_stella
        return ponte_stella.cracha(s.robo, casa.CASA_NUVEM)   # o PC
    def le(s, col, doc):
        r = urllib.request.Request('%s/%s/%s' % (FS, col, doc), headers={'Authorization': 'Bearer ' + s._tok()})
        try: d = json.loads(_abre(r).read())
        except urllib.error.HTTPError as e:
            if e.code == 404: return NAO_EXISTE
            raise
        return [json.loads(l) for l in ((d.get('fields') or {}).get('linhas') or {}).get('stringValue', '').splitlines() if l.strip()]
    def grava(s, col, doc, linhas, se=None):
        """se = a hora da página que quem grava LEU (o carimbo): a nuvem só aceita se ela ainda for essa — senão OutroGravou (a vez é de quem
        chegou primeiro; dono 18/12, "pela vez"). Sem `se`, grava como sempre."""
        corpo = {'fields': {'robo': {'stringValue': s.robo}, 'linhas': {'stringValue': '\n'.join(json.dumps(x, ensure_ascii=False) for x in linhas)}}}
        r = urllib.request.Request('%s/%s/%s?updateMask.fieldPaths=robo&updateMask.fieldPaths=linhas%s' % (FS, col, doc, '&currentDocument.updateTime=' + urllib.parse.quote(se) if se else ''),
                                   data=json.dumps(corpo).encode(), headers={'Authorization': 'Bearer ' + s._tok(), 'Content-Type': 'application/json'}, method='PATCH')
        try: d = json.loads(_abre(r).read() or b'{}')
        except urllib.error.HTTPError as e:
            t = e.read() or b''; e.fp = io.BytesIO(t)   # o motivo continua legível para quem registra o erro (_motivo)
            if se and e.code in (400, 409, 412) and any(m in t for m in (b'FAILED_PRECONDITION', b'ABORTED')): raise OutroGravou('%s/%s' % (col, doc))
            raise
        return d.get('updateTime') or True   # a hora da página na nuvem (o carimbo)
    def horas(s, col, docs):
        """O CARIMBO (dono 12/12, a colheita valendo — parte 1, o peso): a hora em que a nuvem mudou cada página, numa pergunta só e sem
        o conteúdo (a máscara pede só o campo 'robo'). None = a página não existe."""
        base = FS.split('/v1/', 1)[1]
        corpo = {'documents': ['%s/%s/%s' % (base, col, d) for d in docs], 'mask': {'fieldPaths': ['robo']}}
        r = urllib.request.Request(FS + ':batchGet', data=json.dumps(corpo).encode(), method='POST',
                                   headers={'Authorization': 'Bearer ' + s._tok(), 'Content-Type': 'application/json'})
        H = {x['found']['name'].rsplit('/', 1)[1]: x['found'].get('updateTime') for x in json.loads(_abre(r).read()) if 'found' in x}
        return [H.get(d) for d in docs]


class SoCopia:   # uma caixa de PROVA (fora do cérebro de verdade) nunca escreve na nuvem de verdade
    def le(s, col, doc): return None
    def grava(s, col, doc, linhas): return False


def _de_verdade(arq):   # o arquivo é do cérebro de verdade? (a central do PC ou o trabalho da nuvem) — só ele fala com a nuvem
    raiz = os.environ.get('STELLA_TRABALHO') or casa.pc_central()
    return os.path.abspath(arq).startswith(os.path.abspath(raiz) + os.sep)


def _nuvem(arq=''): return NUVEM if NUVEM is not None else (Firestore() if _de_verdade(arq) else SoCopia())


def _copia(arq):
    """a cópia desta máquina. None = não há — ou está ESTRAGADA (10/12: no PC, licoes.jsonl e roteador.jsonl viraram só zeros, de uma
    queda no meio da gravação em 09/12, e toda leitura estourava: o Argus do PC dizia "não consegui pensar" a tudo, com a nuvem inteira).
    Cópia que não se lê não é cópia: fica escrito no registro, a nuvem manda e le() a refaz."""
    try: return [json.loads(l) for l in open(arq, encoding='utf-8') if l.strip()]
    except OSError: return None
    except ValueError as e:
        _registra(arq, 'cérebro: a cópia %s desta máquina estava estragada (%s) — não uso; refaço da nuvem' % (os.path.basename(arq), type(e).__name__))
        return None


def _troca(novo, arq, prazo=20):
    """o rascunho entra no lugar do arquivo, de uma vez. No Windows ninguém troca um arquivo que OUTRO PROGRAMA está lendo naquele instante (24/12
    03:09: o plantão lia a fila do estudo quando a colheita ia gravá-la — "Acesso negado", e ficava um .novo órfão ao lado): espera ele soltar."""
    fim = time.time() + prazo
    while True:
        try: return os.replace(novo, arq)
        except PermissionError:
            if time.time() > fim: os.remove(novo); raise
            time.sleep(0.2)


def _guarda_copia(arq, linhas, por_mandar, nuvem=None):
    """a cópia desta máquina. nuvem = o que a nuvem tem destas linhas (_NA_NUVEM): as horas de cada página vão junto (<arq>.horas), com a
    conta de cada página — quem nasce depois (o vigia que religou) pergunta só as horas e não baixa o caderno inteiro de novo."""
    os.makedirs(os.path.dirname(arq), exist_ok=True); t = '%s.novo-%d-%d' % (arq, os.getpid(), threading.get_ident())   # cada um com o seu rascunho
    with open(t, 'w', encoding='utf-8') as o:
        for x in linhas: o.write(json.dumps(x, ensure_ascii=False) + '\n')
        o.flush(); os.fsync(o.fileno())   # no disco ANTES de trocar: a máquina que cai no meio não deixa um arquivo de zeros no lugar da cópia
    _troca(t, arq)
    if por_mandar: open(arq + '.por-mandar', 'w').write(str(time.time()))
    elif os.path.exists(arq + '.por-mandar'): os.remove(arq + '.por-mandar')
    if nuvem and nuvem[2] and not por_mandar:
        try: json.dump({'horas': list(nuvem[2]), 'contas': _paginas_conta(linhas)[1]}, open(arq + '.horas', 'w'))
        except OSError: pass


def _da_copia(arq):
    """o que esta máquina guardou da nuvem da última vez: (páginas, horas, contas). A hora de uma página só vale se a página da cópia for a
    mesma de quando a hora foi anotada (a conta confere); senão None — e a página é baixada."""
    try: h = json.load(open(arq + '.horas'))
    except (OSError, ValueError): return [], [], []
    c = _copia(arq)
    if c is None: return [], [], []
    P, C = _paginas_conta(c); H, K = h.get('horas') or [], h.get('contas') or []
    return P, [H[i] if i < len(H) and i < len(K) and K[i] == C[i] else None for i in range(len(P))], C


def _motivo(e):   # o porquê, sem o conteúdo nem o crachá: o código HTTP e a mensagem da nuvem, ou o erro da rede
    if isinstance(e, urllib.error.HTTPError):
        try: m = (json.loads(e.read() or b'{}').get('error') or {}).get('message', '')
        except Exception: m = ''
        return 'HTTP %d %s' % (e.code, (m or e.reason or '')[:160])
    if isinstance(e, urllib.error.URLError): return 'rede: %s' % str(e.reason)[:160]
    return '%s: %s' % (type(e).__name__, str(e)[:160])


def _avisa(o_que, col, doc, arq, e):
    """O CÉREBRO NUNCA FALHA CALADO (dono 07/12 11:23): todo erro com a nuvem fica escrito no registro do corpo onde ele está — a pasta
    da cópia é <caixa>/<parte>/<arquivo>, o registro é <caixa>/sala/vigia.log (no PC: a central; na nuvem: o trabalho; numa prova: a
    caixa dela). Só a coleção, o documento e o motivo."""
    _registra(arq, 'cérebro: não %s %s/%s na nuvem (%s) — sigo com a cópia%s' % (o_que, col, doc, _motivo(e), ', fica por mandar' if o_que == 'mandou' else ''))


def _registra(arq, texto):   # o registro do corpo onde a cópia está: <caixa>/sala/vigia.log
    try:
        reg = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(arq))), 'sala', 'vigia.log'); os.makedirs(os.path.dirname(reg), exist_ok=True)
        open(reg, 'a', encoding='utf-8').write(time.strftime('%d/%m %H:%M:%S ') + texto + '\n')
    except Exception: pass


def _nome(doc, n): return doc if n == 1 else '%s-p%d' % (doc, n)   # a página 1 é o documento de sempre: o que já estava guardado continua onde está


def _tam(pagina): return sum(len(json.dumps(x, ensure_ascii=False).encode()) + 1 for x in pagina)


def _paginas_conta(linhas):
    """as linhas, na ordem, em páginas: cada página fecha quando chega a PAGINA — por isso só a ÚLTIMA pode estar abaixo de PAGINA
    (é assim que quem lê sabe onde o caderno acaba) e uma linha nova só mexe na última página. → (páginas, a conta de cada página).
    O tamanho vai SOMANDO linha a linha (12/12: media a página inteira de novo a cada linha — com 100 mil lições, milhões de contas)."""
    P, C, t = [[]], [0], 0
    for x in linhas:
        if t >= PAGINA: P.append([]); C.append(0); t = 0
        b = json.dumps(x, ensure_ascii=False).encode(); P[-1].append(x); C[-1] = zlib.crc32(b + b'\n', C[-1]); t += len(b) + 1
    return P, C


def _conta(pagina):   # a conta de uma página que chegou da nuvem, a mesma de _paginas_conta: é por ela que se sabe se mudou — comparar as linhas não serve, porque quem muda uma ficha a muda no lugar, e a lida muda junto (26/12)
    c = 0
    for x in pagina: c = zlib.crc32(json.dumps(x, ensure_ascii=False).encode() + b'\n', c)
    return c


def _le_paginas(nv, col, doc):
    """as páginas que a nuvem tem: None = sem nuvem; NAO_EXISTE = o caderno nunca foi criado"""
    P = []
    while True:
        p = nv.le(col, _nome(doc, len(P) + 1))
        if p is None: return None
        if p is NAO_EXISTE and not P: return NAO_EXISTE
        if p is not NAO_EXISTE and (p or not P): P.append(list(p))
        if p is NAO_EXISTE or _tam(p) < PAGINA: return P


def _carimbos(nv, col, doc, de, ate):
    """as horas das páginas de..ate-1 (0 = a 1ª) numa pergunta só; None = esta nuvem não sabe dizer (aí se lê do jeito antigo)"""
    if not hasattr(nv, 'horas'): return None
    try: return list(nv.horas(col, [_nome(doc, i + 1) for i in range(de, ate)]))
    except Exception: return None   # se a nuvem caiu, a leitura inteira logo abaixo diz o motivo no registro


def _inteiro(nv, col, doc):   # o caderno inteiro, página por página (o jeito de antes do carimbo)
    L = _le_paginas(nv, col, doc)
    if L is not None and L is not NAO_EXISTE: _NA_NUVEM[(col, doc)] = (time.time(), L, None, [_conta(p) for p in L])
    return L


def _olha(nv, col, doc, arq):
    """O QUE A NUVEM TEM AGORA, em páginas (NAO_EXISTE = o caderno nunca foi criado; None = sem nuvem). O CARIMBO (dono 12/12, a
    colheita valendo — parte 1, o peso: com a colheita o caderno tem ~85 páginas e era baixado INTEIRO a cada 3 s): pergunta só as horas
    das páginas e baixa só a que mudou; a que não mudou vem do que esta máquina já tem."""
    k = (col, doc); v = _NA_NUVEM.get(k)
    if v and time.time() - v[0] < FRESCO: return v[1]
    P, H, C = (v[1], v[2] or [], v[3]) if v else _da_copia(arq)
    N = _carimbos(nv, col, doc, 0, len(P) + 1)
    if N is None: return _inteiro(nv, col, doc)   # a nuvem que não diz as horas: o caderno inteiro, como antes
    if N[0] is None: return NAO_EXISTE
    R, RH, RC, i = [], [], [], 0
    while True:
        if i == len(N):
            mais = _carimbos(nv, col, doc, i, i + 4)
            if mais is None: return _inteiro(nv, col, doc)   # parou de dizer as horas no meio: o caderno inteiro
            N += mais
        h = N[i]
        if h is None: break
        igual = i < len(P) and i < len(H) and H[i] is not None and H[i] == h
        p = P[i] if igual else nv.le(col, _nome(doc, i + 1))
        if p is None: return None
        if p is NAO_EXISTE: break
        if p or not R: R.append(p if igual else list(p)); RH.append(h); RC.append(C[i] if igual else _conta(p))
        cheia = True if igual and i < len(P) - 1 else _tam(p) >= PAGINA   # a do meio que não mudou estava cheia (só a última fica abaixo de PAGINA)
        if not cheia: break
        i += 1
    _NA_NUVEM[k] = (time.time(), R, RH, RC); return R


def _tem(nv, col, doc, arq=''):   # as páginas da nuvem vistas agora há pouco (FRESCO); senão olha de novo — outro corpo pode ter escrito
    P = _olha(nv, col, doc, arq); return [] if P is None or P is NAO_EXISTE else P


def _manda(col, doc, linhas, arq='', lido=None):
    """manda o caderno INTEIRO, página por página, só as que mudaram; a página que sobrou de um caderno que encolheu fica vazia.
    lido = (as horas das páginas, as contas) de quando quem vai gravar as LEU (muda): cada página que muda só é aceita se a nuvem ainda tiver essa
    hora (Firestore.grava se=) — senão OutroGravou. Sem ele, grava por cima do que a nuvem tem agora, como sempre."""
    try:
        nv = _nuvem(arq)
        if lido: H, tem = list(lido[0]), lido[1]; _NA_NUVEM.pop((col, doc), None)
        else: P = _tem(nv, col, doc, arq); v = _NA_NUVEM.pop((col, doc), None); v = v if v and v[1] is P else None; H, tem = list((v[2] or []) if v else []), v[3] if v else [_conta(p) for p in P]
        lidas = list(H) if lido else []; novas, C = _paginas_conta(linhas); H = (H + [None] * len(novas))[:len(novas)]
        for i in range(max(len(novas), len(tem))):
            p, c = (novas[i], C[i]) if i < len(novas) else ([], 0)
            if i >= len(tem) or tem[i] != c:   # tem = a conta de cada página que a nuvem tem
                r = nv.grava(col, _nome(doc, i + 1), p, **({'se': lidas[i]} if i < len(lidas) and lidas[i] else {}))
                if not r: return False
                if i < len(novas): H[i] = r if isinstance(r, str) else None   # a hora nova da página (a nuvem de mentira não diz: None = baixa da próxima vez)
        _NA_NUVEM[(col, doc)] = (time.time(), novas, H, C); return True
    except OutroGravou: raise
    except Exception as e: _avisa('mandou', col, doc, arq, e); return False   # fica "por mandar" na cópia (a Stella enfraquece, não perde)


def _visto(k, L, sinal): _VISTO[k] = (time.time(), L, sinal); return list(L)


def _sinal_nuvem(col, doc):   # o caderno é o mesmo enquanto as horas de todas as páginas forem as mesmas
    v = _NA_NUVEM.get((col, doc))
    return ('nuvem',) + tuple(v[2]) if v and v[2] and None not in v[2] else ('lido', next(_CONTA))


def _marca(arq):
    try: st = os.stat(arq); return ('copia', st.st_mtime_ns, st.st_size)
    except OSError: return ('copia', None, next(_CONTA))


def versao(col, doc, arq):
    """O SINAL DO CADERNO (a colheita valendo — parte 1): muda só quando o que está escrito muda. Quem monta contas em cima das linhas
    (o mapa da memória, aprende._mapa) refaz só quando ele muda. None = ainda não lido."""
    v = _VISTO.get((col, doc, arq)); return v[2] if v else None


def le(col, doc, arq):
    """as linhas de <coleção>/<documento>. A nuvem manda; sem ela, a cópia desta máquina (arq). Caderno que não mudou não é baixado
    nem relido (o carimbo: _olha; a cópia, pela marca do arquivo)."""
    k = (col, doc, arq); v = _VISTO.get(k)
    if v and time.time() - v[0] < FRESCO: return list(v[1])
    if os.path.exists(arq + '.por-mandar'):   # a cópia tem coisa nova que a nuvem ainda não tem: manda antes
        copia = _copia(arq)
        if copia is not None:
            if _manda(col, doc, copia, arq): _guarda_copia(arq, copia, False, _NA_NUVEM.get((col, doc))); return _visto(k, copia, _sinal_nuvem(col, doc))
            return _visto(k, copia, _marca(arq))
    try: P = _olha(_nuvem(arq), col, doc, arq)
    except Exception as e: _avisa('leu', col, doc, arq, e); P = None
    if P is None:   # sem a nuvem: a cópia (e não insiste a cada leitura) — relida só se o arquivo mudou
        m = _marca(arq)
        return _visto(k, v[1], m) if v and v[2] == m else _visto(k, _copia(arq) or [], m)
    if P is NAO_EXISTE:                                                # a primeira vez: o que estava no arquivo sobe
        L = _copia(arq) or []; foi = _manda(col, doc, L, arq)
        _guarda_copia(arq, L, not foi, _NA_NUVEM.get((col, doc)) if foi else None)
        return _visto(k, L, _sinal_nuvem(col, doc) if foi else _marca(arq))
    s_ = _sinal_nuvem(col, doc)
    if v and v[2] == s_: return _visto(k, v[1], s_)                   # nada mudou na nuvem: nem junta as páginas, nem reescreve a cópia
    L = [x for p in P for x in p]; _guarda_copia(arq, L, False, _NA_NUVEM.get((col, doc))); return _visto(k, L, s_)


def grava(col, doc, arq, linhas):
    with _TRAVA:
        linhas = list(linhas); _guarda_copia(arq, linhas, True)
        if _manda(col, doc, linhas, arq): _guarda_copia(arq, linhas, False, _NA_NUVEM.get((col, doc))); _visto((col, doc, arq), linhas, _sinal_nuvem(col, doc))
        else: _visto((col, doc, arq), linhas, _marca(arq))


def muda(col, doc, arq, mudanca, vezes=6):
    """A VEZ DE GRAVAR (dono 18/12: dois gravando a mesma memória — "é só uma não brigar com a outra"; o jeito A, "pela vez"). Quem muda o
    caderno diz A MUDANÇA, não o caderno inteiro: mudanca(as linhas de AGORA) → as linhas novas (ou None = nada a mudar). A guarda lê o que
    a nuvem tem neste instante, aplica e grava dizendo à nuvem "só aceite se ninguém mexeu desde que li" (o carimbo de cada página). Se outro
    gravou no meio (OutroGravou), lê de novo e refaz a mudança em cima do que está lá — ninguém espera ninguém, só repete quem chegou
    depois. Sem a nuvem, fica na cópia desta máquina, por mandar, como o grava. → as linhas que ficaram.
    (18/12: o Estuda lia a fila uma vez e a gravava inteira a cada item, por horas; a limpeza de 170 itens feita no meio foi desfeita.)"""
    k = (col, doc, arq)
    with _TRAVA:
        for _ in range(vezes):
            _VISTO.pop(k, None); _NA_NUVEM.pop((col, doc), None)   # o que há AGORA, não o de 3 segundos atrás
            L = le(col, doc, arq); v = _NA_NUVEM.get((col, doc)); N = mudanca(list(L))   # v = o que a nuvem tinha quando li (as páginas e as horas): é contra ISSO que gravo, demore a mudança o que demorar
            if N is None: return L
            N = list(N)
            try: foi = _manda(col, doc, N, arq, lido=(v[2] or [], v[3]) if v else None)
            except OutroGravou: continue
            _guarda_copia(arq, N, not foi, _NA_NUVEM.get((col, doc)) if foi else None)
            return _visto(k, N, _sinal_nuvem(col, doc) if foi else _marca(arq))
    raise OutroGravou('%s/%s: outro gravou %d vezes seguidas no meio da minha vez' % (col, doc, vezes))


def acrescenta(col, doc, arq, *linhas):
    """põe linhas no fim (uma ou várias, numa gravação só), pela vez (muda): ler, somar e gravar em dois passos perdia a linha do outro —
    do outro programa também, e não só da outra linha deste (até 18/12 a trava era só de dentro do programa)."""
    return muda(col, doc, arq, lambda L: L + list(linhas))
