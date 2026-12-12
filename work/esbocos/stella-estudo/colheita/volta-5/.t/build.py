import json, glob, re, sys, os
T = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.dirname(T)
sits = []
for f in sorted(glob.glob(T + '/b*.txt')):
    cur = None; sec = None
    for ln in open(f, encoding='utf-8').read().split('\n'):
        if ln.startswith('@ '):
            p = [x.strip() for x in ln[2:].split('|')]
            cur = dict(k=p[0], g=p[1], apt=p[2], aes=p[3], PJ=[], PR=[], EJ=[], ER=[]); sits.append(cur)
        elif ln in ('PJ', 'PR', 'EJ', 'ER'):
            sec = ln
        elif ln.strip() and cur is not None:
            cur[sec].append(ln.strip())
old = set(l.split('\t')[0] for l in open(T + '/chaves.txt'))
for fn in ('v4pt.jsonl',):
    for l in open(T + '/' + fn):
        old.add(json.loads(l)['situacao'])
errs = []; seen = set()
for s in sits:
    k = s['k']
    if k in old or k in seen: errs.append('chave repetida ' + k)
    seen.add(k)
    for sec, n in (('PJ', 15), ('PR', 10), ('EJ', 15), ('ER', 10)):
        if len(s[sec]) != n: errs.append('%s %s tem %d' % (k, sec, len(s[sec])))
        if len(set(s[sec])) != len(s[sec]): errs.append('%s %s duplicado' % (k, sec))
    for sec in ('PR', 'ER'):
        for r in s[sec]:
            if re.search(r'\d', r): errs.append('digito ' + k + ' ' + r)
            if len(r.split()) > 25: errs.append('longa ' + k + ' ' + r)
for e in errs: print(e)
if errs: sys.exit(1)
for lg, J, R, A in (('pt', 'PJ', 'PR', 'apt'), ('es', 'EJ', 'ER', 'aes')):
    with open('%s/lulinet-trabalho-%s.jsonl' % (OUT, lg), 'w', encoding='utf-8') as o:
        for s in sits:
            o.write(json.dumps(dict(oficio='lulinet', categoria='trabalho', grupo=s['g'], lingua=lg, para='cliente',
                situacao=s['k'], assunto=s[A], jeitos=s[J], respostas=s[R], gerou='claude-sonnet-5-5'), ensure_ascii=False) + '\n')
print('ok', len(sits))
