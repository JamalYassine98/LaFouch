import json,sys
arq=sys.argv[1]; out="work/esbocos/stella-estudo/colheita/conferido/laulinet-pt.jsonl"
R=json.load(open(sys.argv[2]))
with open(out,"a") as f:
    for r in R:
        d={"arq":arq,"linha":r["l"],"situacao":r["s"],"tira":r.get("t",[]),"porque":r.get("p",[]),"sai_tudo":r.get("x",False)}
        if "c" in r:d["categoria"]=r["c"]
        if "d" in r:d["ao_dono"]=r["d"]
        f.write(json.dumps(d,ensure_ascii=False)+"\n")
print(len(R))
