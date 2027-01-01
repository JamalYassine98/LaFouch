"""AS PALAVRAS QUE O INTELECTO LEVA AO CÉREBRO (cerebro/intelecto/lingua.json, que o porta lê), feitas do material da escola.

    pesos       a língua de cada palavra: o quanto ela é mais do português (a mais) ou do espanhol (a menos), contado nos jeitos e nas respostas da memória. A frase
                escrita na ficha da outra língua sai da conta, e a conta se refaz sem ela
    dicionario  as gírias e abreviações, nas duas línguas: escola/intelecto/palavras.jsonl, uma linha por escrita {escrita, tipo, pt, es}
    moldes      a parte IGUAL das frases da memória, uma vez só, com o que cabe na lacuna, e a que situação cada coisa leva. Só se lê: ainda não vai ao cérebro

    python3 work/stella/escola/lingua_vocab.py                                              faz o lingua.json (o dicionário ou a colheita mudou)
    python3 work/stella/escola/lingua_vocab.py moldes [es|pt] ["o começo ou o molde, com _ na lacuna"]      mostra os moldes"""
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
import collections, json, math, os, re
import intelecto, medir

DICIONARIO = casa.escola('intelecto', 'palavras.jsonl')
SAIDA = casa.cerebro('intelecto', 'lingua.json')
VOLTAS, VEZES = 3, 8            # quantas vezes a conta se refaz sem as frases da outra língua · a palavra precisa aparecer estas vezes
COMECO = (5, 3)                 # o começo só é molde em 5 ou mais jeitos, de 3 ou mais situações
LACUNA = 3                      # a lacuna só é molde com 3 ou mais palavras diferentes no mesmo lugar


# ── O QUE VAI AO CÉREBRO ───────────────────────────────────────────────────────────────────────

def dicionario():
    """→ {a escrita do cliente (sem acento, minúscula): {'pt': a palavra inteira, 'es': …}}, só as línguas em que ela existe"""
    D = {}
    for l in open(DICIONARIO, encoding='utf-8'):
        if l.strip(): x = json.loads(l); D[x['escrita']] = {k: x[k] for k in ('pt', 'es') if x.get(k)}
    return D


def pesos():
    """→ {palavra: o logaritmo de quantas vezes mais ela aparece numa língua do que na outra, de -6 a 6}, só as que pesam ao menos 1"""
    F = [(1 if r['lingua'] == 'pt' else -1, intelecto.as_palavras(t)) for r in medir.situacoes() if r.get('lingua') in ('pt', 'es') for t in (r.get('jeitos') or []) + (r.get('respostas') or [])]; P = {}
    for _ in range(VOLTAS + 1):
        c = {1: collections.Counter(), -1: collections.Counter()}
        for lado, W in F:
            if lado * sum(P.get(w, 0) for w in W) >= -1.5: c[lado].update(W)
        T = {k: sum(x.values()) for k, x in c.items()}
        P = {w: round(max(-6, min(6, math.log((c[1][w] + .5) / T[1]) - math.log((c[-1][w] + .5) / T[-1]))), 1) for w in c[1].keys() | c[-1].keys() if c[1][w] + c[-1][w] >= VEZES}
    return {w: p for w, p in sorted(P.items()) if abs(p) >= 1}


def leva_ao_cerebro():
    d = {'pesos': pesos(), 'palavras': dicionario()}
    with open(SAIDA, 'w', encoding='utf-8') as f: json.dump(d, f, ensure_ascii=False, separators=(',', ':'))
    print('pt %d · es %d · dicionário %d → %s' % (sum(p > 0 for p in d['pesos'].values()), sum(p < 0 for p in d['pesos'].values()), len(d['palavras']), os.path.normpath(SAIDA)))


# ── OS MOLDES ───────────────────────────────────────────────────────────────────────────────

def _cabe_em(w):
    """os moldes em que esta frase (as palavras dela) cabe → (o molde, o que fica na lacuna): o COMEÇO ("voy a _": as 2 ou 3 primeiras, e cabe o resto) e a LACUNA de uma palavra"""
    for n in (2, 3):
        if len(w) > n: yield ' '.join(w[:n]) + ' _', ' '.join(w[n:])
    for i in range(len(w)): yield ' '.join(w[:i] + ('_',) + w[i + 1:]), w[i]


def moldes():
    """→ {'jeitos': quantas frases de 3 ou mais palavras, 'cobertos': quantas encaixam, 'moldes': {(a língua, o molde): {o que cabe: [as situações]}}}. O {robo} sai"""
    J = []
    for r in medir.situacoes():
        for w in (tuple(re.findall(r'[^\W\d_]+', j.replace('{robo}', ' ').lower())) for j in r.get('jeitos') or []):
            if len(w) >= 3: J.append((r.get('lingua'), r.get('situacao'), w))
    M = collections.defaultdict(lambda: collections.defaultdict(set))
    for lg, situacao, w in J:
        for molde, cabe in _cabe_em(w): M[lg, molde][cabe].add(situacao)
    de_comeco = lambda molde: molde.endswith(' _') and len(molde.split()) <= 4
    vale = lambda molde, v: len(v) >= COMECO[0] and len(set().union(*v.values())) >= COMECO[1] if de_comeco(molde) else len(v) >= LACUNA
    M = {k: {c: sorted(s) for c, s in v.items()} for k, v in M.items() if vale(k[1], v)}
    return {'jeitos': len(J), 'cobertos': sum(any((lg, molde) in M for molde, _ in _cabe_em(w)) for lg, _, w in J), 'moldes': M}


def mostra_os_moldes(lingua='', qual=''):
    """qual = um molde só, com tudo o que cabe nele; sem ele, os 15 maiores, com 4 exemplos de cada"""
    B = moldes(); print('frases de 3+ palavras: %d · encaixam num molde: %d (%.0f%%) · moldes: %d' % (B['jeitos'], B['cobertos'], 100.0 * B['cobertos'] / B['jeitos'], len(B['moldes'])))
    V = [(l, m, v) for (l, m), v in sorted(B['moldes'].items(), key=lambda kv: -len(kv[1])) if (not lingua or l == lingua) and (not qual or m == qual)]
    for l, m, v in V[:1 if qual else 15]: print('%s · %s ← %d: %s' % (l, m, len(v), ' | '.join('%s → %s' % (c, ', '.join(s)) for c, s in sorted(v.items())[:len(v) if qual else 4])))


if __name__ == '__main__':
    A = sys.argv[1:]
    if A[:1] == ['moldes']: mostra_os_moldes((A[1:2] or [''])[0], ' '.join(A[2:]).lower().strip())
    else: leva_ao_cerebro()
