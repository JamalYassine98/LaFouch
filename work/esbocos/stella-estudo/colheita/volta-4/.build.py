import sys, json, re, glob
lang = sys.argv[1]
chaves = {l.split('\t')[0] for l in open('.chaves.txt', encoding='utf-8')}
out = []
keys = set()
for f in sorted(glob.glob('.%s?.txt' % lang)):
    blocks = open(f, encoding='utf-8').read().split('## ')[1:]
    for b in blocks:
        ls = b.strip().split('\n')
        k, g, a = [x.strip() for x in ls[0].split('|')]
        body = ls[1:]
        assert len(body) == 25, (k, len(body))
        assert k not in chaves and k not in keys, k
        keys.add(k)
        r = body[15:]
        assert not any(re.search(r'\d', x) for x in r), k
        assert all(len(x.split()) <= 25 for x in r), k
        assert len(set(body[:15])) == 15 and len(set(r)) == 10, k
        out.append(dict(oficio='argus', categoria='trabalho', grupo=g, lingua=lang, para='dono',
                        situacao=k, assunto=a, jeitos=body[:15], respostas=r, gerou='claude-sonnet-5-5'))
with open('argus-trabalho-%s.jsonl' % lang, 'w', encoding='utf-8') as o:
    for d in out:
        o.write(json.dumps(d, ensure_ascii=False) + '\n')
print(len(out))
