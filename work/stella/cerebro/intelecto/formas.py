import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
# AS FORMAS E OS SENTIDOS DAS PALAVRAS (a matéria 1 de 12/12, que a escola usa para juntar as situações repetidas da colheita —
# escola/intelecto/colheita/juntar.py): cada palavra na forma base (simplemma, MIT) e os sentidos dela, os mesmos em pt e es (o Wordnet
# aberto) — unidades(). É do Intelecto (a língua). Até 19/12 este arquivo chamava-se modelo.py e trazia também o "Intelecto menor" (o leitor
# treinado, o catálogo): isso é a BIBLIOTECÁRIA DA STELLA, e mora em memoria/bibliotecaria.py. O PERFIL de cada situação (os Perfis) saiu em
# 14/12: work/obsoletos/intelecto-perfis-ate-14-12.py.
import os, re, functools, collections
from .porta import lista, lingua, inteira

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


def unidades(frase, lg=None):
    """o que a frase diz, em unidades: a FORMA de cada palavra ('f:ir', sem acento) e os SENTIDOS dela ('s:01146732-a') — os da palavra
    como veio E os da forma ("agradecido" é adjetivo; a forma, "agradecer", é verbo: os dois contam). As palavras que contam são as do
    intelecto (porta.lista: as abreviações por extenso, sem as vazias); o acento fica para o dicionário."""
    lg = lg or lingua(frase) or 'pt'; U = []; F = []
    ok = collections.Counter(lista(frase))
    for w0 in re.findall(r'[^\W\d_]+|\d+', (frase or '').lower()):
        k = casa.sem_acento(inteira(w0)); k1 = k[:-1] if len(k) > 4 and k.endswith('s') else k
        if not ok.get(k1): continue
        ok[k1] -= 1; w = w0 if k == casa.sem_acento(w0) else k
        f = forma(w, lg); F.append(casa.sem_acento(f)); U.append('f:' + F[-1])
        U += ['s:' + x for x in dict.fromkeys(sentidos(w, lg) + sentidos(f, lg))]
    return U
