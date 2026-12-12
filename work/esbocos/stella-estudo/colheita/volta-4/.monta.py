import glob, json, re, sys
D = 'work/esbocos/stella-estudo/colheita/volta-4/'
R = '{' + 'robo}'
sits = []
for f in sorted(glob.glob(D + '.d*.txt')):
    cur = None
    for ln in open(f, encoding='utf-8').read().split('\n'):
        if not ln.strip():
            continue
        if ln.startswith('@'):
            k, g, ap, ae = ln[1:].split('|')
            cur = dict(k=k, g=g, ap=ap, ae=ae, jp=[], rp=[], je=[], re=[])
            sits.append(cur)
        else:
            tag, txt = ln.split(' ', 1)
            txt = txt.replace('Titan', R)
            if tag in ('rp', 're'):
                txt = txt.replace(': ', ', ').replace('; ', ', ')
            cur[tag].append(txt)
chaves = set(l.split('\t')[0] for l in open(D + '.chaves.txt', encoding='utf-8'))
erros = []
seen = set()
for s in sits:
    if s['k'] in chaves or s['k'] in seen: erros.append('chave repetida ' + s['k'])
    seen.add(s['k'])
    for t, n in (('jp', 15), ('je', 15), ('rp', 10), ('re', 10)):
        if len(s[t]) != n: erros.append('%s %s tem %d' % (s['k'], t, len(s[t])))
        if len(set(s[t])) != len(s[t]): erros.append('%s %s duplicado' % (s['k'], t))
    for t in ('rp', 're'):
        for x in s[t]:
            if re.search(r'\d', x): erros.append('digito: ' + x)
            if len(x.split()) > 25: erros.append('longa(%d): %s' % (len(x.split()), x))
            if t == 'rp' and re.search(r'\bseñor\b', x): erros.append('pt com señor')
            if t == 're' and re.search(r'\bsenhor\b', x): erros.append('es com senhor')
for l, a, b in (('pt', 'jp', 'rp'), ('es', 'je', 're')):
    with open(D + 'titan-trabalho-%s.jsonl' % l, 'w', encoding='utf-8') as o:
        for s in sits:
            o.write(json.dumps(dict(oficio='titan', categoria='trabalho', grupo=s['g'], lingua=l, para='dono',
                                    situacao=s['k'], assunto=s['ap'] if l == 'pt' else s['ae'],
                                    jeitos=s[a], respostas=s[b], gerou='claude-sonnet-5-5'), ensure_ascii=False) + '\n')
print(len(sits), 'situações;', len(erros), 'erros')
for e in erros: print(e)
