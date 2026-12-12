import json,re
D='work/esbocos/stella-estudo/colheita/conferido/_tmp/'
pt_w=re.compile(r'\b(você|não|senhor|obrigado|também|loja|então|fazer)\b',re.I)
es_w=re.compile(r'\b(señor|usted|también|tienda|entonces|haré|cómo)\b',re.I)
for v in ('v4','v5'):
    P=[json.loads(l) for l in open(D+v+'pt.jsonl')]
    E=[json.loads(l) for l in open(D+v+'es.jsonl')]
    for i,(p,e) in enumerate(zip(P,E)):
        if p['situacao']!=e['situacao'] or p['categoria']!=e['categoria'] or p['grupo']!=e['grupo']: print(v,i,'DIFF',p['situacao'],e['situacao'],e['categoria'],e['grupo'])
        if len(p['respostas'])!=10 or len(e['respostas'])!=10: print(v,i,'n',len(p['respostas']),len(e['respostas']))
        for k,r in enumerate(e['respostas']):
            if pt_w.search(r) and not re.search('señor',r): print(v,i,k,'PT em ES?',r[:80])
        for k,r in enumerate(p['respostas']):
            if es_w.search(r): print(v,i,k,'ES em PT?',r[:80])
        for k,j in enumerate(e['jeitos']):
            if re.search(r'\b(não|você|pra|vc|bora)\b',j): print(v,i,'jeito',k,'PT em ES',j)
        for k,j in enumerate(p['jeitos']):
            if re.search(r'\b(necesito|usted|quiero|cómo|está bien|una|tienda)\b',j): print(v,i,'jeito',k,'ES em PT',j)
        if len(set(e['respostas']))<10 or len(set(p['respostas']))<10: print(v,i,'dup')
