import json,re
k=set(l.split('\t')[0] for l in open('.k1.txt',encoding='utf8'))|set(json.loads(l)['situacao'] for l in open('.v4.jsonl',encoding='utf8'))
for lg in ('pt','es'):
    seen=set();bad=0
    for l in open('todos-reclamacao-e-elogio-%s.jsonl'%lg,encoding='utf8'):
        d=json.loads(l);s=d['situacao']
        e=[]
        if s in k or s in seen:e.append('chave repetida')
        seen.add(s)
        if len(d['jeitos'])!=15 or len(set(d['jeitos']))!=15:e.append('jeitos %d/%d'%(len(d['jeitos']),len(set(d['jeitos']))))
        if len(d['respostas'])!=10 or len(set(d['respostas']))!=10:e.append('resp')
        if any(re.search(r'\d',r) for r in d['respostas']):e.append('digito')
        for r in d['respostas']:
            if len(r.split())>25:e.append('longa '+r)
        if e:bad+=1;print(lg,s,e)
    print(lg,len(seen),'ruins',bad)
