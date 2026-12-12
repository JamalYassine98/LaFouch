import json,sys
n=sys.argv[1];a=int(sys.argv[2]);b=int(sys.argv[3])
S=[json.loads(l) for l in open('sep-%s.jsonl'%n)];F=[json.loads(l) for l in open('f-%s.jsonl'%n)]
for s,f in list(zip(S,F))[a:b]:
    fl=('FATO ' if s['fato'] else '')+('DUV:'+str(s['duvida']) if s['duvida'] else '')
    print('#%d %s [%s] %s'%(s['linha'],s['situacao'],s['categoria'],fl))
    print('  "%s"'%f['assunto'])
    for i,r in enumerate(f['respostas']): print('  %d %s'%(i,r))
