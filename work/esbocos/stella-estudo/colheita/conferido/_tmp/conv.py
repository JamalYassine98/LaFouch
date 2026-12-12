import json, sys
l = sys.argv[1]
base = 'work/esbocos/stella-estudo/colheita/conferido/_tmp/'
rows = [json.loads(x) for x in open(base + l + '.jsonl')]
out = []


def ints(s):
    return [] if s == '-' else [int(x) for x in s.split(',')]


for ln in open(base + l + '.notes'):
    ln = ln.rstrip('\n')
    if not ln:
        continue
    p = ln.split('|')
    i = int(p[0])
    r = rows[i]
    d = {
        "ramo": "pc/esboco/esboco-1212-004411-110",
        "arq": "work/esbocos/stella-estudo/colheita/volta-6/todos-dia-a-dia-" + l + ".jsonl",
        "linha": i,
        "situacao": r['situacao'],
        "tira": ints(p[1]),
        "porque": [p[5]],
        "tira_jeitos": ints(p[2]),
        "sai_tudo": p[3] == '1',
    }
    if p[4]:
        d["categoria"] = p[4]
    if len(p) > 6 and p[6]:
        d["ao_dono"] = p[6]
    out.append(d)
sys.stdout.write("\n".join(json.dumps(d, ensure_ascii=False) for d in out) + "\n")
sys.stderr.write("%d linhas; tiradas=%d; categorias=%d\n" % (len(out), sum(len(d['tira']) for d in out), sum(1 for d in out if 'categoria' in d)))
