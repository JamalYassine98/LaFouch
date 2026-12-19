import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa
# O TETO DO CATÁLOGO (dono 19/12: "concordo" a olhar antes do juiz): em 1 de cada 5 frases que a memória JÁ TEM, a ficha da frase não está
# entre as 14 da mesa. Só lê. Para cada frase sorteada: em que LUGAR da lista do catálogo (até 28) a ficha dela veio — e, quando não veio
# nas 14: outra ficha da mesa tem a MESMA frase (gêmea: aí serve)? veio do 15º ao 28º? não veio? Separa por língua, por dono da ficha
# (de todos × de um robô) e mostra exemplos para o professor ler.  python3 mede_catalogo.py [N]  · pedido "estuda" (matéria intelecto)
sys.path[:0] = [casa.escola(), casa.cerebro(), casa.memoria()]
import os, re, time, random, collections, medir, aprende
from intelecto import maior
N = int(sys.argv[1]) if len(sys.argv) > 1 else 1500; R = random.Random(11); M = aprende._mapa_fichas(); n14 = maior.DO_CATALOGO
S = [x for x in medir.situacoes() if x['jeitos'] and aprende._para(x, 'dono') and aprende._le_o_maior(x)]
norm = lambda t: re.sub(r'\s+', ' ', t.lower()).strip(); de = collections.defaultdict(set)
for x in S:
    for j in x['jeitos']: de[(x['lingua'], norm(j))].add(x['ficha'])
pasta = os.environ.get('STELLA_CEREBRO_INTELECTO') or casa.pc_cerebro('intelecto')
for f in sorted(os.listdir(pasta)):
    if f.startswith('gavetas-'): print('o catálogo: %s de %s' % (f, time.strftime('%d/%m %H:%M', time.localtime(os.path.getmtime(os.path.join(pasta, f))))))
print('a memória (assuntos): de %s' % time.strftime('%d/%m %H:%M', time.localtime(os.path.getmtime(aprende.pasta('assuntos.jsonl')))))
A = R.sample([(j, x) for x in S for j in x['jeitos']], N); C = collections.Counter(); G = collections.defaultdict(collections.Counter); ex = collections.defaultdict(list)
for j, x in A:
    robo = x['oficio'] if x['oficio'] in casa.ROBOS else casa.ROBOS[0]; L = aprende.mesa(j, robo, 'dono', M); nomes = [f['assunto'] for f in L]
    p = nomes.index(x['ficha']) if x['ficha'] in nomes else None; gemeas = de[(x['lingua'], norm(j))] - {x['ficha']}
    irma = next((k for k, f in enumerate(L[:n14]) if f.get('situacao') == x['situacao'] and f['assunto'] != x['ficha']), None)   # a MESMA situação noutra ficha (outra língua, outro 'para quem', outro robô)
    outra_lingua = aprende._lingua(j) not in (None, x['lingua'])   # a frase está numa ficha de língua diferente da dela
    c = ('nas 14: em 1º' if p == 0 else 'nas 14: do 2º ao 5º' if p < 5 else 'nas 14: do 6º ao 14º') if p is not None and p < n14 else \
        'fora das 14, mas uma GÊMEA (a mesma frase noutra ficha) está na mesa' if gemeas & set(nomes[:n14]) else 'fora das 14, mas a MESMA SITUAÇÃO noutra ficha está na mesa%s' % (' (a frase está guardada na ficha da OUTRA LÍNGUA)' if outra_lingua else '') if irma is not None else 'fora das 14: veio do 15º ao 28º' if p is not None else 'NÃO VEIO nem nas 28'
    C[c] += 1; G[x['lingua']][c[:11]] += 1; G['de todos' if x['oficio'] == casa.TODOS else 'de um robô'][c[:11]] += 1; G['%d palavras' % min(len(j.split()), 6)][c[:11]] += 1
    if not c.startswith('nas 14') and len(ex[c]) < 7: ex[c].append((j, x['ficha'], [aprende.candidata(f)[0] for f in L[:3]], p))
print('%d frases sorteadas (a mesa lê %d; o catálogo traz até %d)' % (N, n14, 2 * n14))
for c, n in C.most_common(): print('   %4d  %4.1f%%  %s' % (n, 100 * n / N, c))
serve = sum(n for c, n in C.items() if c.startswith('nas 14') or 'GÊMEA' in c or 'MESMA SITUAÇÃO' in c)
print('a ficha da frase (ou uma gêmea, ou a mesma situação noutra ficha) chega à mesa: %d de %d (%.1f%%) · se a mesa lesse as 28: +%d (%.1f%%)' % (serve, N, 100 * serve / N, C['fora das 14: veio do 15º ao 28º'], 100 * (serve + C['fora das 14: veio do 15º ao 28º']) / N))
for g in ('pt', 'es', 'de todos', 'de um robô', '1 palavras', '2 palavras', '3 palavras', '4 palavras', '5 palavras', '6 palavras'):
    t = sum(G[g].values())
    if t: print('   %-11s %4d frases · nas 14: %4.1f%%' % (g, t, 100 * G[g]['nas 14: em '[:11]] / t if False else 100 * sum(n for k, n in G[g].items() if k.startswith('nas 14')) / t))
for c in ex:
    print('== exemplos · %s' % c)
    for j, fi, tres, p in ex[c]: print('   "%s"  é de: %s%s\n        o catálogo pôs na frente: %s' % (j[:80], fi[:60], ' (veio em %dº)' % (p + 1) if p is not None else '', ' · '.join(tres)))
