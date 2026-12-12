import json,sys
# uso: grava.py ramo arq fonte.jsonl decisoes.py
ramo,arq,fonte,dec=sys.argv[1:5]
S=[json.loads(l) for l in open(fonte)]
D=eval(open(dec).read())
out=open("work/esbocos/stella-estudo/colheita/conferido/novo-todos-jeito-de-responder.jsonl","a")
for d in D:
    s=S[d["linha"]]
    r={"ramo":ramo,"arq":arq,"linha":d["linha"],"situacao":s["situacao"],"tira":d.get("tira",[]),"porque":d.get("porque",[]),"tira_jeitos":d.get("tira_jeitos",[]),"sai_tudo":d.get("sai_tudo",False)}
    if "categoria" in d: r["categoria"]=d["categoria"]
    if "ao_dono" in d: r["ao_dono"]=d["ao_dono"]
    assert len(r["tira"])==len(r["porque"]),d
    out.write(json.dumps(r,ensure_ascii=False)+"\n")
print(len(D), sum(len(d.get("tira",[])) for d in D))
