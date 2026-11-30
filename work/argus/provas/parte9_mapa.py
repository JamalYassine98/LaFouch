# ARGUS · prova da Parte 9: o Argus lê o MAPA dos aprovados (docs/APP-MAPA.md §6) — pedido do dono 29/11 15:00/15:07.
# Roda numa pasta de teste em /tmp para os casos estragados; o mapa de verdade só é lido.
import os, sys, json, tempfile, shutil
A = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(A, 'motor'))
import mapa, retrato
R = []
def ok(nome, cond): R.append((nome, bool(cond))); print(('ok    ' if cond else 'FALHA ') + nome)
ids = sorted(f[:-5] for f in os.listdir(retrato.P_APP) if f.endswith('.json'))
P = [json.load(open(os.path.join(retrato.P_APP, i + '.json'))) for i in ids]
M = mapa.le()
ok('o mapa tem uma linha para cada retrato do app (%d)' % len(ids), not mapa.sem_mapa(ids, M))
ok('a tabela não tem retrato que não existe', not (set(M) - set(ids)))
ok('Caixa guardou o D03 (o "+ Novo objetivo")', mapa.abertos('app-caixa', M) == ['D03'])
ok('Dashboard sem desvio', mapa.abertos('app-dashboard-dia', M) == [])
av = mapa.avisos(P, set(), M)
ok('aviso de desvio aberto para cada retrato com D', len([a for a in av if 'desvio aberto' in a]) == sum(1 for i in ids if M[i]))
ok('sem diferença = não diz que a tela mudou', not any('MUDOU' in a for a in av))
av2 = mapa.avisos(P, {('app-caixa', 'escuro')}, M)
ok('Caixa diferente do retrato = aviso de conserto a conferir pela ESBOCO', any(a.startswith('Caixa:') and 'MUDOU' in a for a in av2))
ok('tela diferente SEM desvio não vira aviso (continua só a FALHA do comparador)', not any(a.startswith('Dashboard') for a in mapa.avisos(P, {('app-dashboard-dia', 'escuro')}, M)))
d = tempfile.mkdtemp(prefix='argus-mapa-')
try:
    t = open(mapa.MAPA, encoding='utf-8').read()
    f = os.path.join(d, 'm1.md'); open(f, 'w').write(t.replace('| app-caixa | Caixa | D03 |', '| app-caixa | Caixa | — |'))
    ok('D fechado no mapa → o retrato deixa de ter desvio', mapa.abertos('app-caixa', mapa.le(f)) == [])
    f = os.path.join(d, 'm2.md'); open(f, 'w').write(t.replace('| app-vendas | Vendas | — |\n', ''))
    ok('retrato novo sem linha no mapa é visto', 'app-vendas' in mapa.sem_mapa(ids, mapa.le(f)))
    f = os.path.join(d, 'm3.md'); open(f, 'w').write(t.replace(mapa.SECAO, '## 6. Outra coisa'))
    try: mapa.le(f); ok('mapa sem a seção 6 para a rodada', False)
    except SystemExit: ok('mapa sem a seção 6 para a rodada', True)
finally: shutil.rmtree(d)
n = sum(1 for _, v in R if v); print('%d de %d' % (n, len(R))); sys.exit(0 if n == len(R) else 1)
