# PROVA · A BATERIA DA SESSÃO (work/stella/robos/argus/bateria.py): a conta do dono — R (recarregar = o que custou se ligar) × o que os passos que FALTAM vão custar a mais aqui (12/12; antes G, o já gasto); a pausa; o resumo conta como nascer de novo.
import os, sys, json, tempfile
L = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
sys.path.insert(0, L + '/work/stella/robos/argus'); import bateria as B
ok = 0; casos = []
def caso(n, c, d=''):
    global ok; ok += bool(c); casos.append(('ok    ' if c else 'FALHA ') + n + (' · ' + str(d) if d and not c else ''))
m = B.mede([100000, 150000, 200000, 210000], ligou=2)
caso('acabou de se ligar (200k) e está em 210k: recarregar custa mais que continuar → seguir (o dono 08/12: "a gente acabou de começar?")', m['P'] == 200000 and not m['recarregar'] and m['N'] > 100, m)
m = B.mede([100000, 150000, 200000] + [200000 + 20000 * k for k in range(1, 16)], ligou=2)
caso('ligada em 200k, cresceu até 500k: o que gastou relendo o que cresceu (120k) ainda não pagou o nascer (412k) → seguir (11/12: o ponto certo)', not m['recarregar'] and m['G'] < m['R'], m)
# OLHAR PARA FRENTE (dono 12/12: "de essa melhoria na bateria"): o que já foi gasto (G) não volta; vale o que FALTA × o a mais de cada passo
X = [100000, 150000, 200000] + [200000 + 20000 * k for k in range(1, 31)]
m = B.mede(X, ligou=2, faltam=20)
caso('a mesma, até 800k, com 20 passos pela frente: custam aqui mais do que nascer (recarregar se paga em ~14) → recarregar, com o motivo', m['recarregar'] and m['N'] < 20 and 'faltam' in m['motivo'], m)
m = B.mede(X, ligou=2, faltam=5)
caso('a mesma, com só 5 passos pela frente: continuar sai mais barato → seguir (mesmo tendo gasto G ≥ R — o que foi gasto não volta)', not m['recarregar'] and m['G'] >= m['R'], m)
caso('sem saber quanto falta: só a pausa fala', not B.mede(X, ligou=2)['recarregar'])
m = B.mede([100000, 150000, 200000, 300000], ligou=2, parada=7200)
caso('parada 2 h com 300k: acordar (tudo pelo preço cheio) custa mais que recarregar → recarregar; sem a pausa, seguir', m['recarregar'] and 'parada' in m['motivo'] and not B.mede([100000, 150000, 200000, 300000], ligou=2)['recarregar'], m)
caso('sem o registro da conversa: só a pausa fala (2 h → recarregar; 10 min → nada a dizer)', B.sem_medida(1000, agora=1000 + 7200)['recarregar'] and B.sem_medida(1000, agora=1600) is None)
m = B.mede([300000, 80000, 90000, 100000])
caso('o resumo (queda de mais da metade) é o nascer de novo: B = 80k', m['B'] == 80000 and not m['recarregar'], m)
caso('conversa que ainda não cresceu: leve, seguir', 'leve' in B.linha(B.mede([50000])))
d = tempfile.mkdtemp(); os.makedirs(os.path.join(d, 'p'))
with open(os.path.join(d, 'p', 'x.jsonl'), 'w') as f:
    for c in (1000, 5000): f.write(json.dumps({'message': {'usage': {'input_tokens': 2, 'cache_read_input_tokens': c, 'cache_creation_input_tokens': 10}}}) + '\n')
    f.write('lixo\n')
caso('lê os passos do .jsonl do Claude Code (o mais novo), ignorando linhas tortas', B.passos(B.conversa(d)) == [1012, 5012])
with open(os.path.join(d, 'p', 'x.jsonl'), 'a') as f:
    f.write(json.dumps({'message': {'usage': {'input_tokens': 0, 'cache_read_input_tokens': 9000, 'cache_creation_input_tokens': 0},
        'content': [{'type': 'tool_use', 'input': {'command': 'python3 tools/status.py comeco CLAUDINHO "x"'}}]}}) + '\n')
caso('o se ligar termina no 1º status.py comeco', B.leitura(B.conversa(d)) == ([1012, 5012, 9000], 2))
with open(os.path.join(d, 'p', 'x.jsonl'), 'a') as f:
    for c in (9100, 9200): f.write(json.dumps({'message': {'usage': {'input_tokens': 0, 'cache_read_input_tokens': c, 'cache_creation_input_tokens': 0}}}) + '\n')
    f.write(json.dumps({'message': {'usage': {'input_tokens': 0, 'cache_read_input_tokens': 9300, 'cache_creation_input_tokens': 0},
        'content': [{'type': 'tool_use', 'input': {'command': 'python3 tools/status.py fim TRACO "x"'}}]}}) + '\n')
T = []; B.leitura(B.conversa(d), T); ag = B.agora(B.conversa(d))
caso('mede o tamanho de cada tarefa (do comeco ao fim) e estima o que falta pela média', T == [3] and ag['F'] == 3 and ag['tarefas'] == [3], (T, ag))
# o status.py guarda a bateria no estado da sessão
sys.path.insert(0, L + '/tools'); import status as ST
o = {}; ST.bateria(o)
caso('o status.py guarda a bateria desta conversa no estado da sessão (C, B, N, quando)', not B.conversa() or ('C' in o.get('bateria', {}) and 'em' in o['bateria']), o)
print('\n'.join(casos)); print('RESULTADO: %d/%d' % (ok, len(casos))); sys.exit(0 if ok == len(casos) else 1)
