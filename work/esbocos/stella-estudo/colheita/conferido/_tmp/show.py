import json,sys
f,a,b=sys.argv[1],int(sys.argv[2]),int(sys.argv[3])
for i,l in enumerate(open('work/esbocos/stella-estudo/colheita/conferido/_tmp/'+f+'.jsonl')):
    if not a<=i<b: continue
    d=json.loads(l)
    print('#%d [%s|%s] %s | para=%s | %d jeitos'%(i,d['categoria'],d['grupo'],d['situacao'],d.get('para'),len(d['jeitos'])))
    print('  J0:',d['jeitos'][0])
    for k,r in enumerate(d['respostas']): print(' ',k,r)
