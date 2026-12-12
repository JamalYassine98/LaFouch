import json,sys,os
ARQ={"pt":"work/esbocos/stella-estudo/colheita/volta-6/titan-trabalho-pt.jsonl","es":"work/esbocos/stella-estudo/colheita/volta-6/titan-trabalho-es.jsonl"}
OUT="work/esbocos/stella-estudo/colheita/conferido/novo6-titan-trabalho.jsonl"
os.makedirs(os.path.dirname(OUT),exist_ok=True)
SRC={l:[json.loads(x) for x in open("tmp-v6/%s.jsonl"%l)] for l in ARQ}
def add(l,n,tira=(),porque=(),tj=(),sai=False,cat=None,dono=None):
    d={"ramo":"pc/esboco/esboco-1212-004441-000","arq":ARQ[l],"linha":n,"situacao":SRC[l][n]["situacao"],"tira":list(tira),"porque":list(porque),"tira_jeitos":list(tj),"sai_tudo":sai}
    if cat:d["categoria"]=cat
    if dono:d["ao_dono"]=dono
    open(OUT,"a").write(json.dumps(d,ensure_ascii=False)+"\n")
