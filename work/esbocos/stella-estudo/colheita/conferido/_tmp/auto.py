import json,re,sys,glob
D='work/esbocos/stella-estudo/colheita/conferido/_tmp/'
pat=re.compile(r'\d|R\$|G\$|US\$|euro|dólar|dolar|guaran|\b\d{1,2}h\b|garanto|prometo|amanhã|hoje mesmo|em minutos|em instantes|já está|já foi|estoque|médic|remédio|advogad|invest',re.I)
for f in sorted(glob.glob(D+'v*.jsonl')):
    for i,l in enumerate(open(f)):
        d=json.loads(l)
        for k,r in enumerate(d['respostas']):
            m=pat.findall(r)
            if m: print(f[-10:-6],i,k,m,r[:90])
