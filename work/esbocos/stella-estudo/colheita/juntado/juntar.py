# A COLHEITA → um lugar só (passo 4, preparação): todo o colhido, com a conferência aplicada, por ofício e categoria. Colhido, NÃO julgado.
# Uso: python3 work/esbocos/stella-estudo/colheita/juntado/juntar.py (lê os ramos pc/esboco/* dos pedidos em _pedidos-*.txt; precisa de git fetch deles)
import subprocess, json, os, re, collections, sys
R = next(str(p) for p in __import__('pathlib').Path(__file__).resolve().parents if (p / 'CLAUDE.md').is_file()); SAI = os.path.join(R, 'work/esbocos/stella-estudo/colheita/juntado')
def g(*a): return subprocess.run(['git', '-C', R] + list(a), capture_output=True, text=True).stdout
def jl(ramo, arq):
    out = []
    for l in g('show', 'origin/%s:%s' % (ramo, arq)).splitlines():
        try: out.append(json.loads(l))
        except ValueError: out.append(None)
    return out
I1 = [l.split(': ')[-1] for l in open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '_pedidos-1.txt')).read().split('\n') if l]
I2 = [l.split(': ')[-1] for l in open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '_pedidos-2.txt')).read().split('\n') if l]
I3 = [l.split(': ')[-1] for l in open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '_pedidos-3.txt')).read().split('\n') if l]
I4, I5 = ([l.strip() for l in open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '_pedidos-%d.txt' % k)).read().split('\n') if l.strip()] for k in (4, 5))   # a volta 6 e a conferência dela
C = 'work/esbocos/stella-estudo/colheita/'
SEP = 'pc/esboco/esboco-1211-170617'
ROB = ['argus', 'titan', 'semp', 'lulinet', 'laulinet']
# etiquetas (o passo 1): (arq, linha) -> etiqueta
ETQ = {}
for f in g('ls-tree', '--name-only', 'origin/' + SEP, C + 'separacao/').split():
    if not f.endswith('.jsonl'): continue
    for x in jl(SEP, f):
        if x: ETQ[(x['arq'], x['linha'])] = x
# conferências: chave -> correção
CONF = {}
k = 19
for robo in ROB:
    for lg in ('pt', 'es'):
        for x in jl('pc/esboco/' + I1[k], C + 'conferido/%s-%s.jsonl' % (robo, lg)):
            if x: CONF[('velho', x['arq'], x['linha'])] = x
        k += 1
for i in I3 + I5:
    B = 'pc/esboco/' + i
    for f in g('diff', '--name-only', 'origin/main...origin/' + B).split():
        if re.search(r'/conferido/novo6?-', f) and f.endswith('.jsonl') and 'segunda' not in f:
            for x in jl(B, f):
                if x and x.get('ramo') and x.get('arq'):
                    CONF[('novo', x['ramo'].replace('lf-', ''), os.path.basename(x['arq']), x['linha'])] = x
# as fontes
FON = []   # (tipo, ramo, arq)
for robo in ROB:
    for lg in ('pt', 'es'):
        FON.append(('velho', 'pc/esboco/esboco-1211-134734', C + '%s-%s.jsonl' % (robo, lg)))
        for v in ('2', '3'):
            if g('cat-file', '-t', 'origin/pc/esboco/esboco-1211-142016:%s%s-%s-%s.jsonl' % (C, robo, lg, v)).strip(): FON.append(('velho', 'pc/esboco/esboco-1211-142016', C + '%s-%s-%s.jsonl' % (robo, lg, v)))
FON += [('novo', 'pc/esboco/' + I1[16], C + 'lulinet-pt-3.jsonl'), ('novo', 'pc/esboco/' + I1[17], C + 'laulinet-pt-3.jsonl')]
for i in I1[:16] + I2[:16] + I4:
    B = 'pc/esboco/' + i
    for f in g('diff', '--name-only', 'origin/main...origin/' + B).split():
        if re.search(r'/volta-[456]/(todos|argus|titan|semp|lulinet|laulinet)-[\w-]+-(pt|es)\.jsonl$', f): FON.append(('novo', B, f))
import unicodedata
def _cat(c):
    c = ''.join(ch for ch in unicodedata.normalize('NFD', c) if unicodedata.category(ch) != 'Mn').lower().strip(' |')
    return 'sobre o robo' if c.startswith('sobre o') else c
VALE = {'cumprimento', 'sentimento', 'nao entendi', 'dia a dia', 'datas', 'ordem geral', 'sobre o robo', 'reclamacao e elogio ao robo', 'jeito de responder', 'momentos delicados', 'fora do limite', 'trabalho', 'sem-etiqueta'}
USOU = set(); DIF = []; N = collections.Counter(); OUT = collections.defaultdict(list)
for tipo, ramo, arq in FON:
    base = os.path.basename(arq)
    for n, x in enumerate(jl(ramo, arq)):
        if not x or not x.get('jeitos') or not x.get('respostas'): N['ruim'] += 1; continue
        if tipo == 'velho':
            e = ETQ.get((base, n)) or {}; c = CONF.get(('velho', base, n)) or {}
            de = e.get('de') or x.get('oficio'); cat = c.get('categoria') or e.get('categoria') or 'sem-etiqueta'
            sit = e.get('situacao') or re.sub(r'\W+', '-', x.get('assunto', '').lower()).strip('-')
            if e.get('fato') and not c: pass
        else:
            c = CONF.get(('novo', ramo, base, n)) or {}
            de = x.get('oficio'); cat = c.get('categoria') or x.get('categoria') or 'sem-etiqueta'; sit = x.get('situacao') or re.sub(r'\W+', '-', x.get('assunto', '').lower()).strip('-')
        cat = _cat(cat)
        if cat not in VALE: c = dict(c, ao_dono=(c.get('ao_dono') or '') + ' categoria sugerida: ' + cat); cat = _cat(x.get('categoria') or (ETQ.get((base, n)) or {}).get('categoria') or 'sem-etiqueta')
        N['casou' if c else 'sem_mudanca'] += 1
        if c: USOU.add(id(c)); DIF.append((c.get('situacao'), sit, x.get('assunto'))) if (c.get('situacao') or '') not in (sit or '', x.get('situacao') or '', (ETQ.get((base, n)) or {}).get('situacao') or '') else None; N['sit_difere'] += (c.get('situacao') or '') not in (sit or '', x.get('situacao') or '', (ETQ.get((base, n)) or {}).get('situacao') or '')
        if c.get('sai_tudo'): N['saiu'] += 1; continue
        if c.get('ao_dono'): N['ao_dono'] += 1
        tira = set(c.get('tira') or []); tj = set(c.get('tira_jeitos') or [])
        resp = [r for k_, r in enumerate(x['respostas']) if k_ not in tira]
        jeit = [j for k_, j in enumerate(x['jeitos']) if k_ not in tj]
        N['tiradas'] += len(x['respostas']) - len(resp)
        if not resp: N['saiu'] += 1; continue
        o = {'oficio': de, 'categoria': cat, 'grupo': x.get('grupo') or e.get('grupo') if tipo == 'velho' else x.get('grupo'), 'lingua': x.get('lingua'),
             'para': x.get('para'), 'situacao': sit, 'assunto': x.get('assunto'), 'jeitos': jeit, 'respostas': resp,
             'estado': 'colhido', 'julgado': False, 'conferido': True,
             'de_onde': '%s:%s#%d' % (ramo, arq, n), 'robo_que_falou': x.get('oficio')}
        if c.get('ao_dono'): o['ao_dono'] = c['ao_dono']
        OUT[(de, cat)].append(o); N['sit'] += 1; N['respostas'] += len(resp); N['jeitos'] += len(jeit)
import shutil, glob
for d in glob.glob(os.path.join(SAI, '*', '')): shutil.rmtree(d)   # refaz as pastas (o script e os pedidos ficam)
for (de, cat), L in OUT.items():
    d = os.path.join(SAI, de or 'sem-oficio'); os.makedirs(d, exist_ok=True)
    L.sort(key=lambda o: (o['lingua'] or '', o['para'] or '', o['situacao'] or ''))
    with open(os.path.join(d, re.sub(r'\W+', '-', cat).strip('-') + '.jsonl'), 'w', encoding='utf-8') as f:
        for o in L: f.write(json.dumps(o, ensure_ascii=False) + '\n')
print(dict(N)); sobra = collections.Counter((k[0], os.path.basename(k[-2])) for k, v in CONF.items() if id(v) not in USOU); print('conferências sem situação:', sum(sobra.values()), sobra.most_common(8)); print(len(FON), 'fontes;', len(CONF), 'conferências;', len(ETQ), 'etiquetas')
print(sorted((k, len(v)) for k, v in OUT.items()))
USADAS = set()

# o passo 2 (a lista do estudo, 150 itens do Argus): os vereditos como foram colhidos
E = []
for i in I2[16:21]:
    for f in g('diff', '--name-only', 'origin/main...origin/pc/esboco/' + i).split():
        if re.search(r'/estudo/argus-\d\.jsonl$', f): E += [dict(x, estado='colhido', julgado=False, de_onde='pc/esboco/%s:%s' % (i, f)) for x in jl('pc/esboco/' + i, f) if x]
os.makedirs(os.path.join(SAI, 'estudo'), exist_ok=True)
with open(os.path.join(SAI, 'estudo', 'argus.jsonl'), 'w', encoding='utf-8') as f:
    for x in E: f.write(json.dumps(x, ensure_ascii=False) + '\n')
print('estudo:', len(E), collections.Counter(x.get('veredito') for x in E))
