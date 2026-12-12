import json, subprocess, sys

B = "pc/esboco/esboco-1212-004448-801"
BASE = "work/esbocos/stella-estudo/colheita/volta-6/lulinet-trabalho-%s.jsonl"
SAIDA = "work/esbocos/stella-estudo/colheita/conferido/novo6-lulinet-trabalho.jsonl"


def carrega(lang):
    arq = BASE % lang
    txt = subprocess.check_output(["git", "show", "origin/%s:%s" % (B, arq)]).decode()
    return arq, [json.loads(l) for l in txt.splitlines()]


def monta(lang, E, Q):
    arq, src = carrega(lang)
    out = []
    for k, v in sorted(E.items()):
        t, p, tj, c = v
        d = {"ramo": B, "arq": arq, "linha": k, "situacao": src[k]["situacao"],
             "tira": t, "porque": p, "tira_jeitos": tj, "sai_tudo": False}
        if c:
            d["categoria"] = c
        if k in Q:
            d["ao_dono"] = Q[k]
        out.append(d)
    return out


def grava(linhas, modo):
    with open(SAIDA, modo) as f:
        for d in linhas:
            f.write(json.dumps(d, ensure_ascii=False) + "\n")
    print(len(linhas), sum(len(d["tira"]) for d in linhas))
