import json,re,subprocess,sys
SRC=[("pc/esboco/esboco-1211-222624-364","volta-4"),("pc/esboco/esboco-1211-232026-748","volta-5")]
def load(ramo,v,l):
    arq=f"work/esbocos/stella-estudo/colheita/{v}/todos-sentimento-{l}.jsonl"
    t=subprocess.run(["git","show",f"origin/{ramo}:{arq}"],capture_output=True,text=True).stdout
    return arq,[json.loads(x) for x in t.splitlines() if x.strip()]
if __name__=="__main__":
    mode=sys.argv[1]
    for ramo,v in SRC:
        for l in("pt","es"):
            arq,rows=load(ramo,v,l)
            if mode=="n": print(v,l,len(rows))
            if mode=="dump" and v==sys.argv[2] and l==sys.argv[3]:
                a,b=int(sys.argv[4]),int(sys.argv[5])
                for i,r in enumerate(rows[a:b],a):
                    print(f"#{i} [{r['situacao']}] cat={r['categoria']} para={r['para']}")
                    for j,x in enumerate(r['jeitos']): print(f"  J{j}: {x}")
                    for j,x in enumerate(r['respostas']): print(f"  R{j}: {x}")
            if mode=="auto":
                pat=re.compile(r"\d|R\$|G\$|US\$|€|\bhoras?\b|amanhã|mañana",re.I)
                for i,r in enumerate(rows):
                    for j,x in enumerate(r['respostas']):
                        if pat.search(x): print(v,l,i,j,r['situacao'],'|',x)
