import json, re, os
d = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
a = [json.loads(l) for l in open(d + '/todos-jeito-de-responder-pt.jsonl', encoding='utf-8')]
b = [json.loads(l) for l in open(d + '/todos-jeito-de-responder-es.jsonl', encoding='utf-8')]
print(len(a), len(b), [x['situacao'] for x in a] == [x['situacao'] for x in b], len({x['situacao'] for x in a}))
bad = [r for x in a + b for r in x['respostas'] if re.search(r'[0-9!?@#%&*{}]', r) or any(ord(c) > 0x2000 for c in r)]
print(len(bad), bad[:5])
print(all(len(x['jeitos']) == 15 and len(x['respostas']) == 10 for x in a + b))
