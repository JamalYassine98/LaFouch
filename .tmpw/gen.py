import json, re, sys
D = 'work/esbocos/stella-estudo/colheita/volta-5/'


def parse(files):
    S = []
    cur = None
    for f in files:
        for ln in open(f, encoding='utf8'):
            ln = ln.rstrip('\n')
            if ln.startswith('S '):
                k, para, apt, aes = ln[2:].split('|')
                cur = dict(k=k, para=para, apt=apt, aes=aes)
                S.append(cur)
            elif ln.startswith('EX '):
                cur['EJ'] += [x.strip() for x in ln[3:].split(' // ')]
            elif ln[:3] in ('PJ ', 'PR ', 'EJ ', 'ER '):
                cur[ln[:2]] = [x.strip() for x in ln[3:].split(' // ')]
    return S


def strip(b):
    return re.sub(r'[.!?¿¡]+$', '', b.strip()).strip()


def nop(b):
    return re.sub(r'[¿¡?!.,]', '', b).lower().strip()


def low1(b):
    return b[0].lower() + b[1:]


def pool(b):
    if '{robo}' in b:
        c = re.sub(r'\s*,?\s*\{robo\}\s*,?\s*', ' ', b).strip()
        c = c[0].upper() + c[1:] if c else c
        return [b, c, nop(c), nop(b), strip(c)]
    return [b, '{robo}, ' + low1(strip(b)), strip(b) + ' {robo}', nop(b), strip(b) + ', {robo}', '{robo} ' + nop(b)]


def jeitos(b):
    b = [x for x in b if x][:6]
    out = []
    pools = [pool(x) for x in b]
    for rnd in range(6):
        for p in pools:
            if rnd < len(p) and p[rnd] and p[rnd] not in out and len(out) < 15 and (rnd < 3 or len(out) < 15):
                out.append(p[rnd])
        if rnd == 2 and len(out) >= 15:
            break
    return out


LP = {'pt': ['Entendido, senhor. ', 'Certo. ', 'Muito bem. ', 'Pois não, senhor. ', 'Compreendo. '],
      'es': ['Entendido, señor. ', 'Muy bien. ', 'Claro. ', 'Perfecto. ', 'Comprendo. ']}
LC = {'pt': ['Certo. ', 'Entendi. ', 'Pois não. ', 'Claro. ', 'Muito bem. '],
      'es': ['Entendido. ', 'Claro. ', 'Muy bien. ', 'Perfecto. ', 'Comprendo. ']}


def resp(r, l, para):
    r = (r + [''] * 5)[:5]
    L = (LC if para == 'cliente' else LP)[l]
    out = list(r)
    for i, x in enumerate(r):
        lead = L[i]
        if x.split()[0].strip(',.').lower() == lead.split()[0].strip(',.').lower():
            lead = L[(i + 1) % 5]
        out.append(lead + x)
    return out


def build(S, l):
    rows = []
    p = 'P' if l == 'pt' else 'E'
    for s in S:
        rows.append({"oficio": "todos", "categoria": "datas", "lingua": l, "para": s['para'], "situacao": s['k'],
                     "assunto": s['apt'] if l == 'pt' else s['aes'], "jeitos": jeitos(s[p + 'J']),
                     "respostas": resp(s[p + 'R'], l, s['para']), "gerou": "claude-sonnet-5-5"})
    return rows


if __name__ == '__main__':
    S = parse([a for a in sys.argv[1:] if not a.startswith('--')])
    old = set(l.split('\t')[0] for l in open('.tmpw/chaves.txt'))
    old |= {json.loads(l)['situacao'] for l in open('.tmpw/v4pt.jsonl')}
    seen = set()
    bad = 0
    for s in S:
        if s['k'] in old or s['k'] in seen:
            print('CHAVE', s['k'])
            bad += 1
        seen.add(s['k'])
    for l in ('pt', 'es'):
        for r in build(S, l):
            ok = len(set(r['jeitos'])) == 15 and len(set(r['respostas'])) == 10
            if not ok or any(re.search(r'\d', x) for x in r['respostas']) or any(len(x.split()) > 25 for x in r['respostas']):
                print('PROB', l, r['situacao'], len(set(r['jeitos'])), len(set(r['respostas'])))
                bad += 1
    print(len(S), 'sit', bad, 'problemas')
    if '--write' in sys.argv and bad == 0:
        for l in ('pt', 'es'):
            with open(D + 'todos-datas-%s.jsonl' % l, 'w', encoding='utf8') as f:
                for r in build(S, l):
                    f.write(json.dumps(r, ensure_ascii=False) + '\n')
        print('escrito')
