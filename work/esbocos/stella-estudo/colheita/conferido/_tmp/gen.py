import json,sys,importlib
n=sys.argv[1]; arq={'1':'semp-es.jsonl','2':'semp-es-2.jsonl','3':'semp-es-3.jsonl'}[n]
mod=importlib.import_module('ent'+n)
S={json.loads(l)['linha']:json.loads(l) for l in open('sep-%s.jsonl'%n)}
out=open('../semp-es.jsonl','a')
for lin,tira,por,cat in mod.E:
    s=S[lin]
    d={"arq":arq,"linha":lin,"situacao":s['situacao'],"tira":tira,"porque":por,"sai_tudo":getattr(mod,'SAI',{}).get(lin,False)}
    if cat: d["categoria"]=cat
    if lin in getattr(mod,'DONO',{}): d["ao_dono"]=mod.DONO[lin]
    out.write(json.dumps(d,ensure_ascii=False)+'\n')
print(len(mod.E))
