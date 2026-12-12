import json,re,sys
pat=re.compile(r'\d|\$|US|G\$|€|\b(hora|horas|minuto|minutos|segundos|ayer|prometo|garantizo|stock|precio|cuesta|pesos)\b|\bv\d',re.I)
for arq in sys.argv[1:]:
    for i,l in enumerate(open(f'fonte/{arq}.jsonl')):
        f=json.loads(l)
        for k,r in enumerate(f['respostas']):
            if pat.search(r): print(arq,i,k,r)
