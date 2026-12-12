import json
B = 'work/esbocos/stella-estudo/colheita/conferido/_tmp/'
rows = [json.loads(l) for l in open('work/esbocos/stella-estudo/colheita/conferido/novo-todos-sobre-o-robo.jsonl')]
P = [json.loads(l) for l in open(B + 'v5-pt.jsonl')]
E = [json.loads(l) for l in open(B + 'v5-es.jsonl')]
for r in rows:
    if 'volta-5' in r['arq'] and r['arq'].endswith('-es.jsonl'):
        for k in r['tira']:
            print(r['linha'], k, '|', P[r['linha']]['respostas'][k][:55], '||', E[r['linha']]['respostas'][k][:55])
