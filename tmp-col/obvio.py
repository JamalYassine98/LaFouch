import json,re,sys,glob
pat=re.compile(r"\d|R\$|G\$|US\$|€|\bhoras?\b|\bhoy\b|\bamanh|\bamanhã\b|\bestoque\b|\bpreço\b|\bprecio\b|\bprazo\b|\bplazo\b|\bgarantia\b|\bgarantía\b|\bpedido\b|\bpedid[oa]\b|\bmédic|\bmedic|\badvogad|\babogad|\bremédio\b")
for f in sorted(glob.glob("tmp-col/v*-*.jsonl")):
    for i,l in enumerate(open(f)):
        d=json.loads(l)
        for k,r in enumerate(d["respostas"]):
            m=pat.search(r)
            tit=[w for w in re.findall(r"(?<![.!?¿¡] )(?<!^)\b[A-ZÁÉÍÓÚ][a-záéíóúñ]+",r)]
            if m or tit:
                print(f,i,k,r,"|",m.group(0) if m else tit)
