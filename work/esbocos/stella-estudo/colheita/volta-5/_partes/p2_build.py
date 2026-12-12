import json, re, sys
sys.dont_write_bytecode = True
import p2_a, p2_b

lines = [l.rstrip('\n').split('|') for l in open('chaves-novas.txt', encoding='utf8')][30:59]
data = {}
for g, items in (("posts e legendas", p2_a.A), ("campanhas", p2_b.B)):
    for t in items:
        data[t[0]] = t
nums = r"\b(dois|duas|tres|três|quatro|cinco|seis|dez|cuatro|diez)\b"
bad = 0
out = {'pt': [], 'es': []}
for g, k, a in lines:
    if k not in data:
        print("falta", k); bad += 1; continue
    _, apt, jp, rp, aes, je, re_ = data[k]
    for lg, ass, j, r in (("pt", apt, jp, rp), ("es", aes, je, re_)):
        if len(j) != 15 or len(set(j)) != 15 or len(r) != 10 or len(set(r)) != 10:
            print("tam", k, lg, len(j), len(r)); bad += 1
        for x in r:
            if re.search(r"\d", x) or re.search(r"[\"'%&@#*]|—", x) or re.search(nums, x.lower()) or len(x.split()) > 25:
                print("resp", k, lg, x); bad += 1
        out[lg].append({"oficio": "semp", "categoria": "trabalho", "grupo": g, "lingua": lg, "para": "dono",
                        "situacao": k, "assunto": ass, "jeitos": j, "respostas": r, "gerou": "claude-sonnet-5-5"})
print(bad, len(out['pt']))
if not bad:
    for lg in out:
        with open('p2-%s.jsonl' % lg, 'w', encoding='utf8') as f:
            for o in out[lg]:
                f.write(json.dumps(o, ensure_ascii=False) + '\n')
