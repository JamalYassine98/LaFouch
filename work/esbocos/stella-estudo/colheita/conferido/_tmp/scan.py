import json, re, sys
pat = re.compile(r"\d|R\$|G\$|US\$|\bh\b|hora|minuto|segundo|amanhã|mañana|hoy|hoje|[A-ZÁÉÍÓÚ][a-záéíóúãõç]+ [A-Z][a-z]+|lei \d|artigo|CLT|garantia de|prazo|estoque|stock|sistema|já enviei|enviei|avisei|registrei|anotei|vou avisar|aviso ao|aviso al|llamo|ligo|te mando|mando|prometo|garanto|garantizo|ya |já ")
f = sys.argv[1]
for i, l in enumerate(open(f)):
    d = json.loads(l)
    hits = [(k, r) for k, r in enumerate(d["respostas"]) if pat.search(r)]
    seen = {}
    for k, r in enumerate(d["respostas"]):
        w = set(re.findall(r"\w+", r.lower()))
        for k2 in range(k):
            w2 = set(re.findall(r"\w+", d["respostas"][k2].lower()))
            if len(w & w2) / max(1, len(w | w2)) > 0.7:
                seen[k] = k2
    if hits or seen:
        print(i, d["situacao"], "FLAG", [k for k, _ in hits], "DUP", seen)
