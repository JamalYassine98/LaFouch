import sys,json; sys.path.insert(0,"tmp-v6")
import add as A
OUT=A.OUT
pt=[json.loads(x) for x in open(OUT)]
C="abre com 'Tranquilo/Respire/Quédese tranquilo', presume que el dueño está nervioso"
C="abre com 'Tranquilo/Respire/Quédese tranquilo', presume que o dono está nervoso"
drop={29:[0],32:[7],36:[5],49:[3],56:[7]}
over={43:{5:C}}
extra={18:[(4,"usa 'chute' (palavra do português) onde em espanhol se diz 'suposición'")],
       56:[(3,"muda para tuteio ('Pásame') no meio de uma fala toda em 'usted'")]}
res=[]
for d in pt:
    n=d["linha"]
    tira=[];porque=[]
    for t,p in zip(d["tira"],d["porque"]):
        if t in drop.get(n,[]): continue
        p=p.replace("'Calma/Respire/Fique tranquilo'","'Tranquilo/Respire/Quédese tranquilo'")
        p=over.get(n,{}).get(t,p)
        tira.append(t);porque.append(p)
    for t,p in extra.get(n,[]):
        tira.append(t);porque.append(p)
    o=sorted(zip(tira,porque))
    tira=[x[0] for x in o];porque=[x[1] for x in o]
    if not tira: continue
    r={"ramo":d["ramo"],"arq":A.ARQ["es"],"linha":n,"situacao":A.SRC["es"][n]["situacao"],"tira":tira,"porque":porque,"tira_jeitos":[],"sai_tudo":False}
    res.append(r)
# line 18 and 56 may not exist in pt records? ensure present
have={r["linha"] for r in res}
print(len(res),sum(len(r["tira"]) for r in res))
with open(OUT,"a") as f:
    for r in res: f.write(json.dumps(r,ensure_ascii=False)+"\n")
