import json, sys
# uso: grava.py <fonte.jsonl> <ramo> <arq> <spec.py>   (spec.py define SPEC = {linha: {...}})
fonte, ramo, arq, specf = sys.argv[1:5]
ns = {}
exec(open(specf).read(), ns)
SPEC = ns["SPEC"]
rows = [json.loads(l) for l in open(fonte)]
out = open("../novo-todos-fora-do-limite.jsonl", "a")
n = 0
for linha in sorted(SPEC):
    s = SPEC[linha]
    t = s.get("tira", {})
    rec = {
        "ramo": ramo, "arq": arq, "linha": linha,
        "situacao": rows[linha]["situacao"],
        "tira": sorted(t), "porque": [t[k] for k in sorted(t)],
        "tira_jeitos": s.get("jeitos", []),
        "sai_tudo": s.get("sai", False),
    }
    if s.get("cat"): rec["categoria"] = s["cat"]
    if s.get("dono"): rec["ao_dono"] = s["dono"]
    out.write(json.dumps(rec, ensure_ascii=False) + "\n")
    n += 1
print(n, "situações,", sum(len(v.get("tira", {})) for v in SPEC.values()), "respostas")
