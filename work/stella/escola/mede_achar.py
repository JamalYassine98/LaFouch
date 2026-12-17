import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
# MEDIDA (dono 17/12 20:10–20:11: "é melhor ou pior que o sistema atual?" · "Sim"): ACHAR A FICHA DE UMA FRASE DITA DE UM JEITO NOVO — o
# CATÁLOGO de hoje (o sentido: intelecto.notas, 0,7 · o centro + 0,3 · o contexto) × AS PALAVRAS (intelecto.lista) × OS DOIS JUNTOS, na MESMA
# prova: uma frase da colheita é ESCONDIDA da ficha dela (o centro da ficha é refeito sem ela) e procura-se a ficha; conta-se se a certa
# fica em 1º, entre as 6 e entre as 14 (a mesa do maior: maior.DO_CATALOGO). As fichas: as da Luna e as de todos, para o cliente.
# ATENÇÃO na leitura: o catálogo foi TREINADO com as frases da colheita (já viu a frase escondida na aula) — a nota dele aqui é a melhor que ele dá.
# SÓ MEDE: não grava nada. Roda como pedido "estuda" (matéria intelecto).
import glob, json, math, random, collections
sys.path[:0] = [casa.cerebro(), casa.escola()]
import numpy as np
from intelecto import lista, carrega, cl, PESO_CENTRO
import treina

N, MESA = 2500, 14


def main():
    diz = lambda *a: print(*a, flush=True); _p, m = carrega(); R = random.Random(7)
    S = [r for f in glob.glob(casa.escola('intelecto', 'colheita', '*', '*.jsonl')) if pathlib.Path(f).parent.name in ('lulinet', 'todos')
         for r in map(json.loads, open(f, encoding='utf-8')) if r.get('para') in ('cliente', 'todos') and not r.get('ao_dono')]
    for lg in ('pt', 'es'):
        X = [r for r in S if r['lingua'] == lg]; J = [(i, j) for i, r in enumerate(X) for j in r['jeitos'] if len(dict.fromkeys(lista(j.replace('{robo}', ' ')))) >= 2]
        E = treina._enc(m, [cl(j) for _i, j in J]).astype(np.float32); dono = np.array([i for i, _j in J]); soma = np.zeros((len(X), E.shape[1]), dtype=np.float32); np.add.at(soma, dono, E)
        quantos = np.bincount(dono, minlength=len(X)); cen = soma / (np.linalg.norm(soma, axis=1, keepdims=True) + 1e-9); ctx = treina._enc(m, [treina.contexto(r) for r in X]).astype(np.float32)
        W = [tuple(dict.fromkeys(lista(j.replace('{robo}', ' ')))) for _i, j in J]; U = collections.defaultdict(collections.Counter)
        for (i, _j), w in zip(J, W):
            for a in w: U[a][i] += 1
        T = collections.Counter(); am = [k for k in R.sample(range(len(J)), min(N, len(J))) if quantos[J[k][0]] >= 2]
        for k in am:
            i = J[k][0]; q = E[k]; s = PESO_CENTRO * (cen @ q) + (1 - PESO_CENTRO) * (ctx @ q)
            c = soma[i] - q; s[i] = PESO_CENTRO * float((c / (np.linalg.norm(c) + 1e-9)) @ q) + (1 - PESO_CENTRO) * float(ctx[i] @ q)   # a ficha dela SEM a frase escondida
            cat = [int(x) for x in np.argsort(-s)[:MESA]]
            sc = collections.Counter()
            for a in W[k]:
                u = U[a]; df = len(u) - (1 if u[i] == 1 else 0)
                if df > 0:
                    for g, n in u.items():
                        if not (g == i and n == 1): sc[g] += math.log(len(X) / df)
            pal = [g for g, _n in sc.most_common(MESA)]; jun = list(dict.fromkeys(x for par in zip(cat, pal + [None] * MESA) for x in par if x is not None))[:MESA]   # um de cada, sem repetir
            for nome, top in (('catálogo (o sentido)', cat), ('palavras', pal), ('os dois juntos', jun)):
                T[nome, 1] += top[:1] == [i]; T[nome, 6] += i in top[:6]; T[nome, 14] += i in top
            T['só o catálogo acha'] += i in cat and i not in pal; T['só as palavras acham'] += i in pal and i not in cat; T['nenhum acha'] += i not in cat and i not in pal
        diz('%s · %d fichas · %d frases · %d escondidas uma a uma' % (lg, len(X), len(J), len(am)))
        for nome in ('catálogo (o sentido)', 'palavras', 'os dois juntos'):
            diz('   %-22s 1ª: %.0f%% · entre as 6: %.0f%% · entre as 14: %.0f%%' % (nome, 100.0 * T[nome, 1] / len(am), 100.0 * T[nome, 6] / len(am), 100.0 * T[nome, 14] / len(am)))
        diz('   na mesa das 14 — só o catálogo acha: %d · só as palavras acham: %d · nenhum acha: %d' % (T['só o catálogo acha'], T['só as palavras acham'], T['nenhum acha']))


if __name__ == '__main__': main()
