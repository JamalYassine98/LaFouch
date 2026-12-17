# A COLHEITA → um lugar só (passo 4, preparação): todo o colhido, com a conferência aplicada, por ofício e categoria. Colhido, NÃO julgado.
# O GABARITO DAS GAVETAS CERTAS (dono 12/12 noite: "ele teria que pegar todas as corretas; o erro seria pegar uma incorreta"): _gabarito-N.jsonl = cada situação com as gavetas certas e as erradas lidas uma a uma (parte 1: 100 situações em português, conferir com o dono antes do resto)
# Uso: python3 work/stella/escola/intelecto/colheita/juntar.py (lê os ramos pc/esboco/* dos pedidos em _pedidos-*.txt; precisa de git fetch deles)
# O último passo (dono 12/12, a ordem da escola do intelecto): AS REPETIDAS VIRAM UMA — `juntar.py repetidas` refaz só ele, no que já está aqui.
# AS GÊMEAS (dono 17/12 19:48): `juntar.py mesmas` junta só as situações de _mesmas.jsonl (as que a leitura disse que são a mesma coisa); o resto não muda.
import subprocess, json, os, re, collections, sys
R = next(str(p) for p in __import__('pathlib').Path(__file__).resolve().parents if (p / 'CLAUDE.md').is_file()); SAI = os.path.join(R, 'work/stella/escola/intelecto/colheita')   # na escola desde 13/12 (antes: work/esbocos/stella-estudo/colheita/juntado)
MESMAS = os.path.join(SAI, '_mesmas.jsonl')   # as situações que a leitura disse que são a mesma coisa: uma linha por assunto {"mesmas": [os nomes], "porque": …}
PARECIDAS = 0.8   # a mesma situação com nomes diferentes: os jeitos dizem o mesmo (as formas e os sentidos do intelecto, nesta medida ou mais)


def _registros(L):
    """as situações de UM grupo (a mesma coisa) → um registro por língua: o nome mais usado; o que era de cada uma vira etiqueta; cada resposta
    guarda de quem era. O que o registro de base tem a mais (veredito, resolve, continua… — postos depois da junção de 12/12) fica."""
    sys.path.insert(0, os.path.join(R, 'work/stella/cerebro')); from intelecto import chave
    mais = lambda L, vazio=None: (collections.Counter(v for v in L if v not in (None, '', vazio)).most_common(1) or [(vazio, 0)])[0][0]
    nomes = collections.Counter(x['situacao'] for x in L); nome = min(nomes, key=lambda n: (-nomes[n], len(n), n))
    et = lambda x, k, v: (x.get('etiquetas') or {}).get(k) or [v]; lista = lambda v: v if isinstance(v, list) else [v] if v else []   # a situação que já foi juntada uma vez traz as etiquetas e as listas dela: rodar de novo soma, não refaz
    of = sorted({o for x in L for o in et(x, 'oficios', x['oficio'])}); pa = sorted({p for x in L for p in et(x, 'para', x.get('para') or 'todos')})
    cat = mais([x['categoria'] for x in L], 'sem-etiqueta')
    for lg in sorted({x['lingua'] for x in L}):
        M = [x for x in L if x['lingua'] == lg]; J, vj, RS, RD, vr = [], set(), [], [], set()
        for x in M:
            for j in x['jeitos']:
                if chave(j) and chave(j) not in vj: vj.add(chave(j)); J.append(j)
            for r in x['respostas']:
                k = ' '.join(re.findall(r'\w+', r.lower()))
                if k and k not in vr: vr.add(k); RS.append(r); RD.append((x.get('respostas_de') or {}) and x['respostas_de'][min(x['respostas'].index(r), len(x['respostas_de']) - 1)] or '%s · %s' % (x['oficio'], x.get('para') or 'todos'))
        base = next((x for x in M if x['situacao'] == nome), M[0])
        o = {'oficio': of[0] if len(of) == 1 else 'todos', 'categoria': cat, 'grupo': mais([x.get('grupo') for x in L]), 'lingua': lg,
             'para': pa[0] if len(pa) == 1 else 'todos', 'situacao': nome, 'assunto': base.get('assunto'), 'jeitos': J, 'respostas': RS,
             'respostas_de': RD, 'estado': 'colhido', 'julgado': False, 'conferido': True,
             'etiquetas': {'oficios': of, 'para': pa, 'nomes': sorted({n for x in L for n in et(x, 'nomes', x['situacao'])}), 'categorias': sorted({c for x in L for c in et(x, 'categorias', x['categoria'])})},
             'juntou': sum(x.get('juntou') or 1 for x in M), 'de_onde': [d for x in M for d in lista(x['de_onde'])], 'robo_que_falou': sorted({r for x in M for r in lista(x.get('robo_que_falou'))})}
        o.update({k: v for k, v in base.items() if k not in o}); yield o

def junta_mesmas(log=print):
    """AS SITUAÇÕES QUE A LEITURA DISSE QUE SÃO A MESMA COISA (dono 17/12 19:48 "Sim": as gêmeas — dividem frases iguais, mas os jeitos não
    chegam a PARECIDAS) viram UMA, pelo mesmo registro da junção (_registros). Só elas: as outras linhas da colheita ficam como estão, letra
    por letra. _mesmas.jsonl: uma linha por assunto {"mesmas": [os nomes das situações], "porque": …}. O que espera o dono não se mexe."""
    import glob
    A = {p: [(l, json.loads(l)) for l in open(p, encoding='utf-8').read().split('\n') if l.strip()] for p in sorted(glob.glob(os.path.join(SAI, '*', '*.jsonl'))) if os.path.basename(os.path.dirname(p)) != 'estudo'}
    antes = sum(len(v) for v in A.values()); feitas = 0
    for l in open(MESMAS, encoding='utf-8'):
        if not l.strip(): continue
        nomes = set(json.loads(l)['mesmas']); G = [x for v in A.values() for _t, x in v if x['situacao'] in nomes and not x.get('ao_dono')]
        if len({x['situacao'] for x in G}) < 2: continue   # já é uma só (ou não existe): nada a fazer
        for p in A: A[p] = [(t, x) for t, x in A[p] if not (x['situacao'] in nomes and not x.get('ao_dono'))]
        for o in _registros(G):
            p = os.path.join(SAI, o['oficio'] or 'sem-oficio', re.sub(r'\W+', '-', o['categoria']).strip('-') + '.jsonl'); A.setdefault(p, []).append((json.dumps(o, ensure_ascii=False), o))
            A[p].sort(key=lambda tx: (tx[1]['lingua'] or '', tx[1]['para'] or '', tx[1]['situacao'] or ''))
            log('  %s (%s): %d situações → 1 · %d jeitos · %d respostas · de %s' % (o['situacao'], o['lingua'], sum(x['lingua'] == o['lingua'] for x in G), len(o['jeitos']), len(o['respostas']), ' + '.join(sorted({x['oficio'] + '/' + x['situacao'] for x in G if x['lingua'] == o['lingua']}))))
        feitas += 1
    for p, v in A.items():
        os.makedirs(os.path.dirname(p), exist_ok=True); open(p, 'w', encoding='utf-8').write(''.join(t + '\n' for t, _x in v))
    log('as mesmas: %d assuntos juntados · %d situações → %d' % (feitas, antes, sum(len(v) for v in A.values())))


def junta_repetidas(log=print):
    """A MESMA SITUAÇÃO em vários ofícios, línguas e para quem, com nomes diferentes, vira UMA (dono 12/12): limpa o material, não o intelecto.
    Junta (1) o mesmo nome de situação (a chave da separação, igual entre robôs e línguas) e (2) nomes diferentes cujos jeitos dizem o mesmo
    na mesma língua — medido pelo que o intelecto entende (formas e sentidos), grupo contra grupo, nunca em corrente. ATENÇÃO (17/12): é a
    junção da ENTRADA — refaz TODOS os registros; rodada de novo no que já está aqui, tira jeitos quase iguais e junta mais dois grupos
    (medido). Para juntar situações escolhidas à mão, sem tocar no resto: junta_mesmas (`juntar.py mesmas`). Fica um registro por
    língua, com o nome mais usado; o que era de cada um vira ETIQUETA (ofícios, para quem, nomes, categorias, de onde), e cada resposta
    guarda de quem era (respostas_de: "ofício · para quem") para a junção escolher depois. O que espera o dono (ao_dono) não se mexe."""
    import glob, math
    sys.path.insert(0, os.path.join(R, 'work/stella/cerebro')); from intelecto import unidades, chave
    X, fica = [], []
    for p in sorted(glob.glob(os.path.join(SAI, '*', '*.jsonl'))):
        if os.path.basename(os.path.dirname(p)) == 'estudo': continue
        for l in open(p, encoding='utf-8'):
            x = json.loads(l); (fica if x.get('ao_dono') else X).append(x)
    antes = len(X)
    V = [collections.Counter(u for j in x['jeitos'] for u in set(unidades(j.replace('{robo}', ''), x.get('lingua')))) for x in X]
    df = collections.Counter(u for c in V for u in c); N = len(X) or 1
    for i, c in enumerate(V):   # o peso: o típico da situação e raro nas outras; o que está em quase todas não separa nada
        w = {u: (1 + math.log(t)) * math.log(N / df[u]) for u, t in c.items() if df[u] < 1500}; n = math.sqrt(sum(v * v for v in w.values())) or 1
        V[i] = {u: v / n for u, v in w.items()}
    pai = list(range(N)); cen = [{X[i]['lingua']: dict(V[i])} for i in range(N)]
    def raiz(i):
        while pai[i] != i: pai[i] = pai[pai[i]]; i = pai[i]
        return i
    def une(a, b):
        a, b = raiz(a), raiz(b)
        if a == b: return
        pai[b] = a
        for lg, c in cen[b].items():
            d = cen[a].setdefault(lg, {})
            for u, v in c.items(): d[u] = d.get(u, 0) + v
    def cos(a, b):
        s = sum(v * b.get(u, 0) for u, v in a.items()); na = math.sqrt(sum(v * v for v in a.values())); nb = math.sqrt(sum(v * v for v in b.values()))
        return s / (na * nb) if na and nb else 0
    pornome = {}
    for i, x in enumerate(X): une(pornome.setdefault(x['situacao'], i), i)
    idx = collections.defaultdict(list)
    for i, w in enumerate(V):
        for u in w: idx[(X[i]['lingua'], u)].append(i)
    pares = []
    for i, w in enumerate(V):
        acc = collections.Counter()
        for u, v in w.items():
            for k in idx[(X[i]['lingua'], u)]:
                if k > i: acc[k] += v * V[k][u]
        pares += [(s, i, k) for k, s in acc.items() if s >= PARECIDAS]
    for s, i, k in sorted(pares, reverse=True):
        a, b = raiz(i), raiz(k); lg = X[i]['lingua']
        if a != b and cos(cen[a][lg], cen[b][lg]) >= PARECIDAS: une(a, b)
    G = collections.defaultdict(list)
    for i in range(N): G[raiz(i)].append(X[i])
    OUT = collections.defaultdict(list)
    for L in G.values():
        for o in _registros(L): OUT[(o['oficio'], o['categoria'])].append(o)
    for x in fica: OUT[(x['oficio'], x['categoria'])].append(x)
    for p in glob.glob(os.path.join(SAI, '*', '*.jsonl')):
        if os.path.basename(os.path.dirname(p)) != 'estudo': os.remove(p)
    for (de, cat), L in OUT.items():
        d = os.path.join(SAI, de or 'sem-oficio'); os.makedirs(d, exist_ok=True)
        L.sort(key=lambda o: (o['lingua'] or '', o['para'] or '', o['situacao'] or ''))
        with open(os.path.join(d, re.sub(r'\W+', '-', cat).strip('-') + '.jsonl'), 'w', encoding='utf-8') as f:
            for o in L: f.write(json.dumps(o, ensure_ascii=False) + '\n')
    depois = sum(len(L) for L in OUT.values()) - len(fica)
    tam = collections.Counter(min(len(L), 10) for L in G.values())
    log('as repetidas: %d situações → %d (%d grupos; %d esperam o dono, sem mexer) · tamanho dos grupos %s' % (antes, depois, len(G), len(fica), sorted(tam.items())))
    return G


if __name__ == '__main__' and sys.argv[1:] == ['repetidas']: junta_repetidas(); sys.exit()
if __name__ == '__main__' and sys.argv[1:] == ['mesmas']: junta_mesmas(); sys.exit()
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
C = 'work/esbocos/stella-estudo/colheita/'   # o caminho DENTRO dos ramos antigos pc/esboco/* (histórico: não muda)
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

# o último passo: as repetidas viram uma (o mesmo de `juntar.py repetidas`)
junta_repetidas()
