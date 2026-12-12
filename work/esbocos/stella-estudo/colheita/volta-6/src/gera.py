import json, re, sys, glob
lang = sys.argv[1]
OVER = {'cumprimentar-outra-pessoa-no-aparelho': 'cliente', 'cumprimentar-crianca': 'cliente'}

def strip(s): return re.sub(r'[.!?¿¡,]+$', '', s)
def low(s): return s[0].lower() + s[1:] if s and s[0].isalpha() else s

lst = []
for f in sorted(glob.glob('src/%s*.txt' % lang)):
    for l in open(f, encoding='utf8'):
        l = l.rstrip('\n')
        if l.startswith('K '):
            k, p, a = l[2:].split('|')
            cur = {'k': k, 'p': OVER.get(k, p), 'a': a}
            lst.append(cur)
        elif l.startswith('J '):
            cur['J'] = l[2:].split('¦')
        elif l.startswith('R '):
            cur['R'] = l[2:].split('¦')

out = []
for b in lst:
    J = [j.strip() for j in b['J']]
    der = []
    for j in J:
        if '{robo}' in j: continue
        n = len(der)
        if n == 0: der.append('{robo}, ' + low(j))
        elif n == 1: der.append(strip(j) + ', {robo}')
        elif n == 2: der.append('{robo} ' + low(strip(j)))
        elif n == 3: der.append(strip(j).lower() + ' {robo}')
        elif n == 4: der.append(re.sub(r"[^\w\s{}']", '', j.lower()))
        else: break
    der.append('{robo}! ' + low(J[5])) if '{robo}' not in J[5] else None
    sem = [re.sub(r'\s+', ' ', j.replace('{robo}', '')).strip(' ,') for j in J if '{robo}' in j]
    allj = []
    for j in J + der + sem:
        if j not in allj: allj.append(j)
    allj = allj[:15]
    out.append(dict(oficio='todos', categoria='cumprimento', grupo=None, lingua=lang, para=b['p'],
                    situacao=b['k'], assunto=b['a'], jeitos=allj,
                    respostas=[r.strip() for r in b['R']][:10], gerou='claude-sonnet-5-5'))
open('todos-cumprimento-%s.jsonl' % lang, 'w', encoding='utf8').write(''.join(json.dumps(d, ensure_ascii=False) + '\n' for d in out))
print(len(out))
