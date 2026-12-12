s = open("monta.py", encoding="utf-8").read()
s = s.replace("    for f in formas:\n        for c in cand:",
              "    for n, f in enumerate(formas):\n        for c in cand[n:] + cand[:n]:")
open("monta.py", "w", encoding="utf-8").write(s)
