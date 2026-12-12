import json, re, os
HERE = os.path.dirname(os.path.abspath(__file__))
base = os.path.dirname(HERE) + '/'
old = set(l.split('\t')[0] for l in open(HERE + '/chaves.txt'))
old |= set(json.loads(l)['situacao'] for l in open(HERE + '/v4-pt.jsonl'))
for lang in ('pt', 'es'):
    seen = set(); n = 0; bad = 0
    for l in open(base + 'todos-jeito-de-responder-%s.jsonl' % lang):
        o = json.loads(l); n += 1; k = o['situacao']
        if k in seen or k in old:
            print(lang, 'chave repetida', k); bad += 1
        seen.add(k)
        if len(o['jeitos']) != 15 or len(set(o['jeitos'])) != 15:
            print(lang, k, 'jeitos', len(set(o['jeitos']))); bad += 1
        if len(o['respostas']) != 10 or len(set(o['respostas'])) != 10:
            print(lang, k, 'resp'); bad += 1
        for r in o['respostas']:
            if re.search(r'\d', r) or len(r.split()) > 25 or re.search(r'[^\w\s,.áéíóúñüçãõâêôàÁÉÍÓÚÑ]', r):
                print(lang, k, 'resp ruim', r); bad += 1
    print(lang, n, 'linhas', bad, 'problemas')
