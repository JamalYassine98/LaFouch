"""A RESPOSTA DELE À PERGUNTA DA AULA: o que o Intelecto anotou dela, e o que isso pede.

    ◇ respondeu? acolher: a certa, só um pedaço, ou outra · pediu ajuda? a pergunta de outro jeito · não era com ela? nenhuma das duas"""
from .a_aula_do_dia import mais_simples
from .a_mesa import Mesa
from .as_marcas import marca, no_ar
from .as_palavras import todas
from .as_partes import NENHUMA

A_RESPOSTA = ('aula-a-resposta-dele', 'aula-uma-ajuda')      # as duas ferramentas da pergunta que está no ar: acolher · ajudar
COMO_FOI = {'certa': A_RESPOSTA[0], 'só um pedaço': A_RESPOSTA[0], 'errada': A_RESPOSTA[0], 'respondeu': A_RESPOSTA[0], 'pediu ajuda': A_RESPOSTA[1], 'não respondeu': None}      # o que ele anota → o que isso pede


def ouviu(f):
    """a consequência do que ele anotou na leitura (f) → era com a pergunta da aula, ou com uma das partes que ela ofereceu? O que ele escreveu que o dono respondeu vale mais do que o nome que deu ("a Orfa", e "não
    respondeu"); e a que não é a certa só é resposta se, na mesma leitura, ele disse que o dono RESPONDEU: "não concordo com isso" é comentário"""
    from .. import o_que_fazer
    if f.get('a_parte', NENHUMA) != NENHUMA: f['o_que_fazer'] = 'biblia-explicar-um-versiculo'; return True
    foi = f.get('a_resposta_da_aula')
    if foi == 'não respondeu' and todas(f.get('o_que_ele_respondeu')) not in ([], ['vazio']): foi = 'errada'      # (às vezes ele escreve a palavra "Vazio" em vez de deixar vazio)
    if foi in ('errada', 'só um pedaço') and f.get('ele') not in ('respondeu', None): foi = 'não respondeu'
    if foi: f['a_resposta_da_aula'] = foi
    faz = COMO_FOI.get(foi)
    if faz or f.get('o_que_fazer') in A_RESPOSTA: f['o_que_fazer'] = faz or o_que_fazer.OUTRA
    return bool(faz)


def acolhe(c):
    """ele respondeu, com as palavras dele → o versículo que liga, o caderno e o que vem amanhã; não era a certa: antes disso, a da aula. None: a pergunta não tem resposta certa, e quem pensa acolhe o que ele contou"""
    a = c.aula
    if not a.get('boa') or c.foi not in ('certa', 'só um pedaço', 'errada'): return None
    outra = c.foi != 'certa'
    return Mesa('a resposta dele à pergunta da aula é outra, ou só um pedaço' if outra else 'ele acertou a pergunta da aula',
                ['%sRepare no que está escrito: %s%s\n\nGuardei a sua resposta no caderno. Amanhã: %s\n\nQuer fazer uma oração curta comigo, para terminar?'
                 % ('A resposta da aula é esta, senhor:\n%s\n\n' % a['resposta'] if outra else 'Isso, senhor. ', marca(a['liga']), ' ' + a['depois'] if a.get('depois') else '', a['amanha'])], [], True)


def ajuda(c):
    """ele pediu ajuda → a pergunta de outro jeito, que continua no ar; a aula não tem ajuda escrita: antes, a última parte da explicação"""
    a = c.aula
    return Mesa('ele pede ajuda com a pergunta da aula', ['Tudo bem, senhor. Vamos de outro jeito. %s %s' % (('' if a.get('ajuda') else a['explica'][-1][1] + ' ') + mais_simples(a), no_ar(a))], [], True)
