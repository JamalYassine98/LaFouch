import json,re
for f in ('v4-es','v5-es'):
    for i,l in enumerate(open(f'tmpc/{f}.jsonl')):
        d=json.loads(l)
        for j,r in enumerate(d['respostas']):
            if re.search(r'señor|\bella\b|\bél\b|\bsu amigo\b|\bsuyo\b|bienvenido\b.*\bello\b|Encantad[oa]|agradecid[oa]',r): print(f,i,j,r[:105])
