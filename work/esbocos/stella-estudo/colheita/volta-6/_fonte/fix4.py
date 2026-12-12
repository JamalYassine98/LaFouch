s = open("monta.py", encoding="utf-8").read()
a = s.index("def jeitos")
b = s.index("sit = ")
novo = '''def jeitos(cores, lang):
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
    for f in formas:
        for c in cand:
            r = f(c)
            if r not in usados:
                usados.append(r)
                extra.append(r)
                break
        else:
            raise SystemExit("sem variante para " + cores[0])
    return cores + extra

'''
s = s[:a] + novo + s[b:]
s = s.replace('c[i:i+4] in ("Titan",)', 'c[i:i+5] == "Titan"')
open("monta.py", "w", encoding="utf-8").write(s)
