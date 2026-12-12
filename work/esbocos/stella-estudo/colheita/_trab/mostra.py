import json,sys
arq,a,b=sys.argv[1],int(sys.argv[2]),int(sys.argv[3])
F=[json.loads(l) for l in open(f'fonte/{arq}.jsonl')]
S=[json.loads(l) for l in open(f'sep/{arq}.jsonl')]
for i in range(a,min(b,len(F))):
    f,s=F[i],S[i]
    assert s['linha']==i,(i,s['linha'])
    flag=('FATO ' if s.get('fato') else '')+('DUV:'+s.get('porque','') if s.get('duvida') else '')
    print(f"#{i} [{s['categoria']}|{s['de']}] {s['situacao']} {flag}")
    print("  assunto:",f['assunto'],"| ex:",f['jeitos'][0])
    for k,r in enumerate(f['respostas']): print(f"  {k}: {r}")
