"""O PEDIDO DO APP, na nuvem: como a ponte o acha e o pega, o que o app mostra enquanto espera, e como ele volta respondido.

    nasce no app (estado novo) → a ponte o pega (recebido), e ele fica anotado no PC → o app mostra quem responde, o passo e a fala sendo escrita
    → volta com a resposta (feito) ou com o motivo (falhou)

Cada pedido é um documento de stellaPedidos: {para: o robô, acao, dados, de: quem fala, estado}. A cada mudança o sinal acorda o app, e só então
ele lê: nada aqui olha de tempo em tempo. Quem escreve é o robô do pedido, com o crachá dele."""
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
import calendar, json, os, threading, time, urllib.error
import cracha

FS = casa.firestore(casa.ESCRITORIO)
ROBO = casa.ROBOS[0]   # a caixa de pedidos é uma só, a do Argus: é ele quem cuida do PC
MOSTRA = {'quem': 200, 'andamento': 200, 'escrevendo': casa.PACOTE, 'ja': casa.PACOTE}   # o que o app mostra enquanto se espera, e quantas letras cabem: quem vai responder · o passo · a fala sendo escrita · as falas já prontas
_SINAL = {'erro': None, 'log': print}


# ── o que se escreve e se lê na nuvem ───────────────────────────────────────────────────────────────

def para_a_nuvem(v):
    """um valor do Python, como o Firestore o guarda"""
    if v is None: return {'nullValue': None}
    if isinstance(v, bool): return {'booleanValue': v}
    if isinstance(v, int): return {'integerValue': str(v)}
    if isinstance(v, float): return {'doubleValue': v}
    if isinstance(v, dict): return {'mapValue': {'fields': {k: para_a_nuvem(x) for k, x in v.items()}}}
    if isinstance(v, (list, tuple)): return {'arrayValue': {'values': [para_a_nuvem(x) for x in v]}}
    return {'stringValue': str(v)}


def da_nuvem(x):
    """um valor do Firestore, no Python (a hora vira segundos)"""
    for tipo, faz in (('stringValue', str), ('integerValue', int), ('doubleValue', float), ('booleanValue', bool)):
        if tipo in x: return faz(x[tipo])
    if 'arrayValue' in x: return [da_nuvem(y) for y in x['arrayValue'].get('values', [])]
    if 'mapValue' in x: return {k: da_nuvem(y) for k, y in x['mapValue'].get('fields', {}).items()}
    if 'timestampValue' in x:
        s = x['timestampValue']; return calendar.timegm(time.strptime(s[:19], '%Y-%m-%dT%H:%M:%S')) + (float('0' + s[19:].rstrip('Z')[:4]) if s[19:20] == '.' else 0)
    return None


def escreve(escrita, robo=ROBO):
    """uma escrita na nuvem do escritório, com o crachá do robô → o que ela respondeu"""
    return cracha.chama('POST', FS + ':commit', {'writes': [escrita]}, robo=robo)


def _de(doc): return doc.get('para') or ROBO


def _muda(doc, campos, com_hora=False, se=None):
    """muda só estes campos do pedido, e o sinal acorda o app · com_hora = anota quando foi · se = só se ninguém mexeu nele desde esta versão"""
    w = {'update': {'name': doc['_nome'], 'fields': {k: {'stringValue': v} for k, v in campos.items()}}, 'updateMask': {'fieldPaths': list(campos)}}
    if com_hora: w['updateTransforms'] = [{'fieldPath': 'respondido', 'setToServerValue': 'REQUEST_TIME'}]
    if se: w['currentDocument'] = {'updateTime': se}
    escreve(w, _de(doc)); sinal(_de(doc))


# ── nasce, é pego, e fica anotado ────────────────────────────────────────────────────────────────

def novos(robo, acoes):
    """os pedidos que ainda ninguém pegou, para este robô, das ações que quem pergunta sabe fazer"""
    igual = lambda campo, valor: {'fieldFilter': {'field': {'fieldPath': campo}, 'op': 'EQUAL', 'value': {'stringValue': valor}}}
    q = {'structuredQuery': {'from': [{'collectionId': 'stellaPedidos'}], 'where': {'compositeFilter': {'op': 'AND', 'filters': [igual('para', robo), igual('estado', 'novo')]}}}}
    L = []
    for d in cracha.chama('POST', FS + ':runQuery', q, robo=robo):
        if 'document' not in d: continue
        doc = d['document']; p = {k: da_nuvem(x) for k, x in doc.get('fields', {}).items()}
        if p.get('acao') in acoes: L.append(dict(p, _nome=doc['name'], _id=doc['name'].rsplit('/', 1)[1], _versao=doc.get('updateTime')))
    return L


def pega(doc):
    """A PONTE PEGA O PEDIDO: só se ninguém mexeu nele desde que foi lido. O PC e a nuvem leem os mesmos: quem pega primeiro atende.
    → False: outro já o pegou"""
    try: _muda(doc, {'estado': 'recebido'}, com_hora=True, se=doc.get('_versao')); return True
    except urllib.error.HTTPError as e:
        if e.code in (400, 409, 412): return False
        raise


def guardavel(doc): return {k: doc[k] for k in ('_nome', '_id', 'dados', 'acao', 'para', 'de') if k in doc}   # o que basta guardar de um pedido para respondê-lo depois


def _anotado(CX, doc): return os.path.join(CX, 'em-curso', str(doc.get('_id')) + '.json')


def anota(CX, doc, vezes=0):
    """FICA ANOTADO no PC até terminar: se ele religar no meio, o pedido não se perde (ponte_stella.retoma_os_pedidos)"""
    try: f = _anotado(CX, doc); os.makedirs(os.path.dirname(f), exist_ok=True); json.dump({'doc': guardavel(doc), 'vezes': vezes}, open(f, 'w', encoding='utf-8'), ensure_ascii=False)
    except Exception: pass   # a caixa falhou: o pedido segue (só não sobrevive a religar)


def terminou(CX, doc):
    """respondeu, falhou, ou passou a esperar a cabeça (aí quem o guarda é conversas_em_espera): já não está em curso"""
    try: os.remove(_anotado(CX, doc))
    except OSError: pass


def no_meio(CX):
    """os que o PC pegou e não terminou → [(o pedido, quantas vezes já foi atendido de novo)]"""
    p = os.path.join(CX, 'em-curso'); L = []
    for n in sorted(os.listdir(p)) if os.path.isdir(p) else []:
        try: c = json.load(open(os.path.join(p, n), encoding='utf-8')); L.append((c['doc'], c.get('vezes') or 0))
        except Exception:
            try: os.remove(os.path.join(p, n))
            except OSError: pass
    return L


# ── enquanto se espera, e a volta ───────────────────────────────────────────────────────────────

def mostra(doc, o_que, valor):
    """o que o app mostra no lugar do "pensando…" (MOSTRA). Só enquanto o pedido espera: respondido, a nuvem recusa"""
    _muda(doc, {o_que: str(valor)[:MOSTRA[o_que]]})


def responde(doc, resposta, estado='feito'):
    """A RESPOSTA VOLTA AO PEDIDO, inteira (resposta = um dicionário). A que não coube, ela diz que não coube: um pacote cortado no meio não abre no app"""
    texto = json.dumps(resposta, ensure_ascii=False)
    if len(texto) > casa.PACOTE:
        print('A RESPOSTA NÃO COUBE NO PACOTE (%d letras): %s' % (len(texto), doc.get('_id')), flush=True)
        texto = json.dumps({'texto': 'Senhor, a minha resposta ficou grande demais para a conversa. Ela está inteira no PC; peça em arquivo que eu mando.', **({'de': resposta['de']} if resposta.get('de') else {})}, ensure_ascii=False)
    _muda(doc, {'estado': estado, 'resposta': texto}, com_hora=True)


def falhou(doc, motivo, log=print):
    """se falhou, volta o motivo: nunca o silêncio"""
    try: responde(doc, {'erro': str(motivo)[:300]}, 'falhou')
    except Exception as e: log('o pedido que falhou (avisar, segue): %s' % str(e)[:160])


def sinal(robo=ROBO):
    """O SINAL ACORDA O APP: a hora desta mudança, no canal ao vivo. O app escuta esse número, e só então lê. Vai por fora (nunca atrasa nem
    derruba a resposta), e cada erro aparece uma vez só no registro."""
    def vai():
        try: cracha.chama('PUT', '%s/conversas/%s.json?auth=%s' % (casa.canal_vivo(casa.ESCRITORIO), robo, cracha.de(robo)), {'.sv': 'timestamp'}, prazo=5); _SINAL['erro'] = None
        except Exception as e:
            m = '%s: %s' % (type(e).__name__, str(e)[:120])
            if m != _SINAL['erro']: _SINAL['erro'] = m; _SINAL['log']('o sinal do pedido não foi (o app só vê a resposta ao voltar à frente): ' + m)
    threading.Thread(target=vai, daemon=True).start()
