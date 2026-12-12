import json,sys,glob,re,os
base='/home/jamal/.stella/sessoes/esboco-4/'
rd=base+'work/esbocos/stella-estudo/colheita/volta-6/'
ex=set()
for l in open(base+'work/esbocos/stella-estudo/colheita/juntado/semp/trabalho.jsonl'):
    ex.add(json.loads(l)['situacao'])
items=[]
for f in sorted(glob.glob(rd+'_rascunho/d*.txt')):
    txt=open(f).read()
    for blk in re.split(r'^## ',txt,flags=re.M)[1:]:
        head,rest=blk.split('\n',1)
        g,k,ap,ae=[x.strip() for x in head.split('|')]
        parts=[[x.strip() for x in p.strip().split('\n') if x.strip()] for p in rest.strip().split('\n--\n')]
        items.append((g,k,ap,ae,parts))
bad=0;seen=set()
out=dict(pt=[],es=[])
for g,k,ap,ae,p in items:
    if k in ex or k in seen:
        print('DUP',k);bad+=1;continue
    seen.add(k)
    if len(p)!=4 or [len(x) for x in p]!=[15,10,15,10]:
        print('LEN',k,[len(x) for x in p]);bad+=1;continue
    for i,(l,a) in enumerate((('pt',ap),('es',ae))):
        j,r=p[i*2],p[i*2+1]
        for x in r:
            if re.search(r'\d',x) or len(x.split())>25:
                print('RESP',k,l,x);bad+=1
        out[l].append(dict(oficio="semp",categoria="trabalho",grupo=g,lingua=l,para="dono",situacao=k,assunto=a,jeitos=j,respostas=r,gerou="claude-sonnet-5-5"))
print(len(seen),'situacoes',bad,'problemas')
if '--write' in sys.argv and not bad:
    for l in out:
        with open(rd+'semp-trabalho-%s.jsonl'%l,'w') as f:
            for d in out[l]:f.write(json.dumps(d,ensure_ascii=False)+'\n')
    print('escrito')
