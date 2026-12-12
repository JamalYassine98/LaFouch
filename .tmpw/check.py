import json, re
D = 'work/esbocos/stella-estudo/colheita/volta-5/'
old = set(l.split('\t')[0] for l in open('.tmpw/chaves.txt')) | {json.loads(l)['situacao'] for l in open('.tmpw/v4pt.jsonl')}
ks = {}
for l in ('pt', 'es'):
    rows = [json.loads(x) for x in open(D + 'todos-datas-%s.jsonl' % l, encoding='utf8')]
    assert all(len(r['jeitos']) == 15 and len(r['respostas']) == 10 for r in rows)
    assert not any(re.search(r'\d', x) for r in rows for x in r['respostas'])
    k = [r['situacao'] for r in rows]
    assert len(set(k)) == len(k) and not set(k) & old
    ks[l] = k
    print(l, len(rows))
assert ks['pt'] == ks['es']
print('ok')
