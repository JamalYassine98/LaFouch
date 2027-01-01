"""O QUE A FONTE TEM PARA UMA FALA, escrito para quem vai pensar a resposta: a cabeça o recebe com o pedido dele e, se precisar de mais, roda o programa (fonte/biblia.py).

    a aula aberta, com o cuidado dela e o que fazer com a pergunta → o endereço dito, ou o último mostrado → ◇ é um ditado? → os versículos parecidos, e as linhas das aulas da Stella"""
from .a_aula_do_dia import mais_simples, o_que_ela_explica, pergunta_no_ar
from .a_busca import ditado, procura
from .a_medida import PARECE
from .a_mesa import de_qual, mostrados
from .as_marcas import marca
from .o_endereco import enderecos
from .o_que_a_stella_estuda import de, sabe
from .o_texto import capitulo, lingua_dele, trecho, versiculo, vizinho
from .os_livros import escreve

MAX = 4                          # quantos versículos parecidos, e quantas linhas das aulas


def mostra(frase, a=None, fio=()):
    """frase = a fala dele · a = a aula aberta · fio = a conversa até aqui → as linhas, cada uma uma vez só; '' = nada"""
    lg = lingua_dele(frase, fio); E, este = de_qual(frase, fio, a); ha_aula = bool(a and a.get('id'))
    L = ['se é a língua dos versículos que ele quer trocar, termine a fala com BIBLIA{es} (a Reina-Valera de 1909) ou BIBLIA{pt} (a Bíblia Livre): o app passa a mostrá-los nela'] + (_da_aula(a) if ha_aula else [])
    for e in E or (enderecos(este) if mostrados(fio) else []): L += _do_endereco(e, lg)      # o que ele disse, ou o último que ela mostrou
    if not E: L += _do_que_ele_lembra(frase, lg)
    return '\n'.join(dict.fromkeys(L + [x for _, P in (o_que_ela_explica(a) if ha_aula else []) for x in P]))


def _da_aula(a):
    L = ['uma boa resposta à pergunta da aula tem: ' + ' · '.join(a['boa']) if a.get('boa') else 'a pergunta da aula não tem resposta errada: ouça e agradeça']
    if a.get('cuidado'): L.append('o cuidado de hoje (só para você: nunca diga): ' + a['cuidado'])
    if pergunta_no_ar(a): L.append('A PERGUNTA ESTÁ NO AR. O que ele disse foi a resposta, certa, curta ou errada? Comece pelo que ele disse, complete, mostre %s, diga que guardou a resposta no caderno e o que vem amanhã (“%s”). Não foi? Responda, faça a pergunta de novo em palavras mais simples (%s) e termine com PERGUNTA{%s}. Ele não está bem? Só ouça, e termine com a marca.'
                                   % (marca(a['liga']), a['amanha'], mais_simples(a), a['id']))
    return L


def _do_endereco(e, lg):
    """o versículo, com o de antes e o de depois; o capítulo, inteiro; e do que ele fala"""
    if e['porque']: return ['%s não existe: %s' % (e['r'], e['porque'])]
    um = lambda v: [(v, versiculo(v, lg)['t'])] if v else []; T = um(vizinho(e['r'], -1)) + trecho(e['r'], lg) + um(vizinho(e['r'], 1)) if e['de'] else capitulo(e['livro'], e['cap'])
    return ['%s: %s' % x for x in T] + ['do que fala esse capítulo: ' + x for x in de(escreve(e['livro'], e['cap']))]


def _do_que_ele_lembra(frase, lg):
    d = ditado(frase); L = ['É um ditado do povo, e não está na Bíblia. O que está escrito de mais parecido: %s — %s %s' % (d[0], versiculo(d[0], lg)['t'], d[1])] if d else []
    return L + ['parecido (%.0f%%): %s — %s' % (x * 100, r, t) for x, r, t in procura(frase, MAX) if x >= PARECE] + ['das aulas da Bíblia: ' + x for _, _, x in sabe(frase, MAX)]
