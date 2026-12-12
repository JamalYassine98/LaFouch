import json,re
D='work/esbocos/stella-estudo/colheita/conferido/_tmp/'
pat=re.compile(r'\b(vos|tú|te |tu |tus|ti |contigo|puedes|quieres|ç|ão\b|ões\b|lh[eao]|muito|obrigad|você|nada será|loja|senhor\b)',re.I)
for v in('v4','v5'):
    E=[json.loads(l) for l in open(D+v+'es.jsonl')]
    for i,d in enumerate(E):
        for k,r in enumerate(d['respostas']):
            m=pat.search(r)
            if m and m.group(0).lower() not in('senhor',): print(v,i,k,m.group(0),'|',r[:100])
        for k,r in enumerate(d['respostas']):
            if not re.search(r'\bseñor\b|usted|\bme\b|\bel\b|\bun\b',r): pass
