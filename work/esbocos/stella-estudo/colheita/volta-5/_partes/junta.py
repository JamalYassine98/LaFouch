import json, re, subprocess, os
base = 'work/esbocos/stella-estudo/colheita/volta-5/'
def g(ref, path):
    return subprocess.run(['git', 'show', ref + ':' + path], capture_output=True, text=True).stdout
ex = {l.split('\t')[0] for l in g('origin/pc/esboco/esboco-1211-170617', 'work/esbocos/stella-estudo/colheita/separacao/chaves.txt').splitlines()}
ex |= {json.loads(l)['situacao'] for l in g('origin/pc/esboco/esboco-1211-222704-333', 'work/esbocos/stella-estudo/colheita/volta-4/semp-trabalho-pt.jsonl').splitlines()}
nums = re.compile(r'\b(um|uma|dois|duas|três|tres|quatro|cinco|seis|sete|oito|nove|dez|cem|mil|uno|dos|cuatro|siete|ocho|nueve|diez)\b', re.I)
out = {}
for lg in ('pt', 'es'):
    rows = []
    for p in '1234':
        rows += [json.loads(l) for l in open(base + '_partes/p%s-%s.jsonl' % (p, lg), encoding='utf8') if l.strip()]
    keys = [r['situacao'] for r in rows]
    assert len(keys) == len(set(keys)), 'repetida'
    assert not [k for k in keys if k in ex], 'ja existe'
    for r in rows:
        assert r['lingua'] == lg and r['oficio'] == 'semp' and r['categoria'] == 'trabalho' and r['para'] == 'dono'
        assert len(r['jeitos']) == 15 and len(set(r['jeitos'])) == 15, r['situacao']
        assert len(r['respostas']) == 10 and len(set(r['respostas'])) == 10, r['situacao']
        for x in r['respostas']:
            assert not re.search(r'\d', x), (r['situacao'], x)
            assert len(x.split()) <= 26, (r['situacao'], x)
            if nums.search(x) and lg == 'pt' and re.search(r'\b(dois|duas|três|quatro|cinco|seis|sete|oito|nove|dez)\b', x, re.I):
                print('num?', r['situacao'], x)
    out[lg] = rows
    print(lg, len(rows))
assert [r['situacao'] for r in out['pt']] == [r['situacao'] for r in out['es']]
for lg in out:
    with open(base + 'semp-trabalho-%s.jsonl' % lg, 'w', encoding='utf8') as f:
        for r in out[lg]:
            f.write(json.dumps(r, ensure_ascii=False) + '\n')
