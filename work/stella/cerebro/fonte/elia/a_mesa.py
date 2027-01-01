"""O QUE VAI À MESA DE QUEM RESPONDE: o que cada ferramenta da Elia recebe (o Pedido), e o que ela traz (a Mesa)."""
import collections
from .as_marcas import marca, marcados
from .o_endereco import enderecos
from .o_texto import trecho, versiculo

# o que ele disse · a conversa até aqui · a aula aberta · o que o Intelecto entendeu · os endereços ditos na fala · o versículo de que se vinha falando · a língua dele · a língua em que quer os versículos
# · a passagem de que fala ('João 2') · a parte que ele escolheu, das que ela ofereceu (a aula) · como foi a resposta dele à pergunta da aula
Pedido = collections.namedtuple('Pedido', 'frase fio aula entendeu E este lg na passagem parte foi')
Mesa = collections.namedtuple('Mesa', 'situacao falas saber certa')      # a situação · as falas prontas · o que se sabe, para explicar: [(o nome, [as peças])] · a 1ª fala responde sozinha?

# as situações que quem responde lê, e que mais de um lugar usa
ORAR, EXPLICAR = 'orar com ele agora, em poucas frases simples como estas, pelo que ele pediu', 'explicar o versículo'
DA_HISTORIA = 'responder o que ele pergunta desta história com o que está escrito nela: primeiro a resposta, com a marca do versículo que a diz, copiada como está; depois, em uma ou duas frases, o que estava acontecendo'


def diz(r, lg='pt'):
    """como o versículo vai à mesa: a marca, que se escreve, e o texto, que se lê para explicar"""
    return '%s diz: %s' % (marca(r), versiculo(r, lg)['t'])


def escrito(R, lg): return 'o-texto', [diz(r, lg) for r in R]      # a peça dos versículos destes endereços


def a_aula_inteira(a, lg):
    """o que uma aula explica, do começo ao fim"""
    return Mesa(EXPLICAR, ['%s %s' % (marca(a['hoje']), ' '.join(x[1] for x in a['explica']))], [escrito([r for r, _ in trecho(a['trecho'])], lg)], True)


# ── DE QUE SE FALA ─────────────────────────────────────────────────────────────────────────────────

def mostrados(fio):
    """os versículos que ela mostrou nesta conversa, na ordem"""
    return [r for q, t in fio if q == 'robô' for r in marcados(t)]


def de_qual(frase, fio=(), a=None):
    """→ (os endereços ditos na fala, o versículo de que se vinha falando: o último que ela mostrou, ou o de hoje, na aula aberta). "O versículo 29" é do trecho aberto, ou do último que ela mostrou"""
    ultimo = next(iter(mostrados(fio)[-1:]), None); a = a or {}
    return enderecos(frase, a.get('trecho') or ultimo), ultimo or a.get('hoje')
