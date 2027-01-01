"""O QUE O INTELECTO ANOTA A MAIS quando quem responde é a Elia, na mesma leitura em que ele diz o que fazer. Nenhuma palavra dele é procurada para adivinhar isso outra vez.

    sempre: em que língua ele quer a Bíblia, e de que passagem fala
    ela acabou de oferecer as partes de um capítulo → qual ele quer · a pergunta da aula está no ar → o que ele respondeu a ela, e como foi"""
from .a_aula_do_dia import pergunta_no_ar
from .a_resposta_dele import COMO_FOI
from .as_partes import NENHUMA, oferecidas

LEITURA = (('lingua_dos_versiculos', ('não falou disso', 'espanhol', 'português'),
            'em que língua ele quer a Bíblia (os versículos, a leitura, as aulas). "espanhol": pediu em espanhol, ou reclamou que veio em português · "português": pediu para voltar, ou reclamou que veio em espanhol · "não falou disso": o resto, também quando só fala nessa língua.'),
           ('passagem', None, 'o livro e o capítulo onde está a história, a cena ou a parábola de que ele fala, mesmo que ele não diga onde: Davi e Golias = "1 Samuel 17" · o dilúvio = "Gênesis 7" · a tempestade no mar = "Marcos 4". Vazio, se ele não fala de nenhuma.'))


def leitura(a=None, fio=()):
    """→ os campos que ele preenche: (o nome, as opções ou o tamanho, o que pôr nele). a = a aula aberta · fio = a conversa até aqui"""
    return LEITURA + _a_parte([*oferecidas(fio)]) + (_a_resposta(a) if pergunta_no_ar(a) else ())


def _a_parte(P):
    return (('a_parte', (*P, NENHUMA), 'qual das partes que a professora acabou de oferecer ele quer: %s, que é a última. Ele a diz pelo número, pelo nome ou pelo assunto dela; se só '
             'aceitou ("sim", "quero"), é a 1. "%s": não quer nenhuma, ou fala de outra coisa.' % (' · '.join('"%s"' % x for x in P), NENHUMA)),) if P else ()


def _a_resposta(a):
    """quem sabe se é a certa é ele, comparando com a da aula, que vai escrita ao lado; a pergunta que não tem resposta certa ("que dom o senhor vê em si?") só quer saber se ele respondeu"""
    boa = a.get('boa') and ' · '.join('"%s"' % x for x in dict.fromkeys(a['boa'] + [a['resposta']]))
    return (
        ('o_que_ele_respondeu', 80, 'em poucas palavras, a resposta dele à pergunta da aula: "%s" Vazio, se a fala dele não responde a ela: é uma pergunta, um pedido, um cumprimento, um agradecimento, um amém, ou ele conta como está.' % a['pergunta'], 'interpretacao'),
        ('a_resposta_da_aula', tuple(k for k in COMO_FOI if (k == 'respondeu') != bool(boa) or k in ('pediu ajuda', 'não respondeu')),
         ('compare o que ele respondeu com a resposta certa: %s. "certa": diz o mesmo, com as palavras dele, ou em poucas · "só um pedaço": falta uma parte do que ela diz · "errada": diz outra coisa, mesmo que pareça verdade, ou '
          'com uma palavra só' % boa if boa else 'essa pergunta não tem resposta errada. "respondeu": disse o que pensa, ou o que vive, sobre isso') + ' · "pediu ajuda": não sabe, não entendeu a pergunta, quer uma dica, ou quer que a repita · "não respondeu": o_que_ele_respondeu ficou vazio.', 'interpretacao'))
