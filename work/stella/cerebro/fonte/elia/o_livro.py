"""DO QUE FALA UM LIVRO, OU UM CAPÍTULO, e quem o escreveu."""
import functools
import casa
from . import a_palavra, o_que_a_stella_estuda
from .a_mesa import Mesa
from .as_aulas import do_capitulo
from .as_palavras import todas
from .as_partes import oferece
from .o_endereco import livros_ditos, os_capitulos
from .os_livros import capitulo_de


def do_que_fala(c):
    """a linha dele nas aulas da Stella (cada livro e cada capítulo tem a sua) e, do capítulo, o nome das partes, para ele escolher. Não há linha: procura como palavra"""
    nome = (os_capitulos(c.E) or [l.upper() for l in livros_ditos(c.frase)] or [c.passagem])[0]; x = next(iter(o_que_a_stella_estuda.de(nome)), None)
    if not x: return a_palavra.explica(c)
    m = o_que_a_stella_estuda.como_ela_diz(x); return m._replace(falas=[(m.falas[0] + ' ' + oferece(do_capitulo(nome))).strip()])


@functools.lru_cache(maxsize=1)
def autores():
    """▤ QUEM ESCREVEU (robos/elia/biblia/quem-escreveu.txt) → {o livro, ou o salmo ('Salmos 90'): a resposta}"""
    D = {}
    for l in open(casa.robo('elia', 'biblia', 'quem-escreveu.txt'), encoding='utf-8'):
        if l.startswith('#') or not l.strip(): continue
        nome, t = l.rstrip('\n').split('\t'); livro, _, salmos = nome.partition('Salmos ')
        if not salmos: D[livro or nome] = t; continue
        for x in salmos.split(' · '): de, _, ate = x.partition('-'); D.update({'Salmos %d' % i: t for i in range(int(de), int(ate or de) + 1)})
    return D


def quem_escreveu(c):
    """a Bíblia, ou o livro, a carta, o salmo de que ele fala, para quem e quando: o que o livro diz, o que a tradição diz, e o que ninguém sabe"""
    livro = next(iter(livros_ditos(c.frase)), '')
    r = next(iter(os_capitulos(c.E)), None) or 'biblia' in todas(c.frase) and not (livro or c.E or c.passagem) and 'A Bíblia'
    r = r or next((x for x in (c.passagem, capitulo_de(c.este or '')) if x and x.startswith(livro)), livro)      # "esse salmo": o de que se falava
    nome = r if r in autores() else r.rsplit(' ', 1)[0]
    return Mesa('quem escreveu ' + nome, ['%s, senhor: %s' % (nome, autores()[nome])], [], True) if nome in autores() else None
