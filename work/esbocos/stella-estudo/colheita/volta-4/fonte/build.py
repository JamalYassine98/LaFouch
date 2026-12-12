import json, re, sys, glob, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
lang = sys.argv[1]
cats = "momentos delicados"
out = []
for f in sorted(glob.glob(lang + "[0-9].txt")):
    cur = None
    for ln in open(f, encoding="utf8"):
        ln = ln.rstrip("\n")
        if ln.startswith("## "):
            k, a, p = [x.strip() for x in ln[3:].split("|")]
            cur = {"oficio": "todos", "categoria": cats, "lingua": lang, "para": p,
                   "situacao": k, "assunto": a, "jeitos": [], "respostas": [],
                   "gerou": "claude-sonnet-5-5"}
            out.append(cur)
        elif ln.startswith("J: "):
            cur["jeitos"].append(ln[3:])
        elif ln.startswith("R: "):
            cur["respostas"].append(ln[3:])
dest = "../todos-momentos-delicados-" + lang + ".jsonl"
with open(dest, "w", encoding="utf8") as fh:
    for o in out:
        fh.write(json.dumps(o, ensure_ascii=False) + "\n")
ex = set(open(".chaves-existentes").read().split())
seen = set()
bad = 0
for o in out:
    k = o["situacao"]
    if len(o["jeitos"]) != 15 or len(o["respostas"]) != 10:
        print("CONT", k, len(o["jeitos"]), len(o["respostas"])); bad += 1
    if k in ex or k in seen:
        print("DUP", k); bad += 1
    seen.add(k)
    if len(set(o["jeitos"])) != 15 or len(set(o["respostas"])) != 10:
        print("REPET", k)
    for r in o["respostas"]:
        if re.search(r"\d", r):
            print("DIG", k, r); bad += 1
        if len(r.split()) > 25:
            print("LONG", k, len(r.split()), r)
        if re.search(r"[^\w\s,.?¿¡!;:'\-]", r):
            print("SYM", k, r)
print(lang, len(out), "situacoes, problemas:", bad)
