import json
d='work/esbocos/stella-estudo/colheita/conferido/_t/'
out=[];nres=nsai=ndv=0;lidas=0;sem_cat=[]
for n,arq in (('1','lulinet-pt.jsonl'),('2','lulinet-pt-2.jsonl')):
    E=[json.loads(l) for l in open(d+'e%s.jsonl'%n)]
    lidas+=len(E)
    dec={}
    for l in open(d+'d%s.txt'%n):
        l=l.rstrip('\n')
        if not l: continue
        i,t,p,c=l.split('|',3); dec[int(i)]=(t,p,c)
    if n=='2':
        dec[7]=('','o cumprimento é em espanhol e as dez respostas estão em português; a visita é atendida na língua dela (regra dos bilíngues)','cumprimento')
    for i in sorted(dec):
        t,p,c=dec[i]; e=E[i]
        assert e['linha']==i
        sai=(n=='2' and i==7)
        tira=[int(x) for x in t.split(',')] if t else []
        r=dict(arq=arq,linha=i,situacao=e['situacao'],tira=tira,porque=[p]*max(len(tira),1) if p else [],sai_tudo=sai)
        if e['duvida']:
            if c: r['categoria']=c; ndv+=1
            else: sem_cat.append((arq,i))
        if not tira and not sai and 'categoria' not in r: continue
        nres+=len(tira); nsai+=sai
        out.append(r)
# duvidas sem decisao
for n,arq in (('1','lulinet-pt.jsonl'),('2','lulinet-pt-2.jsonl')):
    for l in open(d+'e%s.jsonl'%n):
        e=json.loads(l)
        if e['duvida'] and not any(r['arq']==arq and r['linha']==e['linha'] for r in out):
            print('DUVIDA SEM DECISAO',arq,e['linha'])
open('work/esbocos/stella-estudo/colheita/conferido/lulinet-pt.jsonl','w').write(''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in out))
print(lidas,len(out),nres,nsai,ndv,sem_cat)
