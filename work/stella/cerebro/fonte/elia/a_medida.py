"""QUANTO UM TEXTO É AQUILO QUE SE LEMBRA, de 0 a 1. Uma conta só acha o versículo, a linha das aulas, o ditado do povo e a dúvida da aula.

    a nota = quanto do pedaço está no texto × quanto está na mesma ordem
    cada palavra pesa o quanto é rara · a mesma palavra dita de outra forma ("ajudarei" · "ajudo") vale um pouco menos

Um pedaço lembrado nunca vem com as palavras certas: "tudo posso naquele que me fortalece" está escrito "Posso todas as coisas em Cristo que me fortalece"."""
import collections, functools, math, os, re
from intelecto import lista
from .as_palavras import DE_PERGUNTAR, que_dizem, todas
from .os_livros import livros

CERTO, PARECE, ASSUNTO = 0.8, 0.45, 0.75      # daqui para cima: é aquele, ou quase igual · é parecido · fala disso
TETO, DESCONHECIDA = 6.0, 4.5      # o peso da palavra rara · o da que o texto não tem: a de outra tradução ("verbo", "elevo") não apaga o resto da frase
OLHADOS = 60                     # quantos textos, os que mais cobrem a frase, são medidos pela ordem
FINS = set('''a o e i u r m l ar er ir or ei eu iu ou ai ia ava iam avam aria eria iria ado ada ido ida ando endo indo am em aram eram iram ara era ira asse esse isse assem essem issem amo emo imo arei erei irei
arao erao irao aste este iste arem erem irem armo ermo irmo do da ndo ram ria va sse ste mo ro rem rei rao cao coe sao soe mento mente dor dora ade dade eza oso osa ico ica inho inha zinho zinha ito ita re vel vei
nte ncia'''.split())      # os fins de palavra: o que muda de uma forma para a outra


@functools.lru_cache(maxsize=1)
def nomes():
    """os nomes de gente e de lugar: as palavras que a Bíblia só escreve com maiúscula, também no meio da frase"""
    grande, pequena = collections.Counter(), collections.Counter()
    for C in livros('pt').values():
        for V in C.values():
            for t in V.values():
                for m in re.finditer(r'(?<=[a-zà-ÿ,;] )[A-Za-zÀ-ÿ]+', t or ''): (grande if m.group()[0].isupper() else pequena).update(que_dizem(m.group()))
    return {w for w in grande if grande[w] >= 8 * pequena[w]} - {'deu', 'senhor'}


class Textos:
    """textos com nome, prontos para achar por palavras. L = [(o nome, o texto)] · palavras = as de cada texto, quando quem chama já as leu"""
    def __init__(s, L, palavras=None):
        s.L = L; s.onde, s.raiz = {}, {}      # a palavra → os textos que a têm · as quatro primeiras letras → as palavras
        for i, (_, t) in enumerate(L):
            for w in palavras[i] if palavras else set(lista(t)): s.onde.setdefault(w, []).append(i)
        for w in s.onde: s.raiz.setdefault(w[:4], []).append(w)

    def formas(s, w, raiz=False):
        """a palavra, e as outras formas dela nos textos → {a palavra do texto: quanto vale}. raiz=True: só as da mesma raiz ("perdoar" · "perdoou"), e o nome de gente ou de lugar é só ele mesmo ("Pedro"
        não é "pedra"): um pedaço lembrado tem a ordem das palavras para conferir, e a pergunta de uma história não"""
        F = {w: 1.0} if w in s.onde else {}
        for v in s.raiz.get(w[:4], ()) if len(w) >= 4 and not (raiz and w in nomes()) else ():
            k = len(os.path.commonprefix((w, v))); x = k / max(len(w), len(v))
            if v != w and x >= 0.5 and max(len(w), len(v)) - k <= 6 and (not raiz or v not in nomes() and any(_e_o_fim(w, j) and _e_o_fim(v, j) for j in range(k, 3, -1))): F[v] = 0.55 + 0.35 * x
        return F

    def regua(s, frase, ordem=True):
        """a frase, pronta para medir → (as formas de cada palavra, o peso de cada uma, a conta: um texto → a nota). ordem=False: é um assunto, e não um pedaço lembrado: só quanto dele está no texto"""
        F = {w: s.formas(w) for w in lista(frase) if w not in DE_PERGUNTAR}
        peso = {w: min(TETO, math.log(1 + len(s.L) / (1 + len(s.onde[max(f, key=f.get)])))) if f else DESCONHECIDA for w, f in F.items()}; tudo = sum(peso.values())
        volta = {v: w for w, f in F.items() for v in f}; palavras = lambda t: [volta.get(w, volta.get(w[:-1], w) if w.endswith('s') else w) for w in todas(t)]
        A = [w for w in palavras(frase) if w not in DE_PERGUNTAR]
        def mede(t):
            T = set(lista(t)); B = palavras(t); segue, junto = _em_ordem(A, B) if ordem else (len(A), len(A))
            cobre = sum(peso[w] * max((x for v, x in f.items() if v in T), default=0) for w, f in F.items()) / tudo
            return round(min(1, cobre * (0.4 + (0.45 * segue + 0.15 * junto) / len(A)) + 0.01 * min(1, len(A) / len(B))), 3)      # quanto está nele · na mesma ordem · tudo junto · e, no empate, o mais curto
        return F, peso, mede

    def mede(s, frase, ordem=True): return s.regua(frase, ordem)[2]

    def acha(s, frase, n=3, minimo=2, ordem=True):
        """→ [(a nota, o nome, o texto)], a melhor primeiro. minimo = quantas palavras que dizem alguma coisa a frase precisa ter"""
        F, peso, mede = s.regua(frase, ordem); tem = {}
        if len(F) < minimo: return []
        for w, f in F.items():
            for v, x in f.items():
                for i in s.onde[v]: d = tem.setdefault(i, {}); d[w] = max(x, d.get(w, 0))
        C = sorted(((sum(peso[w] * x for w, x in d.items()) / sum(peso.values()), -i) for i, d in tem.items()), reverse=True)[:OLHADOS]
        return [(x, *s.L[-i]) for x, i in sorted(((mede(s.L[-i][1]), i) for c, i in C if c >= 0.25), reverse=True)[:n]]


def _e_o_fim(w, j): return w[j:] in FINS or not w[j:] and w[-1] not in 'aeiou'      # ("mago" tem fim, o "o": a raiz dele é "mag")


def _em_ordem(A, B):
    """→ (quantas palavras de A aparecem em B na mesma ordem, o maior pedaço seguido)"""
    L, J, maior = [0] * (len(B) + 1), [0] * (len(B) + 1), 0
    for a in A:
        l, j = [0], [0]
        for k, b in enumerate(B):
            l.append(L[k] + 1 if a == b else max(L[k + 1], l[k])); j.append(J[k] + 1 if a == b else 0)
        L, J = l, j; maior = max(maior, max(j))
    return L[-1], maior


def parecidas(a, b):
    """duas frases curtas dizem a mesma coisa? (todas as palavras de uma estão na outra, na ordem)"""
    return max((x[0] for p, q in ((a, b), (b, a)) for x in Textos([('', p)]).acha(q, 1, minimo=1)), default=0) >= CERTO
