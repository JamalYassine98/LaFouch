import json, re, subprocess, sys
sys.path.insert(0, '.')
from _d1 import D1
from _d2 import D2
from _d3 import D3
from _d4 import D4, D5

ALL = D1 + D2 + D3 + D4 + D5
FIX = [
    (", a conversa fica guardada", ", não há pressa"),
    ("a conversa fica guardada", "não há pressa"),
    (", a loja estará sempre aberta para a nossa conversa", ", a nossa conversa pode continuar quando quiser"),
    (", la conversación queda guardada", ", no hay prisa"),
    ("la conversación queda guardada", "no hay prisa"),
    (", la tienda siempre tendrá lugar para nuestra conversación", ", nuestra conversación puede seguir cuando quiera"),
]
def fix(s):
    for a, b in FIX:
        s = s.replace(a, b)
    return s

old = subprocess.run(["git", "show", "origin/pc/esboco/esboco-1211-170617:work/esbocos/stella-estudo/colheita/separacao/chaves.txt"], capture_output=True, text=True).stdout
oldkeys = {l.split("\t")[0] for l in old.splitlines() if l.strip()}
print("chaves antigas", len(oldkeys))

errs = []
seen = set()
for lang, ji, ri in (("pt", 4, 5), ("es", 6, 7)):
    rows = []
    for t in ALL:
        grupo, chave, apt, aes = t[0], t[1], t[2], t[3]
        j = [x.strip() for x in t[ji].split("|")]
        r = [fix(x.strip()) for x in t[ri].split("|")]
        if len(j) != 15: errs.append((lang, chave, "jeitos", len(j)))
        if len(r) != 10: errs.append((lang, chave, "respostas", len(r)))
        if any(re.search(r"\d", x) for x in r): errs.append((lang, chave, "digito"))
        if any(not x for x in j + r): errs.append((lang, chave, "vazio"))
        if len(set(j)) != len(j): errs.append((lang, chave, "jeito repetido"))
        if len(set(r)) != len(r): errs.append((lang, chave, "resp repetida"))
        for x in r:
            if len(x.split()) > 25: errs.append((lang, chave, "longa", len(x.split())))
        if chave in oldkeys: errs.append((lang, chave, "ja existe"))
        if lang == "pt":
            if chave in seen: errs.append((lang, chave, "dup"))
            seen.add(chave)
        rows.append({"oficio": "lulinet", "categoria": "trabalho", "grupo": grupo, "lingua": lang,
                     "para": "cliente", "situacao": chave, "assunto": apt if lang == "pt" else aes,
                     "jeitos": j, "respostas": r, "gerou": "claude-sonnet-5-5"})
    if not errs:
        with open(f"lulinet-trabalho-{lang}.jsonl", "w", encoding="utf-8") as f:
            for row in rows:
                f.write(json.dumps(row, ensure_ascii=False) + "\n")
    print(lang, len(rows))
print("erros", errs)
