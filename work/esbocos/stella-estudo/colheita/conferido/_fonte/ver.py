import json, re, sys
arq, a, b = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
rows = [json.loads(l) for l in open(arq, encoding="utf-8")]
for i, r in enumerate(rows[a:b], a):
    R = r["respostas"]
    dups = [k for k in range(len(R)) if any(R[k].endswith(R[j]) and k != j for j in range(len(R)) if j != k and len(R[j])>15)]
    print(f"## {i} [{r['para']}] {r['situacao']} — {r['assunto']} (dup:{dups})")
    print("J:", " | ".join(f"{k}:{j}" for k, j in enumerate(r["jeitos"][:8])))
    for k, x in enumerate(R):
        if k in dups: continue
        m = "!" if re.search(r"\d|R\$|US\$|G\$", x) else " "
        print(f"{m}{k}: {x}")
