"""▤ AS AULAS DELE (robos/elia/aulas, um arquivo por livro), e O QUE CADA VERSÍCULO QUER DIZER.

    um endereço → ◇ há uma explicação escrita para ele? é ela → ◇ não há? a parte da aula que fala dele → ◇ são muitas partes? nada: quem chama as oferece

Uma aula nova, ou escrita de novo, vale na hora, sem a ponte recomeçar."""
import collections, functools, glob, json, os
import casa
from .as_marcas import marca
from .as_palavras import que_dizem
from .o_texto import trecho
from .os_livros import capitulo_de

Aulas = collections.namedtuple('Aulas', 'todas partes palavras')      # {o nome da aula: ela} · {o versículo: a parte da aula que o explica} · [(o capítulo, as palavras dela, como está escrita, o que quer dizer)]


def _os_arquivos(): return sorted(glob.glob(casa.robo('elia', 'aulas', '*.json')))


def enquanto_as_mesmas(n=1):
    """guarda o que a função fez (até n respostas) enquanto os arquivos das aulas são os mesmos"""
    def guarda(f):
        g = functools.lru_cache(n)(lambda _, *a, **k: f(*a, **k))
        return functools.wraps(f)(lambda *a, **k: g(tuple((x, os.path.getmtime(x)) for x in _os_arquivos()), *a, **k))
    return guarda


@enquanto_as_mesmas()
def lidas():
    """todas as aulas, lidas uma vez → Aulas"""
    A, V, P = {}, {}, []
    for arq in _os_arquivos():
        for a in json.load(open(arq, encoding='utf-8'))['aulas']:
            cap = capitulo_de(a['trecho']); A[a['id']] = a; P += [(cap, que_dizem(p), p, d) for p, d in a['palavras']]
            for x in a['explica']:
                if len(x) > 2: V.update((r, x[1]) for r, _ in trecho(cap + ':' + x[2]))      # (o assunto, o texto, os versículos dele)
    return Aulas(A, V, P)


def do_capitulo(cap):
    """as aulas de um capítulo ("Romanos 11"), na ordem"""
    return [a for a in lidas().todas.values() if capitulo_de(a['trecho']) == cap]


def que_falam_de(r):
    """as aulas que falam de um trecho"""
    V = {v for v, _ in trecho(r)} if ':' in r else ()
    return [a for a in do_capitulo(capitulo_de(r)) if any(v in V for v, _ in trecho(a['trecho']))]


def partes_para_dizer(a):
    """as partes de uma aula, até três, prontas para dizer: os versículos e a explicação"""
    return ['%s %s' % (marca(capitulo_de(a['trecho']) + ':' + x[2] if len(x) > 2 else a['hoje']), x[1]) for x in [x for x in a['explica'] if len(x) > 2] or a['explica']][:3]


# ── O QUE UM VERSÍCULO QUER DIZER ─────────────────────────────────────────────────────────────────────

@functools.lru_cache(maxsize=1)
def _explicados(): return dict(l.rstrip('\n').split('\t', 1) for l in open(casa.robo('elia', 'biblia', 'explica.txt'), encoding='utf-8') if '\t' in l)


def explicacao(r):
    """nas palavras dela → o texto, ou None. De um trecho de dois ou três, o de cada um, com o número; de um maior, as partes que falam dele, até duas aulas"""
    X, P = _explicados(), lidas().partes; V = [v for v, t in trecho(r) if t]
    if X.get(r) or not V: return X.get(r)
    if len(V) <= 3 and all(v in X for v in V): return ' '.join(X[v] if len(V) == 1 else '%s: %s' % (v.split(':')[1], X[v]) for v in V)
    T = list(dict.fromkeys(P.get(v) for v in V)); A = que_falam_de(r)
    if None in T: T = [a['explica'][-1][1] for a in A]      # as aulas de Romanos dizem na última parte o que o trecho inteiro quer dizer
    return ' '.join(T) if T and (len(A) == 1 or len(T) <= 5) else None
