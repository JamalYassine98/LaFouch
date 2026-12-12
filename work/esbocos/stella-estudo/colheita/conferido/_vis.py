import sys,json,subprocess
nome,a,b=sys.argv[1],int(sys.argv[2]),int(sys.argv[3])
P="FETCH_HEAD:work/esbocos/stella-estudo/colheita/separacao/"
g=lambda p:subprocess.check_output(["git","show",P+p],text=True).splitlines()
sep=[json.loads(l) for l in g(nome+".jsonl")]
fon=[json.loads(l) for l in g("_fonte/"+nome+".jsonl")]
for i in range(a,min(b,len(sep))):
    s=sep[i];f=fon[s["linha"]]
    print(f'## {i} L{s["linha"]} {s["situacao"]} [{s["categoria"]}] para={f.get("para")} fato={s["fato"]} duvida={s["duvida"]}')
    for k,r in enumerate(f["respostas"]):print(f'  {k}: {r}')
