"""▤ COMO O POVO DIZ (robos/elia/biblia/como-o-povo-diz.txt), lido uma vez. O arquivo tem quatro partes:

    NÃO ESTÁ      um ditado, que não é da Bíblia
    ESTÁ          uma frase famosa, que a Bíblia Livre diz com outras palavras
    PASSAGEM      o nome que o povo dá a uma história
    PARA A HORA   o que a gente vive → os versículos que servem"""
import functools, re
import casa
from .a_medida import Textos

NAO_ESTA, ESTA, PASSAGEM, PARA_A_HORA = 'NÃO ESTÁ', 'ESTÁ', 'PASSAGEM', 'PARA A HORA'


def _linhas():
    """→ (a parte do arquivo, as colunas)"""
    parte = ''
    for l in open(casa.robo('elia', 'biblia', 'como-o-povo-diz.txt'), encoding='utf-8'):
        if l.startswith('=='): parte = re.match(r'== ([^:,]+)', l).group(1)
        elif l.strip() and not l.startswith('#'): yield parte, l.rstrip('\n').split('\t')


@functools.lru_cache(maxsize=1)
def frases():
    """→ (as frases, prontas para achar; {a frase: (o endereço, o que ela é, o que a Elia acrescenta)})"""
    D = {}
    for parte, C in _linhas():
        if parte.startswith(PARA_A_HORA): continue
        r, F, *mais = C
        for f in F.split(' · '): D[f] = (r, parte, ' '.join(mais).strip())
    return Textos([(f, f) for f in D]), D


@functools.lru_cache(maxsize=1)
def horas():
    """→ {uma palavra dele: (o tema, os endereços)}; 'qualquer' = quando ele não diz para quê"""
    H = {}
    for parte, C in _linhas():
        if not parte.startswith(PARA_A_HORA): continue
        T, R = C; T = T.split(' · ')
        for t in T: H.setdefault(casa.sem_acento(t).lower(), (T[0], R.split(' · ')))
    return H
