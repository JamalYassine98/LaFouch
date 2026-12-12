import json, sys
f, a, b = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
J = len(sys.argv) > 4
for i, l in enumerate(open(f)):
    if not a <= i < b:
        continue
    d = json.loads(l)
    print(f"## {i} {d['situacao']} | {d['assunto']} | para={d['para']}")
    if J:
        print("  J:", " | ".join(f"{k}:{j[:30]}" for k, j in enumerate(d["jeitos"][:8])))
    for k, r in enumerate(d["respostas"]):
        print(f"  {k}) {r}")
