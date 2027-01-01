"""▤ A BÍBLIA INTEIRA: os 66 livros, palavra por palavra, em português (a Bíblia Livre) e em espanhol (a Reina-Valera de 1909).

    robos/elia/biblia/<a tradução>.txt, lido uma vez → o livro → o capítulo → o versículo → o texto. O versículo 0 é o título do salmo

O endereço é um só nas duas línguas, com o nome do livro em português: em espanhol só muda o que se mostra. É a caixa "A BÍBLIA INTEIRA" da página "ELIA · a aula do dia" do circuito."""
import functools
import casa

TRADUCAO = {'pt': ('livre.txt', 'Bíblia Livre'), 'es': ('reina-valera.txt', 'Reina-Valera 1909')}      # a língua → o arquivo, e o nome da tradução
ANTIGO = 39                      # quantos livros tem o Antigo Testamento: os primeiros


@functools.lru_cache(maxsize=None)
def _como_esta(lg):
    """o arquivo desta língua, com os nomes dos livros nela → {o livro: {o capítulo: {o versículo: o texto}}}"""
    B = {}
    for l in open(casa.robo('elia', 'biblia', TRADUCAO[lg][0]), encoding='utf-8'):
        r, _, texto = l.rstrip('\n').partition('\t'); livro, _, onde = r.rpartition(' '); cap, _, v = onde.partition(':')
        B.setdefault(livro, {}).setdefault(int(cap), {})[int(v)] = texto.strip()
    return B


@functools.lru_cache(maxsize=None)
def livros(lg='pt'):
    """o texto inteiro, nesta língua → {o livro, em português: {o capítulo: {o versículo: o texto}}}: os mesmos 66 nas duas, na mesma ordem"""
    return _como_esta('pt') if lg == 'pt' else dict(zip(_como_esta('pt'), _como_esta(lg).values()))


def nome_em(livro, lg): return livro if lg == 'pt' else dict(zip(_como_esta('pt'), _como_esta(lg)))[livro]


@functools.lru_cache(maxsize=1)
def so_em_espanhol():
    """os nomes de livro que só existem em espanhol (juan, mateo, hechos…)"""
    nomes = lambda lg: {casa.sem_acento(n.split()[-1]).lower() for n in _como_esta(lg)}; return nomes('es') - nomes('pt')


# ── um endereço por escrito ─────────────────────────────────────────────────────────────────────────

def escreve(livro, cap, de=None, ate=None):
    """→ 'Romanos 3:27-31' · 'Romanos 3:27' · 'Romanos 3', o capítulo inteiro"""
    return livro + ' %d' % cap + (':%d' % de if de else '') + ('-%d' % ate if ate and ate != de else '')


def capitulo_de(r): return r.split(':')[0]                # 'Romanos 3:27' → 'Romanos 3'


def existe(livro, cap, de=None, ate=None):
    """◇ existe? → (sim ou não, por que não, o mais perto que existe)"""
    C = livros()[livro]; fim = len(C)
    if cap not in C: return False, '%s termina no capítulo %d' % (livro, fim) if cap else 'os capítulos começam no 1', escreve(livro, fim, de if de and C[fim].get(de) else None)
    ultimo = max(C[cap])
    if de and ate > ultimo: return False, '%s %d termina no versículo %d' % (livro, cap, ultimo), escreve(livro, cap, ultimo)
    if de and not C[cap].get(de): return False, 'os manuscritos mais antigos não têm %s %d:%d, e a Bíblia Livre o deixa vazio' % (livro, cap, de), escreve(livro, cap, de + 1)
    return True, '', None
