import json,sys,re
f=sys.argv[1];a=int(sys.argv[2]);b=int(sys.argv[3])
for i,l in enumerate(open(f)):
    if i<a or i>=b: continue
    d=json.loads(l)
    print(f"#{i} [{d['para']}] {d['situacao']} | {d['assunto']}")
    print("  J:", " | ".join(f"{k}:{j}" for k,j in enumerate(d['jeitos'])) if '-j' in sys.argv else "")
    for k,r in enumerate(d['respostas']): print(f"  {k}. {r}")
