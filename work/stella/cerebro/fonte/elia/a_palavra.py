"""EXPLICA UMA PALAVRA, UMA PESSOA OU UM LUGAR da Bíblia, como já está escrito. Só a mesma palavra é resposta: "vinha" não explica "vinho".

    as palavras dele, e depois as do que o Intelecto entendeu → ◇ a aula aberta, ou o capítulo de que se fala, a explica? → ◇ há uma linha das aulas da Stella com aquele nome? → ◇ outras aulas a explicam?
    o que elas mais dizem → ◇ nada? vão a quem pensa a história de que se fala, as linhas que falam daquilo e as palavras parecidas"""
import os
from intelecto import lista
from . import a_historia, a_trava, o_versiculo_pedido
from .a_medida import nomes
from .a_mesa import Mesa
from .as_aulas import lidas
from .as_palavras import DE_CONTAR_UM_NOME, EM_VOLTA, do_assunto, sem
from .o_endereco import enderecos
from .o_que_a_stella_estuda import como_ela_diz, sabe
from .os_livros import capitulo_de


def explica(c):
    """→ a Mesa, ou None. Sem palavra nenhuma ("e o que significa?"), é do versículo que ele fala"""
    dele, foi = sem(EM_VOLTA, c.frase), _sem_enderecos(c.entendeu); linhas, parecidas = [], []; onde = [capitulo_de(r) for r in ((c.aula or {}).get('trecho'), c.este) if r]
    if not do_assunto(dele) and (not c.entendeu or enderecos(c.entendeu)): return o_versiculo_pedido.explica(c)
    for t in ([dele] if c.lg == 'pt' or not foi else []) + [sem(DE_CONTAR_UM_NOME, foi)]:      # (o que ele entendeu diz o nome que o dono não disse, "e quem era ele?", e como as aulas o escrevem: "Rut" é Rute)
        w = do_assunto(t); P = [x for x in lidas().palavras if w and all(any(_a_mesma(p, q) for q in x[1]) for p in w)]; I = [x for x in P if {*x[1]} == w]
        aqui = next((x for r in onde for x in I if x[0] == r), None); s = () if aqui else sabe(t); linhas += s
        if s and s[0][0] > 1.1: return como_ela_diz(*[x for n, _, x in s if n == 2] or [s[0][2]])
        palavra, diz = aqui[2:] if aqui else _o_que_mais_dizem(I)
        if diz: return Mesa('o que quer dizer ' + palavra, ['“%s”, senhor: %s.' % (_grande(palavra), diz)], [], True)
        parecidas += sorted(P, key=lambda x: (x[0] not in onde, len({*x[1]} ^ w)))[:2]
    return _as_pistas(c, linhas, parecidas)


def _as_pistas(c, linhas, parecidas):
    """não está escrita: a aula da passagem de que ele fala, as linhas que falam de tudo o que ele disse ("a mãe de Moisés"), e as palavras parecidas"""
    H = c.passagem and a_historia.responde(c); T = [a_trava.trava(x) for n, _, x in dict.fromkeys(linhas) if n >= 1 or not H]      # "quem era essa mulher?": a da passagem de que se fala, e não a primeira mulher da Bíblia
    T = list(dict.fromkeys(T[:2] + ['%s: %s' % (_grande(x[2]), x[3]) for x in parecidas] + T[2:]))
    if H: return H if H.certa else H._replace(falas=T[:3] + H.falas)
    return Mesa('responder a pergunta dele pelas aulas da Bíblia', T, [], False) if T else None


def _o_que_mais_dizem(I):
    """uma palavra que várias aulas explicam, cada uma no lugar dela → (como está escrita, o que elas mais dizem dela e, se duas ou mais dão outro sentido, ele também: "medo; em outros lugares, respeito").
    A que só vale ali ("aqui, …") não entra"""
    I = [x for x in I if not x[3].startswith('aqui')]
    if not I: return '', ''
    x, _ = _a_mais_dita(I); outras = [y for y in I if not _mesmo_sentido(x[3], y[3])]; y, vezes = _a_mais_dita(outras) if outras else (None, 0)
    return x[2], x[3] + ('; em outros lugares, ' + y[3] if vezes > 1 else '')


def _a_mais_dita(I):
    """→ (a explicação que mais aulas dão, quantas a dão); no empate, a dita igual por mais aulas, depois a mais curta, depois a primeira"""
    vezes, _, _, i = max((sum(1 for y in I if _mesmo_sentido(x[3], y[3])), sum(1 for y in I if x[3] == y[3]), -len(x[3]), -i) for i, x in enumerate(I)); return I[-i], vezes


def _mesmo_sentido(a, b): return a == b or {w[:3] for w in lista(a)} & {w[:3] for w in lista(b)}


def _a_mesma(p, q):
    """"interceder" · "intercede"; um nome é só ele mesmo"""
    return p == q or not {p, q} & nomes() and len(os.path.commonprefix((p, q))) >= max(4, 0.75 * max(len(p), len(q)))


def _sem_enderecos(t):
    for e in reversed(enderecos(t)): t = t[:e['onde'][0]] + t[e['onde'][1]:]
    return t


def _grande(t): return t[:1].upper() + t[1:]
