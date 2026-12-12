import json,re,subprocess,sys
d='work/esbocos/stella-estudo/colheita/volta-4/'
ch=subprocess.run(['git','show','origin/pc/esboco/esboco-1211-170617:work/esbocos/stella-estudo/colheita/separacao/chaves.txt'],capture_output=True,text=True).stdout
ex={l.split('\t')[0] for l in ch.splitlines()}
res={}
for lg in ('pt','es'):
    ks=[]
    try: f=open(d+f'todos-sentimento-{lg}.jsonl')
    except FileNotFoundError: continue
    for l in f:
        o=json.loads(l);ks.append(o['situacao'])
        assert len(o['jeitos'])==15 and len(o['respostas'])==10,o['situacao']
        assert not any(re.search(r'\d',r) for r in o['respostas']),o['situacao']
        assert all(len(r.split())<=25 for r in o['respostas']),o['situacao']
        assert o['lingua']==lg
    res[lg]=ks
    print(lg,len(ks),len(set(ks)),[k for k in ks if k in ex])
if len(res)==2: print('mesmas chaves:',res['pt']==res['es'])
