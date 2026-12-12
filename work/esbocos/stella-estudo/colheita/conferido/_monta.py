import json,sys,re
sys.path.insert(0,"work/esbocos/stella-estudo/colheita/conferido")
import _achar as a
RAMO={"v4":("pc/esboco/esboco-1211-222624-364","volta-4"),"v5":("pc/esboco/esboco-1211-232026-748","volta-5")}
out=[]
for ln in open("work/esbocos/stella-estudo/colheita/conferido/_notas.txt",encoding="utf-8"):
    ln=ln.strip()
    if not ln: continue
    parts=[p.strip() for p in ln.split("|")]
    m=re.match(r"(v\d) ([a-z+]+?)\s*(\d+)$",parts[0])   # "v4 pt+es12" ou "v5 pt 3"
    v,langs,idx=m.group(1),m.group(2).split("+"),int(m.group(3))
    ramo,vd=RAMO[v]
    tira=[];porque=[];tj=[];sai=False;cat=None;dono=None;saimot=None
    for p in parts[1:]:
        if p.startswith("r "):
            for it in re.split(r";\s*(?=\d+:)",p[2:]):
                it=it.strip()
                if not it: continue
                i,_,m=it.partition(":")
                tira.append(int(i));porque.append(m.strip())
        elif p.startswith("j "):
            tj=[int(x) for x in p[2:].replace(",", " ").split()]
        elif p.startswith("sai"):
            sai=True;saimot=p[3:].strip(": ")
        elif p.startswith("cat "):
            cat=p[4:].strip()
        elif p.startswith("dono:"):
            dono=p[5:].strip()
    for l in langs:
        arq,rows=a.load(ramo,vd,l)
        row=rows[idx]
        d={"ramo":ramo,"arq":arq,"linha":idx,"situacao":row["situacao"],"tira":tira,"porque":porque,"tira_jeitos":tj,"sai_tudo":sai}
        if sai and saimot: d["porque_sai"]=saimot
        if cat: d["categoria"]=cat
        if dono: d["ao_dono"]=dono
        out.append(d)
dest="work/esbocos/stella-estudo/colheita/conferido/novo-todos-sentimento.jsonl"
with open(dest,"w",encoding="utf-8") as f:
    for d in out: f.write(json.dumps(d,ensure_ascii=False)+"\n")
print(len(out),"linhas;",sum(len(d["tira"]) for d in out),"respostas;",sum(d["sai_tudo"] for d in out),"saem;",sum("categoria" in d for d in out),"cat;",sum("ao_dono" in d for d in out),"dono")
