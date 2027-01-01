"""AS MARCAS QUE ANDAM DENTRO DA FALA. Quem escreve a fala não escreve versículo: escreve a marca, e quem põe o texto é o programa. O app nunca as vê (a_fala.baloes as transforma).

    VERSICULO{Romanos 13:10} → o cartão do versículo · com " · es", o da tradução espanhola (quem põe a língua é a trava)
    PERGUNTA{rm-3-27}, no fim → ele não respondeu à pergunta da aula: ela continua no ar, e o app não guarda a fala dele no caderno
    BIBLIA{es} · BIBLIA{pt} → ele pediu os versículos nessa língua: o app guarda a escolha, e a manda em cada pedido"""
import re
from .o_endereco import um_versiculo

MARCA, NO_AR, NA_LINGUA = re.compile(r'VERS[IÍ]CULO\s*\{([^{}]*)\}', re.I), re.compile(r'\s*PERGUNTA\s*\{([^{}]*)\}', re.I), re.compile(r'\s*BIBLIA\{(es|pt)\}')


def marca(r, lg='pt'): return 'VERSICULO{%s%s}' % (r, '' if lg == 'pt' else ' · ' + lg)
def no_ar(aula): return 'PERGUNTA{%s}' % aula['id']
def na_lingua(lg): return 'BIBLIA{%s}' % lg


def marcados(t):
    """os versículos que uma fala mostra, na ordem"""
    return [e['r'] for e in map(um_versiculo, MARCA.findall(str(t or ''))) if e]
