import json,sys
l,a,b=sys.argv[1],int(sys.argv[2]),int(sys.argv[3])
rows=[json.loads(x) for x in open('work/esbocos/stella-estudo/colheita/conferido/_tmp/'+l+'.jsonl')]
for i in range(a,min(b,len(rows))):
    r=rows[i]
    print(f"#{i} [{r['para']}] {r['situacao']} :: {r['assunto']}")
    print(" J:"+" | ".join(f"{k}:{j}" for k,j in enumerate(r['jeitos'])))
    for k,x in enumerate(r['respostas']): print(f"  {k}. {x}")
