import json, sys, os
# uso: grava.py ramo arq fonte entradas.json
ramo, arq, fonte, ent = sys.argv[1:5]
rows = [json.loads(l) for l in open(fonte)]
out = "work/esbocos/stella-estudo/colheita/conferido/novo-argus-trabalho.jsonl"
os.makedirs(os.path.dirname(out), exist_ok=True)
ex = [json.loads(l) for l in open(out)] if os.path.exists(out) else []
ex = [e for e in ex if not (e["ramo"] == ramo and e["arq"] == arq)]
for e in json.load(open(ent)):
    d = rows[e["linha"]]
    r = {"ramo": ramo, "arq": arq, "linha": e["linha"], "situacao": d["situacao"],
         "tira": e.get("tira", []), "porque": e.get("porque", []),
         "tira_jeitos": e.get("tira_jeitos", []), "sai_tudo": e.get("sai_tudo", False)}
    if "categoria" in e: r["categoria"] = e["categoria"]
    if "ao_dono" in e: r["ao_dono"] = e["ao_dono"]
    assert len(r["tira"]) == len(r["porque"]), e
    ex.append(r)
open(out, "w").write("".join(json.dumps(x, ensure_ascii=False) + "\n" for x in ex))
print(len(ex))
