"""O MAPA DO APP, dentro do conferidor do app (dono 01/01 05:52 e 08:48): cada tela com o caminho até ela, os botões e o que cada um faz, o código que a desenha e o que o dono aprovou.
Ele responde na hora, como a conferidora do código:

    python3 mapa_do_app.py onde <tela ou botão>      onde fica, como se chega, o que tem, que código a desenha e o que foi aprovado
    python3 mapa_do_app.py mudou [a pasta do app]    só as telas que o código de agora alcança, e por quê
    python3 mapa_do_app.py anda [a pasta do app]     os olhos vão só ao que falta: o que mudou, e onde ninguém passou. Sem a pasta: o app publicado do Teste

ELE SE ATUALIZA SOZINHO (dono 01/01 08:47). Um app novo não o joga fora: ele compara o código de antes com o de agora, envelhece só o que a mudança alcança, e o resto continua valendo.
Ninguém inventa um caminho: tudo aqui foi visto no app."""
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
import bisect, collections, difflib, glob, hashlib, json, os, re, shutil, subprocess, time

ABAS = ['Início', 'Vender', 'Peças', 'Dinheiro', 'Ajustes']
RETRATOS = casa.robo('argus', 'retratos', 'app')
NOMES = casa.escola('intelecto', 'nomes-da-casa.jsonl')      # os outros jeitos de chamar cada tela: a mesma matéria da escola
DESVIOS = os.path.join(casa.raiz(), 'docs', 'APP-MAPA.md'), '## 6. Retratos do Argus'      # a tabela do que o dono aprovou e o retrato ainda não mostra
VIVO = ('stellaAprendizado', 'mapa')      # onde mora o que as mãos usam, na casa dela: uma linha diz a versão; as outras, um lugar cada uma
CODIGO = ('app.js', 'style.css', 'index.html')


def _n(t):
    """um nome, para comparar: sem acento, em letras pequenas e simples"""
    return re.sub(r'\s+', ' ', casa.sem_acento((t or '').lower()).encode('ascii', 'ignore').decode()).strip()


# ── GUARDAR E LER ─────────────────────────────────────────────────────────────────────
# As mãos usam o caminho e os botões, e leem isso da casa dela, em qualquer máquina. O conferidor usa também o código de cada tela: o mapa inteiro fica na máquina em que os olhos andam,
# junto com o app em que foi visto. É contra esse app que se compara o de agora.

def _caixa(*p): return casa.caixa('aprendizado', *p)


def das_maos():
    """→ {'versao', 'feito', 'lugares': {o nome: {'passos', 'tocaveis'}}}. Sem mapa: nenhum lugar"""
    import guarda
    L = [x for x in guarda.le(*VIVO, _caixa('mapa.jsonl')) or () if isinstance(x, dict)]
    return dict({'versao': None}, **(L[0] if L and L[0].get('versao') else {}), lugares={x['nome']: {k: v for k, v in x.items() if k != 'nome'} for x in L if x.get('nome')})


def le():
    """o mapa inteiro desta máquina → o das mãos, e mais: 'app' (a pasta do app em que foi visto), 'codigo' (a marca dele), 'partida' (o que roda ao abrir o app), 'arquivos', e em cada lugar
    'abre', 'css' e 'nomes' (o código que o desenha), 'velho' (por quê) e 'igual' (bateu com o aprovado). Onde os olhos ainda não andaram: só o das mãos"""
    try: M = json.load(open(_caixa('mapa-inteiro.json'), encoding='utf-8'))
    except (OSError, ValueError): return das_maos()
    M['app'] = _caixa('mapa-app', M['codigo']); return M if os.path.isdir(M['app']) else das_maos()


def grava(M):
    if not M['lugares']: raise SystemExit('o passeio não achou lugar nenhum: o mapa não é trocado por um vazio')
    import guarda
    pasta = _caixa('mapa-app', M['codigo']); arq = _caixa('mapa-inteiro.json')
    if not os.path.isdir(pasta):
        os.makedirs(pasta + '.novo', exist_ok=True); [shutil.copyfile(os.path.join(M['app'], f), os.path.join(pasta + '.novo', f)) for f in CODIGO + ('sw.js',) if os.path.exists(os.path.join(M['app'], f))]; os.replace(pasta + '.novo', pasta)
    M['app'] = pasta; json.dump({k: v for k, v in M.items() if k != 'app'}, open(arq + '.novo', 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':')); os.replace(arq + '.novo', arq)
    [shutil.rmtree(x, ignore_errors=True) for x in glob.glob(_caixa('mapa-app', '*')) if x != pasta and time.time() - os.path.getmtime(x) > 86400]      # (o app de antes fica um dia: uma conferência que começou com ele ainda o lê)
    guarda.grava(*VIVO, _caixa('mapa.jsonl'), [{'versao': str(M['versao']), 'feito': M.get('feito', '')}] + [
        {'nome': n, 'passos': v['passos'], 'tocaveis': [{k: x for k, x in t.items() if k not in ('roda', 'erros')} for t in v['tocaveis']]} for n, v in M['lugares'].items() if v['passos'][0][0] != 'js'])


def versao_viva():
    """a versão do app que os olhos desta máquina já olharam por dentro, ou None"""
    M = le(); return M['versao'] if M.get('partida') else None


# ── O CAMINHO: “abre Despesas” ──────────────────────────────────────────────────────────

def plano(destino):
    """→ {'tela', 'passos': [('aba', o nome) · ('toca', o nome)]}, ou None. Vale o nome inteiro de uma tela; depois, a tela cujo nome aparece no pedido; outro jeito de chamá-la
    (“configurações” é Ajustes); e por último uma janela, só pelo nome inteiro. De dois que servem, o nome mais comprido"""
    V = das_maos(); T = _telas(V); d = _n(destino); dito = lambda L: [k for k in L if k and re.search(r'\b%s\b' % re.escape(k), d)]
    if d in T: return T[d]
    if dito(T): return T[max(dito(T), key=len)]
    J = jeitos(); L = [j for j in dito(J) if _n(J[j]) in T]
    if L: return T[_n(J[max(L, key=len)])]
    return next((_ida(V, n) for n in V['lugares'] if ' | janela: ' in n and _n(_nome(n)) == d), None)


def telas(): return sorted(v['tela'] for v in _telas(das_maos()).values())


def _telas(V):
    """as telas → {o nome, para comparar: a ida}. As aprovadas primeiro; depois, as outras que o app mostrou"""
    T = aprovadas(V)
    for n in V['lugares']: ' | janela: ' in n or T.setdefault(_n(_nome(n)), _ida(V, n))
    return T


def aprovadas(V=None):
    """as telas que o dono aprovou, com o nome que ele deu. O caminho é o que o app mostrou; de reserva, o do retrato, se é só de dedo"""
    V, T = V or das_maos(), {}
    for r in _retratos():
        nome = re.split(r'[›\]]', r.get('tela') or '')[-1].strip() or r.get('tela'); n = lugar_de(V, r); passos = None if n else _com_o_dedo(r.get('passos') or [])
        if n or passos is not None: T.setdefault(_n(nome), _ida(V, n, nome) if n else {'tela': nome, 'passos': passos})
    return T


def _ida(V, n, nome=None): return {'tela': nome or _nome(n), 'passos': [('aba', ABAS[p[1]]) if p[0] == 'aba' else ('toca', _fixo(p[1])) for p in V['lugares'][n]['passos']]}
def _fixo(nome): return max((x.strip() for x in re.split(r'\d[\d.,]*|#', nome)), key=len) or nome      # os números são da loja de cada um: o dedo procura o pedaço fixo mais comprido do nome


def _nome(lugar):
    """o nome que uma pessoa diria: o da janela, ou o da tela. O Início não tem título"""
    tela, _, janela = lugar.partition(' | janela: '); return janela or re.sub(r'\s*\[[^\]]*\]$', '', tela.split('›')[-1]).strip() or 'Início'


def _com_o_dedo(js):
    """os passos do retrato, como gestos; None = algum não é do dedo"""
    L = []
    for p in js:
        aba, toca = re.search(r'aba\((\d)\)', p), re.search(r'tocaNome\("([^"]+)"', p)
        if aba: L.append(('aba', ABAS[int(aba.group(1))]))
        elif toca: L.append(('toca', _fixo(json.loads('"%s"' % toca.group(1)))))
        else: return None
    return L


def jeitos():
    """{o jeito de chamar: o nome da tela}"""
    J = {}
    try:
        for l in open(NOMES, encoding='utf-8'):
            x = json.loads(l)
            for j in [j for L in (x.get('jeitos') or {}).values() for j in L] if x.get('tipo') == 'tela' else (): J.setdefault(_n(j), x['nome'])
    except (OSError, ValueError): pass
    return J


# ── O QUE O DONO APROVOU ────────────────────────────────────────────────────────────────

def _retratos():
    for f in sorted(glob.glob(os.path.join(RETRATOS, '*.json'))):
        try: yield json.load(open(f, encoding='utf-8'))
        except Exception: continue


def aprovados(busca):
    """os retratos aprovados das telas que a busca nomeia: “ajustes” acha Ajustes, e “a tela de Ajustes” também. O nome exato primeiro; depois o mais comprido"""
    b = (busca or '').lower().strip(); nome = lambda x: (x.get('tela') or '').lower().strip()
    L = [x for x in _retratos() if nome(x) and (b in nome(x) or re.search(r'\b%s\b' % re.escape(nome(x)), b))] if b else []
    return sorted(L, key=lambda x: (nome(x) != b, -len(nome(x))))


def aprovado_de(lugar, R):
    """o retrato aprovado de um lugar do mapa, ou None"""
    return next((x for x in R if lugar in (x.get('lugar_mapa'), x.get('titulo'))), None)


def lugar_de(M, retrato):
    """o lugar do mapa que o retrato mostra: o de mesmo nome, ou aquele a que o caminho do retrato leva hoje. None = nenhum"""
    return next((n for n in (retrato.get('lugar_mapa'), retrato.get('titulo'), (M.get('retratos') or {}).get(retrato.get('id'))) if n in M['lugares']), None)


def desvios(caminho=DESVIOS[0]):
    """{id do retrato: ['D01', …]}: o que o dono aprovou e o retrato ainda não mostra. Um retrato com desvio NÃO é o certo naquele ponto. Sem a tabela = erro (ela é obrigatória)"""
    t = open(caminho, encoding='utf-8').read()
    if DESVIOS[1] not in t: raise SystemExit('o mapa %s não tem a seção "%s"' % (caminho, DESVIOS[1]))
    s = t[t.index(DESVIOS[1]):]; m = re.search(r'\n## ', s[3:]); s = s[:m.start() + 3] if m else s
    L = [[x.strip() for x in l.strip().strip('|').split('|')] for l in s.splitlines()]
    return {c[0]: re.findall(r'D\d\d', c[2]) for c in L if len(c) == 3 and re.match(r'^app-[\w-]+$', c[0])}


def avisos(retratos, difs, D=None):
    """o que a porta mostra, só como aviso: cada retrato com desvio aberto, dizendo se a tela MUDOU nesta rodada (difs = {(id, tema)}), e cada retrato sem linha na tabela"""
    D = desvios() if D is None else D; mud = {i for i, _ in difs}
    return ['%s: desvio aberto %s%s' % (x['tela'], ' '.join(D[x['id']]), ' — a tela MUDOU: se for o conserto, o Argus confere com o esboço (docs/APP-MAPA.md) e regrava o retrato' if x['id'] in mud else '')
            for x in retratos if D.get(x['id'])] + ['%s: retrato sem linha no mapa (docs/APP-MAPA.md §6)' % x['id'] for x in sorted(retratos, key=lambda x: x['id']) if x['id'] not in D]


# ── O CÓDIGO DE CADA TELA: o navegador diz, linha por linha, o que rodou ao abri-la ─────────

class Linhas:
    """um arquivo do app em linhas, contando como o navegador conta (um emoji vale 2)"""
    def __init__(s, arquivo):
        s.texto = open(arquivo, encoding='utf-8').read().split('\n'); s.ini, p = [0], 0
        for l in s.texto: p += (len(l) if l.isascii() else len(l.encode('utf-16-le')) // 2) + 1; s.ini.append(p)
    def de(s, pos): return bisect.bisect_right(s.ini, pos) - 1


_LIDOS = {}
def _linhas(app, arquivo):
    k = os.path.join(app, arquivo); m = os.path.getmtime(k)
    if _LIDOS.get(k, (None,))[0] != m: _LIDOS[k] = (m, Linhas(k))
    return _LIDOS[k][1]


def faixas(L):
    """as linhas → [[da, até], …], com as duas pontas dentro"""
    F = []
    for l in sorted(L):
        if F and l <= F[-1][1] + 1: F[-1][1] = max(F[-1][1], l)
        else: F.append([l, l])
    return F


def _caem(F, L):
    """as linhas de L que estão dentro das faixas F"""
    return [l for l in L for i in [bisect.bisect_right(F, [l, 1 << 60]) - 1] if i >= 0 and F[i][0] <= l <= F[i][1]]


def liga(pg):
    """antes de o app carregar (abrir.abre(antes=…)): o navegador passa a contar o que roda"""
    c = pg._argus_codigo = pg.context.new_cdp_session(pg)
    c.send('Profiler.enable'); c.send('Profiler.startPreciseCoverage', {'callCount': True, 'detailed': True})


def rodou(pg, app, partes=False):
    """as linhas do app.js que rodaram desde a última vez → as faixas. De fora para dentro, letra por letra: o pedaço que não rodou pinta por cima do que rodou. Basta um pedaço dela ter
    rodado (um lado de um "? :") para a linha contar.
    partes=True: também cada função do app, [o nome, da linha, até a linha]. O que está fora delas são definições (tabelas, nomes): a tela que alcançam é a de quem as usa"""
    J = _linhas(app, 'app.js'); viva = bytearray(J.ini[-1] + 1); P, dentro = [], -1
    F = next((s['functions'] for s in pg._argus_codigo.send('Profiler.takePreciseCoverage')['result'] if s['url'].split('?')[0].endswith('/app.js')), [])
    for a, b, v in sorted(((x['startOffset'], x['endOffset'], x['count'] > 0) for f in F for x in f['ranges']), key=lambda t: t[0] - t[1]):
        viva[a:b] = (b'\x01' if v else b'\x00') * (b - a)
    rodam = faixas(i for i, l in enumerate(J.texto) if l.strip() and 1 in viva[J.ini[i] + len(l) - len(l.lstrip()):J.ini[i + 1] - 1])
    if not partes: return rodam
    for f in sorted(F, key=lambda f: (f['ranges'][0]['startOffset'], -f['ranges'][0]['endOffset'])):
        r = f['ranges'][0]
        if r['startOffset'] < dentro or not f['functionName'] and r['count'] == 1: continue      # (a casca do app, e as caixas sem nome que só rodam ao abrir: as partes são as de dentro)
        P.append([f['functionName'] or '(sem nome)', J.de(r['startOffset']), J.de(r['endOffset'] - 1)]); dentro = r['endOffset']
    return rodam, P


# ── O DESENHO DE CADA TELA: as regras do style.css que pegam alguma coisa dela ──────────────

_REGRAS = {}
def regras(app):
    """as regras do style.css → [(o seletor, da linha, até a linha, o texto, o @media em que está)]. O nome de uma animação (@keyframes) conta como o seletor dela"""
    k = os.path.join(app, 'style.css'); m = os.path.getmtime(k)
    if _REGRAS.get(k, (None,))[0] == m: return _REGRAS[k][1]
    t = open(k, encoding='utf-8').read(); limpo = re.sub(r'/\*.*?\*/', lambda c: re.sub(r'[^\n]', ' ', c[0]), t, flags=re.S)
    ini = [0] + [i + 1 for i, c in enumerate(limpo) if c == '\n']; de = lambda p: bisect.bisect_right(ini, p) - 1; R, pilha, desde = [], [], 0
    for c in re.finditer(r'[{};]', limpo):
        if c[0] == '{': pilha.append((limpo[desde:c.start()].strip(), desde + len(limpo[desde:c.start()]) - len(limpo[desde:c.start()].lstrip())))
        elif c[0] == '}' and pilha:
            sel, a = pilha.pop()
            if sel.startswith('@keyframes') or sel.startswith('@font-face') or not sel.startswith('@') and not any(x[0].startswith('@keyframes') for x in pilha): R.append((sel, de(a), de(c.start()), limpo[a:c.end()], ' '.join(x[0] for x in pilha)))
        desde = c.end()
    _REGRAS[k] = (m, R); return R


PEGA = r"""(S)=>{const L=[];S.forEach((s,i)=>{if(s[0]==='@')return;try{const E=[...document.querySelectorAll(s)];if(E.some(e=>e.getClientRects().length))L.push(i);else if(E.length)L.push(-i-1)}catch(e){L.push(i)}});
 const N=new Set();for(const e of document.querySelectorAll('body *')){N.add(e.tagName.toLowerCase());if(e.id)N.add('#'+e.id);for(const c of e.classList)N.add('.'+c)}return [L,[...N].sort()]}"""      # (o que o navegador não entende conta como pegando)
MOMENTO = re.compile(r'::?(?:before|after|placeholder|selection|backdrop|marker|hover|active|focus(?:-visible|-within)?|-webkit-[\w-]+|-moz-[\w-]+)(?:\([^)]*\))?')
ESCONDE = re.compile(r'\b(?:display|visibility|opacity|height|width|transform|content)\s*:')


def desenho(pg, app):
    """→ ({as linhas das regras que pegam esta tela}, os nomes que ela tem: uma regra nova só a alcança se pegar num deles). A peça escondida só conta se a regra é das que escondem"""
    R = regras(app); L, nomes = pg.evaluate(PEGA, [MOMENTO.sub('', s) or '*' for s, *_ in R]); pegas = [R[i] for i in L if i >= 0] + [R[-i - 1] for i in L if i < 0 and ESCONDE.search(R[-i - 1][3])]
    usa = ' '.join(r[3] for r in pegas); pegas += [r for r in R if r[0].startswith('@font-face') or r[0].startswith('@keyframes') and re.search(r'\b%s\b' % re.escape(r[0].split()[-1]), usa)]
    return faixas(l for r in pegas for l in range(r[1], r[2] + 1)), nomes


# ── O APP MUDOU: que telas a mudança alcança ────────────────────────────────────────────

SEMPRE = ' [inicio]'      # o Início mostra também o que é de todas: a barra de baixo, a conversa. Mudou alguma coisa, ele vai
DADO = re.compile(r'lafouch-v\d+|\bAPP_BUILD = \d+|\bv\d{3,}\b|\b\d+\.\d+\.\d+\b|\b1[6-9]\d{8}\b')      # o que muda a cada versão sem ser código
NEGA = re.compile(r':(?:not|has|is|where)\((?:[^()]|\([^()]*\))*\)')      # o que um seletor nega, ou procura dentro: não diz que tela ele pega
DEFINE = re.compile(r'^\s*(?:(?:async\s+)?(?:function\*?|const|let|var|class)\s+([\w$]+)|([\w$]+)\s*=(?!=))')      # function x · var x = … , y = …
_soma = lambda *p: hashlib.sha1(open(os.path.join(*p), 'rb').read()).hexdigest()


def marca(app): return hashlib.sha1(json.dumps([_soma(app, f) for f in CODIGO] + sorted(arquivos(app).items())).encode()).hexdigest()[:16]      # dois apps com a mesma marca são o mesmo


def arquivos(app):
    """o resto do app (as imagens, os sons, os livros) → {o arquivo: a soma dele}"""
    T = [os.path.relpath(os.path.join(d, f), app).replace(os.sep, '/') for d, _, F in os.walk(app) for f in F]
    return {f: _soma(app, f)[:12] for f in sorted(T) if f not in CODIGO + ('version.json', 'sw.js', 'argus_origem.json')}


def _so_o_codigo(l): return DADO.sub('', re.sub(r'(^|\s{2,})//.*$', '', l)).strip()      # sem o comentário da linha


def mudancas(antes, agora, arquivo):
    """[(as linhas de antes que saíram ou mudaram, as vizinhas de quem só entrou, o texto de agora)], sem o que só mudou de comentário ou de número de versão · e quem andou de lugar: [(da linha, quanto)]"""
    a, b = os.path.join(antes, arquivo), os.path.join(agora, arquivo); d = subprocess.run(['git', 'diff', '--no-index', '--no-color', '-U0', a, b], capture_output=True, text=True, errors='replace').stdout
    A, B = _linhas(antes, arquivo).texto, _linhas(agora, arquivo).texto; D, anda, passo = [], [], 0
    for h in re.finditer(r'^@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@', d, re.M):
        i, n, j, m = (int(x) if x else 1 for x in h.groups()); velhas, novas = list(range(i - 1, i - 1 + n)), B[j - 1:j - 1 + m]; passo += m - n; anda.append((i - 1 + n if n else i, passo))
        if [x for x in map(_so_o_codigo, A[i - 1:i - 1 + n] if n else []) if x] != [x for x in map(_so_o_codigo, novas if m else []) if x]: D.append((velhas, [] if n else [i - 1, i], '\n'.join(novas if m else [])))
    return D, anda


def alcanca(M, agora):
    """→ {'telas': {o lugar: {'desenho': [as partes do código que o desenham], 'botao': [os botões dele]}}, 'todas': [por que alcança o app inteiro], 'ninguem': [o que mudou, e nenhuma
    tela do mapa usa]}"""
    L, P, antes = M['lugares'], M['partida'], M['app']; J = _linhas(antes, 'app.js').texto; ini = [x[1] for x in P['partes']]; T, todas, ninguem = {}, [], []

    def parte(l): i = bisect.bisect_right(ini, l) - 1; return P['partes'][i] if i >= 0 and l <= P['partes'][i][2] else None

    def anota(n, como, o_que): o_que in T.setdefault(n, {}).setdefault(como, []) or T[n][como].append(o_que)

    inicio = (L.get(SEMPRE) or {}).get('abre') or []

    def chega(linhas, onde):
        """quem roda estas linhas: cada tela ao abrir, e cada botão ao ser tocado. Elas rodam ao abrir o app, e não é para desenhar o Início: é o app inteiro"""
        achou = False
        for n, v in L.items():
            if _caem(v.get('abre') or [], linhas): anota(n, 'desenho', onde); achou = True
            for t in v['tocaveis']:
                if _caem(t.get('roda') or [], linhas): anota(n, 'botao', t['nome']); achou = True
        if _caem(P['js'], [l for l in linhas if not _caem(inicio, [l])]): todas.append('%s: roda ao abrir o app' % onde); achou = True
        return achou

    def usam(nome, vistos=frozenset()):
        """mudou uma definição (uma tabela, um nome): alcança quem a usa"""
        achou = False
        for i in _onde_diz(antes, nome) if nome not in vistos else ():
            p = parte(i); d = [] if p else _definida_em(J, i)
            achou = (chega([i], nome) or perto_de(p, nome) if p else any(usam(x, vistos | {nome}) for x in d if x != nome)) or achou
        return achou

    def perto_de(p, onde):
        """ninguém viu esta linha rodar, mas a função dela roda: abrem-se as telas que a usam (o pedaço pode aparecer com outros dados)"""
        return chega(range(p[1], p[2] + 1), onde + ', num pedaço que ninguém viu rodar')

    def pega(linhas, onde):
        N = [n for n, v in L.items() if _caem(v.get('css') or [], linhas)]; [anota(n, 'desenho', onde) for n in N]; return bool(N)

    # JUNTA PRIMEIRO, E PERGUNTA DEPOIS: de cada função, todas as linhas mexidas; de cada tabela, o nome. Assim uma linha que ninguém usa não cala a do lado
    FUNCOES, NOMES_ = {}, {}
    for velhas, perto, texto in mudancas(antes, agora, 'app.js')[0]:
        for f in re.findall(r'^\s*(?:async\s+)?function\*?\s+([\w$]+)', texto, re.M) if not velhas else ():      # a função que já havia, escrita outra vez: vale a última
            for p in P['partes']: p[0] == f and FUNCOES.setdefault((p[1], p[0]), (p, set()))[1].update(range(p[1], p[2] + 1))
        for a in re.findall(r'\bACT\.([\w$]+)\s*=', texto): [anota(n, 'botao', t['nome']) for n, v in L.items() for t in v['tocaveis'] if t.get('act') == a]      # o que um botão faz
        if not velhas and not (parte(perto[0]) and parte(perto[0]) is parte(perto[-1])):      # código novo, fora das funções: uma função nova não alcança ninguém sozinha (quem passou a chamá-la também mudou)
            if _so_define(texto): continue
            d = [x for x in _definida_em(J, perto[0]) if x in _definida_em(J, perto[-1])]      # no meio de uma tabela: alcança quem usa a tabela
            if d: NOMES_.update(dict.fromkeys(d))
            else: todas.append('código novo que roda ao abrir o app, perto da linha %d: %s' % (perto[0] + 1, next(l.strip() for l in texto.split('\n') if _so_o_codigo(l))[:80]))
            continue
        for l in velhas or perto:
            p = parte(l)
            if p: FUNCOES.setdefault((p[1], p[0]), (p, set()))[1].add(l)
            elif velhas and re.search(r'\w', _so_o_codigo(J[l])):
                d = _definida_em(J, l)
                if d: NOMES_.update(dict.fromkeys(d))
                elif _caem(P['js'], [l]): todas.append('roda ao abrir o app: ' + J[l].strip()[:80])
    for p, linhas in FUNCOES.values():
        sem = [l for l in linhas if not any(_caem(v.get('abre') or [], [l]) or any(_caem(t.get('roda') or [], [l]) for t in v['tocaveis']) for v in L.values()) and not _caem(P['js'], [l])]
        achou = chega(sorted(linhas), p[0]); achou = bool(sem) and perto_de(p, p[0]) or achou
        if not achou: ninguem.append(p[0])
    for d in NOMES_: usam(d) or ninguem.append(d)
    # O DESENHO: a regra que saiu, mudou, trocou de lugar (a de baixo é a que ganha) ou foi para outro @media
    R0, R1 = regras(antes), regras(agora); corpo = lambda r: (r[4], r[0], re.sub(r'\s+', ' ', r[3])); tem = {x for v in L.values() for x in v.get('nomes') or ()}
    for _, a, b, c, d in [x for x in difflib.SequenceMatcher(None, [*map(corpo, R0)], [*map(corpo, R1)], autojunk=False).get_opcodes() if x[0] != 'equal']:
        for r in R0[a:b]: pega(range(r[1], r[2] + 1), _curto(r[0])) or ninguem.append(_curto(r[0]))
        for r in R1[c:d]:      # a regra nova: as telas que têm os nomes dela. Um nome que tela nenhuma tem não conta: o código pode pô-lo depois
            S = [{x for x in re.findall(r'[.#][\w-]+', NEGA.sub('', MOMENTO.sub('', x)))} for x in r[0].split(',')] if r[0][0] != '@' else []
            N = [n for n, v in L.items() if any((s & tem or not s) and s & tem <= set(v.get('nomes') or ()) for s in S)]; [anota(n, 'desenho', _curto(r[0])) for n in N]; N or ninguem.append(_curto(r[0]))
    def sem_o_numero(x, f):
        try: return re.sub(r'\s+', ' ', DADO.sub('', re.sub(r'<!--.*?-->', '', open(os.path.join(x, f), encoding='utf-8').read(), flags=re.S)))
        except OSError: return None
    for f, o_que in (('index.html', 'a casca do app (index.html)'), ('sw.js', 'o que guarda o app no aparelho (sw.js)')):
        x, y = sem_o_numero(antes, f), sem_o_numero(agora, f)
        if x is not None and x != y: todas.append(o_que)
    A0, A1 = M.get('arquivos') or {}, arquivos(agora)
    for f in sorted(f for f in {**A0, **A1} if A0.get(f) != A1.get(f)) if A0 else ():      # uma imagem, um som, um livro: alcança quem diz o nome dele, ou o da pasta
        diz = next((x for nome in (os.path.basename(f), os.path.dirname(f) + '/') if len(nome) > 1 for x in [[[i for i, l in enumerate(_linhas(antes, a).texto) if nome in l] for a in CODIGO]] if any(x)), None)
        if diz is None: ninguem.append(f); continue
        for i in diz[0]:
            p = parte(i)
            if p: chega([i], f) or perto_de(p, f)
            else: [usam(d) for d in _definida_em(J, i) or [f]]
        pega(diz[1], f)
        if diz[2]: todas.append('a casca do app (%s)' % f)
    return {'telas': T, 'todas': list(dict.fromkeys(todas)), 'ninguem': list(dict.fromkeys(ninguem))}


def envelhece(M, agora, versao):
    """O APP MUDOU: o desenho, ou o botão, que a mudança alcança fica por olhar de novo; o resto continua valendo, e só anda de linha. O que alcança o app inteiro não muda o mapa, mas
    nenhuma tela fica sabida igual ao aprovado. → o que a mudança alcançou"""
    E = alcanca(M, agora); V = M['lugares'].values()
    for n, v in M['lugares'].items():
        T = E['telas'].get(n, {})
        if T.get('desenho'): v['velho'] = ', '.join(T['desenho'][:3])
        for t in v['tocaveis']: t['nome'] in T.get('botao', ()) and t.pop('roda', None)
        if T or E['todas']: v.pop('igual', None)
    def anda(arquivo, *faixas):
        A = mudancas(M['app'], agora, arquivo)[1]; de = [x[0] for x in A]; hoje = lambda l: l + (A[bisect.bisect_right(de, l) - 1][1] if de and l >= de[0] else 0)
        for F in faixas:
            for f in F: f[-2:] = [hoje(f[-2]), hoje(f[-1])]
    anda('app.js', M['partida']['js'], M['partida']['partes'], *[v['abre'] for v in V if v.get('abre')], *[t['roda'] for v in V for t in v['tocaveis'] if t.get('roda')]); anda('style.css', *[v['css'] for v in V if v.get('css')])
    M.update(app=agora, codigo=marca(agora), arquivos=arquivos(agora), versao=str(versao)); return E


def _curto(s): return re.sub(r'\s+', ' ', s)[:60]


DEFINICAO = re.compile(r'(async\s+)?function\b|(const|let|var|class)\s|(ACT|window)\.[\w$]+ = |if \(.*\) return;|[}\])]+[;,)]*$')
CARREGOU = "document.addEventListener('DOMContentLoaded', function () {"      # cada família do app põe aqui as suas ações


def _so_define(t):
    """o texto novo só define coisas (funções, tabelas, ações)? Então ele não faz nada ao abrir o app. O bloco que espera o app carregar vale pelo que tem dentro"""
    if re.search(r'^  (?:const|let|var)\b(?!.*(?:function|=>)).*\b(?:document|localStorage)\.', t, re.M): return False
    L = [l for l in t.split('\n') if _so_o_codigo(l)]; recuo = lambda l: len(l) - len(l.lstrip()); k = min(map(recuo, L), default=0); dentro = None
    for l in L:
        if recuo(l) > k: dentro is None or dentro.append(l); continue
        if dentro and not _so_define('\n'.join(dentro)): return False
        dentro = [] if _so_o_codigo(l) == CARREGOU else None
        if dentro is None and not DEFINICAO.match(l[k:]): return False
    return not dentro or _so_define('\n'.join(dentro))


def _definida_em(J, l):
    """os nomes da tabela, ou das variáveis, em que esta linha está; [] = não está em nenhuma: é uma ordem solta"""
    fundo = lambda x: len(x) - len(x.lstrip()); menor = fundo(J[l]) + 1
    for i in range(l, max(-1, l - 600), -1):
        if not J[i].strip() or fundo(J[i]) >= menor: continue
        d = DEFINE.match(J[i]); menor = fundo(J[i])
        if d: return list(dict.fromkeys([d[1] or d[2]] + re.findall(r'[,\s]([\w$]+)\s*=(?![=>])', J[i]) * (i == l)))
        if menor <= 2: return []
    return []


_DIZ, _SEM = {}, re.match('', '')
def _onde_diz(app, nome):
    k = (app, nome)
    if k not in _DIZ: r = re.compile(r'(?<![\w$.])%s(?![\w$])' % re.escape(nome)); _DIZ[k] = [i for i, l in enumerate(_linhas(app, 'app.js').texto) if nome in l and r.search(l) and nome not in (DEFINE.match(l) or _SEM).groups()]
    return _DIZ[k]


# ── OS OLHOS ANDAM PELO APP, e completam o mapa ─────────────────────────────────────────

LUGAR = "()=>{const A=window.__argus,j=A.janela();return A.titulo()+(j&&j.titulo?' | janela: '+j.titulo:'')}"
QUAL = "([n,k])=>{const A=window.__argus,c=A.chaveNome(n);return A.tocaveis().map((e,i)=>[A.chaveNome(A.nome(e)),i]).filter(x=>x[0]===c).map(x=>x[1])[k]}"      # o k-ésimo botão com este nome, onde quer que esteja hoje
def _chave(nome): return re.sub(r'\d[\d.,]*', '#', nome or '')      # (os números mudam com os dados: o botão é o mesmo)


def passo(pg, p):
    """um passo do caminho, no app aberto → o que ele fez; None = o botão já não existe"""
    import dedo
    tipo, x, *qual = p
    if tipo == 'toca': i = pg.evaluate(QUAL, [x, qual[0] if qual else 0]); return None if i is None else dedo.faz(pg, i, 950)
    pg.evaluate(x) if tipo == 'js' else pg.evaluate('(k)=>window.__argus.aba(k)', x); pg.wait_for_timeout(950); return ''      # (js: o caminho do retrato aprovado, para a tela a que o dedo ainda não chegou)


def olha(pw, nav, app, porta, passos):
    """o que UM olho faz: abre o app do zero, anda até o último passo e conta o que viu. → {'nome': onde parou, 'fez': o que o último toque fez, 'rodou': o código que ele rodou, 'css',
    'nomes', 'tocaveis', 'erros'}; {} = um botão do caminho já não existe"""
    import abrir, perigo, retrato
    erros, fez = [], None; b, pg = abrir.abre(pw, navegador=nav, porta=porta, antes=lambda pg: (liga(pg), pg.on('pageerror', lambda e: erros.append(str(e)[:160]))))
    try:
        if not passos: js, partes = rodou(pg, app, True); return {'partida': {'js': js, 'partes': partes}, 'abas': pg.evaluate('()=>window.__argus.nAbas()')}
        if list(passos[0]) == ['aba', 0]: passo(pg, ['aba', len(ABAS) - 1])      # (o Início já está aberto: para ele se desenhar, sai e volta)
        for k, p in enumerate(passos):
            if k == len(passos) - 1: rodou(pg, app)
            fez = passo(pg, p)
            if fez is None: return {}
        nome = pg.evaluate(LUGAR)
        for _ in range(10):      # o nome que fica: o mesmo duas vezes seguidas
            pg.wait_for_timeout(300); antes, nome = nome, pg.evaluate(LUGAR)
            if nome == antes: break
        js = rodou(pg, app); css, nomes = desenho(pg, app)
        return {'nome': nome, 'fez': fez, 'rodou': js, 'css': css, 'nomes': nomes, 'erros': erros, 'tocaveis': [] if ' | janela: ' in nome else [{c: t.get(c) for c in ('nome', 'act', 'aba', 'sinal')} for t in pg.evaluate(retrato.TOCAVEIS) if not perigo.perigoso(t)]}
    finally: b.close()


def falta(M, ja=(), fundo=2):
    """o que falta olhar, e não está em ja → [(os passos, o lugar, o botão dele, ou None: é o próprio lugar)]: as telas velhas, e os botões que ninguém tocou. Uma janela velha, ou um lugar nunca visto,
    fica para o fim: quem toca no botão que leva a ele já o vê"""
    T, J = [], []
    for n, v in M['lugares'].items():
        janela = ' | janela: ' in n
        if v.get('velho') and not janela: T.append((v['passos'], n, None))
        elif v.get('velho') or not v.get('abre'): J.append((v['passos'], n, None))
        elif not janela and len(v['passos']) <= fundo:
            for i, t in enumerate(v['tocaveis']):
                if 'roda' not in t: T.append((v['passos'] + [['toca', t['nome'], sum(1 for y in v['tocaveis'][:i] if _chave(y['nome']) == _chave(t['nome']))]], n, t))
    T, J = ([x for x in X if json.dumps(x[0], ensure_ascii=False) not in ja] for X in (T, J)); return T or J


def passeia(app, porta, M, aviso=lambda *a: None):
    """OS OLHOS VÃO SÓ AO QUE FALTA, até oito ao mesmo tempo; sem mapa nenhum, partem das abas de baixo e vão ao app inteiro. Quem caiu continua de onde parou (motor/fila): o que já foi
    visto deste código não se olha de novo. → (os erros que o app deu, quantas vezes ele foi aberto)"""
    import fila
    L = M['lugares']; M.update(app=app, codigo=marca(app), arquivos=arquivos(app)); ja, caiu, conhecia = set(), set(), any(v.get('abre') for v in L.values()); da = lambda p: json.dumps(p, ensure_ascii=False); rodada = 'mapa-' + M['codigo']
    def olhos(vez):
        """cada um vai a um lugar, ou toca num botão → o que viram, na mesma ordem"""
        I = [(['anda', _nome(n) + (': ' + b['nome'] if b else ''), p], 'mapa_do_app:olha', [app, porta, p]) for p, n, b in vez]; R = fila.roda('app', rodada, I, aviso=aviso); ja.update(da(p) for p, *_ in vez)
        return [(R.get(da(i[0])) or {}).get('resultado') for i in I]
    dos_retratos = {da([['js', p] for p in r['passos']]): r for r in _retratos() if r.get('passos')}; vez = []
    def proxima():
        """o que falta; por último, a tela aprovada que o mapa não conhece: vale o caminho do retrato"""
        return falta(M, ja) or [(json.loads(p), r['tela'], None) for p, r in dos_retratos.items() if p not in ja and not lugar_de(M, r)]
    if (M.get('partida') or {}).get('codigo') != M['codigo'] or not conhecia:
        r = olhos([([], 'O app abre', None)])[0]
        if not r: raise SystemExit('o app não abriu: o mapa fica como estava')
        M['partida'] = dict(r['partida'], codigo=M['codigo']); vez = [] if conhecia else [([['aba', k]], ABAS[k], None) for k in range(r['abas'])]
    vez = vez or proxima()
    while vez:
        for (passos, de, botao), r in zip(vez, olhos(vez)):
            if r is None:      # o olho caiu: volta uma vez; caiu de novo, ela continua por olhar
                if da(passos) not in caiu: caiu.add(da(passos)); ja.discard(da(passos))
                continue
            if not r:      # o botão do caminho já não existe. O lugar sai do mapa: se outro botão leva a ele, ele volta por lá
                if botao is not None: L[de]['tocaveis'] = [t for t in L[de]['tocaveis'] if t is not botao]; da(L[de]['passos']) in ja or L[de].update(velho='um botão dela sumiu')
                elif L.pop(de, None): [t.pop('roda', None) for v in L.values() for t in v['tocaveis'] if t.get('para') == de]
                continue
            n, v = r['nome'], L.get(r['nome']) or {}
            if botao is not None: botao.update(faz=r['fez'], para=n, roda=r['rodou'], erros=r['erros'])
            elif da(passos) in dos_retratos: M.setdefault('retratos', {})[dos_retratos[da(passos)]['id']] = n
            elif de != n and L.pop(de, None): [t.update(para=n) for x in L.values() for t in x['tocaveis'] if t.get('para') == de]      # o lugar tem outro nome agora
            if v.get('abre') and not v.get('velho'): continue
            sabia = {(_chave(t['nome']), t.get('act')): {k: t[k] for k in ('faz', 'para', 'roda', 'erros') if k in t} for t in v.get('tocaveis') or []}
            L[n] = dict({'erros': r['erros'], 'passos': v['passos'] if v and v['passos'][0][0] != 'js' else passos, 'abre': r['rodou'], 'css': r['css'], 'nomes': r['nomes'], 'tocaveis': [dict(t, **sabia.get((_chave(t['nome']), t['act']), {})) for t in r['tocaveis']]},
                        **({'nasceu': M['versao']} if conhecia and not v else {k: v[k] for k in ('nasceu',) if k in v}))
        vez = proxima()
    shutil.rmtree(fila.pasta('app', rodada), ignore_errors=True); return os_erros(M), len(ja)


def os_erros(M):
    """os erros que o app deu, em cada lugar e em cada botão: ficam no mapa até o código deles mudar → [(o lugar, o erro)]"""
    return list(dict.fromkeys((n, e) for n, v in M['lugares'].items() for x in (v, *v['tocaveis']) for e in x.get('erros') or []))


def anda(app, porta, versao, aviso=print, novas=()):
    """o mapa passa a ser o do app desta pasta, com o que as pessoas mostraram andando por ele → (o mapa, o que a mudança alcançou, os erros que o app deu, quantas vezes ele foi aberto)"""
    M = le(); E = envelhece(M, app, versao) if M.get('app') and M['codigo'] != marca(app) else {'telas': {}, 'todas': [], 'ninguem': []}
    M['versao'] = str(versao); junta(M, novas); erros, n = passeia(app, porta, M, aviso); M['feito'] = time.strftime('%Y-%m-%d %H:%M'); grava(M); return M, E, erros, n


def publicado():
    """o app publicado do Teste, o mesmo do celular do dono, baixado e conferido pela soma → (a pasta, a versão)"""
    sys.path.insert(0, casa.cerebro('maos')); import navegador_do_pc; www, v = navegador_do_pc.baixa()
    if not str(v.get('v', '')).isdigit(): raise SystemExit('o Teste não respondeu agora: sem a versão confirmada não há mapa novo')
    return www, str(v['v'])


# ── QUEM ANDA PELO APP, DESENHA ─────────────────────────────────────────────────────────

def _da_nuvem(caminho, como='GET'):
    import aovivo, urllib.request
    return json.loads(urllib.request.urlopen(urllib.request.Request(aovivo._base_fs() + caminho, headers={'Authorization': 'Bearer ' + aovivo.login()}, method=como), timeout=20).read() or b'{}')


def _lida(x):
    try: return json.loads(x)
    except (TypeError, ValueError): return None


def do_app():
    """o que o app do Teste contou de quem andou por ele (mapaVivo, na nuvem do Teste: um documento por aparelho; no app, src/nucleo/relatorio.js) → (as novidades, os documentos lidos)"""
    import valores
    D = _da_nuvem('/mapaVivo?pageSize=100').get('documents', []); return [x for d in D for x in map(_lida, valores.do_documento(d).get('novas') or [])], ['/mapaVivo/%s?currentDocument.updateTime=%s' % (d['name'].split('/')[-1], d['updateTime']) for d in D]


def apaga(lidos):
    """o que já está no mapa sai da nuvem. O aparelho contou mais alguma coisa no meio: fica, e lê-se de novo"""
    for d in lidos:
        try: _da_nuvem(d, 'DELETE')
        except OSError: pass


def junta(M, novas):
    """o que alguém viu andando pelo app: [{'v': a versão, 'de': o lugar, 'nome' e 'act': o botão, 'para': onde parou}] → quantas coisas o mapa não sabia. Um lugar novo entra com o
    caminho que o mostrou, e um olho vai olhá-lo. (Na loja dele os números são outros: “Dólar · G$ #” é o mesmo lugar)"""
    import perigo
    L, n = M['lugares'], 0; acha = lambda nome: next((x for x in L if _chave(x) == _chave(nome)), None)
    for x in novas:
        if not isinstance(x, dict) or not all(isinstance(x.get(k) or '', str) for k in ('de', 'nome', 'act', 'para')): continue      # (qualquer aparelho do Teste escreve lá)
        if str(x.get('v')) != str(M['versao']) or not (x.get('de') and x.get('nome') and x.get('para')) or perigo.perigoso(dict({'act': ''}, **x)) or not acha(x['de']): continue      # (um caminho nunca passa por apagar, vender, salvar ou mandar)
        v, para = L[acha(x['de'])], acha(x['para']) or x['para']; t = next((t for t in v['tocaveis'] if _chave(t['nome']) == _chave(x['nome']) and t.get('act') == x.get('act')), None)
        if t is None: t = {'nome': x['nome'], 'act': x.get('act')}; v['tocaveis'].append(t)
        if t.get('para'): continue      # (o que já se viu vale mais)
        t['para'] = para; n += 1
        if para not in L: L[para] = {'passos': v['passos'] + [['toca', x['nome'], 0]], 'tocaveis': [], 'nasceu': M['versao']}
    return n


# ── QUE TELAS O CONFERIDOR ABRE ─────────────────────────────────────────────────────────

def _do_conferidor(_={}):
    """a marca do conferidor de agora: mudou o jeito de conferir, o que tinha batido confere-se de novo"""
    if not _: _[0] = hashlib.sha1(''.join(_soma(f) for p in (('motor', '*.py'), ('motor', 'js', '*.js'), ('setor_app', '*.py')) for f in sorted(glob.glob(casa.robo('argus', *p)))).encode()).hexdigest()
    return _[0]


def _igual(r): return hashlib.sha1((_do_conferidor() + json.dumps(r, sort_keys=True)).encode()).hexdigest()[:12]
def sabe(M):
    """guarda o que se soube agora; se o mapa já é o de outra versão, fica o dela"""
    if le().get('codigo') == M['codigo']: grava(M)


def bateu(M, r): n = lugar_de(M, r); n and M['lugares'][n].update(igual=_igual(r))      # esta tela bateu com o aprovado: fica sabido, até o código dela mudar


def a_conferir(M, P, E=None, pedidas=(), so_o_que_mudou=False):
    """→ [(o retrato aprovado, por que se abre)]. A tela que já bateu com o aprovado, e cujo código continua o mesmo, não se abre de novo"""
    E = E or {'telas': {}, 'todas': [], 'ninguem': []}; mudou = bool(E['telas'] or E['todas'] or E['ninguem'])
    def porque(r):
        n = lugar_de(M, r); v = M['lugares'].get(n) or {}; T = E['telas'].get(n) or {}
        if r['tela'] in pedidas: return 'o pedido diz'
        if T: return ', '.join(['mudou ' + x for x in T.get('desenho', [])[:4]] + ['o botão “%s”' % x for x in T.get('botao', [])[:4]])
        if E['todas']: return 'o app inteiro: ' + E['todas'][0]
        if mudou and n == SEMPRE: return 'mostra também o que é de todas'
        if not v.get('abre'): return 'o mapa ainda não a viu por dentro'
        if v.get('velho'): return 'o olho ainda não voltou a ela'
        if not so_o_que_mudou and v.get('igual') != _igual(r): return 'ainda não bateu com o aprovado'
    return [(r, x) for r in P for x in [porque(r)] if x]


def funcoes(M):
    """as funções com nome do app → (as que rodaram em algum lugar do passeio, as que nunca rodaram)"""
    import limpeza
    V = M['lugares'].values(); viva = {l for F in [M['partida']['js']] + [v.get('abre') or [] for v in V] + [t.get('roda') or [] for v in V for t in v['tocaveis']] for a, z in F for l in range(a, z + 1)}
    T = [(n, i) for i, l in enumerate(_linhas(M['app'], 'app.js').texto) for rx in limpeza.DEF for n in rx.findall(l)]; sim = {n for n, i in T if i in viva}
    return sim, sorted({n for n, _ in T} - sim)


# ── PERGUNTAR AO MAPA ───────────────────────────────────────────────────────────────────

def botoes(W):
    """os botões que têm pelo menos metade destas palavras, e o que o app mostrou que fazem → [(quantas tem, o lugar, o botão)]"""
    W = [_n(w) for w in W]; L = [(sum(w in _n(t['nome']) for w in W), n, t) for n, v in das_maos()['lugares'].items() for t in v['tocaveis'] if t.get('faz')] if W else []
    return sorted((x for x in L if x[0] >= max(1, (len(W) + 1) // 2)), key=lambda x: (-x[0], len(x[2]['nome'])))


def onde(busca):
    """o que o mapa sabe do que se pergunta: a tela (ou o botão), o caminho, os botões, o código que a desenha e o aprovado"""
    M = le(); L = M['lugares']; b = _n(busca); R = list(_retratos()); D = desvios(); O = []
    achei = [n for n in L if _n(_nome(n)) == b or _n(n.split('janela: ')[-1]) == b] or [n for n in L if b in _n(n)]
    partes = _partes(M) if achei else {}; quantas = collections.Counter(p for X in partes.values() for p in X)
    for n in achei[:4]:
        v = L[n]; r = aprovado_de(n, R); so_dela = sorted((p for p in partes[n] if quantas[p] <= max(3, len(L) // 10)), key=quantas.get)
        O += [n, '  como se chega: ' + ' → '.join('aba ' + ABAS[p[1]] if p[0] == 'aba' else 'toca em “%s”' % p[1] if p[0] == 'toca' else 'o caminho do retrato' for p in v['passos'])]
        O += ['  botão “%s”: %s' % (t['nome'], t.get('faz') or 'ninguém tocou ainda') for t in v['tocaveis'][:30]]
        O += ['  o código dela: ' + (', '.join(so_dela[:12]) or 'ainda não olhado')] + ['  o aprovado: ' + ('%s, da versão %s%s' % (r['id'], r.get('versao_app'), '; falta nele: ' + ' '.join(D[r['id']]) if D.get(r['id']) else '') if r else 'nenhum')] + (['  VELHA: %s' % v['velho']] if v.get('velho') else [])
    B = [(n, t) for n, v in L.items() for t in v['tocaveis'] if b in _n(t['nome'])] if not achei else []
    O += ['“%s”, em %s: %s' % (t['nome'], n, t.get('faz') or 'ninguém tocou ainda') for n, t in B[:12]]
    return '\n'.join(O) or 'o mapa não conhece “%s”' % busca


def _partes(M):
    """{o lugar: as partes do código que o desenham, pelo nome}"""
    P = (M.get('partida') or {}).get('partes') or []; ini = [p[1] for p in P]; em = lambda a, z: P[max(0, bisect.bisect_right(ini, a) - 1):bisect.bisect_right(ini, z)]
    return {n: list(dict.fromkeys(p[0] for a, z in v.get('abre') or [] for p in em(a, z) if p[2] >= a and p[0] != '(sem nome)')) for n, v in M['lugares'].items()}


if __name__ == '__main__':
    a = sys.argv[1:]; sys.path[:0] = [casa.robo('argus', 'motor'), os.path.join(casa.raiz(), 'work', 'kit')]
    if a[:1] == ['onde'] and a[1:]: print(onde(' '.join(a[1:])))
    elif a[:1] == ['mudou']:
        M = le(); t = time.time()
        if not M.get('app'): raise SystemExit('nenhum olho andou pelo app nesta máquina ainda: rode “anda”')
        E = alcanca(M, a[1] if a[1:] else os.path.join(casa.raiz(), 'www')); print('da versão %s para esta · %d de %d lugares · %.1f s' % (M['versao'], len(E['telas']), len(M['lugares']), time.time() - t))
        for n, T in E['telas'].items(): print('  %s · %s' % (n, ' · '.join((['o desenho: ' + ', '.join(T['desenho'][:6])] if T.get('desenho') else []) + (['os botões: ' + ', '.join('“%s”' % b for b in T['botao'][:6])] if T.get('botao') else []))))
        for x in E['todas']: print('  O APP INTEIRO · ' + x)
        if E['ninguem']: print('  e mudou o que nenhuma tela do mapa usa: ' + ', '.join(E['ninguem'][:20]))
    elif a[:1] == ['anda']:
        import esboco, socket
        app, v = (a[1], str(json.load(open(os.path.join(a[1], 'version.json')))['v'])) if a[1:] else publicado(); k = socket.socket(); k.bind(('127.0.0.1', 0)); porta = k.getsockname()[1]; k.close(); esboco.serve(app, porta); t = time.time()
        try: novas, lidos = ((), ()) if a[1:] else do_app()
        except Exception as e: novas, lidos = (), (); print('  (sem o que o app contou: %s)' % str(e)[:120])
        try: M, E, erros, n = anda(app, porta, v, lambda x: print('  ' + x, flush=True), novas); apaga(lidos)
        finally: subprocess.run(['fuser', '-k', '%d/tcp' % porta], capture_output=True)      # o servidor que este passeio subiu sai com ele
        print('mapa vivo: %d lugares (versão %s) · o app abriu %d vezes em %.1f min · erros do app: %d · por olhar: %d' % (len(M['lugares']), v, n, (time.time() - t) / 60, len(erros), len(falta(M))))
    else: print(__doc__)
