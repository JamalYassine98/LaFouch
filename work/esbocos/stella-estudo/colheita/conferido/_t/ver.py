import json,sys,re
n=sys.argv[1]; a,b=int(sys.argv[2]),int(sys.argv[3])
d='work/esbocos/stella-estudo/colheita/conferido/_t/'
F=[json.loads(l) for l in open(d+'f%s.jsonl'%n)]
E=[json.loads(l) for l in open(d+'e%s.jsonl'%n)]
for i in range(a,min(b,len(F))):
    f,e=F[i],E[i]
    fl=''.join(x for x,k in (('F',e['fato']),('D',e['duvida'])) if k)
    print(f"#{i} [{e['categoria']}|{e['de']}|{fl}] {e['situacao']} <{f['para']}> {f['assunto']}")
    if e['duvida'] not in (False,True): print("   DUV:",e['duvida'])
    if e['fato'] not in (False,True): print("   FATO:",e['fato'])
    for j,r in enumerate(f['respostas']):
        flag='!' if re.search(r'\d|R\$|G\$|hor|amanh|prazo|estoque|dispon',r,re.I) else ' '
        print(f" {flag}{j} {r}")
