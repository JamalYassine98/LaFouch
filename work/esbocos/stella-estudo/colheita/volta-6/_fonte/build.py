import json, glob, re, sys, os
base = os.path.dirname(os.path.abspath(__file__))
out = os.path.dirname(base)
ex = set(json.loads(l)['situacao'] for l in open(os.path.join(out, '..', 'juntado/todos/jeito-de-responder.jsonl')))
blocks = []
for f in sorted(glob.glob(base + '/c*.txt')):
    for b in open(f, encoding='utf-8').read().split('\n\n'):
        b = b.strip()
        if not b: continue
        d = {}
        for ln in b.split('\n'):
            k, _, v = ln.partition(' ')
            d[k] = v.strip()
        blocks.append(d)
seen = set(); bad = []
rows = {'pt': [], 'es': []}
for d in blocks:
    k = d['K']
    if k in ex or k in seen: bad.append('chave repetida ' + k)
    seen.add(k)
    for lg, J, R, A in (('pt', 'JP', 'RP', 'A'), ('es', 'JE', 'RE', 'B')):
        j = [x.strip() for x in d[J].split('|') if x.strip()]
        r = [x.strip() for x in d[R].split('|') if x.strip()]
        if len(j) != 15: bad.append(f'{k} {lg} jeitos {len(j)}')
        if len(r) != 10: bad.append(f'{k} {lg} respostas {len(r)}')
        for x in r:
            if re.search(r'\d', x): bad.append(f'{k} {lg} digito: {x}')
            if len(x.split()) > 25: bad.append(f'{k} {lg} longa: {x}')
        if len(set(j)) != 15: bad.append(f'{k} {lg} jeito repetido')
        if len(set(r)) != 10: bad.append(f'{k} {lg} resposta repetida')
        rows[lg].append({"oficio": "todos", "categoria": "jeito de responder", "grupo": None, "lingua": lg,
                         "para": d['P'], "situacao": k, "assunto": d[A], "jeitos": j, "respostas": r,
                         "gerou": "claude-sonnet-5-5"})
if bad:
    print('\n'.join(bad)); sys.exit(1)
os.makedirs(out, exist_ok=True)
for lg in rows:
    with open(os.path.join(out, f'todos-jeito-de-responder-{lg}.jsonl'), 'w', encoding='utf-8') as fh:
        for r in rows[lg]: fh.write(json.dumps(r, ensure_ascii=False) + '\n')
print('ok', len(rows['pt']), len(rows['es']))
