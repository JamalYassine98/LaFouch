import json, re, sys
sys.path.insert(0, '.')
import d1
import d2
D = d1.D
GER = "claude-sonnet-5-5"
OP = {"pt": ["Pois não.", "Tudo bem.", "Perfeito.", "Está certo."],
      "es": ["Muy bien.", "Perfecto.", "Está bien así.", "Cómo no."]}

def nop(b):
    return re.sub(r"[.,!?¿¡]", "", b).lower()

FORMS = [(0,0),(0,1),(0,2),(1,0),(1,3),(1,4),(2,0),(2,2),(3,1),(3,3),(4,0),(4,4),(5,1),(5,2),(5,3)]
def jeitos(b):
    out = []
    for i, w in FORMS:
        x = b[i]
        if w == 0: s = x
        elif w == 1: s = "{robo}, " + x[0].lower() + x[1:] if False else "{robo}, " + x
        elif w == 2: s = x.rstrip(".!?") + ", {robo}"
        elif w == 3: s = nop(x)
        else: s = "{robo} " + nop(x)
        out.append(s)
    return out

def respostas(c):
    out = list(c)
    for k in range(4):
        # abertura que não repete a primeira palavra do núcleo
        for o in OP_L:
            if o.split()[0].strip(".,").lower() != c[k].split()[0].strip(".,").lower():
                break
        out.append(o + " " + c[k])
        OP_L.append(OP_L.pop(0))
    return out

known = set(l.split("\t")[0] for l in open(sys.argv[1], encoding="utf-8").read().splitlines() if l)
keys = [d[0] for d in D]
assert len(set(keys)) == len(keys), "repetida"
assert not (set(keys) & known), set(keys) & known
for lang, ib, ic in (("pt", 3, 4), ("es", 5, 6)):
    OP_L = list(OP[lang])
    lines = []
    for d in D:
        r = respostas(d[ic])
        j = jeitos(d[ib])
        rec = {"oficio": "todos", "categoria": "jeito de responder", "lingua": lang, "para": d[2],
               "situacao": d[0], "assunto": d[1], "jeitos": j, "respostas": r, "gerou": GER}
        assert len(j) == 15 and len(set(j)) == 15, (d[0], lang, "jeitos")
        assert len(r) == 10 and len(set(r)) == 10, (d[0], lang, "resp")
        for x in r:
            assert not re.search(r"\d", x) and len(x.split()) <= 25, (d[0], x)
        lines.append(json.dumps(rec, ensure_ascii=False))
    open("work/esbocos/stella-estudo/colheita/volta-4/todos-jeito-de-responder-%s.jsonl" % lang, "w", encoding="utf-8").write("\n".join(lines) + "\n")
    print(lang, len(lines))
