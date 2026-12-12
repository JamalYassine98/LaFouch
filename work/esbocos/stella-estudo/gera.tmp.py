import json,sys,runpy
lang,src,dec,ramo,arq,out=sys.argv[1:7]
D=runpy.run_path(dec)["D"]
rows=[json.loads(l) for l in open(src)]
n=0
import os
os.makedirs(os.path.dirname(out),exist_ok=True)
with open(out,"a") as f:
    for i in sorted(D):
        t,tj,sai,cat,dono=D[i]
        r=rows[i]
        if not(t or tj or sai or cat or dono): continue
        for k in t: assert 0<=k<len(r["respostas"])
        ks=sorted(t)
        o={"ramo":ramo,"arq":arq,"linha":i,"situacao":r["situacao"],"tira":ks,"porque":[t[k] for k in ks]}
        if tj: o["tira_jeitos"]=tj
        o["sai_tudo"]=sai
        if cat: o["categoria"]=cat
        if dono: o["ao_dono"]=dono
        f.write(json.dumps(o,ensure_ascii=False)+"\n"); n+=1
print(n,"linhas;",sum(len(D[i][0]) for i in D),"respostas tiradas")
