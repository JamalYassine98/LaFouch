import json,sys
f,a,b=sys.argv[1],int(sys.argv[2]),int(sys.argv[3])
for i,l in enumerate(open(f)):
    if a<=i<b:
        d=json.loads(l)
        print(f"#{i} [{d['categoria']}/{d.get('grupo')}] {d['situacao']} para={d['para']}")
        print("  J:", " | ".join(f"{k}:{j}" for k,j in enumerate(d['jeitos'][:10])))
        for k,r in enumerate(d['respostas']): print(f"  r{k}: {r}")
