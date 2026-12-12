import json, re
D = 'work/esbocos/stella-estudo/colheita/volta-4/'
for l in ('pt', 'es'):
    rows = [json.loads(x) for x in open(D + 'titan-trabalho-%s.jsonl' % l, encoding='utf-8')]
    bad = [(r['situacao'], t) for r in rows for t in r['respostas'] if re.search(r'[%$&@#*:;/()\[\]{}]|Titan|—|–', t)]
    print(l, len(rows), len({r['situacao'] for r in rows}), len(bad), set(r['grupo'] for r in rows))
    for b in bad[:5]: print(b)
