import json,sys
f=sys.argv[1];a=int(sys.argv[2]);b=int(sys.argv[3])
for i,l in enumerate(open(f)):
    if i<a or i>=b: continue
    d=json.loads(l)
    J=d['jeitos']
    print(f"#{i} {d['situacao']} ({len(J)}): "+" || ".join(f"{k}:{J[k]}" for k in (0,3,6,8,10,12) if k<len(J)))
