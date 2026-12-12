import json,re,sys
sys.path.insert(0,"/home/runner/work/_temp/esboco/_tmpA")
import d1,d2,d3
D=d1.D
out=[]
for lin in ("pt","es"):
    for k,a,para,pj,pr,ej,er in D:
        j,r=(pj,pr) if lin=="pt" else (ej,er)
        assert len(j)==15 and len(r)==10,(k,lin,len(j),len(r))
        assert not any(re.search(r"\d",x) for x in r),(k,lin)
        out.append(dict(oficio="todos",categoria="sobre o robo",grupo="",lingua=lin,para=para,situacao=k,assunto=a,jeitos=j,respostas=r,gerou="claude-sonnet-5-5"))
import os
os.makedirs("/home/runner/work/_temp/esboco/work/esbocos/stella-estudo/colheita/volta-5",exist_ok=True)
p="/home/runner/work/_temp/esboco/work/esbocos/stella-estudo/colheita/volta-5/_parteA.jsonl"
open(p,"w").write("".join(json.dumps(o,ensure_ascii=False)+"\n" for o in out))
print(len(out),len(D))
