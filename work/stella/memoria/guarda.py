import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
# A PORTA DE GUARDAR DO CÉREBRO DA STELLA (dono 07/12 04:47–05:04: "Stella é a colmeia, ela MORA na nuvem e fica mais forte com o PC; se o
# PC desligar ela enfraquece mas continua trabalhando"; "o cérebro é dela, o Argus é só um pedaço"). O que ela aprende (licoes.py) e
# lembra (conversa.py) passa SÓ por aqui. A casa é a CASA DA STELLA na nuvem (casa.CASA_NUVEM, 08/12; antes o teste) — Firestore:
# <coleção>/<documento> {linhas}, com o crachá do robô para a casa —
# o mesmo no PC e na nuvem. O CADERNO NÃO TEM TETO (dono 10/12: a Stella estuda sem parar e nada do que aprendeu pode cair): quando
# enche uma página (PAGINA), continua na seguinte — <documento>, <documento>-p2, <documento>-p3… —, e só a página que mudou é mandada. A máquina onde ela está guarda uma CÓPIA no arquivo de sempre: lê rápido e, se a internet cair, nada se
# perde (a cópia fica "por mandar" e sobe na próxima vez). A primeira vez, o que já estava no arquivo sobe para a nuvem.
# Desenho e estudo: work/esbocos/stella-cerebro-nuvem. Prova: work/stella/provas/prova_cerebro_nuvem.py.
import json, os, time, threading, urllib.request, urllib.error
_TRAVA = threading.RLock()   # duas linhas ao mesmo tempo (a conversa e a conferência em segundo plano) não se atropelam

NUVEM = None          # None = a nuvem de verdade (Firestore); a prova troca por uma de mentira
PAGINA = 400000       # bytes: a página fecha quando chega aqui (um documento da nuvem aceita ~900 mil letras) e o caderno segue na próxima
FS = casa.firestore(casa.CASA_NUVEM)
_VISTO = {}           # (coleção, documento) → (hora, linhas): várias leituras na mesma resposta não vão à nuvem de novo
_NA_NUVEM = {}        # (coleção, documento) → (hora, páginas): o que a nuvem tem, visto agora há pouco — para mandar só a página que mudou
FRESCO = 3            # segundos
NAO_EXISTE = ()       # a nuvem ainda não tem o documento (≠ documento vazio: o dono pode ter apagado tudo)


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
        try: d = json.loads(urllib.request.urlopen(r, timeout=15).read())
        except urllib.error.HTTPError as e:
            if e.code == 404: return NAO_EXISTE
            raise
        return [json.loads(l) for l in ((d.get('fields') or {}).get('linhas') or {}).get('stringValue', '').splitlines() if l.strip()]
    def grava(s, col, doc, linhas):
        corpo = {'fields': {'robo': {'stringValue': s.robo}, 'linhas': {'stringValue': '\n'.join(json.dumps(x, ensure_ascii=False) for x in linhas)}}}
        r = urllib.request.Request('%s/%s/%s?updateMask.fieldPaths=robo&updateMask.fieldPaths=linhas' % (FS, col, doc), data=json.dumps(corpo).encode(),
                                   headers={'Authorization': 'Bearer ' + s._tok(), 'Content-Type': 'application/json'}, method='PATCH')
        urllib.request.urlopen(r, timeout=15).read(); return True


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


def _guarda_copia(arq, linhas, por_mandar):
    os.makedirs(os.path.dirname(arq), exist_ok=True); t = '%s.novo-%d-%d' % (arq, os.getpid(), threading.get_ident())   # cada um com o seu rascunho
    with open(t, 'w', encoding='utf-8') as o:
        for x in linhas: o.write(json.dumps(x, ensure_ascii=False) + '\n')
        o.flush(); os.fsync(o.fileno())   # no disco ANTES de trocar: a máquina que cai no meio não deixa um arquivo de zeros no lugar da cópia
    os.replace(t, arq)
    if por_mandar: open(arq + '.por-mandar', 'w').write(str(time.time()))
    elif os.path.exists(arq + '.por-mandar'): os.remove(arq + '.por-mandar')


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


def _paginas(linhas):
    """as linhas, na ordem, em páginas: cada página fecha quando chega a PAGINA — por isso só a ÚLTIMA pode estar abaixo de PAGINA
    (é assim que quem lê sabe onde o caderno acaba) e uma linha nova só mexe na última página."""
    P = [[]]
    for x in linhas:
        if _tam(P[-1]) >= PAGINA: P.append([])
        P[-1].append(x)
    return P


def _le_paginas(nv, col, doc):
    """as páginas que a nuvem tem: None = sem nuvem; NAO_EXISTE = o caderno nunca foi criado"""
    P = []
    while True:
        p = nv.le(col, _nome(doc, len(P) + 1))
        if p is None: return None
        if p is NAO_EXISTE and not P: return NAO_EXISTE
        if p is not NAO_EXISTE and (p or not P): P.append(list(p))
        if p is NAO_EXISTE or _tam(p) < PAGINA: return P


def _tem(nv, col, doc):   # as páginas da nuvem vistas agora há pouco (FRESCO); senão olha de novo — outro corpo pode ter escrito
    v = _NA_NUVEM.get((col, doc))
    if v and time.time() - v[0] < FRESCO: return v[1]
    P = _le_paginas(nv, col, doc); return [] if P is None or P is NAO_EXISTE else P


def _manda(col, doc, linhas, arq=''):
    """manda o caderno INTEIRO, página por página, só as que mudaram; a página que sobrou de um caderno que encolheu fica vazia"""
    try:
        nv = _nuvem(arq); tem = _tem(nv, col, doc); novas = _paginas(linhas); _NA_NUVEM.pop((col, doc), None)
        for i in range(max(len(novas), len(tem))):
            p = novas[i] if i < len(novas) else []
            if (i >= len(tem) or tem[i] != p) and not nv.grava(col, _nome(doc, i + 1), p): return False
        _NA_NUVEM[(col, doc)] = (time.time(), novas); return True
    except Exception as e: _avisa('mandou', col, doc, arq, e); return False   # fica "por mandar" na cópia (a Stella enfraquece, não perde)


def le(col, doc, arq):
    """as linhas de <coleção>/<documento>. A nuvem manda; sem ela, a cópia desta máquina (arq)."""
    k = (col, doc, arq); v = _VISTO.get(k)
    if v and time.time() - v[0] < FRESCO: return list(v[1])
    copia = _copia(arq)
    if copia is not None and os.path.exists(arq + '.por-mandar'):   # a cópia tem coisa nova que a nuvem ainda não tem: manda antes
        if _manda(col, doc, copia, arq): _guarda_copia(arq, copia, False)
        _VISTO[k] = (time.time(), copia); return list(copia)
    try:
        L = _le_paginas(_nuvem(arq), col, doc)
        if L is not None and L is not NAO_EXISTE: _NA_NUVEM[(col, doc)] = (time.time(), L); L = [x for p in L for x in p]
    except Exception as e: _avisa('leu', col, doc, arq, e); L = None
    if L is None: _VISTO[k] = (time.time(), copia or []); return copia or []   # sem a nuvem: a cópia (e não insiste a cada leitura)
    if L is NAO_EXISTE:                                                # a primeira vez: o que estava no arquivo sobe
        L = copia or []
        _guarda_copia(arq, L, not _manda(col, doc, L, arq))
    else: L = list(L); _guarda_copia(arq, L, False)
    _VISTO[k] = (time.time(), L); return list(L)


def grava(col, doc, arq, linhas):
    with _TRAVA:
        linhas = list(linhas); _guarda_copia(arq, linhas, True); _VISTO[(col, doc, arq)] = (time.time(), linhas)
        if _manda(col, doc, linhas, arq): _guarda_copia(arq, linhas, False)


def acrescenta(col, doc, arq, linha):
    """põe UMA linha no fim, lendo e gravando sob a mesma trava (ler, somar e gravar em dois passos perdia a linha do outro)."""
    with _TRAVA: grava(col, doc, arq, le(col, doc, arq) + [linha])
