import sys,json,re,subprocess
ramo,arq,a,b=sys.argv[1:5]
t=subprocess.run(["git","show",f"origin/{ramo}:work/esbocos/stella-estudo/colheita/{arq}"],capture_output=True,text=True).stdout.splitlines()
for i,l in enumerate(t):
    if not(int(a)<=i<int(b)):continue
    d=json.loads(l)
    print(f"#{i} [{d.get('oficio')}|{d['para']}] {d['assunto']}")
    print("  J:"," | ".join(f"{k}:{x}" for k,x in enumerate(d['jeitos'])))
    for k,r in enumerate(d['respostas']):
        fl="!" if re.search(r"\d|R\$|G\$",r) else " "
        print(f" {fl}{k} {r}")
