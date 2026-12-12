import json
R = {"a": ("pc/esboco/esboco-1211-222714-361", "work/esbocos/stella-estudo/colheita/lulinet-pt-3.jsonl"),
     "b": ("pc/esboco/esboco-1211-222717-656", "work/esbocos/stella-estudo/colheita/laulinet-pt-3.jsonl")}


def add(k, linha, situacao, tira=(), porque=(), jeitos=(), sai=False, categoria=None, dono=None):
    r, a = R[k]
    d = dict(ramo=r, arq=a, linha=linha, situacao=situacao, tira=list(tira), porque=list(porque),
             tira_jeitos=list(jeitos), sai_tudo=sai)
    if categoria:
        d["categoria"] = categoria
    if dono:
        d["ao_dono"] = dono
    with open("work/esbocos/stella-estudo/colheita/conferido/novo-voltas-3.jsonl", "a") as f:
        f.write(json.dumps(d, ensure_ascii=False) + "\n")
