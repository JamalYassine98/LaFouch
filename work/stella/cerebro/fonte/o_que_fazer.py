"""O QUE FAZER COM UMA FALA (dono 26/12): na mesma leitura em que entende, o Intelecto diz qual das três saídas é a dela: o nome de uma ferramenta de quem responde · conversar (basta
falar) · outra coisa (nenhuma delas faz isso: sobe a quem pensa). E o que ele disse tem consequência (conclui). É a caixa "O INTELECTO SUGERE UMA" da página "A FONTE"."""
import json, re
import casa

CONVERSAR, OUTRA = 'conversar', 'outra coisa'
TRABALHO = ('mexer', 'criar', 'entregar')      # as ações que mudam alguma coisa; olhar e nenhuma, não


def saidas(robo='argus', aula=None):
    """tudo o que o Intelecto pode dizer que se faz com uma fala a este robô"""
    from . import ferramentas; return tuple(ferramentas.de_quem(robo, aula)) + (CONVERSAR, OUTRA)


def conclui(f, pensada=''):
    """A CONSEQUÊNCIA DO QUE ELE DISSE na leitura (f), um lugar só para a conversa e para a prova da escola. pensada = a última fala do robô, quando foi quem pensa que a deu. O tipo de
    cada ferramenta (olha, mexe, para, cria) está no ensino dela"""
    if not isinstance(f, dict): return f
    from . import ferramentas; from .elia import a_resposta_dele, as_ferramentas
    if a_resposta_dele.ouviu(f): return f      # com a aula da Elia no ar, o que ele anotou da resposta já diz o que ela pede
    faz = str(f.get('o_que_fazer') or ''); linha = (ferramentas.FERRAMENTAS.get(faz) or ferramentas.ganhas().get(faz) or as_ferramentas.FAZ.get(faz) or ('',))[0]
    if linha and 'a_linha' in f and not _e_dela(str(f['a_linha']), faz + ' ' + linha): f['o_que_fazer'] = CONVERSAR      # copiou a linha de outra coisa: é a situação que ele achou, e não uma ferramenta
    tipo = ferramentas.ensino(str(f.get('o_que_fazer') or '')).get('acao'); ele, acao = f.get('ele'), f.get('que_acao')
    volta = ele == 'respondeu' or '?' in pensada and f.get('continua') == 'continua'
    if volta: f['volta'] = True                          # a resposta volta a quem perguntou, e não à mesa inteira (leitura.pela_mesa)
    if tipo and (ele == 'deu uma ideia' or ele == 'comentou' and tipo != 'olha') or ele == 'comentou' and f.get('o_que_fazer') in as_ferramentas.FAZ:
        f['o_que_fazer'] = CONVERSAR                     # só comentou, ou deu uma ideia: nada se mexe, e nenhum versículo que ele não pediu
    elif acao == 'criar' and tipo in ('olha', 'mexe') or acao == 'mexer' and tipo == 'olha' and ferramentas.so_consulta(f['o_que_fazer']) or acao == 'olhar' and tipo in ('mexe', 'para'):
        f['o_que_fazer'] = OUTRA                         # quer criar, ou mudar, e ela só olha; ou só quer saber, e ela mexe (mandou PARAR é para parar, seja qual for a palavra)
    elif f.get('o_que_fazer') == OUTRA and ele == 'perguntou' and f.get('bate') == 'sim':
        f['o_que_fazer'] = CONVERSAR                     # perguntou, e a situação é exatamente uma que a memória já responde
    elif f.get('o_que_fazer') == CONVERSAR and (ele in ('mandou', 'respondeu') and acao in TRABALHO or volta and pensada):
        f['o_que_fazer'] = OUTRA                         # mandou fazer, ou disse sim ao que se propôs: conversar não basta; ou respondeu a quem pensa, e é a ele que volta
    return f


def _e_dela(copiada, linha):
    """a linha que ele copiou é a desta ferramenta? (metade das palavras)"""
    W = lambda t: set(re.findall(r'[^\W_]{3,}', casa.sem_acento(t).lower())); w = W(copiada); return len(w & W(linha)) * 2 >= max(len(w), 1)
