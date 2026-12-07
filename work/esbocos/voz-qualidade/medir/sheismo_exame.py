# O EXAME DA PISTA DO "SH" (régua parte 4): por PESSOA, quantos ll/y da frase saíram "sh/zh" puros (ʃ/ʒ sem o "d"/"t" antes) e quantos
# "dj" (dʒ, o "y" com toque, comum no Paraguai). Compara a pilha "Rioplatense" com o controle (Espanha, México: quase nunca "sh") e
# olha o gabarito escondido (quem escreveu "Paraguay"/"Argentina"/"Uruguay" no sotaque).
#   python3 sheismo_exame.py [entrada=/tmp/cv22/sheismo.jsonl]
import json, re, sys, collections
E = sys.argv[1] if len(sys.argv) > 1 else '/tmp/cv22/sheismo.jsonl'
L = [json.loads(l) for l in open(E, encoding='utf-8') if l.strip()]
P = collections.defaultdict(lambda: {'esp': 0, 'sh': 0, 'dj': 0, 'n': 0, 'sot': '', 'grupo': ''})
for x in L:
    s = x['fon'].replace(' ', '')
    p = P[x['cid']]; p['esp'] += x['esperados']; p['n'] += 1; p['sot'] = x['sotaque']; p['grupo'] = x['grupo']
    p['sh'] += len(re.findall(r'(?<![td])[ʃʒ]', s)); p['dj'] += s.count('dʒ')


def gab(sot):
    if re.search('aragua', sot.split(':')[-1] if 'Rioplatense' in sot and ',' not in sot else sot.replace('Rioplatense: Argentina, Uruguay, este de Bolivia, Paraguay', ''), re.I): return 'PY'
    resto = sot.replace('Rioplatense: Argentina, Uruguay, este de Bolivia, Paraguay', '')
    if re.search('[oó]rdob|atamarc', resto, re.I): return 'AR-interior'
    if re.search('rgentin|ruguay|Paysand|Plata', resto, re.I): return 'AR/UY'
    return None


def taxa(p): return p['sh'] / max(p['esp'], 1)


por = collections.defaultdict(list)
for cid, p in P.items(): por[p['grupo']].append(taxa(p))
print('pessoas · clipes:', len(P), len(L))
for g, v in sorted(por.items()):
    v = sorted(v); n = len(v)
    print('%-6s %4d pessoas · "sh" por ll/y: mediana %.2f · ≥0,5: %d%% · zero: %d%%' % (g, n, v[n // 2], 100 * sum(t >= .5 for t in v) / n, 100 * sum(t == 0 for t in v) / n))
print('-- o gabarito escondido (quem disse de onde é):')
for cid, p in sorted(P.items(), key=lambda kv: str(gab(kv[1]['sot']))):
    g = gab(p['sot'])
    if g: print('%-12s %s  clipes %2d  ll/y %2d  sh %2d  dj %2d  → %.2f   (%s)' % (g, cid[:8], p['n'], p['esp'], p['sh'], p['dj'], taxa(p), p['sot'][-50:]))
