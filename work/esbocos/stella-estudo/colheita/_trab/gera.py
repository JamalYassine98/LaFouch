import json,glob,importlib.util,re
out=[]
tot_resp=0;sai=0;duv=0;dono=0
for fn in sorted(glob.glob('notas*.py')):
    sp=importlib.util.spec_from_file_location('n',fn);m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m)
    for arq,lst in m.N.items():
        S=[json.loads(l) for l in open(f'sep/{arq}.jsonl')]
        F=[json.loads(l) for l in open(f'fonte/{arq}.jsonl')]
        for (ln,tira,porq,sai_tudo,cat,ao) in lst:
            s=S[ln];assert len(tira)==len(porq),(arq,ln)
            d={"arq":arq+".jsonl","linha":ln,"situacao":s["situacao"],"tira":tira,"porque":porq,"sai_tudo":sai_tudo}
            if cat:d["categoria"]=cat
            if ao:d["ao_dono"]=ao
            out.append(d)
            tot_resp+=len(tira);sai+=sai_tudo;duv+=bool(cat);dono+=bool(ao)
with open('../conferido/argus-es.jsonl','w') as f:
    for d in out:f.write(json.dumps(d,ensure_ascii=False)+"\n")
print(len(out),'linhas; respostas tiradas',tot_resp,'; saem',sai,'; duvidas resolvidas',duv,'; ao dono',dono)
