import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
# O LEITOR ENTENDE · matéria 1 da escola: AS FORMAS E OS SENTIDOS (dono 12/12, falas 343–344: "o dicionário seria apenas um material escolar, do
# mesmo jeito que os audios treinaram o ouvido"). Os dois dicionários são o MATERIAL; o que o leitor aprende vem da COLHEITA:
#   · as FORMAS (simplemma, MIT): cada palavra vai à forma base — "fui"/"vou" = "ir", "obrigada" = "obrigado", "llegué" = "llegar";
#   · os SENTIDOS (o Wordnet aberto: pt CC BY-SA, es CC BY): cada forma ganha os sentidos possíveis, os MESMOS nas duas línguas
#     ("obrigado" e "gracias" se encontram; "rápido" = "veloz");
#   · o CONTEXTO (a colheita): cada situação aprende o seu PERFIL — as formas e os sentidos que aparecem nos jeitos dela, com mais peso para
#     o que é típico dela e raro nas outras. Um sentido que só um jeito usa pesa pouco; o que vários jeitos dela usam (palavras diferentes,
#     o mesmo sentido) pesa muito: é assim que ele aprende qual sentido vale ali ("ponto" de "direto ao ponto" ≠ "ponto de ônibus").
# Para ler uma frase nova, o leitor dá a nota de cada situação pelo perfil; se a melhor ganha por pouco ou tem nota baixa, diz DÚVIDA.
#   · as EXPRESSÕES (matéria 2, dono 12/12 "Sim"): as palavras que andam JUNTAS nos jeitos da colheita mais do que o acaso explica ("tudo bem",
#     "direto ao ponto" = direto+ponto, "boa noite") viram uma unidade a mais ('e:tudo_bem'), além das palavras soltas: o leitor as aprende do
#     material (Perfis), não de uma lista escrita à mão.
# Sem os dicionários instalados, usa só as formas que ele mesmo conhece (as palavras): nunca quebra, só entende menos.
import os, re, math, functools, collections
from .porta import lista, lingua, _ABREV

SENTIDOS_POR_PALAVRA = 3   # os sentidos mais comuns de cada forma (os raros enchem de ruído)
_WN = {}


def _wn(lg):
    if lg not in _WN:
        try:
            import wn
            wn.config.data_directory = os.environ.get('STELLA_WN') or os.path.join(os.path.expanduser('~'), '.stella', 'wn')
            _WN[lg] = wn.Wordnet('omw-%s:1.4' % lg)
        except Exception: _WN[lg] = None
    return _WN[lg]


@functools.lru_cache(maxsize=200000)
def forma(w, lg):
    """a forma base, COM acento (o dicionário de sentidos tem os acentos: "rápido")"""
    try:
        import simplemma; return simplemma.lemmatize(w, lang=(lg, 'es' if lg == 'pt' else 'pt')).lower()
    except Exception: return w


@functools.lru_cache(maxsize=200000)
def sentidos(w, lg):
    """os sentidos de uma palavra: o id do sentido sem a língua ('01146732-a'), o mesmo em pt e es"""
    W = _wn(lg)
    if W is None: return ()
    try: return tuple(s.id.split('-', 2)[-1] for s in W.synsets(w)[:SENTIDOS_POR_PALAVRA])
    except Exception: return ()


def unidades(frase, lg=None, expressoes=None):
    """o que a frase diz, em unidades: a FORMA de cada palavra ('f:ir', sem acento) e os SENTIDOS dela ('s:01146732-a') — os da palavra
    como veio E os da forma ("agradecido" é adjetivo; a forma, "agradecer", é verbo: os dois contam). As palavras que contam são as do
    leitor (porta.lista: as abreviações por extenso, sem as vazias); o acento fica para o dicionário."""
    lg = lg or lingua(frase) or 'pt'; U = []; F = []
    ok = collections.Counter(lista(frase))
    for w0 in re.findall(r'[^\W\d_]+|\d+', (frase or '').lower()):
        k = casa.sem_acento(w0); k = _ABREV.get(k, k); k1 = k[:-1] if len(k) > 4 and k.endswith('s') else k
        if not ok.get(k1): continue
        ok[k1] -= 1; w = w0 if k == casa.sem_acento(w0) else k
        f = forma(w, lg); F.append(casa.sem_acento(f)); U.append('f:' + F[-1])
        U += ['s:' + x for x in dict.fromkeys(sentidos(w, lg) + sentidos(f, lg))]
    if expressoes: U += ['e:%s_%s' % p for p in zip(F, F[1:]) if p in expressoes]   # as expressões que o leitor aprendeu (Perfis)
    return U


class Perfis:
    """O PERFIL DE CADA SITUAÇÃO, aprendido dos jeitos dela (o BM25: o que é típico dela e raro nas outras pesa mais).
    situacoes = {nome: [jeitos]}; lingua = {nome: 'pt'|'es'} (a língua de cada situação, para ler os jeitos dela)."""
    K1, B = 1.2, 0.75
    COMUM = 1500   # situações
    EXPR_VEZES, EXPR_FORCA = 5, 2.0   # a expressão: as duas formas juntas em 5 jeitos ou mais, e juntas e^2 ≈ 7 vezes mais que o acaso (o PMI)

    def __init__(s, situacoes, linguas=None):
        s.tf, s.tam, df = {}, {}, collections.Counter()
        s.expressoes = s.aprende_expressoes(situacoes, linguas)
        for n, J in situacoes.items():
            c = collections.Counter(u for j in J for u in set(unidades(j, (linguas or {}).get(n), s.expressoes)))
            s.tf[n], s.tam[n] = c, sum(c.values()); df.update(c.keys())
        N = len(situacoes) or 1; s.media = sum(s.tam.values()) / N or 1
        s.idf = {u: math.log(1 + (N - d + .5) / (d + .5)) for u, d in df.items()}
        s.por = collections.defaultdict(list)
        for n, c in s.tf.items():
            for u in c: s.por[u].append(n)

    def aprende_expressoes(s, situacoes, linguas=None):
        """a matéria 2: os pares de formas vizinhas que andam juntos nos jeitos mais do que o acaso explica"""
        um, dois = collections.Counter(), collections.Counter()
        for n, J in situacoes.items():
            for j in J:
                F = [u[2:] for u in unidades(j, (linguas or {}).get(n)) if u.startswith('f:')]
                um.update(F); dois.update(set(zip(F, F[1:])))
        t = sum(um.values()) or 1
        return {p for p, c in dois.items() if c >= s.EXPR_VEZES and math.log(c * t / (um[p[0]] * um[p[1]])) >= s.EXPR_FORCA}

    def notas(s, frase, lg=None, entre=None):
        """[(nota, situação)] da melhor para a pior; entre = só estas situações (o filtro do robô, da língua, de para quem)"""
        Q = collections.Counter(unidades(frase, lg, s.expressoes)); N = collections.Counter()
        for u, q in Q.items():
            idf = s.idf.get(u)
            if not idf or len(s.por[u]) > s.COMUM: continue   # a unidade que está em quase toda situação não separa nada (e pesa na conta)
            for n in s.por[u]:
                if entre is not None and n not in entre: continue
                tf = s.tf[n][u]; N[n] += idf * tf * (s.K1 + 1) / (tf + s.K1 * (1 - s.B + s.B * s.tam[n] / s.media))
        return sorted(((v, n) for n, v in N.items()), reverse=True)

    def le(s, frase, lg=None, entre=None, margem=1.25, minimo=0.0):
        """→ (a situação, a nota) ou (None, o porquê da DÚVIDA): a melhor precisa ganhar da segunda por `margem` e passar de `minimo`"""
        R = s.notas(frase, lg, entre)
        if not R: return None, 'nada'
        if R[0][0] < minimo: return None, 'nota baixa'
        if len(R) > 1 and R[0][0] < margem * R[1][0]: return None, 'empate'
        return R[0][1], R[0][0]
