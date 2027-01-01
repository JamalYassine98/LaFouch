"""▤ O QUE A STELLA ESTUDA: as aulas da Bíblia da escola dela (escola/intelecto/base: o mapa dos capítulos, quem é quem, as palavras, os lugares), lidas de lá, nunca copiadas.

    um assunto, um nome ou uma palavra → ◇ há uma linha que explica justamente aquele nome? é ela → ◇ não há? as que o mencionam, a melhor primeiro

As da escola são lidas uma vez: uma nova só vale quando o programa recomeça."""
import collections, functools, glob, json, os, re
import casa
from .a_medida import ASSUNTO, Textos, nomes
from .a_mesa import Mesa
from .as_palavras import DE_PERGUNTAR, miolo, que_dizem
from .o_endereco import livros_ditos
from .os_livros import livros

QUE_EXPLICAM = re.compile('quem-e-quem|as-palavras|os-lugares|o-mundo|de-onde-veio')      # as aulas que explicam gente, lugares e palavras, um por linha: as outras só mencionam
Linhas = collections.namedtuple('Linhas', 'todas explicam')      # as linhas, prontas para achar · [(as palavras do nome, as que são só dela: "SIMÃO", e não "CIRENE", é o livro?, o nome, a linha)]


@functools.lru_cache(maxsize=1)
def linhas():
    """cada uma com o nome do que explica: o capítulo ('Rute 2'), ou a palavra, a pessoa, o lugar ('GRAÇA')"""
    L, explicam, nomes_de_livro = [], [], {n.upper() for n in livros()}
    for arq in sorted(glob.glob(casa.escola('intelecto', 'base', '*biblia', '*.json'))):
        novas = list(_da_aula(json.load(open(arq, encoding='utf-8'))['livro'])); explica = QUE_EXPLICAM.search(os.path.basename(arq)); L += novas
        explicam += [({*que_dizem(n)}, {*que_dizem(re.split(' (?:de|do|da|dos|das) ', n, flags=re.I)[0])}, not explica, n, n + ': ' + r) for n, r in novas if explica or n in nomes_de_livro]
    return Linhas(Textos([(n, n + ': ' + r) for n, r in L]), explicam)


def _da_aula(texto):
    """as linhas de uma aula da escola → (o nome, o que diz). Com número, dentro de um livro: é o capítulo dele; fora de um livro: é um assunto"""
    livro = None
    for i, l in enumerate(texto.splitlines()):
        m = re.match(r'(?:- )?(\d{1,3})[.:] (.+)|- ([^:]{2,70}): (.+)', l.strip())
        if m and m.group(1) and livro: yield livro + ' ' + m.group(1), m.group(2)
        elif m:
            n, _, r = (m.group(2) or m.group(3) + ': ' + m.group(4)).partition(': ')
            if r and re.search(r'[^\W\d]{2}', n[:70]): yield n, r
        elif l.strip() and (i == 0 or l.isupper()):      # o título da aula, ou o de um livro dentro dela: daqui em diante, as linhas com número são os capítulos dele
            X = set(livros_ditos(l)); livro = X.pop() if len(X) == 1 else None if X else livro


@functools.lru_cache(maxsize=256)
def sabe(assunto, n=3):
    """O QUE ELAS DIZEM DE UM ASSUNTO ("o que é graça?" · "quem foi Barnabé?" · "onde fala de Davi e Golias?") → [(a nota, o nome, a linha)], a melhor primeiro. A que EXPLICA o que ele perguntou, pelo
    nome, tem nota maior que 1: o nome todo ("João Batista") antes do que só começa igual ("Judas": o Iscariotes), e a pessoa antes do livro com o nome dela. Sem essa, as que o mencionam"""
    f = miolo(assunto); todas, explicam = linhas(); w = {*que_dizem(f)} - DE_PERGUNTAR
    R = [(2 - 0.3 * (w != N) - 0.4 * livro, nome, x) for N, dela, livro, nome, x in explicam if w and (w == N or w <= dela and w <= nomes())]
    M = [(1.1, nome, x) for N, dela, _, nome, x in explicam if w and w <= dela]      # "a arca": a da aliança
    M += [(x if len(w) > 1 else min(x, 0.99), nome, r) for x, nome, r in todas.acha(f, 30, minimo=1, ordem=False) if x >= ASSUNTO]      # uma palavra só, no meio de uma linha que fala de outra coisa, ainda não é a resposta
    return sorted(R, key=lambda x: -x[0])[:n] or sorted(M, key=lambda x: (-x[0], len(x[2])))[:n]


def de(nome):
    """as linhas que têm exatamente este nome ('Rute 2')"""
    return [x for n, x in linhas().todas.L if n == nome]


def como_ela_diz(x, *mais):
    """uma linha → a Mesa: "GRAÇA: um presente…" vira “Graça”, senhor: um presente… (o endereço vai sem aspas: "Rute 2, senhor: …"). mais = as de quem tem o mesmo nome (José)"""
    n, _, t = x.partition(': '); n = n if re.search(r'\d', n) and not n.isupper() else ' '.join(w.lower() if i and len(w) < 3 else w.capitalize() for i, w in enumerate(n.split()))
    return Mesa('o que é ' + n, ['%s, senhor: %s' % (n if re.search(r'\d', n) else '“%s”' % n, re.sub(r': (?=[A-ZÀ-Ý])', '. ', t) if len(t) < 160 else t) + ''.join(' Há outro com o mesmo nome: ' + y.partition(': ')[2] for y in mais)], [], True)
