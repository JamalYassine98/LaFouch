"""A BUSCA: onde está escrita uma frase lembrada, mesmo com palavras trocadas ou de outra tradução.

    o pedaço → a nota de cada versículo → ◇ é comprido, e passa de um para o seguinte? os dois juntos → ◇ o povo diz assim? vale o versículo de verdade

O ditado do povo também se acha aqui: ele não está na Bíblia, e o que volta é o que está escrito de mais parecido."""
import functools
from intelecto import lista
from .a_medida import Textos
from .as_palavras import miolo, todas
from .como_o_povo_diz import NAO_ESTA, frases
from .o_texto import lingua_de, versiculo, vizinho
from .os_livros import capitulo_de, escreve, livros

FAMOSA = 0.7                     # daqui para cima é a frase famosa (como o povo diz)
SEM_DUVIDA = 0.9                 # abaixo disto, uma frase comprida ainda pode ser de dois versículos seguidos


@functools.lru_cache(maxsize=2)
def versiculos(lg='pt'):
    """todos os versículos de uma tradução, prontos para achar"""
    return Textos([(escreve(l, c, v), t) for l, C in livros(lg).items() for c, V in C.items() for v, t in V.items() if v and t])


@functools.lru_cache(maxsize=512)
def procura(pedaco, n=3):
    """→ ((a nota de 0 a 1, o endereço, o texto), …), o melhor primeiro (CERTO: é aquele · PARECE: é parecido)"""
    lg = lingua_de(pedaco); f = miolo(pedaco); I = versiculos(lg); R = I.acha(f, n); famosa = frase_famosa(pedaco)
    if R and R[0][0] < SEM_DUVIDA and len(todas(f)) > 8: R += _de_dois(R, I.mede(f), lg)
    if famosa and famosa[2] != NAO_ESTA:      # a frase famosa vale pelo versículo de verdade
        nota, r = famosa[:2]; R = [x for x in R if x[1] != r] + [(max([nota] + [x[0] for x in R if x[1] == r]), r, versiculo(r, lg)['t'])]
    return tuple(sorted(dict.fromkeys(R), reverse=True)[:n])


def _de_dois(R, mede, lg):
    """o pedaço passa de um versículo para o seguinte? → os dois juntos, se juntos combinam bem mais"""
    L, alto = [], R[0][0] + 0.1
    for _, r, _ in R:
        for a, b in ((r, vizinho(r, 1)), (vizinho(r, -1), r)):
            if not (a and b and capitulo_de(a) == capitulo_de(b)): continue
            juntos = a + '-' + b.split(':')[1]; v = versiculo(juntos, lg)
            if v and mede(v['t']) > alto: L.append((mede(v['t']), juntos, v['t']))
    return L


# ── COMO O POVO DIZ ─────────────────────────────────────────────────────────────────────────────────

@functools.lru_cache(maxsize=512)
def frase_famosa(frase):
    """a que é esta → (a nota, o endereço, o que ela é, o que a Elia acrescenta), ou None. As duas têm de se cobrir ("o amor" não é "Deus é amor")"""
    I, D = frases(); f = miolo(frase); dele = {v for x in I.regua(f)[0].values() for v in x}
    for nota, d, _ in I.acha(f, 5, minimo=1):
        W = set(lista(d)); parte = len(W & dele) / max(1, len(W))
        if nota >= FAMOSA and (parte >= 0.6 or parte >= 0.4 and len(set(lista(f))) >= 3): return (nota, *D[d])
    return None


def ditado(frase):
    """é um ditado do povo, que não está na Bíblia? → (o endereço do que está escrito de mais parecido, o que ela acrescenta), ou None: nem parece, ou um versículo combina mais"""
    d = frase_famosa(frase)
    if not d or d[2] != NAO_ESTA: return None
    v = procura(frase, 1); return None if v and v[0][0] > d[0] else (d[1], d[3])
