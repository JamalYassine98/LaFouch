import json, collections
B = 'work/esbocos/stella-estudo/colheita/conferido/_tmp/'
L = [json.loads(l) for l in open(B + 'v5-pt.jsonl')]
E = [json.loads(l) for l in open(B + 'v5-es.jsonl')]
print('desalinhado', [i for i, (a, b) in enumerate(zip(L, E)) if a['situacao'] != b['situacao'] or a['para'] != b['para']])
print(collections.Counter(x['para'] for x in L))
out = open(B + 'v5-pt.txt', 'w')
for i, x in enumerate(L):
    out.write(f"#{i} [{x['para'][0]}] {x['situacao']} | " + " | ".join(f"{k}:{j}" for k, j in enumerate(x['jeitos'][:5])) + "\n")
    for k, r in enumerate(x['respostas']):
        out.write(f" {k}. {r}\n")
out.close()
