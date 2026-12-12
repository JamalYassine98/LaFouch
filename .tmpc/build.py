import json,sys
notes,src,ramo,arq,out=sys.argv[1:6]
rows=[json.loads(l) for l in open(src)]
with open(out,'a') as o:
  for l in open(notes):
    l=l.strip()
    if not l: continue
    p=l.split('|'); idx=int(p[0]); kv={}
    for x in p[1:]:
        k,_,v=x.partition('='); kv[k]=v
    r=rows[idx]
    tira=[int(x) for x in kv.get('tira','').split(',') if x]
    por=[s.strip() for s in kv.get('porque','').split(';') if s.strip()]
    if len(por)!=len(tira): por=[kv.get('porque','')]*len(tira)
    e=dict(ramo=ramo,arq=arq,linha=idx,situacao=r['situacao'],tira=tira,porque=por,
       tira_jeitos=[int(x) for x in kv.get('jeitos','').split(',') if x],
       sai_tudo=kv.get('sai')=='1')
    if kv.get('jeitos_porque'): e['jeitos_porque']=kv['jeitos_porque']
    if kv.get('cat'): e['categoria']=kv['cat']
    if kv.get('dono'): e['ao_dono']=kv['dono']
    o.write(json.dumps(e,ensure_ascii=False)+"\n")
