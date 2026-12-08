# PROVA · A BATERIA DA SESSÃO (tools/bateria.py): C, B e N ≈ 12,5·B/(C−B) pelos passos da conversa; o resumo conta como nascer de novo.
import os, sys, json, tempfile
L = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
sys.path.insert(0, L + '/tools'); import bateria as B
ok = 0; casos = []
def caso(n, c, d=''):
    global ok; ok += bool(c); casos.append(('ok    ' if c else 'FALHA ') + n + (' · ' + str(d) if d and not c else ''))
m = B.mede([100000, 120000, 150000, 200000])
caso('nasceu com 100k, está em 200k: renascer se paga em 12,5 passos → renascer', m['B'] == 100000 and m['C'] == 200000 and m['N'] == 12.5 and m['renascer'], m)
m = B.mede([300000, 80000, 90000, 100000])
caso('o resumo (queda de mais da metade) é o nascer de novo: B = 80k', m['B'] == 80000 and m['N'] == 50.0 and not m['renascer'], m)
caso('conversa que ainda não cresceu: leve, seguir', 'leve' in B.linha(B.mede([50000])))
d = tempfile.mkdtemp(); os.makedirs(os.path.join(d, 'p'))
with open(os.path.join(d, 'p', 'x.jsonl'), 'w') as f:
    for c in (1000, 5000): f.write(json.dumps({'message': {'usage': {'input_tokens': 2, 'cache_read_input_tokens': c, 'cache_creation_input_tokens': 10}}}) + '\n')
    f.write('lixo\n')
caso('lê os passos do .jsonl do Claude Code (o mais novo), ignorando linhas tortas', B.passos(B.conversa(d)) == [1012, 5012])
print('\n'.join(casos)); print('RESULTADO: %d/%d' % (ok, len(casos))); sys.exit(0 if ok == len(casos) else 1)
