"""O PEDIDO DO APP, na nuvem: como a ponte o acha e o pega, o que o app mostra enquanto espera, e como ele volta respondido.

    nasce no app (estado novo) → fica anotado no PC, e a ponte o pega (recebido) → o app mostra quem responde, o passo e a fala sendo escrita
    → volta com a resposta (feito) ou com o motivo (falhou) · a nuvem não respondeu? a resposta espera aqui, pronta, e vai na volta seguinte

Cada pedido é um documento de stellaPedidos: {para: o robô, acao, dados, de: quem fala, estado}. A cada mudança o sinal acorda o app, e só então
ele lê: nada aqui olha de tempo em tempo. Quem escreve é o robô do pedido, com o crachá dele."""
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
import json, os, threading, urllib.error
import cracha, saude, valores

FS = casa.firestore(casa.ESCRITORIO)
ROBO = casa.ROBOS[0]   # a caixa de pedidos é uma só, a do Argus: é ele quem cuida do PC
MOSTRA = {'quem': 200, 'andamento': 200, 'escrevendo': casa.PACOTE, 'ja': casa.PACOTE}   # o que o app mostra enquanto se espera, e quantas letras cabem: quem vai responder · o passo · a fala sendo escrita · as falas já prontas
_SINAL = {'erro': None, 'log': print}


# ── o que se escreve e se lê na nuvem ───────────────────────────────────────────────────────────────

def escreve(escrita, robo=ROBO):
    """uma escrita na nuvem do escritório, com o crachá do robô → o que ela respondeu"""
    return cracha.chama('POST', FS + ':commit', {'writes': [escrita]}, robo=robo)


def _de(doc): return doc.get('para') or ROBO


def _muda(doc, campos, com_hora=False, se=None):
    """muda só estes campos do pedido, e o sinal acorda o app · com_hora = anota quando foi · se = só se ninguém mexeu nele desde esta versão"""
    w = {'update': {'name': doc['_nome'], 'fields': valores.campos(campos)}, 'updateMask': {'fieldPaths': list(campos)}}
    if com_hora: w['updateTransforms'] = [{'fieldPath': 'respondido', 'setToServerValue': 'REQUEST_TIME'}]
    if se: w['currentDocument'] = {'updateTime': se}
    escreve(w, _de(doc)); sinal(_de(doc))


# ── nasce, é pego, e fica anotado ────────────────────────────────────────────────────────────────

def busca(robo, **iguais):
    """os pedidos deste robô que têm estes campos, do mais velho para o mais novo"""
    F = [{'fieldFilter': {'field': {'fieldPath': k}, 'op': 'EQUAL', 'value': {'stringValue': v}}} for k, v in dict(iguais, para=robo).items()]
    q = {'structuredQuery': {'from': [{'collectionId': 'stellaPedidos'}], 'where': {'compositeFilter': {'op': 'AND', 'filters': F}}}}
    D = [d['document'] for d in cracha.chama('POST', FS + ':runQuery', q, robo=robo) if 'document' in d]
    return sorted((dict(valores.do_documento(d), _nome=d['name'], _id=d['name'].rsplit('/', 1)[1], _versao=d.get('updateTime')) for d in D), key=lambda p: p.get('quando') or 0)


def novos(robo, acoes):
    """os pedidos que ainda ninguém pegou, para este robô, das ações que quem pergunta sabe fazer"""
    return [p for p in busca(robo, estado='novo') if p.get('acao') in acoes]


def como_esta(doc):
    """o estado dele agora, na nuvem: novo, recebido, feito, falhou ou cancelado; None = já não existe"""
    try: return valores.do_documento(cracha.chama('GET', 'https://firestore.googleapis.com/v1/' + doc['_nome'], robo=_de(doc))).get('estado')
    except urllib.error.HTTPError as e:
        if e.code == 404: return None
        raise


def pega(CX, doc):
    """PEGA O PEDIDO, e antes disso ele FICA ANOTADO: se este corpo cair entre uma coisa e outra, não se perde. O PC e a nuvem leem os mesmos: quem pega primeiro atende, nunca os dois
    → False: outro já o pegou"""
    anota(CX, doc)
    try: meu = _e_meu(doc)
    except Exception: solta(doc); raise            # não se sabe se foi: quem vê é no_meio
    if not meu: terminou(CX, doc)
    return meu


def _e_meu(doc):
    """só se ninguém mexeu nele desde que foi lido. O que já estava recebido (o PC o pegou, e caiu) muda de mão do mesmo jeito, e o balão diz"""
    try:
        if doc.get('estado') == 'recebido': _muda(doc, {'andamento': 'o PC caiu: continuo daqui, pela nuvem…'}, se=doc.get('_versao'))
        else: _muda(doc, {'estado': 'recebido'}, com_hora=True, se=doc.get('_versao'))
        return True
    except urllib.error.HTTPError as e:
        if e.code in (400, 409, 412) or e.code == 403 and como_esta(doc) != doc.get('estado'): return False      # (403: a regra não deixa pegar o que outro já pegou)
        raise


def guardavel(doc): return {k: doc[k] for k in ('_nome', '_id', 'dados', 'acao', 'para', 'de') if k in doc}   # o que basta guardar de um pedido para respondê-lo depois


_NA_MAO = set()      # os que este programa atende agora. O que está anotado e não está aqui ficou no meio: o PC religou, ou a nuvem não recebeu a resposta


def _anotado(CX, doc): return os.path.join(CX, 'em-curso', str(doc.get('_id')) + '.json')


def anota(CX, doc, vezes=0, **pronta):
    """FICA ANOTADO no PC até terminar: se ele religar no meio, o pedido não se perde. pronta = {resposta, estado}: já foi pensada, e só falta a nuvem a receber"""
    _NA_MAO.add(doc.get('_id'))
    try: saude.grava(_anotado(CX, doc), {'doc': guardavel(doc), 'vezes': vezes, **pronta})
    except OSError: pass     # a caixa falhou: o pedido segue (só não sobrevive a religar)


def por_entregar(CX):
    """◇ há pedido que ficou no meio: uma resposta pronta que a nuvem não recebeu, ou um que não se sabe se foi pego?"""
    p = os.path.join(CX, 'em-curso'); return [n[:-5] for n in (os.listdir(p) if os.path.isdir(p) else []) if n.endswith('.json') and n[:-5] not in _NA_MAO]


def solta(doc):
    """não deu para saber se foi pego, ou se a resposta chegou: fica anotado, e a volta seguinte vê (no_meio)"""
    _NA_MAO.discard(doc.get('_id'))


def terminou(CX, doc):
    """respondeu, falhou, ou passou a esperar a cabeça (aí quem o guarda é conversas_em_espera): já não está em curso"""
    try: os.remove(_anotado(CX, doc))
    except OSError: pass
    solta(doc)


def no_meio(CX, log=print):
    """O QUE FICOU NO MEIO. A resposta estava pronta: vai agora. Ninguém o pegou ainda, ou outro já o respondeu (a nuvem, com o PC caído): sai daqui.
    → [(o pedido, quantas vezes já foi atendido de novo)]: os que é preciso atender outra vez"""
    L = []
    for id_ in sorted(por_entregar(CX)):
        arq = _anotado(CX, {'_id': id_})
        try: c = json.load(open(arq, encoding='utf-8')); doc = c['doc']
        except FileNotFoundError: continue                                        # (terminou agora mesmo)
        except (OSError, ValueError, KeyError): os.remove(arq); continue
        if c.get('resposta'): entrega(CX, doc, c['resposta'], c['estado'], log)
        elif como_esta(doc) == 'recebido': L.append((doc, c.get('vezes') or 0))
        else: terminou(CX, doc)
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


def entrega(CX, doc, resposta, estado='feito', log=print):
    """A RESPOSTA NÃO SE PERDE. A nuvem não respondeu (a internet caiu na hora): fica anotada, pronta, e vai na volta seguinte (no_meio). A nuvem a recusou (ele cancelou o
    pedido, ou outro já o respondeu): repetir não muda, e ela sai daqui → False: ficou por entregar"""
    try: responde(doc, resposta, estado)
    except Exception as e:
        if not (isinstance(e, urllib.error.HTTPError) and e.code < 500 and e.code not in (401, 429)):
            anota(CX, doc, resposta=resposta, estado=estado); solta(doc); log('a resposta de %s está pronta, e espera a nuvem: %s' % (doc.get('_id'), str(e)[:160])); return False
        log('a nuvem recusou a resposta de %s (%s): já não a espera' % (doc.get('_id'), e))
    terminou(CX, doc); return True


def falhou(CX, doc, motivo, log=print):
    """se falhou, volta o motivo, em palavras que o dono lê no balão: nunca o silêncio"""
    return entrega(CX, doc, {'erro': em_palavras(motivo)}, 'falhou', log)


def em_palavras(motivo):
    """POR QUE NÃO DEU, uma frase sem ponto para pôr depois de "não respondeu: ". O que é de dentro do programa fica no registro"""
    if isinstance(motivo, urllib.error.HTTPError): return 'a nuvem recusou o que eu pedi a ela (erro %d)' % motivo.code if motivo.code < 500 else 'a nuvem está fora do ar agora'
    if isinstance(motivo, OSError): return 'a internet falhou no meio' if isinstance(motivo, (urllib.error.URLError, ConnectionError, TimeoutError)) else 'não consegui usar um arquivo do PC'
    if isinstance(motivo, str) or type(motivo) in (ValueError, RuntimeError): return str(motivo)[:300]      # (os da casa já são escritos para ele)
    return 'deu um erro por dentro (%s)' % type(motivo).__name__


def sinal(robo=ROBO):
    """O SINAL ACORDA O APP: a hora desta mudança, no canal ao vivo. O app escuta esse número, e só então lê. Vai por fora (nunca atrasa nem
    derruba a resposta), e cada erro aparece uma vez só no registro."""
    def vai():
        try: cracha.ao_vivo('conversas/' + robo, {'.sv': 'timestamp'}, robo, prazo=5); _SINAL['erro'] = None
        except Exception as e:
            m = '%s: %s' % (type(e).__name__, str(e)[:120])
            if m != _SINAL['erro']: _SINAL['erro'] = m; _SINAL['log']('o sinal do pedido não foi (o app só vê a resposta ao voltar à frente): ' + m)
    threading.Thread(target=vai, daemon=True).start()
