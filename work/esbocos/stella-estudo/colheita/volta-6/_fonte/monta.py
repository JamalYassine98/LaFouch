import json, glob, re, sys, os
base = os.path.dirname(os.path.abspath(__file__))
out = os.path.dirname(base)

def baixa(c):
    c = c.lstrip()
    i = 1 if c[:1] in "¿¡" else 0
    if c[i:i+5] == "Titan" or c[i:i+3] in ("Dia", "Día"):
        return c
    return c[:i] + c[i:i+1].lower() + c[i+1:]

def sem_pont(c):
    c = baixa(c)
    return re.sub(r"[¿¡?!.]", "", c).strip()

def jeitos(cores, lang):
    cand = [c for c in cores if "{robo}" not in c and not c.lstrip().startswith("Titan")]
    cand = cand[2:] + cand[:2]
    oi = "oi" if lang == "pt" else "hola"
    formas = [
        lambda c: "{robo}, " + baixa(c),
        lambda c: sem_pont(c),
        lambda c: re.sub(r"[?!.]+$", "", c.strip()) + ", {robo}",
        lambda c: oi + " {robo}, " + baixa(c),
        lambda c: "{robo} " + sem_pont(c),
    ]
    usados = list(cores)
    extra = []
    for n, f in enumerate(formas):
        for c in cand[n:] + cand[:n]:
            r = f(c)
            if r not in usados:
                usados.append(r)
                extra.append(r)
                break
        else:
            raise SystemExit("sem variante para " + cores[0])
    return cores + extra

sit = {"pt": [], "es": []}
for f in sorted(glob.glob(os.path.join(base, "a*.txt"))):
    grupo = None
    cur = None
    for l in open(f, encoding="utf-8"):
        l = l.rstrip("\n")
        if not l.strip():
            continue
        if l.startswith("#grupo:"):
            grupo = l.split(":", 1)[1].strip()
        elif l.startswith("@"):
            k, apt, aes = l[1:].split("|")
            cur = {"k": k, "g": grupo, "a": {"pt": apt, "es": aes},
                   "p": [], "P": [], "e": [], "E": []}
            sit["pt"].append(cur)
        elif l[:2] in ("p:", "P:", "e:", "E:"):
            cur[l[0]].append(l[2:])
        else:
            print("linha estranha", f, l[:60])
            sys.exit(1)

for lang, cc, rr in (("pt", "p", "P"), ("es", "e", "E")):
    path = os.path.join(out, "titan-trabalho-%s.jsonl" % lang)
    with open(path, "w", encoding="utf-8") as fo:
        for s in sit["pt"]:
            assert len(s[cc]) == 10 and len(s[rr]) == 10, (s["k"], len(s[cc]), len(s[rr]))
            d = {"oficio": "titan", "categoria": "trabalho", "grupo": s["g"],
                 "lingua": lang, "para": "dono", "situacao": s["k"],
                 "assunto": s["a"][lang], "jeitos": jeitos(s[cc], lang),
                 "respostas": s[rr], "gerou": "claude-sonnet-5-5"}
            fo.write(json.dumps(d, ensure_ascii=False) + "\n")
print(len(sit["pt"]), "situacoes")
