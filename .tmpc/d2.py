import json,sys
a=int(sys.argv[2]);b=int(sys.argv[3])
for i,l in enumerate(open(sys.argv[1])):
    if a<=i<b:
        d=json.loads(l);print(f"#{i} [{d['para']}|{d['situacao']}]")
        for k,r in enumerate(d['respostas']):print(f" {k}. {r}")
