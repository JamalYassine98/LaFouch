import json, sys, os
D = "work/esbocos/stella-estudo/colheita/conferido/_fonte/"
OUT = "work/esbocos/stella-estudo/colheita/conferido/novo-todos-datas.jsonl"
SRC = {"v4-pt": ("pc/esboco/esboco-1211-222634-398", "work/esbocos/stella-estudo/colheita/volta-4/todos-datas-pt.jsonl"),
       "v4-es": ("pc/esboco/esboco-1211-222634-398", "work/esbocos/stella-estudo/colheita/volta-4/todos-datas-es.jsonl"),
       "v5-pt": ("pc/esboco/esboco-1211-232033-451", "work/esbocos/stella-estudo/colheita/volta-5/todos-datas-pt.jsonl"),
       "v5-es": ("pc/esboco/esboco-1211-232033-451", "work/esbocos/stella-estudo/colheita/volta-5/todos-datas-es.jsonl")}
out = []
lidas = 0
for key in SRC:
    n = D + "n-" + key + ".txt"
    if not os.path.exists(D + "lidas-" + key + ".txt"):
        continue
    rows = [json.loads(l) for l in open(D + key + ".jsonl", encoding="utf-8")]
    cover = int(open(D + "lidas-" + key + ".txt").read())
    lidas += cover
    notes = {}
    if os.path.exists(n):
        for l in open(n, encoding="utf-8"):
            l = l.rstrip("\n")
            if not l.strip():
                continue
            p = l.split(";")
            notes[int(p[0])] = p
    for i, r in enumerate(rows[:cover]):
        R = r["respostas"]
        tira = {}
        for k in range(len(R)):
            for j in range(k):
                if len(R[j]) >= 12 and R[k].endswith(R[j]):
                    tira[k] = "repete a resposta %d quase igual (só com 'Entendo.'/'Muito bem.' na frente)" % j
        sai = False; cat = None; jeitos = []; dono = None
        if i in notes:
            p = notes[i] + [""] * 7
            ks = [int(x) for x in p[1].split(",") if x.strip()]
            ws = [w.strip() for w in p[2].split("/")]
            for q, k in enumerate(ks):
                tira[k] = ws[q] if q < len(ws) else ws[-1]
            jeitos = [int(x) for x in p[3].split(",") if x.strip()]
            sai = p[4].strip() == "sai"
            cat = p[5].strip() or None
            dono = p[6].strip() or None
        if not tira and not jeitos and not sai and not cat and not dono:
            continue
        ks = sorted(tira)
        e = {"ramo": SRC[key][0], "arq": SRC[key][1], "linha": i, "situacao": r["situacao"], "tira": ks,
             "porque": [tira[k] for k in ks], "tira_jeitos": jeitos, "sai_tudo": sai}
        if cat:
            e["categoria"] = cat
        if dono:
            e["ao_dono"] = dono
        out.append(e)
open(OUT, "w", encoding="utf-8").write("".join(json.dumps(e, ensure_ascii=False) + "\n" for e in out))
print(lidas, "situações lidas;", len(out), "linhas;", sum(len(e["tira"]) for e in out), "respostas tiradas;",
      sum(e["sai_tudo"] for e in out), "saem;", sum("categoria" in e for e in out), "categorias;",
      sum("ao_dono" in e for e in out), "ao dono")
