"""ACHA A HISTÓRIA de que ele fala, e a conta, ou responde o que ele pergunta dela. É a página "Acha a história" do circuito.

    as palavras dela → soma os sinais de cada aula → ◇ alguma conta isso? · não: a linha de quem é, ou do lugar → ◇ é para contar, sem ninguém conferir? só a que tem certeza"""
import collections, math
from . import a_palavra
from .a_medida import ASSUNTO, Textos
from .a_mesa import DA_HISTORIA, Mesa, a_aula_inteira, escrito
from .as_aulas import enquanto_as_mesmas, lidas, partes_para_dizer
from .as_marcas import marca
from .as_palavras import DE_CONTAR, DE_DUVIDAR, DE_PERGUNTAR, que_dizem, sem
from .como_o_povo_diz import PASSAGEM, frases
from .o_endereco import livros_ditos
from .o_texto import trecho
from .os_livros import ANTIGO, capitulo_de, livros

CONTA, FOLGA = 0.55, 0.09        # daqui para cima a aula conta isso · e com essa vantagem sobre a de outro capítulo é ela, sem dúvida
NO_TITULO, NA_PARTE, NA_EXPLICACAO, NO_VERSICULO = 4, 3, 2, 1      # quanto pesa uma palavra, pelo lugar da aula em que está
Indice = collections.namedtuple('Indice', 'aulas palavras tamanho nomes')      # as aulas, prontas para achar · as palavras de cada uma, contadas · quantas são · os nomes que o povo dá: [(as palavras do nome, o versículo)]


@enquanto_as_mesmas()
def indice():
    """todas as aulas, prontas para achar a que conta uma história"""
    A, C = lidas().todas, []; do_povo = [({*que_dizem(n)}, trecho(d[0])[0][0]) for n, d in frases()[1].items() if d[1] == PASSAGEM]
    for a in A.values():
        c = collections.Counter(); C.append(c); explica, mais = a['explica'], a.get('mais') or ()
        for peso, T in ((NO_TITULO, [a['titulo']]), (NA_PARTE, [x[0] for x in explica]), (NA_EXPLICACAO, [x[1] for x in explica] + [m['se'] for m in mais]), (NO_VERSICULO, [t for _, t in trecho(a['trecho'])])):
            for w in que_dizem(' '.join(T)): c[w] += peso
    return Indice(Textos([(k, '') for k in A], C), C, [sum(c.values()) for c in C], do_povo)


@enquanto_as_mesmas(256)
def que_contam(assunto, passagem=None, este=None, n=2):
    """QUE AULA CONTA ISSO ("o que Jesus respondeu à mãe quando faltou o vinho") → ((a nota, a aula), …), a melhor primeiro. passagem = a que o Intelecto reconheceu ('João 2') · este = o versículo de que
    se vinha falando: sem palavra nenhuma da história ("qual é o contexto?"), é a dele · n=1: a que vai ser CONTADA, sem ninguém conferir, e por isso só a que tem certeza"""
    A = lidas().todas; I = indice(); dela = [w for w in dict.fromkeys(que_dizem(sem(DE_CONTAR, assunto))) if w not in DE_PERGUNTAR]
    soma, tudo = _pelas_palavras(I, dela); do_livro = set(livros_ditos(assunto)) & set([*livros()][:ANTIGO])      # Jonas, Rute, Daniel: no Antigo Testamento o nome do livro é o da pessoa
    nome, onde = _pelo_nome_do_povo(I, {*que_dizem(assunto)}); R = []
    if do_livro and not onde and len(dela) == 1: nome, onde = set(dela), min(do_livro) + ' 1:1'      # só o nome dele ("a história de Jonas"): começa no começo do livro
    for i, (k, _) in enumerate(I.aulas.L):
        V = {r for r, _ in trecho(A[k]['trecho'])}; cap = capitulo_de(A[k]['trecho'])
        nota = (soma[i] / tudo if tudo else este in V) + (0.6 + 0.4 * (nome >= set(dela))) * (onde in V) + 0.6 * (cap == passagem) + 0.2 * (este in V) + 0.2 * (cap.rsplit(' ', 1)[0] in do_livro)
        if nota >= CONTA: R.append((nota, k, cap, onde in V or cap == passagem or este in V))
    R.sort(reverse=True)
    return () if n == 1 and R and not _tem_certeza(R) else tuple((round(x, 2), A[k]) for x, k, *_ in R[:n])


def _pelas_palavras(I, W):
    """→ ({a aula: quanto as palavras da história pesam nela}, o peso de todas): a palavra rara pesa mais, e a aula comprida não ganha por ser comprida"""
    soma, tudo, N = collections.Counter(), 0, len(I.aulas.L)
    for w in W:
        F = I.aulas.formas(w, raiz=True); p = math.log(1 + N / sum(len(I.aulas.onde[v]) * x for v, x in F.items())) if F else math.log(1 + N); tudo += p; vezes = collections.Counter()
        for v, x in F.items():
            for i in I.aulas.onde[v]: vezes[i] += I.palavras[i][v] * x
        for i, k in vezes.items(): soma[i] += p * k / (k + 0.5 + 0.7 * I.tamanho[i] * N / sum(I.tamanho))
    return soma, tudo


def _pelo_nome_do_povo(I, W):
    """o nome que o povo dá à história, se ele o disse inteiro → (as palavras dele, o versículo); a palavra "parábola", sozinha, não escolhe nenhuma"""
    return max(((P, r) for P, r in I.nomes if P - {'parabola'} and P - {'parabola'} <= W), key=lambda x: (len(x[0] & W), x[0] <= W), default=(set(), None))


def _tem_certeza(R):
    """a passagem, o nome ou o versículo de que se falava diz que é ela; ou a folga sobre a de outro capítulo"""
    melhor = R[0]; folga = melhor[0] - next((r[0] for r in R if r[2] != melhor[2]), 0)
    return melhor[3] or folga >= FOLGA or melhor[0] >= ASSUNTO and folga >= FOLGA / 3


def as_aulas_dela(c, n=2):
    """as aulas da história de que ele fala, pelas palavras dele e pelo que o Intelecto entendeu (em espanhol, só por este)"""
    return [a for _, a in que_contam(' '.join(x for x in (c.entendeu, c.frase if c.lg == 'pt' or not c.entendeu else '') if x), c.passagem, c.este, n)]


# ── AS DUAS FERRAMENTAS ──────────────────────────────────────────────────────────────────────────────

def conta(c):
    """ELE QUER UMA HISTÓRIA, ou saber onde ela fica: a aula que a conta, como está escrita. A vida inteira de alguém ("a história de Moisés") não cabe numa aula: é a linha dele"""
    A = as_aulas_dela(c, 1)
    if not A: m = a_palavra.explica(c._replace(passagem=None)); return m if m and m.certa else None
    m = a_aula_inteira(A[0], c.lg); r = A[0]['trecho']; return m._replace(situacao='contar a história de ' + r, falas=['Está em %s, senhor. %s' % (r, m.falas[0])])


def responde(c):
    """ELE PERGUNTA UMA COISA DE UMA HISTÓRIA (o que alguém disse, por quê, quem estava ali): a dúvida que a aula já responde sai como está; o resto o Intelecto responde com a aula e os versículos na mesa,
    e o que não está neles sobe"""
    H = as_aulas_dela(c); m = duvida(H, c.entendeu or c.frase)
    if m or not H: return m
    saber = [('a-historia-de-' + a['trecho'], ['%s: %s' % tuple(x[:2]) for x in a['explica']] + ['%s %s' % (m['se'], m['diz']) for m in a.get('mais') or ()]) for a in H]
    return Mesa(DA_HISTORIA, partes_para_dizer(H[0]), saber + [escrito([r for r, _ in trecho(H[0]['trecho'])], c.lg)], False)


# ── A DÚVIDA QUE A AULA JÁ ESPERA ─────────────────────────────────────────────────────────────────────

def duvida(A, *T):
    """a que uma destas aulas já espera, dita quase com as mesmas palavras → a Mesa dela, ou None. T = a fala dele, e o que o Intelecto entendeu. Mede dos dois lados: "isso é pecado?" está inteiro em
    "existe pecado sem perdão?", e não é a mesma pergunta"""
    D = [_pronta(t) for t in T if t]
    for a in A:
        for x in a.get('mais') or ():
            q, mede = _pronta(x['se'])
            if any(min(d(q), mede(t)) >= ASSUNTO for t, d in D): return a_resposta_da_duvida(x)
    return None


def _pronta(t):
    """→ (a pergunta, sem as palavras em volta; a conta que a mede com outra). Uma palavra só não diz que pergunta é"""
    t = sem(DE_DUVIDAR, t); return t, indice().aulas.mede(t, ordem=False) if len(set(que_dizem(t)) - DE_PERGUNTAR) > 1 else lambda _: 0


def a_resposta_da_duvida(x): return Mesa(x['se'], ['%s %s' % (marca(x['versiculo']), x['diz'])], [], True)
