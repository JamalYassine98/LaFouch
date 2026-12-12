import json, re
old = set(json.loads(l)['situacao'] for l in open('../juntado/todos/cumprimento.jsonl'))
keys = {}
for lang in ['pt', 'es']:
    try: rows = [json.loads(l) for l in open('todos-cumprimento-%s.jsonl' % lang)]
    except FileNotFoundError: continue
    ks = [r['situacao'] for r in rows]
    keys[lang] = ks
    bad = []
    for r in rows:
        if len(r['jeitos']) != 15 or len(set(r['jeitos'])) != 15: bad.append((r['situacao'], 'jeitos', len(r['jeitos']), len(set(r['jeitos']))))
        if len(r['respostas']) != 10 or len(set(r['respostas'])) != 10: bad.append((r['situacao'], 'resp', len(r['respostas'])))
        for x in r['respostas']:
            if re.search(r'\d', x) or len(x.split()) > 25: bad.append((r['situacao'], 'x', x))
    print(lang, len(rows), 'dup', len(ks) - len(set(ks)), 'velhas', [k for k in ks if k in old], bad)
if len(keys) == 2: print('iguais', keys['pt'] == keys['es'])
