import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella'))   # a casa da Stella
# A PROVA DO NOVO ANTES DE ENTRAR (dono 26/12 00:37: "o que fazer" na 1ª leitura, em todos os robôs): roda os programas da escola e a conferência da conversa com o código e as aulas de
# novo/ no lugar dos de hoje, só dentro deste processo — a conversa de verdade e a memória não mudam. Sai daqui quando o novo entrar.
#   prova.py [hoje] le robo=elia "frase" "==" "rm-3-21| frase"…     a conversa (medir.le: só lê) · com "hoje" na frente: o código e as aulas de hoje, para comparar
#   prova.py [hoje] aula <materia> [paralela|super N semente S]     a prova de uma aula (treina.aula); com a semente, as mesmas perguntas para o de hoje e o novo, e, na leitura, com a ficha de quem
#                                                                   responde na mesa e as catorze fichas que a conversa põe (o formulário da escola só ia até seis)
#                                                                   duas = a prova e a paralela · com=12b: a aula da montagem é variantes/12b.json
#   prova.py ferramentas [so uma,outra]                              a prova das ferramentas (entrada.prova_ferramentas), sem tocar na que está em vigor
import os, json, glob, importlib.abc, importlib.util
AQUI = os.path.dirname(os.path.abspath(__file__)); NOVO = os.path.join(AQUI, 'novo'); RAIZ = os.path.normpath(os.path.join(AQUI, '..', '..', '..'))
args = sys.argv[1:]
if args[:1] == ['varias']:   # várias provas num pedido só, uma depois da outra: prova.py varias "hoje com=11a aula montar-frase duas" "com=12b aula montar-frase duas"
    import shlex, subprocess, time, casa; sys.path.insert(0, casa.escola()); import aula_ao_vivo; _d = time.sleep; aula_ao_vivo.time = type('T', (), dict(vars(time), sleep=staticmethod(lambda s: _d(min(s, .05)))))
    with aula_ao_vivo.a_vez(log=lambda t: print(t, flush=True)):   # a vez é uma só para todas: sem soltá-la entre uma e outra
        for x in args[1:]: print('\n#### prova.py', x, flush=True); subprocess.run([sys.executable, os.path.abspath(__file__), *shlex.split(x)], env=dict(os.environ, STELLA_COM_A_VEZ='1'))
    sys.exit()
HOJE = args[:1] == ['hoje']; args = args[1:] if HOJE else args
COM = [x[4:] for x in args if x.startswith('com=')]; FIM = 'fim' in args; TUDO = 'tudo' in args; args = [x for x in args if not x.startswith('com=') and x not in ('fim', 'tudo')]   # com=06b: a aula da leitura é variantes/06b.json · fim: a lista das ferramentas vai no fim da mesa, e não na frente da conversa
TROCA = {}   # o nome do módulo → (o arquivo novo, o lugar dele de verdade)
for p in glob.glob(os.path.join(NOVO, '**', '*.py'), recursive=True) if not HOJE else ():
    onde = os.path.relpath(p, NOVO).replace('\\', '/'); n = os.path.basename(p)[:-3]
    n = ('intelecto' if n == '__init__' else 'intelecto.' + n) if '/cerebro/intelecto/' in onde else 'fonte.' + n if '/cerebro/fonte/' in onde else n
    TROCA[n] = p, os.path.join(RAIZ, *onde.split('/'))


class Carrega(importlib.abc.SourceLoader):
    def __init__(s, nome): s.nome = nome
    def get_filename(s, nome=None): return TROCA[s.nome][1]
    def get_data(s, p): return open(TROCA[s.nome][0], 'rb').read()


class Acha(importlib.abc.MetaPathFinder):
    def find_spec(s, nome, path=None, target=None):
        if nome not in TROCA: return None
        return importlib.util.spec_from_file_location(nome, TROCA[nome][1], loader=Carrega(nome), submodule_search_locations=[os.path.dirname(TROCA[nome][1])] if nome == 'intelecto' else None)


sys.meta_path.insert(0, Acha()); _glob, _open = glob.glob, open
def _o_novo(p, *a, **k):   # os dados novos (o vocabulário das línguas, o que o povo diz) valem no lugar dos de hoje
    try: q = os.path.join(NOVO, os.path.relpath(os.path.abspath(p), RAIZ)) if isinstance(p, str) else ''
    except ValueError: q = ''   # noutro disco
    return _open(q if q and not q.endswith('.py') and os.path.isfile(q) else p, *a, **k)
def _aulas_novas(p, **k):   # a aula nova de uma matéria vale no lugar da mais nova de hoje
    L = _glob(p, **k); q = str(p).replace('\\', '/')
    if 'intelecto/base/' in q and q.endswith('/*.json') and '*' not in q.split('intelecto/base/')[1].split('/')[0]:
        m = q.split('/')[-2]; V = [c for c in COM if {'06': 'situacao', '11': 'montar-frase', '12': 'montar-frase'}.get(c[:2]) == m]
        if V: return [os.path.join(AQUI, 'variantes', V[0] + '.json')]
        N = [] if HOJE else _glob(os.path.join(NOVO, 'work', 'stella', 'escola', 'intelecto', 'base', m, '*.json'))
        return N or (sorted(L)[-1:] if args[:1] == ['aula'] else L)   # a prova de uma aula lê o livro como a conversa: o da aula em vigor (os de antes estão dentro dele)
    return L
glob.glob = _aulas_novas
if not HOJE: import builtins; builtins.open = _o_novo
import casa; sys.path[:0] = [casa.escola(), casa.memoria(), casa.cerebro()]
from fonte import ferramentas; ferramentas.PROVADAS = 'ferramentas-provadas-do-novo.json'
print('o código e as aulas de %s' % ('HOJE' if HOJE else 'novo/: ' + ', '.join(sorted(TROCA))), flush=True)
import time; from intelecto import maior; _pede = maior._pede
def _da_vez(*a, **k):
    """a conversa do dono vem primeiro: enquanto um robô responde a ele, a prova espera — três leituras juntas não cabem no Intelecto"""
    c = casa.pc_central(); n = 0
    while (os.path.isdir(os.path.join(c, 'em-curso')) and os.listdir(os.path.join(c, 'em-curso'))) or any(time.time() - os.path.getmtime(p) < 6 for p in _glob(os.path.join(c, 'memoria', '*.jsonl'))):
        if not n: print('… ele está conversando: espero', flush=True)
        n = 1; time.sleep(1)
    return _pede(*a, **k)
maior._pede = _da_vez
if TUDO:   # tudo: cada leitura dele, inteira, como ele a escreveu
    _entende = maior._entende
    def _mostra(*a, **k): f, seg = _entende(*a, **k); print('     ele anotou: ' + json.dumps({c: v for c, v in f.items() if c != '_forca'}, ensure_ascii=False), flush=True); return f, seg
    maior._entende = _mostra
import aula_ao_vivo; _dorme = time.sleep; aula_ao_vivo.time = type('T', (), dict(vars(time), sleep=staticmethod(lambda s: _dorme(min(s, .05)))))   # a vez da prova: quem a solta a pega de novo em menos de 2 s (a escola emenda uma prova na outra), e esta nunca entrava
if os.environ.get('STELLA_COM_A_VEZ'):   # quem chamou (varias) já tem a vez
    import contextlib
    @contextlib.contextmanager
    def _ja_tenho(*a, **k): yield True
    aula_ao_vivo.a_vez = _ja_tenho
if FIM:
    import re; _usa = maior.usa
    def _lista_no_fim(*a, **k):
        anota = _usa(*a, **k)
        def f(sistema, frase, *b, **c):
            m = re.search(r'\n*### Quais ferramentas pode usar.*?(?=\n\n(?:CONVERSA|NA MESA|NO TELEFONE)|\Z)', frase, re.S)
            return anota(sistema, frase[:m.start()] + frase[m.end():] + '\n\n' + m.group().strip().replace('### Quais ferramentas pode usar', 'QUAIS FERRAMENTAS QUEM RESPONDE PODE USAR') if m else frase, *b, **c)
        return f
    maior.usa = _lista_no_fim
if args[:1] in (['le'], ['caminho'], ['junto']) and os.name == 'nt':   # a receita que só lê roda no Ubuntu do PC; aqui, no Windows, é o mesmo programa debaixo da mesma trava, só sem o limite de processador
    import types, tempfile, subprocess; d_ = tempfile.mkdtemp(); _open(os.path.join(d_, 'resource.py'), 'w').write('RLIMIT_CPU = 0\ndef setrlimit(*a): pass\n')
    os.environ['PYTHONPATH'] = d_; sys.path.append(d_); sys.modules['aparelho'] = types.SimpleNamespace(pede=lambda *a, **k: 'sem o meu corpo', guarda_foto=lambda *a: None)
    from fonte import programa; _run = subprocess.run; programa.subprocess = types.SimpleNamespace(DEVNULL=subprocess.DEVNULL, run=lambda *a, preexec_fn=None, **k: _run(*a, **k))
if args[:1] == ['le']:   # "robo=argus" no meio da lista muda de robô (e começa outra conversa)
    import medir, aula_ao_vivo; robo, L = 'argus', []
    O = [x[5:].split(':', 1) for x in args if x.startswith('obra=')]; args = [x for x in args if not x.startswith('obra=')]   # obra=argus:conserta as câmeras: com um trabalho em curso (o que ele anota a mais: trabalho.leitura)
    if O:
        sys.path.insert(0, casa.central()); import trabalho
        for n, (q, o) in enumerate(O): p = {'id': '%s-1226-00000%d-000' % (q, n + 1), 'papel': q.upper(), 'robo': q, 'fala': o, 'trabalho': True, 'quem': 'chat'}; trabalho._RODANDO[p['id']] = {'p': p, 'P': [p], 'feitos': set(), 't': time.time()}
        P_ = [x[9:] for x in args if x.startswith('pergunta=')]; args = [x for x in args if not x.startswith('pergunta=')]   # pergunta=… : outra maneira de perguntar (os trabalhos no %s; "campo|depois de qual linha|texto")
        if P_: c_, d_, x_ = P_[0].split('|', 2); (n_, E_, t_), = trabalho.leitura(); L_ = t_.split('AGORA: ', 1)[1].split('. A fala manda', 1)[0]; trabalho.leitura = lambda: ((c_, E_, x_.replace('%s', L_), d_),)
    for x in args[1:] + ['robo=']:
        if not x.startswith('robo='): L.append(x); continue
        if L:
            with aula_ao_vivo.a_vez(log=lambda t: None): print('\n######## %s' % robo.upper(), flush=True); medir.le(L, robo=robo)
        robo, L = x[5:], []
elif args[:1] == ['aula-lida']:   # as respostas à pergunta da aula (respostas-da-aula.txt: a aula | a fala inventada | o que ela é): como ele lê cada uma, sem o resto da conversa
    import aprende, conversa, aula_ao_vivo, collections; from fonte import biblia
    conversa._arq, conversa._todas = (lambda r: ''), (lambda r: []); L = [l.rstrip('\n').split('|') for l in _open(os.path.join(AQUI, 'respostas-da-aula.txt'), encoding='utf-8') if l.strip()]
    S = dict(zip('c p e a n r'.split(), ('certa', 'só um pedaço', 'errada', 'pediu ajuda', 'não respondeu', 'respondeu'))); K = collections.Counter()
    with aula_ao_vivo.a_vez(log=lambda t: None):
        for id_, frase, certo in L:
            a = biblia.aula(id_); t = time.time(); aprende._DA_MESA.clear(); aprende.pela_mesa(frase, 'elia', casa.mesa('dono'), quem='dono', aula=a); foi = (maior.anotou(frase) or {}).get('a_resposta_da_aula'); ok = foi in [S[c] for c in certo]; K[certo[0], ok] += 1; K[ok] += 1
            print('%s %s "%s" → %s · %s · %s · faz %s · %.1f s' % ('ok ' if ok else 'NAO', id_, frase, certo, foi, maior.entendeu(frase)[:90], maior.decidiu(frase), time.time() - t), flush=True)
    print('certas %d de %d · ' % (K[True], len(L)) + ' · '.join('%s %d/%d' % (S[c], K[c, True], K[c, True] + K[c, False]) for c in S), flush=True)
elif args[:1] == ['mesas']:   # a mesa de hoje e a mesa sem as fichas que só repetem uma ferramenta que já está na lista de quem responde: o que ele diz para fazer em cada uma
    import aprende, conversa, aula_ao_vivo, collections; from fonte import biblia
    conversa._arq, conversa._todas = (lambda r: ''), (lambda r: []); L = [l.rstrip('\n').split('|') for l in _open(os.path.join(AQUI, 'frases-da-elia.txt'), encoding='utf-8') if l.strip()]; _mesa = aprende.mesa; K = collections.Counter()
    MESAS = {'hoje': _mesa, 'sem': lambda *a, **k: [f for f in _mesa(*a, **k) if f.get('situacao') not in biblia.FAZ]}
    with aula_ao_vivo.a_vez(log=lambda t: None):
        for fr, certo in L:
            C = ['biblia-' + c for c in certo.split(',')] + certo.split(','); R = {}
            for nome, m in MESAS.items():
                aprende.mesa = m; aprende._DA_MESA.clear(); maior._entende.cache_clear(); t = time.time(); aprende.pela_mesa(fr, 'elia', casa.mesa('dono'), quem='dono'); x = aprende.lida(fr, 'elia', quem='dono'); por, fz = aprende.resolve_de(x, fr)
                fi = (x or {}).get('situacao'); que = fz if por == 'ferramenta' else 'sobe' if por in ('sobe', 'fio', 'sessao') or not x else fi; ok = que in C or 'todos' in C and bool(x) and por != 'ferramenta' or 'sobe' in C and que == 'sobe'
                R[nome] = ok, que, fi, (maior._ULT.get('decidiu') or ''), time.time() - t; K[nome, ok] += 1; K[nome, 'sobe'] += que == 'sobe'
            print('%s %s → %s\n%s' % ('=' if R['hoje'][1] == R['sem'][1] else '≠', fr, certo, '\n'.join('     %-4s %s %s · ficha %s · disse %s · %.1f s' % (n, 'ok ' if r[0] else 'NAO', r[1], r[2], r[3], r[4]) for n, r in R.items())), flush=True)
    for n in MESAS: print('%-5s certas %d de %d · sobe %d' % (n, K[n, True], len(L), K[n, 'sobe']), flush=True)
elif args[:1] == ['julga']:   # a ficha dela que já traz a resposta escrita sai sem ninguém a comparar com o que ele perguntou: e se o Intelecto a julgasse, como julga a fala dos outros robôs (maior.monta: serve?)
    import aprende, conversa, aula_ao_vivo, bibliotecaria as b; from fonte import biblia
    conversa._arq, conversa._todas = (lambda r: ''), (lambda r: []); L = [l.strip() for l in _open(os.path.join(AQUI, args[1]), encoding='utf-8') if l.strip()]
    with aula_ao_vivo.a_vez(log=lambda t: None):
        R = aprende._mapa_licoes('elia')['resp']; quem = b.quem_responde('elia', None); m_ = b.ligado()['m']
        for fr in L:
            aprende._DA_MESA.clear(); t = time.time(); aprende.pela_mesa(fr, 'elia', casa.mesa('dono'), quem='dono'); x = aprende.lida(fr, 'elia', quem='dono'); por, fz = aprende.resolve_de(x, fr); t1 = time.time() - t; sit = (x or {}).get('situacao')
            P = b.para_montar(fr, x, [l['resposta'] for l, _ in R.get(aprende._chave(x['assunto']), ())], 'elia', None, 'dono') if x and por == 'conversa' else None
            if not P or not P[3]: print('·     %s → %s · ficha %s · disse %s · %s · %.1f s' % (fr, fz or por, sit, maior._ULT.get('decidiu'), maior.entendeu(fr)[:100], t1), flush=True); continue
            E = m_.encode([b.cl(y) for y in [fr] + list(x['nomes'])], normalize_embeddings=True, show_progress_bar=False); perto = float(max(E[1:] @ E[0])) if len(E) > 1 else 0
            t = time.time(); j = maior.monta(fr, P[0], [P[3]], quem_responde=quem, fio=(), quem='dono'); print('%-5s %s → %s (perto %.2f) · disse %s · %s · %.1f + %.1f s | %s | %s' % ('SERVE' if j else 'NÃO' if j is False else '?', fr, sit, perto, maior._ULT.get('decidiu'), maior.entendeu(fr)[:100], t1, time.time() - t, maior._MONTOU.diz[:140], P[3][:140]), flush=True)
elif args[:1] == ['perto']:   # perto DESDE: das falas de verdade dele que saíram com uma frase pronta da memória, quão perto cada uma está dos jeitos da ficha (a frase pronta foi escrita para eles) — o resultado fica no PC
    import re, aprende, bibliotecaria as b, numpy as np; D = args[1]; ATE = next((x[4:] for x in args if x.startswith('ate=')), '9'); M = aprende._mapa_fichas(); L = b.ligado(); m_ = L['m']; F = {}
    for f in M['A']: F.setdefault(f.get('situacao') or f['assunto'], []).append(f)
    le = lambda p: [json.loads(l) for l in _open(p, encoding='utf-8', errors='replace').read().split('\n') if l.startswith('{') and l.endswith('}')]
    V = {}
    for r in ('argus', 'stella'):
        for x in le(os.path.join(casa.pc_central(), 'memoria', r + '.jsonl')):
            if x.get('em', '') < D: continue
            if x.get('de') == 'dono': V.setdefault(x['em'], {})['frase'] = x['texto']
            elif x.get('caso'): V.setdefault(x['em'], {}).setdefault('casos', []).append((r, x['texto'], x['caso'].get('veredito'), x['caso'].get('degrau')))
    reais = {v['frase']: v for v in V.values() if v.get('frase')}; vistas, S = set(), []
    for d in le(casa.pc_cerebro('maior', 'leituras.jsonl')):
        if d.get('passo') != 'montar' or not D <= d.get('em', '') < ATE or d['frase'] not in reais or d['frase'] in vistas: continue
        vistas.add(d['frase']); g, mesa = d['pensou'], d.get('mesa') or {}; J = [j for f in F.get(mesa.get('situacao'), []) for j in f['nomes']]
        if g.get('serve') != 'sim' or not J: continue
        E = m_.encode([b.cl(d['frase']), b.cl(g.get('interpretacao') or '')] + [b.cl(j) for j in J], normalize_embeddings=True, show_progress_bar=False); q, i, X = E[0], E[1], E[2:]; c = X.mean(0); c /= np.linalg.norm(c) + 1e-9
        copia = max([len(set(g['fala'].lower().split()) & set(str(p).lower().split())) / (len(set(g['fala'].lower().split())) or 1) for p in mesa.get('pecas') or ['']])
        S.append((float((X @ q).max()), float(c @ q), float((X @ i).max()), copia, bool(mesa.get('saber')), mesa.get('situacao'), d['frase'], g['fala'], [(r, v) for r, t, v, gr in reais[d['frase']].get('casos', [])]))
    for x in sorted(S, key=lambda x: x[0]): print('%.2f centro %.2f entendeu %.2f copia %.2f%s | %s | %s → %s | %s' % (*x[:4], ' SABER' if x[4] else '', x[5], x[6].replace('\n', ' ')[:260], x[7].replace('\n', ' ')[:200], x[8]), flush=True)
    print('falas de verdade com a frase da memória: %d' % len(S))
    ROT = next((x[8:] for x in args if x.startswith('rotulos=')), '')   # rotulos=WRW…: na ordem de cima, se a resposta servia (R) ou não (W); aqui, a conta de cada medida
    if ROT:
        NOMES = re.compile(r'\b(?:%s)\b[,!.]?\s*' % '|'.join(casa.mesa('dono') + casa.ROBOS), re.I); S.sort(key=lambda x: x[0]); X_ = []
        for x, r in zip(S, ROT):
            J = [j for f in F.get(x[5], []) for j in f['nomes']]; sem = NOMES.sub('', x[6]).strip() or x[6]
            E = m_.encode([b.cl(sem)] + [b.cl(NOMES.sub('', j).strip() or j) for j in J], normalize_embeddings=True, show_progress_bar=False); X_.append((x[0], float((E[1:] @ E[0]).max()), x[1], x[3], x[4], r))
        for nome, k in (('com o nome', 0), ('sem o nome', 1), ('centro', 2)):
            for so in ('copia', 'todas'):
                print(nome, so, ' · '.join('%.2f: tira %d que não serviam e %d que serviam' % (c, sum(1 for y in X_ if y[k] < c and not y[4] and (so == 'todas' or y[3] >= .5) and y[5] == 'W'), sum(1 for y in X_ if y[k] < c and not y[4] and (so == 'todas' or y[3] >= .5) and y[5] == 'R')) for c in (.6, .65, .7, .72, .75, .78, .8)))
        print('sem o saber: %d não serviam, %d serviam · copiadas: %d não serviam, %d serviam' % tuple(sum(1 for y in X_ if not y[4] and y[5] == r and (y[3] >= .5 or not c)) for c in (0, 1) for r in 'WR'))
        for y, x in zip(X_, S): print('%s %.2f → sem o nome %.2f%s | %s' % (y[5], y[0], y[1], ' SABER' if y[4] else ' copia' if y[3] >= .5 else '', x[6][:70].replace('\n', ' ')))
elif args[:1] == ['copia']:   # copia DESDE N: falas de verdade que saíram com um cartão, montadas de novo tirando ou mudando UMA peça de cada vez: qual delas faz o Intelecto copiar? Só lê; o resultado fica no PC
    import re, datetime, aprende, conversa, bibliotecaria as b; D, N = args[1], int(args[2]); le = lambda p: [json.loads(l) for l in _open(p, encoding='utf-8', errors='replace').read().split('\n') if l.startswith('{') and l.endswith('}')]
    DE = {}
    for r in ('argus', 'stella'):
        for x in le(os.path.join(casa.pc_central(), 'memoria', r + '.jsonl')):
            if x.get('de') == 'dono': DE.setdefault(x['texto'], r)
    vis, S = set(), []
    for d in le(casa.pc_cerebro('maior', 'leituras.jsonl')):
        m = d.get('mesa') or {}
        if d.get('passo') == 'montar' and d.get('em', '') >= D and d['frase'] in DE and d['frase'] not in vis and d['pensou'].get('serve') == 'sim' and not m.get('saber') and len(d['frase'].split()) > 3 and d.get('fio'): vis.add(d['frase']); S.append(d)
    S = S[::max(1, len(S) // N)][:N]; livro, forma = maior.aula('montar-frase'); CASOS = conversa.casos
    sem = dict(forma, properties={k: v for k, v in forma['properties'].items() if k != 'a_mesa_diz'}, required=[k for k in forma['required'] if k != 'a_mesa_diz']); livro_sem = re.sub(r'(?m)^3\. "a_mesa_diz".*$', '', livro).replace('"a_mesa_diz" (o pedaço da mesa que responde), ', '')
    copia = lambda f, P: max([len(set(f.lower().split()) & set(p.lower().split())) / (len(set(f.lower().split())) or 1) for p in P] or [0]) >= .5; K = {}
    with aula_ao_vivo.a_vez(log=lambda t: None):
        for d in S:
            r, P, sit = DE[d['frase']], d['mesa']['pecas'], d['mesa']['situacao']; ate = (datetime.datetime.fromisoformat(d['em']) + datetime.timedelta(hours=3)).isoformat(); conversa.casos = lambda q: [c for c in CASOS(q) if c['em'] < ate[:16]]
            topo = maior.na_mesa(b.quem_responde(r)) + maior.a_conversa(d['frase'], d['fio'], 'dono') + '\n\nO QUE VOCÊ ENTENDEU DA ÚLTIMA FALA (na leitura): ' + str(d['pensou'].get('interpretacao')); lin = lambda P: '\n\nMEMÓRIA:\n[1] situação: %s\n    respostas: %s' % (sit, ' | '.join(P)); pt = '\n\nLÍNGUA DA PESSOA: português — a fala inteira sai em português.'
            L = ['em %s ele disse "%s", e você respondeu "%s"' % (x[1], x[2], x[3]) for x in b.lembrancas(r, d['frase'], 2) if x[0] > .5]
            V = {'hoje': (livro, topo + lin(P) + pt, forma), 'sem a linha que copia da mesa': (livro_sem, topo + lin(P) + pt, sem), 'sem cartão': (livro, topo + '\n\nMEMÓRIA: (nada)' + pt, forma),
                 'cartão antes da conversa, só como jeito': (livro, 'O SEU JEITO DE FALAR (frases suas de outras conversas, só para o tom: nenhuma responde a esta): %s\n\n' % ' | '.join(P) + topo + '\n\nMEMÓRIA: (nada)' + pt, forma),
                 'lembranças, e o cartão só como jeito': (livro, 'O SEU JEITO DE FALAR (frases suas de outras conversas, só para o tom: nenhuma responde a esta): %s\n\n' % ' | '.join(P) + topo + '\n\nMEMÓRIA:' + (''.join('\n[%d] o que você lembra: %s' % (i + 1, x) for i, x in enumerate(L)) or ' (nada)') + pt, forma)}
            print('\n%s · %s | %s | fio %d | entendeu: %s' % (d['em'][5:16], r, d['frase'].replace('\n', ' ')[:300], len(d['fio']), d['pensou'].get('interpretacao')), flush=True)
            for nome, (l_, c_, f_) in V.items():
                g, seg, *_ = maior.usa(prazo=60)(l_, c_, f_, 700); f = str(g.get('fala') or ''); q = 'SUBIU' if g.get('serve') == 'não' or not f else 'COPIOU' if copia(f, P) else 'escreveu'; K.setdefault(nome, []).append(q)
                print('   %-40s %-8s %.1f s | mesa diz: %s | %s | promete %s' % (nome, q, seg, str(g.get('a_mesa_diz'))[:110], f.replace('\n', ' ')[:330], g.get('promete')), flush=True)
    for n, L in K.items(): print('%-42s copiou %d · escreveu %d · subiu %d' % (n, L.count('COPIOU'), L.count('escreveu'), L.count('SUBIU')))
    print('letras: o livro %d · a mesa da última fala %d' % (len(livro), len(topo)))
elif args[:1] == ['caminho']:   # caminho DESDE N: falas de verdade dele ao Argus e à Stella, cada uma com a conversa que havia na hora, pelo caminho INTEIRO (entende, diz o que fazer, fala): "hoje" e novo/, uma depois da outra, na mesma ordem. Só lê: a ferramenta que FAZ não roda, só se diz qual é
    import datetime, aprende, conversa, intelecto, bibliotecaria as b; D, N = args[1], int(args[2]); ATE = next((x[4:] for x in args if x.startswith('ate=')), '9'); le = lambda p: [json.loads(l) for l in _open(p, encoding='utf-8', errors='replace').read().split('\n') if l.startswith('{') and l.endswith('}')]
    TODAS, CASOS, DE = conversa._todas, conversa.casos, {}; T_ = {}
    for r in ('argus', 'stella'): [DE.setdefault(c['pedido'][:300], r) for c in CASOS(r) if c.get('em', '') >= D and c.get('pedido')]
    vis, S = set(), []
    for d in le(casa.pc_cerebro('maior', 'leituras.jsonl')):
        fr = d.get('frase') or ''
        if d.get('passo') == 'ler' and D <= d.get('em', '') < ATE and fr[:300] in DE and fr not in vis and len(fr.split()) > 2 and any(q == 'dono' for q, _ in d.get('fio') or ()): vis.add(fr); S.append(d)
    S = S[::max(1, len(S) // N)][-N:]; K = {}; os.environ['STELLA_CEREBRO_LEITURAS'] = os.path.join(AQUI, 'nao-existe', 'x')   # a prova não entra no que ele pensou de verdade
    G = {}; monta_ = maior._monta
    def _ve(*a, **k): x = monta_(*a, **k); G.update(x[0], lembrou=list(a[9]) if len(a) > 9 else []); return x
    maior._monta = _ve
    with aula_ao_vivo.a_vez(log=lambda t: None):
        for n, d in enumerate(S):
            G.clear(); fr, r, fio = d['frase'], DE[d['frase'][:300]], tuple(tuple(x) for x in d['fio']); ate = (datetime.datetime.fromisoformat(d['em']) + datetime.timedelta(hours=3)).isoformat()[:16]
            b.fio = lambda *a, **k: fio; conversa._todas = lambda q: [x for x in T_.setdefault(q, TODAS(q)) if str(x.get('em')) < ate]; t = time.time()
            try:
                Q, _ = aprende.pela_mesa(fr, r, casa.mesa('dono'), quem='dono'); q = Q[0] if Q[0] not in casa.SO_DO_DONO else r; x = aprende.lida(fr, q, quem='dono'); por, nome = aprende.resolve_de(x, fr); d_ = intelecto.decidiu(fr); e_ = intelecto.entendeu(fr); fala = (aprende.pronta(q, fr, conta=False, quem='dono') or {}).get('resposta') or ''
            except Exception as e: print('[%d] ERRO %s: %s' % (n + 1, type(e).__name__, e), flush=True); continue
            fez = 'FAZ' if por == 'ferramenta' and not ferramentas.so_consulta(nome, q) else 'FALA' if fala else 'SOBE'; K[fez] = K.get(fez, 0) + 1
            print('\n[%d] %s %s | %s\n   entendeu: %s | disse %s | ficha %s\n   %s %s · %.1f s | %s%s' % (n + 1, d['em'][5:16], q, fr.replace('\n', ' ')[:420], e_, d_, x and (x.get('situacao') or x['assunto']), fez, nome or por or '', time.time() - t, fala.replace('\n', ' ')[:900], '' if fala else getattr(maior._MONTOU, 'diz', '')[:200]), flush=True)
            print('VER ' + json.dumps({'n': n + 1, 'em': d['em'], 'robo': q, 'ele': fr, 'antes': list(fio[-1]) if fio else [], 'entendeu': e_, 'disse': d_, 'fez': fez, 'com': nome or por or '', 'fala': fala, 's': round(time.time() - t, 1), 'penso': G.get('penso'), 'lembrou': G.get('lembrou'), 'nao_saiu': '' if fala else G.get('fala')}, ensure_ascii=False), flush=True)
    print('TOTAL', K)
elif args[:1] == ['junto']:   # junto: o dono ao lado (26/12 17:41): fica de pé e responde uma fala por vez, com a conversa que vai se formando. O pedido é um arquivo em Stella/Claude outputs/junto/<n>.json
    # {robo, frase, zera, livros: {materia: [[o que estava ('*' = o livro inteiro), o que fica], …]}, ficha: {robo: quem ele é}} e a resposta sai em <n>.out.json. As mudanças dos livros vêm no pedido: valem só aqui. A ferramenta que FAZ não roda, só se diz qual é
    import re, aprende, intelecto, bibliotecaria as b, traceback; P_ = os.path.join(os.path.dirname(casa.pc_central()), 'Claude outputs', 'junto'); os.makedirs(P_, exist_ok=True); os.environ['STELLA_CEREBRO_LEITURAS'] = os.path.join(AQUI, 'nao-existe', 'x')
    C, G, TR, FI, feitos, parado = [], {}, {}, {}, {f for f in os.listdir(P_)}, time.time(); aula_, monta_, pers_ = maior.aula, maior._monta, casa.personalidade; casa.personalidade = lambda n, *a, **k: FI.get(n) or pers_(n, *a, **k)
    def _aula(m):
        l, f = aula_(m)
        for a_, z_ in TR.get(m, ()):
            if a_ != '*' and a_ not in l: raise ValueError('não achei no livro %s: %s' % (m, a_[:80]))
            l = z_ if a_ == '*' else l.replace(a_, z_)
        return l, f
    def _ve(*a, **k): x = monta_(*a, **k); G.update(x[0], lembrou=list(a[9]) if len(a) > 9 else []); return x
    import livre, tempfile, shutil; CX_ = tempfile.mkdtemp(); shutil.copy(livre._arq(casa.pc_central()), livre._arq(CX_))   # o caderno desta prova é uma cópia: o dela não muda
    def _escreve(CX, x, log=print):
        with _open(livre._arq(CX), 'a', encoding='utf-8') as a: a.write(json.dumps(x, ensure_ascii=False) + '\n')
    livre._escreve = _escreve; QUIS_, quer_ = [], maior.quer
    def _quer(*a, **k):
        g = quer_(*a, **k)
        if not k.get('conversa'): QUIS_.append(g)
        return g
    maior.quer = _quer; livre.chama = lambda *a, **k: None; livre._estuda = lambda *a, **k: None   # aqui nada vai ao chat, e a aula não abre: só se vê que ela quis
    import dono; dono.ultima = lambda CX: (parado if not [f for f in os.listdir(P_) if re.fullmatch(r'\d+\.json', f) and f not in feitos] and len(QUIS_) < 8 else time.time(), 'prova')   # a hora da última fala dele; ela para se chega outra, ou depois de oito vontades
    def _decide(r, fr, o):
        """UMA VONTADE SÓ, na conversa e no silêncio (intelecto.quer): a leitura ouviu, com tudo o que ela aprendeu, e o que isso trouxe segue com ela (maior.aprendi); aqui ela vê, se importa, quer e ESCOLHE — falar, uma das ferramentas dela, ou pedir ajuda. A que consulta roda, e ela quer de novo com o
        que veio; a que FAZ não roda aqui, só se diz qual é"""
        T_, fez, passos = ferramentas.de_quem(r), [], []; L_ = b.lembrancas(r, fr); o['lembra'] = L_; F_ = livre.ficou(livre.paginas(CX_)); o['ficou'] = F_.split('\n')
        for _ in range(3):
            pode = {'falar': 'dizer alguma coisa a ele', **{n: x[0] + (' · NÃO FAZ: ' + ferramentas.ensino(n)['nao'] if ferramentas.ensino(n).get('nao') else '') for n, x in T_.items() if n not in [y[0] for y in fez]}, 'pedir ajuda': 'passar a quem pensa mais fundo e faz'}
            o['aprendi'] = A_ = maior.aprendi(fr, pode, L_)
            g = maior.quer(casa.personalidade(r, falar=True), F_, 'O senhor falou comigo.', '\n'.join('- usei "%s", e ela trouxe: %s' % y for y in fez), pode, conversa=maior.a_conversa(fr, tuple(map(tuple, C[-b.FIO:])), 'dono'), entendi=intelecto.entendeu(fr) or '', aprendi=A_)
            e = g['escolha']; passos.append(g); o.update(passos=passos, disse=e, com=e); G.update(penso='%s · %s · %s' % (g.get('importa'), g.get('quero'), g.get('porque')))
            if e == 'falar': return ('FALA' if g.get('fala') else 'SOBE'), g.get('fala') or ''
            if e == 'pedir ajuda': return 'SOBE', ''
            if not ferramentas.so_consulta(e, r): return 'FAZ', ''
            fez.append((e, str(ferramentas.viva(e, r, fr) or 'nada')[:3000])); o['trouxe'] = fez
        return 'SOBE', ''
    maior.aula, maior._monta = _aula, _ve; b.fio = lambda *a, **k: tuple(C[-b.FIO:]); b.ligado(); b.lembrancas('stella', 'bom dia'); _open(os.path.join(P_, 'pronta'), 'w').write(str(time.time())); print('pronta', flush=True)
    while time.time() - parado < 2400:
        N_ = sorted((f for f in os.listdir(P_) if re.fullmatch(r'\d+\.json', f) and f not in feitos), key=lambda f: int(f[:-5]))
        if not N_: time.sleep(.3); continue
        f = N_[0]
        try: d = json.load(_open(os.path.join(P_, f), encoding='utf-8'))
        except ValueError: time.sleep(.3); continue
        feitos.add(f); parado = time.time(); r = d.get('robo') or 'stella'; fr = d.get('frase') or ''
        if d.get('fim'): break
        if d.get('zera'): C.clear()
        if d.get('fio'): C[:] = [tuple(x) for x in d['fio']]
        if d.get('de_novo') and len(C) > 1: del C[-2:]
        TR = d.get('livros') or {}; FI.clear(); FI.update(d.get('ficha') or {}); G.clear(); maior._entende.cache_clear(); monta_.cache_clear(); t = time.time(); o = {'robo': r, 'ele': fr, 'antes': list(C[-1]) if C else []}
        try:
            Q, _ = aprende.pela_mesa(fr, r, casa.mesa('dono'), quem='dono'); q = r if d.get('ela_decide') else Q[0] if Q[0] not in casa.SO_DO_DONO else r; o['para'] = [list(Q), list(intelecto.para_quem() or ())]; x = aprende.lida(fr, q, quem='dono'); por, nome = aprende.resolve_de(x, fr); o.update(robo=q, entendeu=intelecto.entendeu(fr), disse=intelecto.decidiu(fr), ficha=x and (x.get('situacao') or x['assunto']))
            if d.get('ela_decide'): fez, fala = _decide(q, fr, o)
            else: fala = (aprende.pronta(q, fr, conta=False, quem='dono') or {}).get('resposta') or ''; fez = 'FAZ' if por == 'ferramenta' and not ferramentas.so_consulta(nome, q) else 'FALA' if fala else 'SOBE'
            o.update(fez=fez, com=o.get('com') or nome or por or '', fala=fala, penso=G.get('penso'), mesa_diz=G.get('a_mesa_diz'), lembrou=G.get('lembrou'), nao_saiu='' if fala else G.get('fala'), por_que=getattr(maior._MONTOU, 'diz', ''))
            C.extend([('dono', fr), ('robô', fala or d.get('fala_da_cabeca') or ('Faço agora, senhor.' if fez == 'FAZ' else 'Vou pensar melhor nisso, senhor.'))])
        except Exception as e: o['erro'] = traceback.format_exc()[-900:]
        o['s'] = round(time.time() - t, 1); s_ = os.path.join(P_, f[:-5] + '.out.json'); json.dump(o, _open(s_ + '.novo', 'w', encoding='utf-8'), ensure_ascii=False); os.replace(s_ + '.novo', s_); print(f, o.get('fez'), o['s'], flush=True)
        if d.get('ela_decide') and o.get('fala'):   # respondeu; agora, sem ele esperar, ela escolhe o que quer fazer (n.depois.json)
            QUIS_.clear()
            try: x_ = {'fim': livre.vive(CX_, print, maior, (o['entendeu'] or '', o['fala'])), 'fez': list(QUIS_), 'paginas': livre.paginas(CX_)[-len(QUIS_) or None:]}
            except Exception: x_ = {'erro': traceback.format_exc()[-900:]}
            json.dump(x_, _open(s_[:-9] + '.depois.json', 'w', encoding='utf-8'), ensure_ascii=False)
    os.remove(os.path.join(P_, 'pronta')); shutil.rmtree(CX_, True); print('fechou', flush=True)
elif args[:1] == ['lembra']:   # lembra robo=stella "frase" …: o que cada fala faz o robô lembrar das conversas de verdade (bibliotecaria.lembrancas) — o resultado fica no PC
    import bibliotecaria as b; r_ = next((x[5:] for x in args if x.startswith('robo=')), 'stella')
    for fr in args[1:]:
        if fr.startswith('robo='): continue
        t = time.time(); L_ = b.lembrancas(r_, fr, 4); print('\n"%s" · %.2f s' % (fr, time.time() - t)); [print('   %.2f %s | %s → %s' % (s, d, p[:130], q[:170])) for s, d, p, q in L_]
elif args[:1] == ['distancia']:   # distancia "R|a frase|a situação" …: quão perto a frase está das perguntas dessa ficha (bibliotecaria.parecida: o centro), e do jeito mais próximo — R = a resposta servia, W = não
    import aprende, bibliotecaria as b, numpy as np; L = b.ligado(); m_ = L['m']; A = aprende._mapa_fichas()['A']; X_ = []
    for r, fr, sit in (x.split('|') for x in args[1:]):
        f = next((f for f in A if (f.get('situacao') or f['assunto']) == sit and f.get('lingua') == ('es' if fr[:1] in '¿¡' else 'pt')), None)
        if not f: print('sem a ficha: %s | %s' % (sit, fr)); continue
        V = L['gavetas'][f['lingua']]; i = np.flatnonzero(V['nomes'] == f['assunto']); E = m_.encode([b.cl(y) for y in [fr] + list(f['nomes'])], normalize_embeddings=True, show_progress_bar=False)
        X_.append((float(V['centro'][i[0]] @ E[0]) if len(i) else -1, float(max(E[1:] @ E[0])), r)); print('%s centro %.2f jeito %.2f | %s | %s (%d jeitos)' % (r, *X_[-1][:2], fr, sit, len(f['nomes'])), flush=True)
    for nome, k in (('centro', 0), ('jeito', 1)): print(nome, ' · '.join('%.2f: tira %d que não serviam e %d que serviam' % (c, sum(1 for y in X_ if y[k] < c and y[2] == 'W'), sum(1 for y in X_ if y[k] < c and y[2] == 'R')) for c in (.5, .55, .6, .65, .7, .75, .78, .8)))
elif args[:1] == ['aula']:
    import treina, supergerar, bibliotecaria
    def curto(t):   # do registro de cada pergunta: certo ou errado, a última fala e o que ele respondeu, inteiro
        i = t.find(' → {'); fr = [l for l in t[:i].split('\n') if l.startswith(('dono: ', 'cliente: '))]
        return t[:16] + (fr or [''])[-1] + t[i:] if i > 0 and len(t) > 500 else t[:2500]
    if 'semente' in args:
        s = int(args[args.index('semente') + 1]); os.environ['STELLA_SEM_CONFERENTE'] = '1'   # só a leitura, como na conversa
        def com(g, ficha):
            def f(n, provas=(), semente=1, **k):
                if 'livro' in k: k['livro'] = ''   # as MESMAS perguntas para o de hoje e o novo: o que cada livro já cita não muda o sorteio
                Q = g(n, (), semente=s, **k)
                return [dict(q, frase='QUEM RESPONDE:\n%s\n\n%s' % (bibliotecaria.quem_responde(q['robo']), q['frase'].replace('CONVERSA:\ncliente: ', 'CONVERSA:\ndono: '))) for q in Q] if ficha else Q
            return f
        supergerar._SIT['despedida'] = 'cliente-diz-que-foi-bom-conversar'   # o nome da ficha mudou na biblioteca, e o de hoje ainda procura a de antes: a prova caía
        _c = supergerar._carrega; supergerar._carrega = lambda: {k: v for k, v in _c().items() if k in [*supergerar._SIT.values(), *supergerar._CUMP_SIT.values()] or sum('senhor' not in x.lower() for x in v['respostas']) >= 3}   # as mesmas fichas para os dois
        supergerar.gerar_situacao, supergerar.gerar_montar = com(supergerar.gerar_situacao, True), com(supergerar.gerar_montar, False)
        if HOJE and args[1] == 'situacao':
            c = treina._como_corrige; treina._como_corrige = lambda *a: (lambda r: (dict(r[0], properties=dict(r[0]['properties'], mais_proxima={'type': 'string', 'enum': [str(i) for i in range(1, 15)]})), *r[1:]))(c(*a))
    for par in ([False, True] if 'duas' in args else ['paralela' in args]): r = treina.aula(args[1], paralela=par, super_n=int(args[args.index('super') + 1]) if 'super' in args else 0, log=lambda t: print(curto(str(t)), flush=True))
elif args[:1] == ['mesa']:   # a ficha certa chega à mesa? com o assunto da conversa de antes OUTRO, o MESMO, ou nenhum · as três contas: a maior das duas notas (até 26/12) · uma e uma · duas da frase para uma do assunto
    import random, numpy as np, aprende, bibliotecaria as b, collections; R = random.Random(7); M = aprende._mapa_fichas(); L = b.ligado(); N = 14; c = collections.Counter(); t = 0
    F = [f for f in M['A'] if f.get('lingua') == 'pt' and f.get('oficio') in ('todos', 'argus', 'stella') and aprende._le_o_maior(f) and aprende._para(f, 'dono') and len(f['nomes']) > 4]; V = L['gavetas']['pt']; P = list(V['nomes'])
    for f in R.sample(F, int(args[1])):
        o = R.choice(F); fr = R.choice(f['nomes']); E = L['m'].encode([b.cl(x) for x in (fr, o.get('em_palavras') or o['situacao'], f.get('em_palavras') or f['situacao'])], normalize_embeddings=True, show_progress_bar=False)
        S = [b.notas(V, e, 'argus' if f['oficio'] == 'todos' else f['oficio'], 'dono') for e in E]; O = [list(np.argsort(-s)[:N]) for s in S]; t += 1
        for q, j in (('outro assunto', 1), ('mesmo assunto', 2)):
            um = lambda a, z: list(dict.fromkeys(i for k in range(N) for i in O[0][a * k:a * k + a] + O[j][z * k:z * k + z]))[:N]
            for n, X in (('a maior', list(np.argsort(-np.maximum(S[0], S[j]))[:N])), ('1 e 1', um(1, 1)), ('2 e 1', um(2, 1)), ('3 e 1', um(3, 1))): c[q, n] += f['assunto'] in {str(P[i]) for i in X}
        c['sem assunto', '-'] += f['assunto'] in {str(P[i]) for i in O[0]}
    for k, v in sorted(c.items()): print('%-16s %-10s %5.1f%%' % (*k, 100 * v / t), flush=True)
elif args[:1] == ['ferramentas']:
    import entrada, supergerar
    if 'so' in args: g = supergerar.gerar_ferramentas; so = args[args.index('so') + 1].split(','); supergerar.gerar_ferramentas = lambda *a, **k: g(so=so)
    print(json.dumps(entrada.prova_ferramentas(), ensure_ascii=False))
