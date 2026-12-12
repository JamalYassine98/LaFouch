import json, glob, re, sys, os
base = os.path.dirname(os.path.abspath(__file__))
out = os.path.dirname(base)
ja = set()
for f in glob.glob(os.path.join(base, "..", "..", "juntado", "**", "*.jsonl"), recursive=True):
    for l in open(f, encoding="utf-8"):
        try:
            ja.add(json.loads(l)["situacao"])
        except Exception:
            pass
for f in glob.glob(os.path.join(base, "..", "..", "juntado", "**", "chaves*.txt"), recursive=True):
    ja |= set(x.strip() for x in open(f, encoding="utf-8"))
print("chaves ja existentes:", len(ja))
ok = True
chaves = {}
for lang in ("pt", "es"):
    p = os.path.join(out, "titan-trabalho-%s.jsonl" % lang)
    ks = []
    for n, l in enumerate(open(p, encoding="utf-8"), 1):
        d = json.loads(l)
        k = d["situacao"]
        ks.append(k)
        if len(d["jeitos"]) != 15 or len(set(d["jeitos"])) != 15:
            print(lang, k, "jeitos", len(d["jeitos"]), len(set(d["jeitos"]))); ok = False
        if len(d["respostas"]) != 10 or len(set(d["respostas"])) != 10:
            print(lang, k, "respostas"); ok = False
        for r in d["respostas"]:
            if re.search(r"\d", r):
                print(lang, k, "digito:", r); ok = False
            if len(r.split()) > 25:
                print(lang, k, "longa:", len(r.split()), r); ok = False
            if re.search(r"[\U0001F000-\U0001FFFF☀-➿•\-\*]", r) and re.search(r"[\U0001F000-\U0001FFFF☀-➿•\*]", r):
                print(lang, k, "simbolo:", r); ok = False
            if lang == "pt" and re.search(r"\bsenhor\b", r) is None and False:
                pass
        if k in ja:
            print(lang, "chave ja existe:", k); ok = False
    if len(ks) != len(set(ks)):
        print(lang, "chave repetida nos meus"); ok = False
    chaves[lang] = ks
    print(lang, len(ks), "situacoes")
if chaves["pt"] != chaves["es"]:
    print("pt e es diferem"); ok = False
print("OK" if ok else "FALHOU")
sys.exit(0 if ok else 1)
