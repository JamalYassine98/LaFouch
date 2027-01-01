"""A AULA ABERTA NA TELA DELE, e a pergunta dela, que continua no ar até ele responder. É a página "Faz a aula do dia" do circuito.

    o pedido do app traz o nome da aula ('rm-3-27') e o trecho → a aula, sabendo se ele já respondeu: ela acolheu a resposta quando mostrou o versículo que liga, sem a marca da pergunta"""
import time
from . import o_texto
from .as_aulas import lidas
from .as_marcas import NO_AR, marca, marcados, no_ar
from .o_endereco import CABE

HORAS = 12                       # até quando o que ela disse ainda é desta aula


def aula_aberta(dados):
    """a que o dono tem aberta na tela da Elia (dados do pedido do app: aula, trecho) → aula(…), ou None"""
    try:
        import conversa; desde = time.strftime('%Y-%m-%dT%H:%M', time.gmtime(time.time() - HORAS * 3600))
        return aula(dados.get('aula'), dados.get('trecho'), [x.get('texto') or '' for x in conversa.todas('elia') if x.get('de') == 'elia' and str(x.get('em')) >= desde])
    except Exception: return None


def aula(id_, trecho='', ditas=()):
    """→ a aula. ditas = as falas dela de hoje: uma acolheu a resposta ('respondida'); nenhuma traz a marca = ela só fez a pergunta na página ('na_pagina'). Um id que não existe não é erro: fica só o
    trecho aberto ("o versículo 29" é dele), ou None"""
    a = lidas().todas.get(id_)
    if a:
        respondida = any(a['liga'] in marcados(t) and not NO_AR.search(t) for t in ditas)
        return dict(a, respondida=respondida, na_pagina=not (any(NO_AR.search(t) for t in ditas) or respondida))
    v = o_texto.versiculo(str(trecho)) if trecho else None
    return {'trecho': v['r']} if v else None


def pergunta_no_ar(a): return bool(a and a.get('id') and not a.get('respondida'))


def mais_simples(a):
    """a pergunta de hoje de outro jeito: a ajuda da aula, com a pergunta, quando ela só diz onde olhar"""
    x = a.get('ajuda') or ''; return x if '?' in x else (x + ' ' + a['pergunta']).strip()


def continua(a, so_marca=False):
    """o fim da fala que não foi sobre a resposta: a pergunta de hoje outra vez, em palavras mais simples, e a marca"""
    return ('' if so_marca else '\n\nA nossa pergunta continua aqui, sem pressa: ' + mais_simples(a)) + ' ' + no_ar(a)


def o_que_ela_explica(a):
    """a aula de hoje, para explicar → as peças da mesa: a explicação, as palavras e o trecho (do comprido, o versículo de hoje), e o que ele pode perguntar. O cuidado não vem aqui: é só para ela ler, com a ficha
    (bibliotecaria.quem_responde)"""
    T = o_texto.trecho(a['trecho']); T = T if len(T) <= 2 * CABE else o_texto.trecho(a['hoje'])
    return [('a-aula-de-hoje', ['%s: %s' % tuple(x[:2]) for x in a['explica']] + ['“%s” quer dizer %s' % tuple(x) for x in a['palavras']] + ['%s: %s' % x for x in T])] + (
        [('o-que-ele-pode-perguntar-da-aula', ['%s %s %s' % (x['se'], marca(x['versiculo']), x['diz']) for x in a['mais']])] if a.get('mais') else [])
