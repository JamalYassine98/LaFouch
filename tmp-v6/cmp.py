import json,re
pt=[json.loads(x) for x in open("tmp-v6/pt.jsonl")]
es=[json.loads(x) for x in open("tmp-v6/es.jsonl")]
rec={}
for x in open("work/esbocos/stella-estudo/colheita/conferido/novo6-titan-trabalho.jsonl"):
    d=json.loads(x); rec[d["linha"]]=d
pat=re.compile(r"\b(Tranquilo|Tranquila|Respire|Qu[eé]dese tranquilo|Cálmese|Calma|Tranquilícese)\b")
bad=0
for i,(p,e) in enumerate(zip(pt,es)):
    ps=set(rec.get(i,{}).get("tira",[]))
    ec=[k for k,r in enumerate(e["respostas"]) if pat.search(r)]
    ptc=[k for k,r in enumerate(p["respostas"]) if re.search(r"\b(Calma|Respire|Fique tranquilo)\b",r)]
    if i<105 and (set(ec)!=set(ptc) or p["situacao"]!=e["situacao"]):
        print(i,p["situacao"],e["situacao"],"es calm",ec,"pt calm",ptc,"pt tira",sorted(ps))
