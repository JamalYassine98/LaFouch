import json,sys
f,a,b=sys.argv[1],int(sys.argv[2]),int(sys.argv[3])
for i,l in enumerate(open(f)):
    if not a<=i<b: continue
    d=json.loads(l)
    print(f"## {i} {d['situacao']} | {d['categoria']}/{d['grupo']} | para={d['para']} | {d['assunto']}")
    print("J:"," / ".join(f"{k}:{x}" for k,x in enumerate(d['jeitos'][:6])))
    for k,r in enumerate(d['respostas']): print(f" {k}. {r}")
