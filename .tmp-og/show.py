import json,sys
l,a,b=sys.argv[1],int(sys.argv[2]),int(sys.argv[3])
r=[json.loads(x) for x in open('.tmp-og/%s.jsonl'%l)]
for i,d in enumerate(r[a:b],a):
    print('##',i,d['situacao'],'|',d['assunto'],'|',d['categoria'])
    print(' J:',' / '.join('%d:%s'%(j,x) for j,x in enumerate(d['jeitos'])))
    for j,x in enumerate(d['respostas']): print('  ',j,x)
