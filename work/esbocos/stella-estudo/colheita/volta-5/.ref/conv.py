#!/usr/bin/env python3
"""Uso: conv.py check <arq.txt>...   |   conv.py merge <pt|es> <saida.jsonl> <arq.txt>...
Bloco: '## chave | grupo | assunto' seguido de 15 linhas 'J: ...' e 10 linhas 'R: ...'."""
import sys, json, re, os
AQUI = os.path.dirname(os.path.abspath(__file__))
usadas = set(l.split("\t")[0] for l in open(AQUI + "/chaves.txt", encoding="utf8") if l.strip())
for f in ("v4pt.jsonl", "v4es.jsonl"):
    for l in open(AQUI + "/" + f, encoding="utf8"):
        usadas.add(json.loads(l)["situacao"])
OK = re.compile(r"^[A-Za-zÀ-ÿñÑ ,.\?!¿¡;:'\-]+$")

def le(arqs):
    blocos, erros = [], []
    for a in arqs:
        cur = None
        for n, l in enumerate(open(a, encoding="utf8"), 1):
            l = l.rstrip("\n")
            if l.startswith("## "):
                p = [x.strip() for x in l[3:].split("|")]
                if len(p) != 3:
                    erros.append(f"{a}:{n} cabecalho ruim"); cur = None; continue
                cur = {"k": p[0], "g": p[1], "a": p[2], "J": [], "R": [], "src": f"{a}:{n}"}
                blocos.append(cur)
            elif l.startswith("J: ") and cur is not None:
                cur["J"].append(l[3:].strip())
            elif l.startswith("R: ") and cur is not None:
                cur["R"].append(l[3:].strip())
            elif l.strip():
                erros.append(f"{a}:{n} linha solta: {l[:40]}")
    vistos = {}
    for b in blocos:
        w = b["src"]
        if b["k"] in usadas: erros.append(f"{w} chave ja usada {b['k']}")
        if b["k"] in vistos: erros.append(f"{w} chave repetida {b['k']}")
        vistos[b["k"]] = 1
        if len(b["J"]) != 15: erros.append(f"{w} {b['k']} jeitos={len(b['J'])}")
        if len(set(b["J"])) != len(b["J"]): erros.append(f"{w} {b['k']} jeitos repetidos")
        if len(b["R"]) != 10: erros.append(f"{w} {b['k']} respostas={len(b['R'])}")
        if len(set(b["R"])) != len(b["R"]): erros.append(f"{w} {b['k']} respostas repetidas")
        for r in b["R"]:
            if re.search(r"\d", r): erros.append(f"{w} {b['k']} digito: {r}")
            if not OK.match(r): erros.append(f"{w} {b['k']} simbolo: {r}")
            if len(r.split()) > 25: erros.append(f"{w} {b['k']} longa: {r}")
            if "{robo}" in r: erros.append(f"{w} {b['k']} robo na resposta")
    return blocos, erros

if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "check":
        b, e = le(sys.argv[2:])
        print(len(b), "blocos;", len(e), "erros")
        for x in e: print(" ", x)
    else:
        lingua, saida, arqs = sys.argv[2], sys.argv[3], sys.argv[4:]
        b, e = le(arqs)
        for x in e: print(x)
        with open(saida, "w", encoding="utf8") as f:
            for x in b:
                f.write(json.dumps({"oficio": "titan", "categoria": "trabalho", "grupo": x["g"], "lingua": lingua,
                                    "para": "dono", "situacao": x["k"], "assunto": x["a"], "jeitos": x["J"],
                                    "respostas": x["R"], "gerou": "claude-sonnet-5-5"}, ensure_ascii=False) + "\n")
        print(len(b), "situacoes ->", saida, "| erros:", len(e))
