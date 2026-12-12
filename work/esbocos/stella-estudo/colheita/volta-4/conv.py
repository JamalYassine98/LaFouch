import json, re, sys, glob, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
lang = sys.argv[1]
chaves = set(l.split("\t")[0] for l in open("chaves_prev.txt", encoding="utf-8")) if len(sys.argv) > 2 else set()
sit = []
for f in sorted(glob.glob(f"d-{lang}-*.txt")):
    cur = None
    for l in open(f, encoding="utf-8"):
        l = l.rstrip("\n")
        if l.startswith("#"):
            k, g, a = l[1:].split("|")
            cur = {"oficio": "semp", "categoria": "trabalho", "grupo": g, "lingua": lang, "para": "dono",
                   "situacao": k, "assunto": a, "jeitos": [], "respostas": [], "gerou": "claude-sonnet-5-5"}
            sit.append(cur)
        elif l.startswith("- "):
            cur["jeitos"].append(l[2:])
        elif l.startswith("= "):
            cur["respostas"].append(l[2:])
bad = 0
seen = set()
for s in sit:
    p = []
    if len(s["jeitos"]) != 15: p.append(f"jeitos {len(s['jeitos'])}")
    if len(s["respostas"]) != 10: p.append(f"resp {len(s['respostas'])}")
    if any(re.search(r"\d", r) for r in s["respostas"]): p.append("digito")
    if any(len(r.split()) > 25 for r in s["respostas"]): p.append("longa")
    if s["situacao"] in seen or s["situacao"] in chaves: p.append("chave repetida")
    seen.add(s["situacao"])
    if p: bad += 1; print(s["situacao"], p)
print(len(sit), "situacoes", bad, "com problema")
if "--out" in sys.argv:
    with open(f"semp-trabalho-{lang}.jsonl", "w", encoding="utf-8") as o:
        for s in sit: o.write(json.dumps(s, ensure_ascii=False) + "\n")
