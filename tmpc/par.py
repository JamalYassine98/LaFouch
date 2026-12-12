import json
for v in ('v4','v5'):
    a=[json.loads(l)['situacao'] for l in open(f'tmpc/{v}-pt.jsonl')]
    b=[json.loads(l)['situacao'] for l in open(f'tmpc/{v}-es.jsonl')]
    print(v,a==b,len(a),len(b),sum(x!=y for x,y in zip(a,b)))
import re
for f in ('v4-es','v5-es'):
    for i,l in enumerate(open(f'tmpc/{f}.jsonl')):
        d=json.loads(l)
        for j,r in enumerate(d['respostas']):
            if re.search(r'\b(Pásame|pásame|Dime|dime|Cuéntame|cuéntame|Dime|tú|tu pedido|puedes|quieres|tienes|Dinos|Mándame|Avísame)\b',r): print(f,i,j,r[:100])
