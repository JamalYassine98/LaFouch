"""A CONFERIDORA DO CÓDIGO: um dos dois conferidores do Argus, o fiscal (dono 01/01 05:45). Ela compara o código com o circuito; o outro, o do app (setor_app), compara a tela com o aprovado. Ela lê duas coisas, o circuito
(work/esbocos/sessoes-potenciadas/circuito.txt, só na máquina do Claudinho) e o código, e NÃO USA NADA do Argus nem da Stella: funciona mesmo com os dois quebrados. O Claudinho a chama em toda mudança.
  A ORDEM   ideia nova → circuito → código (dono 01/01 05:35). A ideia entra primeiro na caixa dela (falta: …); só então o código abre; e só sai quando a caixa já diz como ficou
  A PORTA   na entrada (tools/status.py comeco): antes de eu mexer num arquivo, ela diz que páginas do Guia ler e me faz perguntas; só abre com a resposta certa (--sei "A: …"), e entrega tudo o que o circuito sabe dele
            na saída (tools/envia.py): arquivo mexido sem passar por ela, caixa que não foi relida, código que não abre, função repetida ou sem uso, chamada para o que não existe = não sai. O circuito nunca sai
  A TRANCA  o código da Stella, as telas dela no app, os livros, as fichas dos robôs e por onde o código sai (tools/envia.py, os robôs do GitHub que publicam) ficam trancados no computador: fora da porta ninguém escreve neles; o envio, ou o fim do trabalho, tranca de novo. E o git só aceita um commit com o selo
  A CASA    todo arquivo tem uma caixa que o explica, e a função sem caixa própria mora nela: "código: arquivo.*" (com a pasta na frente, se há outro com o mesmo nome). A função NOVA que outro arquivo usa tem de estar dita pelo nome
  A PROVA   antes de cada selo ela põe estragos de propósito, na memória: se não vê um, nenhum selo vale (enxerga)
  A TELA    o que o texto diz aparece no desenho e no Guia; senão o circuito não monta (na_tela), e --tela abre tudo de verdade
  conferidora.py                                   o circuito está em dia com o código? algo sumiu?
  conferidora.py --le <página…> · --onde <texto>   a página do Guia, inteira · onde mora uma coisa
  conferidora.py --mapa <arquivo | página.caixa | assunto>   tudo o que o circuito já sabe disso, de uma vez
  conferidora.py --enxerga                         ela prova que ainda enxerga: estragos de propósito, só na memória
  conferidora.py --sem-caixa                       o que existe no código, no app e na nuvem, e não tem lugar no circuito
  conferidora.py --textos                          o endereço velho escrito num texto: regras, robôs do GitHub, ferramentas, documentos e comentários
  conferidora.py --tela                            abre o circuito como o dono, no PC e no celular, e diz o que está errado na tela
  conferidora.py depois <arquivo…>                 o que falta para estes arquivos ganharem o selo
  conferidora.py --conferi <página…>               reli estas páginas ao lado do código de agora
  conferidora.py --guarda --saiu "página.caixa=onde ficou" --pagina "nome=dono hh:mm …"     a resposta sobre o que sumiu"""
import ast, builtins, collections, datetime, dis, functools, glob, hashlib, json, os, random, re, subprocess, sys, time, types, unicodedata
EU = os.path.abspath(__file__); RAIZ_ = EU.split(os.sep + os.path.join('work', 'stella') + os.sep)[0]; STELLA = os.path.join(RAIZ_, 'work', 'stella'); CIRCUITO = os.path.join(RAIZ_, 'work', 'esbocos', 'sessoes-potenciadas'); PORTA = os.path.join(CIRCUITO, 'porta.json')
TEM = os.path.exists(os.path.join(CIRCUITO, 'circuito.txt'))   # o circuito mora só na máquina do Claudinho: nas outras não há o que conferir, e a porta fica aberta
UMA_VEZ = functools.lru_cache(None)   # o que ela já leu nesta vez não lê de novo: só o arquivo que mudou
_LIDO = UMA_VEZ(lambda c: open(c, encoding='utf-8', errors='ignore').read())
EXT = ('py', 'js', 'json', 'jsonl', 'md', 'npz', 'mjs', 'yml', 'html', 'css', 'txt', 'rules')   # o fim de um nome de arquivo não é uma função
TELAS = ('functions', '../lafouch-app/src', '../lafouch-app/src/nucleo', '../lafouch-app/src/familias')   # a nuvem e o app: o que não é em Python
AVISOS = {}   # {página: o que mudou no código depois de ela ser conferida}: aparece no Guia
ERROS = []   # as páginas que apontam para um endereço que já não existe


def os_modulos():
    """o código da Stella: {módulo: os arquivos com esse nome}"""
    M = {}
    for d, _, fs in os.walk(STELLA):
        if '__pycache__' in d or os.sep + 'provas' in d: continue
        for f in fs:
            if f.endswith('.py'): M.setdefault(f[:-3], []).append(os.path.join(d, f))
    return M


def a_marca(t, nome):
    """a função inteira que a caixa cita (ou, se não é uma função, as linhas que falam dela): é ela que não pode mudar calada"""
    m = re.search(r'^([ \t]*)(?:async\s+)?def %s\b.*?(?=^\1(?:def|class)\s|\Z)' % re.escape(nome), t, re.S | re.M)
    return hashlib.sha1((m.group(0) if m else '\n'.join(l for l in t.split('\n') if re.search(r'\b%s\b' % re.escape(nome), l))).encode()).hexdigest()[:8]


def arruma():
    """ELA ARRUMA SOZINHA O QUE NÃO TEM RISCO: a função que mudou de arquivo SEM MUDAR por dentro ganha o endereço novo em toda caixa que a cita. Mudou por dentro, ou há duas iguais: ela só avisa. Roda antes de o circuito abrir (dono 31/12 14:27 e 01/01 02:37)"""
    ver = lambda n: json.load(open(os.path.join(CIRCUITO, n), encoding='utf-8')) if os.path.exists(os.path.join(CIRCUITO, n)) else {}
    E = ver('mapa.json').get('enderecos', {}); MARCA = {c: h for v in ver('conferido.json').values() for c, h in v.items() if not c.startswith('@')}; MOD = os_modulos(); TX = {m: '\n'.join(open(c, encoding='utf-8', errors='replace').read() for c in sorted(cs)) for m, cs in MOD.items()}
    fez, duvida = [], []; FORA = {os.path.splitext(x)[0] for d in ('functions', 'tools', 'lafouch-app/src', 'lafouch-app/src/nucleo') for r in [os.path.join(RAIZ_, *(['..'] if d.startswith('lafouch-app') else []), d)] if os.path.isdir(r) for x in os.listdir(r)}   # o que mora fora da Stella (a nuvem da loja, as ferramentas, o app) a conferência já olha
    for e in sorted(E):
        m, n = e.split('.', 1)
        if n in EXT or m not in TX and m in FORA: continue
        tem = lambda x: re.search(r'^[ \t]*(?:async\s+)?def %s\b' % re.escape(n), TX[x], re.M)
        if e not in MARCA or m in TX and re.search(r'\b%s\b' % re.escape(n), TX[m]): continue
        foi = [x for x in TX if tem(x)]; igual = [x for x in foi if a_marca(TX[x], n) == MARCA[e]]
        if len(igual) == 1: fez.append((e, igual[0] + '.' + n))
        elif foi: duvida.append('%s: há %s em %s, mas mudou por dentro: conferir' % (e, n, ', '.join(sorted(foi)[:4])))
    c = os.path.join(CIRCUITO, 'circuito.txt'); x = y = open(c, encoding='utf-8').read()
    for v, n in fez: y = re.sub(r'(?<![\w.])%s(?!\w)' % re.escape(v), n, y)
    if x != y: open(c, 'w', encoding='utf-8').write(y)
    for v, n in fez: print('ARRUMEI o endereço: %s → %s' % (v, n))
    return duvida


NAO_SEI = arruma() if TEM else []
MODULOS = os_modulos() if TEM else {}   # um .js com o nome de um .py (mesa, conversa): "mesa.entra" é do .py
if TEM: sys.path.insert(0, CIRCUITO); import quadros as Q
caixa = lambda x: Q.QUADROS[x.split('.')[0]]['pecas'][x.split('.')[1]]
dito = lambda o: dict(a.split('=', 1) for a in (sys.argv[n + 1] for n, a in enumerate(sys.argv) if a == o))   # o que se responde a ela na linha de comando: --saiu, --pagina, --ainda "nome=resposta"
onde = lambda p: ' · '.join(x for x in (p[6].get('onde'), p[6].get('nota')) if x)   # o endereço no código, e o que se anotou junto dele


@UMA_VEZ
def os_arquivos():
    """o endereço de cada arquivo do projeto e do app, como o git os conhece. Da pasta do app, só o que é do app: a Stella que há naquele ramo é velha"""
    return tuple(x for r in (RAIZ_, os.path.join(os.path.dirname(RAIZ_), 'lafouch-app')) if os.path.isdir(r) for x in subprocess.run(['git', '-C', r, 'ls-files', '-co', '--exclude-standard'], capture_output=True, text=True).stdout.split('\n') if x and 'obsoletos/' not in x and (r == RAIZ_ or not x.startswith('work/')) and os.path.exists(os.path.join(r, x)))


def conferencia(avisa=False, grava=True):
    """O CIRCUITO × O CÓDIGO (dono 31/12 14:21 e 14:27): cada caixa diz onde mora no código e quando foi conferida. Diz: o endereço que já não existe · A REVER, a página cujo código mudou depois de conferida (conferido.json guarda a marca de cada função) · o título repetido · o arquivo que nenhuma caixa cita. Tudo fica em conferencia.txt; avisa = só diz, sem parar · grava = False: só olha"""
    RAIZ = STELLA; MOD = os_modulos()
    REPO = RAIZ_; APP = os.path.join(os.path.dirname(REPO), 'lafouch-app'); MODX = {m: list(v) for m, v in MOD.items()}; import glob
    for pasta, ext in ((os.path.join(REPO, 'functions'), '.js'), (os.path.join(REPO, 'tools'), '.py'), (os.path.join(APP, 'src', 'nucleo'), '.js'), (os.path.join(APP, 'src'), '.js')):
        for f in sorted(glob.glob(os.path.join(pasta, '*' + ext))):
            m = os.path.basename(f)[:-len(ext)]
            if not m.startswith('teste-') and m not in MOD: MODX.setdefault(m, []).append(f)
    ONDE_PROCURAR = [REPO, os.path.join(REPO, 'work', 'stella'), *(os.path.join(REPO, 'work', 'stella', x) for x in ('central', 'cerebro', 'memoria', 'escola', 'robos/argus', 'base')), os.path.join(REPO, 'functions'),
                     os.path.join(REPO, '.github', 'workflows'), APP, os.path.join(APP, 'src'), os.path.join(APP, 'src', 'nucleo')]
    acha = lambda p: next((c for c in (os.path.join(r, p) for r in ONDE_PROCURAR) if os.path.exists(c)), None)
    def trecho(c, nome):   # o pedaço de um arquivo que fala de um nome: cada linha que o cita e o bloco que ela abre (as linhas seguintes, mais para dentro) — serve a .py, .js e .yml
        ls, out = le_(c).split('\n'), []
        for i, l in enumerate(ls):
            if re.search(r'(?<![\w-])%s(?![\w-])' % re.escape(nome), l):
                r = len(l) - len(l.lstrip()); out.append(l); j = i + 1
                while j < len(ls) and (not ls[j].strip() or len(ls[j]) - len(ls[j].lstrip()) > r): out.append(ls[j]); j += 1
        return hashlib.sha1('\n'.join(out).encode()).hexdigest()[:8]
    def marca_de(c):   # um arquivo: o conteúdo · uma pasta: os nomes e os tamanhos do que há nela
        if os.path.isdir(c): return hashlib.sha1(repr(sorted((os.path.relpath(os.path.join(d, f), c), os.path.getsize(os.path.join(d, f))) for d, _, fs in os.walk(c) if '__pycache__' not in d for f in fs)).encode()).hexdigest()[:8]
        return hashlib.sha1(open(c, 'rb').read()).hexdigest()[:8]
    txt = {}; le_ = lambda c: txt.setdefault(c, open(c, encoding='utf-8', errors='replace').read())
    L, ok, n, soltas, CITA, T, VELHAS, CAMINHOS, ERRO = [], [], 0, 0, {}, {}, [], {}, []
    for k, q in Q.QUADROS.items():
        sem, velho, some = [], [], []
        for i, p in q['pecas'].items():
            o = onde(p); n += 1
            if not o and not p[6].get('porta'): sem.append(i)   # a porta (a peça › que leva a uma página de dentro) não tem código a conferir
            if not p[6].get('visto') and not p[6].get('porta'): velho.append(i)
            some += ['%s: %s' % (i, x) for x in _casas()[1].get(k + '.' + i, ())]
            for mod, nome in re.findall(r'\b([a-z_]{3,})\.(_?[a-zA-Z][a-zA-Z_0-9]*)', o):
                if mod in MOD:
                    CITA.setdefault(k, set()).add((mod, nome))
                    if nome not in ('py', 'jsonl', 'json', 'md', 'npz', 'js', 'mjs', 'yml', 'html', 'css', 'txt', 'rules') and not any(re.search(r'\b%s\b' % re.escape(nome), le_(c)) for c in MOD[mod]): some.append('%s: %s.%s' % (i, mod, nome))
                elif mod in MODX: CITA.setdefault(k, set()).add((mod, nome))
            some += ['%s: %s (o arquivo não existe)' % (i, x) for x in dict.fromkeys(re.findall(r'(?<![\w/<>.*-])[\w./-]*[\w-]\.(?:pyw|py|mjs|js|yml|java|sh|bat|rules)\b(?![\w*])', o)) if not acha(x) and not any(('/' + y).endswith('/' + x.lstrip('./')) for y in os_arquivos())]
            cam = [m for m in re.finditer(r'[\w./-]+\.(?:js|mjs|yml|rules|md|pyw|sh|bat|py)\b|[\w-]+(?:/[\w.-]+)+', o) if acha(m.group(0).rstrip('.'))]
            for j, m in enumerate(cam):   # A MARCA FINA (31/12): "arquivo: nome · nome" → só os trechos desses nomes; o arquivo citado sem nome (ou uma pasta) continua inteiro ('*')
                c = m.group(0).rstrip('.'); f = acha(c); depois = o[m.end():cam[j + 1].start() if j + 1 < len(cam) else len(o)]
                itens = [x for x in re.split(r'\s*[·,]\s*', depois.strip().lstrip(':').strip()) if x] if depois.lstrip().startswith(':') and os.path.isfile(f) else []   # só vale lista de NOMES (um por item); frase escrita = o arquivo inteiro
                nomes = {x.rstrip('()') for x in itens if '.' not in x} if itens and all(re.fullmatch(r'[A-Za-z_][\w.-]{2,}(\(\))?', x) for x in itens) else set()
                nomes = nomes if nomes and all(re.search(r'(?<![\w-])%s(?![\w-])' % re.escape(w), le_(f)) for w in nomes) else set()
                CAMINHOS.setdefault(k, {}).setdefault(c, set()).update(nomes or {'*'})
            if k != 'cerebro' and not q.get('pai'): T.setdefault(re.sub(r'[^a-zà-ú ]', '', p[3].lower().split(' · ')[0]).strip(), set()).add(k)
        VELHAS += ['%s: %s' % (k, r[0]) for r in q.get('regioes', ()) if re.search(r'COMO (TEM DE )?FICA|· hoje|FALHA HOJE|JÁ FOI FEITO', r[0])]
        solta = [i for i, p_ in q['pecas'].items() if not p_[6].get('porta') and not any(i in l[:2] for l in q['ligacoes'])] if len(q['pecas']) > 1 and not q.get('indice') else []; soltas += len(solta)   # caixa solta: nenhuma linha chega nem sai (dono 31/12 13:43: é fluxograma)
        if not velho:
            ok.append(k)
            if sem or some or solta: ERRO.append((k, sem + some + ['solta: ' + i for i in solta]))
        L.append('%-12s %3d peças · sem endereço %3d · sem "visto" %3d · caixas soltas %2d · endereço que não existe: %s' % (k, len(q['pecas']), len(sem), len(velho), len(solta), ', '.join(some) or '—'))
    ERROS[:] = ERRO
    assert avisa or not ERRO, 'PÁGINA CONFERIDA COM ENDEREÇO ERRADO OU CAIXA SOLTA:\n' + '\n'.join('%s: %s' % (k, ' · '.join(x)) for k, x in ERRO)
    marca = lambda mod, nome: a_marca('\n'.join(le_(c) for c in sorted(MODX[mod])), nome)
    arq = os.path.join(CIRCUITO, 'conferido.json'); M = json.load(open(arq, encoding='utf-8')) if os.path.exists(arq) else {}
    CASA = {}; [CASA.setdefault(casa_de(f).split('.')[0], {}).update({f.split('work/stella/')[-1][:-3] + '.*': o_resto(f)}) for f in sorted([os.path.relpath(c, RAIZ_).replace(os.sep, '/') for cs in MODULOS.values() for c in cs] + do_codigo([d for d in TELAS[:2] if os.path.isdir(os.path.join(RAIZ_, d))])) if casa_de(f)]
    agora = {k: {**CASA.get(k, {}), **{'%s.%s' % c: marca(*c) for c in sorted(CITA.get(k, ()))}, **{'@' + c + ('' if n_ == '*' else '#' + n_): (marca_de(acha(c)) if n_ == '*' else trecho(acha(c), n_)) for c, ns in sorted(CAMINHOS.get(k, {}).items()) for n_ in sorted(['*'] if '*' in ns else ns)}} for k in Q.QUADROS}
    relidas = (' '.join(sys.argv) + ' --').split(' --conferi ')[-1].split(' --')[0].split() * ('--conferi' in sys.argv); velhas = [x for k in relidas for x in por_confirmar(k, M.get(k, {}), agora[k], dito('--ainda'))]
    assert not velhas, 'O CÓDIGO MUDOU, E A PÁGINA AINDA DIZ ISTO:\n  ' + '\n  '.join(velhas) + '\nOlhe o código de cada uma. Já foi feito: tire a linha da caixa. Ainda está assim: --ainda "página.caixa=o que viu, e onde"'
    for k in relidas: M[k] = agora[k]   # o quadro que acabo de conferir (ou de reler) ganha a marca de hoje
    for k in ok: M.setdefault(k, {})   # a página sem marca ninguém leu: entra como não relida (dono 01/01 16:04)
    for k in M:
        for c in [c for c in M[k] if c.startswith('@') and c not in agora.get(k, {}) and any(x.startswith(c + '#') for x in agora.get(k, {}))]: del M[k][c]   # a marca do arquivo inteiro deu lugar às marcas finas dele
        for c in [c for c in M[k] if k in agora and c not in agora[k]]: del M[k][c]   # o que o quadro deixou de citar (a peça mudou de página, ou saiu) não tem mais o que vigiar
        for c, h in agora.get(k, {}).items(): M[k].setdefault(c, 'não relida')   # o endereço novo numa caixa também: só conta depois de lido; o que já tinha marca fica como estava
    if grava: json.dump(M, open(arq, 'w', encoding='utf-8'), ensure_ascii=False, indent=1, sort_keys=True)
    AVISOS.update({k: [c for c, h in sorted(v.items()) if agora.get(k, {}).get(c) != h] for k, v in M.items() if k in Q.QUADROS and any(agora[k].get(c) != h for c, h in v.items())})
    rever = ['%s: %s' % (k, ', '.join(c for c, h in sorted(v.items()) if agora.get(k, {}).get(c) != h)) for k, v in sorted(M.items()) if k in Q.QUADROS and any(agora[k].get(c) != h for c, h in v.items())]
    rep_ = sorted(('%s: %s' % (t, ', '.join(sorted(v))) for t, v in T.items() if len(v) > 1 and len(t) > 3), key=lambda x: -x.count(','))
    corta = ['%s › %s (%s)' % (k, i, p[3]) for k, q in Q.QUADROS.items() for i, p in q['pecas'].items() if p[4] and re.search(r'([:,]|(^|\s)(e|de|da|do|que|com|a|o))$', str(p[4][-1]).strip())]; assert not corta, 'FRASE CORTADA NO MEIO: ' + ' · '.join(corta)   # a caixa diz a coisa inteira (31/12: a máquina que encurtou os textos deixou 13 assim, e ninguém via)
    fora = [c for c in sorted(os.path.relpath(c, RAIZ).replace(os.sep, '/') for m_, cs in MOD.items() if m_ != '__init__' for c in cs) if not caixas_de('work/stella/' + c)]
    so_end = [k for k in ok if any('só o endereço' in str(p[6].get('visto')) for p in Q.QUADROS[k]['pecas'].values())]
    cab = ('PÁGINA CONFERIDA COM ENDEREÇO QUE JÁ NÃO EXISTE, OU CAIXA SOLTA: %s\n' % ' · '.join('%s (%d)' % (k, len(x)) for k, x in ERRO) if ERRO else '') + ('A REVER (o código mudou depois de conferido): %s\n' % ' · '.join(rever) if rever else '') + ('RELIDOS POR DENTRO: %d · SÓ COM O ENDEREÇO LIGADO (falta reler o texto da caixa): %d · ' % (len(ok) - len(so_end), len(so_end))) + 'conferidos: %d de %d páginas = %d quadros + %d páginas de dentro deles (%s) · %d peças · caixas soltas: %d · títulos em mais de um quadro: %d · arquivos de código que nenhuma peça cita: %d de %d' % (len(ok), len(Q.QUADROS), sum(not q.get('pai') for q in Q.QUADROS.values()), sum(bool(q.get('pai')) for q in Q.QUADROS.values()), ', '.join(ok) or 'nenhum', n, soltas, len(rep_), len(fora), sum(map(len, MOD.values())))
    if grava: open(os.path.join(CIRCUITO, 'conferencia.txt'), 'w', encoding='utf-8').write('\n'.join([cab, '', *L, '', 'A REVER (o código mudou depois de conferido):', *(rever or ['nada']), '', 'PODE ESTAR VELHO (áreas "hoje", "como fica", "já foi feito"):', *VELHAS, '', 'O MESMO TÍTULO EM MAIS DE UM QUADRO:', *rep_, '', 'QUEM MAIS USA (o mesmo código em mais de uma página: mexer nele mexe em todas):', *('%s: %s' % (e, ' '.join(c)) for e, c in sorted(quem_usa().items(), key=lambda x: -len(x[1])) if len({x.split('.')[0] for x in c}) > 1), '', 'NÃO SEI PARA ONDE FOI (o endereço mudou, e a função também):', *(NAO_SEI or ['nada']), '', 'ARQUIVOS SEM PEÇA:', *fora]) + '\n'); return cab

def as_fichas():
    """a ficha do robô é o lugar de verdade: mudou, a página dele é revista e ganha a marca nova"""
    S = []
    for k, q in Q.QUADROS.items():
        if q.get('ficha'):
            r, m = q['ficha']; agora = hashlib.sha1(open(os.path.join(STELLA, 'robos', r, 'identidade', 'PERSONALIDADE-%s.md' % r.upper()), 'rb').read()).hexdigest()[:8]
            if agora != m: S.append('a ficha do %s mudou (%s, e o quadro "%s" foi feito com a %s): reveja o quadro em quadros.py' % (r, agora, k, m))
    return S
def frase(p):
    """o que a caixa diz, inteiro: a frase do desenho e o que só o Guia mostra"""
    return '. '.join(x.rstrip('.') if n < len(p[6].get('mais', ())) else x for n, x in enumerate([x[:1].upper() + x[1:] if n else x for n, x in enumerate([*p[4], *p[6].get('mais', ())])]))


def onde_mora(alvo):
    """ONDE MORA um arquivo, uma função ou um assunto: as caixas que falam dele. Busca pela palavra, de propósito: achar pelo sentido é ofício da bibliotecária"""
    print('\nONDE MORA "%s":' % alvo)
    for k, q in Q.QUADROS.items():
        for i, p in q['pecas'].items():
            if k != 'cerebro' and alvo.lower() in ' '.join(map(str, [p[3], frase(p), onde(p), *p[6].values()])).lower(): print('  %s.%s · %s · %s · conferido %s%s' % (k, i, p[3], onde(p) or 'sem endereço', p[6].get('visto') or 'NÃO', ''.join('\n      defeito: ' + x for x in p[6].get('defeito', ()))))
def o_resto(f):
    """do arquivo, o que nenhuma caixa cita pelo nome: é o que a casa dele explica → a marca. O que ele traz dos outros não conta"""
    t = _LIDO(os.path.join(RAIZ_, f)); L = t.split('\n'); diz = ' '.join(onde(caixa(x)) for x in caixas_de(f))
    if f.endswith(PY): B = [(getattr(n, 'name', ''), '\n'.join(L[n.lineno - 1:n.end_lineno])) for n in _LE(t).body if not isinstance(n, (ast.Import, ast.ImportFrom))]
    else: M = [*FUNCAO_JS.finditer(t)]; B = [('', t[:M[0].start()] if M else t)] + [(m.group(1) or m.group(2), t[m.start():x.start() if x else len(t)]) for m, x in zip(M, [*M[1:], None])]
    return hashlib.sha1('\n'.join(x for n, x in B if not (n and re.search(r'(?<!\w)%s(?!\w)' % re.escape(n), diz))).encode()).hexdigest()[:8]


def quem_usa():
    """QUEM MAIS USA: {o endereço no código: as caixas que o citam}. Mexer nele mexe em todas elas"""
    U = {}
    for k, q in Q.QUADROS.items():
        for i, p in q['pecas'].items():
            for m, n in dict.fromkeys(re.findall(r'\b([a-z_]{3,})\.(_?[a-zA-Z]\w*)', onde(p))):
                if k != 'cerebro' and n not in EXT: U.setdefault(m + '.' + n, []).append(k + '.' + i)
    return U


def o_mapa():
    """o que o circuito tem agora: as caixas (o texto e o endereço), os endereços do código, as ligações e as páginas"""
    P = {k + '.' + i: '%s: %s | %s' % (p[3], frase(p), onde(p)) for k, q in Q.QUADROS.items() if k != 'cerebro' for i, p in q['pecas'].items()}
    E = {}; [E.setdefault('.'.join(t), n) for n, x in P.items() for t in re.findall(r'\b([a-zA-Z_]\w*)\.([a-zA-Z_]\w*)', x.rsplit(' | ', 1)[1])]
    return {'pecas': P, 'enderecos': E, 'ligacoes': {'%s.%s>%s.%s' % (k, l[0], k, l[1]): l[2] for k, q in Q.QUADROS.items() if k != 'cerebro' for l in q.get('ligacoes') or ()}, 'paginas': {k: len(q['pecas']) for k, q in Q.QUADROS.items() if k != 'cerebro'}}


def o_que_sumiu(V, A, ditos=(), paginas=()):
    """V = o mapa de antes · A = o de agora → o que sumiu e ninguém disse onde ficou: caixa, endereço, ligação ou página (a página só nasce, some ou se parte com a palavra do dono)"""
    import glob
    P, SAI = A['pecas'], {n: d['ficou'] for n, d in V['sairam'].items()}; SAI.update(ditos); NOMES = {e.split('.')[1] for e in A['enderecos']} | {w for x in P.values() for w in re.findall(r'\w+', x.rsplit(' | ', 1)[1])}
    COD = {os.path.basename(f)[:-3]: f for f in glob.glob(os.path.join(STELLA, '**', '*.py'), recursive=True)}
    vive = lambda e: e.split('.')[0] in COD and re.search(r'\b%s\b' % re.escape(e.split('.')[1]), open(COD[e.split('.')[0]], encoding='utf-8', errors='ignore').read())
    def ficou(n, v=()): return n if n in P else ficou(SAI[n], (*v, n)) if n in SAI and n not in v else None   # a caixa, onde quer que esteja hoje (None: saiu com um motivo, ou ninguém disse)
    porta = {(k + '.' + a, p[5] + '.' + str((p[6] if len(p) > 6 else {}).get('em'))) for k, q in Q.QUADROS.items() for l in q.get('ligacoes') or () for a, i in [l[:2]] for p in [q['pecas'].get(i)] if p and p[5]}
    S = ['a caixa %s — %s' % (n, x) for n, x in V['pecas'].items() if n not in P and n not in SAI] + ['o endereço %s (estava em %s)' % (e, n) for e, n in V['enderecos'].items() if e.split('.')[1] not in NOMES and e not in SAI and vive(e)]
    for l, t_ in V.get('ligacoes', {}).items():
        a, b = (ficou(x) for x in l.split('>'))
        if a and b and a != b and l not in SAI and '%s>%s' % (a, b) not in A['ligacoes'] and (a, b) not in porta: S.append('a ligação %s → %s%s' % (a, b, ' ("%s")' % t_ if t_ else ''))
    G = V.get('paginas'); sumiu = [g for g in G or () if g not in A['paginas'] and g not in paginas]
    for g in A['paginas']:
        if G is not None and g not in G and g not in paginas:
            de = {}; [de.__setitem__(n.split('.')[0], de.get(n.split('.')[0], 0) + 1) for n in V['pecas'] for i in [n.split('.')[1]] if SAI.get(n) == g + '.' + i or n not in P and P.get(g + '.' + i, '').split(': ')[0] == V['pecas'][n].split(': ')[0]]   # a mesma caixa (o nome e o título), noutra página
            S.append('a página %s NASCEU%s' % (g, ', com caixas que eram de ' + ' e '.join('%s (%d)' % x for x in sorted(de.items(), key=lambda x: -x[1])) + ': é um corte' if de else ''))
    return S + ['a página %s SUMIU (tinha %d caixas)' % (g, G[g]) for g in sumiu]


def nada_some(avisa=False):
    """NADA SOME CALADO (dono 31/12 19:39 e 01/01 02:37): mapa.json guarda o que o circuito tinha; sumiu uma caixa, um endereço ou uma ligação, ou nasceu ou sumiu uma página, nada sai até alguém dizer onde aquilo ficou (--saiu, --pagina), e a resposta fica guardada com o texto inteiro. avisa = só diz, sem gravar"""
    arq = os.path.join(CIRCUITO, 'mapa.json'); V = json.load(open(arq, encoding='utf-8')) if os.path.exists(arq) else {'pecas': {}, 'enderecos': {}, 'sairam': {}}; A = o_mapa(); P = A['pecas']
    ditos, paginas = dito('--saiu'), dito('--pagina')
    for n, d in ditos.items():
        assert n in V['pecas'] or n in V['enderecos'] or n in V.get('ligacoes', ()), '--saiu: "%s" não estava no mapa' % n; assert d in P or d.startswith('porque ') and len(d) > 15, '--saiu: "%s" não é uma peça de hoje, nem um motivo ("porque …")' % d
    for g, d in paginas.items(): assert re.match(r'dono \d\d:\d\d ', d), '--pagina: a página só nasce, some ou se parte com a palavra dele: "%s=dono hh:mm …"' % g
    sem = o_que_sumiu(V, A, ditos, paginas)
    if avisa: return sem
    assert not sem, 'A AJUDANTE PAROU: %d coisas sumiram ou mudaram, e ninguém disse onde ficaram:\n%s\nDiga com --saiu "nome=quadro.peca", --saiu "nome=porque …" ou --pagina "nome=dono hh:mm …"' % (len(sem), '\n'.join(sem))
    for n, x in P.items():
        a = V['pecas'].get(n)
        if a and a != x and len(x.split(' | ')[0]) < .7 * len(a.split(' | ')[0]): print('O TEXTO ENCOLHEU em %s\n   era: %s\n   é:   %s' % (n, a, x))
    junto = [l for l in V.get('ligacoes', {}) if any(ditos.get(x, '').startswith('porque ') for x in l.split('>'))]
    if junto: print('COM AS CAIXAS QUE SAÍRAM, saíram estas ligações (as vizinhas continuam ligadas?): ' + ' · '.join(junto))
    for n, d in ditos.items(): V['sairam'][n] = {'ficou': d, 'era': V['pecas'].get(n) or V['enderecos'].get(n) or 'a ligação' + (' "%s"' % V['ligacoes'][n] if V['ligacoes'][n] else '')}
    for g, d in paginas.items(): V['sairam'][g] = {'ficou': d, 'era': 'a página, com %d caixas' % (V.get('paginas') or {}).get(g, 0)}
    json.dump({**A, 'sairam': V['sairam']}, open(arq, 'w', encoding='utf-8'), ensure_ascii=False, indent=1, sort_keys=True)


# ---------- A PORTA (dono 01/01 03:29)
def _porta(J=None):
    if J is not None: json.dump(J, open(PORTA, 'w', encoding='utf-8'), ensure_ascii=False, indent=1); return J
    return json.load(open(PORTA, encoding='utf-8')) if os.path.exists(PORTA) else {'abertas': {}, 'selos': {}, 'tentou': {}}


CADERNO = os.environ.get('LF_CADERNO', '/home/claude/guardado/caderno.md')   # as frases do dono, com a hora: "- 01/01 15:52 · DELE: …". Só nesta máquina: o projeto é público
PY = ('.py', '.pyw')   # o escudinho do PC (stella.pyw) também é Python
GUARDA = re.compile(r'(work/stella/.*(\.(pyw?|m?js|sh|bat|ps1)|/Dockerfile)|work/stella/(escola/intelecto/base|memoria/conhecimentos)/.*\.(md|txt|jsonl?)|work/stella/(.*/)?identidade/[^/]*\.md|functions/[^/]*\.js|\.\./lafouch-app/src/.*\.js|firestore[^/]*\.rules|(\.\./lafouch-app/)?(tools/[^/]+\.(py|m?js|sh)|\.github/workflows/[^/]+\.yml))$')


def _telas(troca=()):
    """{o arquivo: o texto}, das telas do app e das funções da nuvem, sem os testes. troca: como em _arvores"""
    troca = {os.path.join(RAIZ_, f): x for f, x in dict(troca).items() if f.endswith('.js')}; L = {os.path.join(RAIZ_, d, x) for d in TELAS if os.path.isdir(os.path.join(RAIZ_, d)) for x in os.listdir(os.path.join(RAIZ_, d)) if x.endswith('.js') and not (d == 'functions' and x.startswith('teste-'))} | set(troca)
    return {c: troca[c] if c in troca else _LIDO(c) for c in sorted(L)}


@UMA_VEZ
def e_dela(f):
    """esta tela do app, ou esta função da nuvem, é da Stella? O título dela, na primeira linha, diz o nome dela ou o de um robô"""
    a = os.path.join(RAIZ_, f); return os.path.exists(a) and bool(re.search(r'stella|argus|\b(elia|semp)\b|titan|lulinet|robôs|laboratório', next((l for l in _LIDO(a).split('\n') if l.strip()), ''), re.I))


def do_codigo(fs):
    """destes arquivos ou pastas, o que o circuito explica e ela guarda: o código da Stella inteira, com o Argus dentro · os livros dela · as fichas dos robôs · e, da nuvem e do app, só o que é dela (o que tem caixa, ou diz o nome dela no título) → os caminhos, a partir da raiz do projeto"""
    R = []
    for f in fs:
        a = f if os.path.isabs(f) else os.path.join(RAIZ_, f); T = [os.path.join(d, x) for d, _, xs in os.walk(a) for x in xs] if os.path.isdir(a) else [a]; R += [os.path.relpath(x, RAIZ_).replace(os.sep, '/') for x in T]
    return sorted({f for f in R if GUARDA.match(f) and not re.search(r'/(provas|__pycache__|obsoletos)/|^functions/teste-', f) and (not f.startswith(('functions/', '../', 'tools/', '.github/')) or caixas_de(f) or ('/src/' in f or f.startswith('functions/')) and e_dela(f))})   # a loja tem a conferência do Argus; das ferramentas e dos robôs do GitHub, só por onde o código sai: os que têm caixa


@UMA_VEZ
def caixas_de(f):
    """as caixas que explicam este arquivo → ['página.caixa']. O livro é explicado também por quem cita a pasta dele; o código, só se a caixa cita a pasta inteira ("estudos/")"""
    m, nome, fim = os.path.splitext(os.path.basename(f))[0], re.escape(os.path.basename(f)), re.escape('/'.join(f.split('/')[-2:])); dois = len(MODULOS.get(m, ())) > 1 and f.endswith('.py') and os.path.exists(os.path.join(RAIZ_, f)); so = '(?=(?:%s)\\b)' % '|'.join({'0', *(x for a in re.findall(r'^(?:(?:async )?def|class) (\w+)|^(\w+)(?:, \w+)* = ', open(os.path.join(RAIZ_, f), encoding='utf-8').read(), re.M) for x in a if x)}) if dois else ''   # dois arquivos com o mesmo nome: "estudo.conta" é do que tem a função
    E = re.compile((r'(?<![\w/.])%s\.%s(?!(?:%s)\b)\w|' % (re.escape(m), so, '|'.join(('pyw', *(e for e in EXT if not f.endswith('.' + e))))) if f.endswith('.py') or m not in MODULOS and not f.endswith('.pyw') else '') + r'%s|(?<![\w/])%s' % (fim, nome))
    rel, pasta = f.split('work/stella/')[-1], re.compile(r'[\w-]+(?:/[\w.-]+)*/(?=[\s,;·)]|$)' if f.endswith(('.py', '.js', '.rules')) else r'[\w-]+(?:/[\w.-]+)+/?'); da_pasta = lambda o: any(rel.startswith(x.rstrip('/.') + '/') for x in pasta.findall(o))
    casa = _casas()[0].get(f, ()); return [k + '.' + i for k, q in Q.QUADROS.items() if k != 'cerebro' for i, p in q['pecas'].items() for o in [onde(p)] if m in o and E.search(o) or '/' in o and da_pasta(o) or k + '.' + i in casa]


@UMA_VEZ
def _casas():
    """a caixa que diz "arquivo.*" é A CASA dele no circuito (com a pasta na frente, se há outro com o mesmo nome) → ({o arquivo: as caixas}, {a caixa: o que não aponta para um arquivo só})"""
    F = [os.path.relpath(c, RAIZ_).replace(os.sep, '/') for cs in MODULOS.values() for c in cs] + [os.path.relpath(c, RAIZ_).replace(os.sep, '/') for c in _telas()]; R, ruim = {}, {}
    for x, o in ((k + '.' + i, onde(p)) for k, q in Q.QUADROS.items() if k != 'cerebro' for i, p in q['pecas'].items()):
        for n in re.findall(r'(?<![\w/.-])([\w/-]+)\.\*', o):
            f = [f for f in F if ('/' + f[:-3]).endswith('/' + n)]
            if len(f) == 1: R.setdefault(f[0], []).append(x)
            if len(f) != 1 or len(R[f[0]]) > 1: ruim.setdefault(x, []).append('%s.* (%s)' % (n, 'a casa dele já é %s' % R[f[0]][0] if len(f) == 1 else '%d arquivos com esse nome' % len(f)))
    return R, ruim


@UMA_VEZ
def casa_de(f):
    """A CASA DO ARQUIVO (_casas), ou a única caixa que fala dele. É dela toda função que não tem caixa própria → 'página.caixa', ou None"""
    T, C = _casas()[0].get(f, []), caixas_de(f); return T[0] if T else C[0] if len(C) == 1 else None


# ---------- A TRANCA (dono 01/01 05:27): o arquivo fica trancado no próprio computador (chattr +i). Escrever, apagar ou trocar não funciona, por ferramenta
# nenhuma. Só a porta destranca, e só os arquivos daquele trabalho; o envio tranca de novo
def _chave(fs, sinal):
    fs = [os.path.join(RAIZ_, f) for f in fs if os.path.exists(os.path.join(RAIZ_, f))]
    for n in range(0, len(fs), 200): subprocess.run(['chattr', sinal + 'i', *fs[n:n + 200]], capture_output=True)


def destrancados():
    """dos arquivos que ela guarda, os que estão sem tranca agora"""
    F = do_codigo([d for d in ('work/stella', 'functions', 'tools', '.github/workflows', *('../lafouch-app/' + x for x in ('src', 'tools', '.github/workflows'))) if os.path.isdir(os.path.join(RAIZ_, d))] + [x for x in os.listdir(RAIZ_) if x.endswith('.rules')]) if TEM else []; S = set()
    for n in range(0, len(F), 200):
        for l in subprocess.run(['lsattr', '-d', *(os.path.join(RAIZ_, f) for f in F[n:n + 200])], capture_output=True, text=True).stdout.split('\n'):
            a, _, x = l.partition(' ')
            if x and 'i' not in a: S.add(os.path.relpath(x.strip(), RAIZ_).replace(os.sep, '/'))
    return sorted(S)


def tranca():
    """tranca tudo o que não está com a porta aberta, e põe o gancho no git (GANCHO) → o que estava sem tranca, sem ter passado por ela"""
    J = _porta(); S = [f for f in destrancados() if f not in J['abertas']]; _chave(S, '+')
    g = os.path.join(RAIZ_, '.git', 'hooks', 'pre-commit')   # a pasta do app é do mesmo projeto: um gancho só serve às duas
    if TEM and os.path.isdir(os.path.dirname(g)) and (not os.path.exists(g) or open(g, encoding='utf-8').read() != GANCHO): open(g, 'w', encoding='utf-8').write(GANCHO); os.chmod(g, 0o755)
    return S


def para_o_git(raiz, ponta):
    """o que chegou do GitHub também precisa entrar: destranca só o que muda entre aqui e lá, e o que está mudado aqui (o git o guarda e o devolve na junção); quem chama tranca de novo depois (tranca)"""
    if TEM: _chave(do_codigo([os.path.join(os.path.abspath(raiz), f) for x in (['HEAD', ponta], ['HEAD']) for f in subprocess.run(['git', '-C', raiz, 'diff', '--name-only', *x], capture_output=True, text=True).stdout.split('\n') if f]), '-')


def fecha():
    """O TRABALHO ACABOU: fecha o arquivo que ficou igual, e o que mudou e já tem o selo do que é agora. O que mudou e ainda não tem selo continua aberto, e é dito"""
    J = _porta(); mudou = lambda f: subprocess.run(['git', '-C', os.path.dirname(os.path.join(RAIZ_, f)), 'status', '--porcelain', '--', os.path.basename(f)], capture_output=True, text=True).stdout.strip()
    for f in list(J['abertas']):
        if not mudou(f): J['abertas'].pop(f); J['selos'].pop(f, None)
        elif J['selos'].get(f) == _sha(f): J['abertas'].pop(f)
    _porta(J); tranca(); return sorted(J['abertas'])


def a_fazer(c):
    """o que esta caixa diz que ainda vai mudar: está errado, falta, ou tem que ir para outro lugar. É por aqui que uma ideia entra no circuito, antes de virar código"""
    k, _, i = c.partition('.'); p = Q.QUADROS.get(k, {'pecas': {}})['pecas'].get(i); return [*p[6].get('defeito', ()), *p[6].get('faltam', ()), *([p[6]['ir']] if p[6].get('ir') else ())] if p else []


def _palavras(t): return {x for x in re.findall(r'[a-z0-9]{4,}', ''.join(c for c in unicodedata.normalize('NFD', t.lower()) if unicodedata.category(c) != 'Mn'))}


def perguntas(assunto, F, vez=0):
    """o que ela me pergunta antes de abrir → [(a letra, a pergunta, a resposta que está no circuito)]. Mudam a cada tentativa: decorar não serve"""
    C = sorted({c for f in F for c in caixas_de(f)}); P = sorted({c.split('.')[0] for c in C}); r = random.Random('%s|%s|%d' % (assunto, F, vez)); cx = lambda c: Q.QUADROS[c.split('.')[0]]['pecas'][c.split('.')[1]]; nome = lambda c: '%s › %s' % (Q.QUADROS[c.split('.')[0]]['titulo'].split(' · ')[0], cx(c)[3])
    R = [('A', 'em que páginas do circuito esse código aparece? (os nomes, todos)', P)]
    W = [(c, a, b[0]) for c in C for a, *b in cx(c)[6].get('quando', ()) if b]; X = [(c, x) for c in C for t in ('defeito', 'decisao') for x in cx(c)[6].get(t, ())]
    if W: c, a, b = r.choice(W); R.append(('B', 'em %s: o que acontece quando %s?' % (nome(c), a), b))
    if X: c, x = r.choice(X); R.append(('C', 'em %s: o que já se sabe que está errado, ou que o dono já decidiu?' % nome(c), x))
    return R


def entrega(alvos):
    """O MAPA DO ASSUNTO, NA MINHA MESA (31/12 14:21: como a bibliotecária põe as fichas na mesa do Intelecto, ela põe as caixas na minha): de cada arquivo, ou de um assunto em palavras, tudo o que o circuito já sabe → as linhas"""
    U, R = quem_usa(), []; cx = lambda c: Q.QUADROS[c.split('.')[0]]['pecas'][c.split('.')[1]]; TODAS = [k + '.' + i for k, q in Q.QUADROS.items() if k != 'cerebro' for i in q['pecas']]
    for a in alvos:
        arq = bool(GUARDA.search(a)); m = os.path.splitext(os.path.basename(a))[0]; w = _palavras(a)
        C = caixas_de(a) if arq else [a] if a in TODAS else [c for c in TODAS if w and len(w & _palavras(cx(c)[3] + ' ' + ' '.join(map(str, [frase(cx(c)), *cx(c)[6].values()])))) == len(w)]
        R += ['', 'O QUE O CIRCUITO SABE DE %s · %d caixas: %s' % (a, len(C), ' · '.join('%s (%s)' % (c, cx(c)[3].strip('› ')) for c in C[:14]) + (' …' if len(C) > 14 else '') or 'nenhuma: falta a caixa dele')]
        for nome, campo in (('ESTÁ ERRADO', 'defeito'), ('O DONO DECIDIU', 'decisao'), ('FALTA', 'faltam'), ('CUIDADO', 'cuidado')): R += ['  %s · %s: %s' % (nome, c, x) for c in C for x in cx(c)[6].get(campo, ())]
        R += ['  TEM QUE IR · ' + x for x in dict.fromkeys(x for c in C for x in (cx(c)[6].get('ir') or '').split(' · ') if x and (not arq or x.startswith(m + '.')))]
        R += ['  QUEM MAIS USA · %s: %s' % (n, ' '.join(cs)) for n, cs in sorted(U.items()) if arq and n.startswith(m + '.') and len({x.split('.')[0] for x in cs}) > 1]
    return R


def antes(assunto, arquivos, respostas=()):
    """ANTES DE MEXER → (abriu?, o que ela diz)"""
    F = do_codigo(arquivos) if TEM else []; J = _porta() if F else {}; fechadas = [f for f in F if J['abertas'].get(f, {}).get('assunto') != assunto]   # outro trabalho, outra ideia: passa pela porta de novo
    if not fechadas: _chave([f for f in F if J['selos'].get(f) != _sha(f)], '-'); return True, ''   # a volta ao mesmo trabalho: abre o que uma recusa trancou
    ch = ' '.join(fechadas); vez = J['tentou'].get(ch, 0); PG = perguntas(assunto, fechadas, vez); sem = [f for f in fechadas if not caixas_de(f)]; S = {a.strip().upper()[:1]: b for a, _, b in (x.partition(':') for x in respostas)}; erro = []
    for l, p, certo in PG:
        if l not in S: erro.append('falta responder %s' % l); continue
        if isinstance(certo, list):
            disse = {x for x in re.findall(r'[\w-]+', S[l]) if x in Q.QUADROS}; falta = sorted(set(certo) - disse); demais = sorted(disse - set(certo)); erro += ['%s: esqueceu %s' % (l, ', '.join(falta))] * bool(falta) + ['%s: não é de %s' % (l, ', '.join(demais))] * bool(demais)
        else:
            c, d = _palavras(certo), _palavras(S[l])
            if len(c & d) < .5 * len(c): erro.append('%s: não é isso' % l)
    minhas = {c for f in fechadas for c in caixas_de(f)}; disse = re.findall(r'\w+\.\w+', S.get('D', '')); ideia = {c: a_fazer(c) for c in disse if a_fazer(c) and (c in minhas or not minhas)}   # IDEIA -> CIRCUITO -> CÓDIGO (dono 01/01 05:35)
    if not ideia: erro.append('D: ' + ('%s não diz nada do que vai mudar, ou não é caixa destes arquivos. A ideia entra primeiro lá (falta: …), e só depois no código' % ', '.join(disse) if disse else 'falta responder D'))
    hora = re.search(r'\d\d/\d\d \d\d:\d\d', S.get('D', '')); frases = [l for l in (_LIDO(CADERNO).split('\n') if os.path.exists(CADERNO) else ()) if hora and l.startswith('- %s · DELE' % hora.group(0))]   # o pedido é a frase dele, e não o meu resumo (dono 01/01 15:52)
    if not frases: erro.append('D: falta a hora da frase do dono, como está no caderno (dd/mm hh:mm)')
    citam = {n for c in ideia for n in re.findall(r'\b\w+\.\w+', onde(caixa(c))) if n.split('.')[1] not in (*EXT, 'pyw')}   # e só se abre o que as caixas do pedido explicam, ou o que usa o que elas citam
    erro += ['o dono não pediu %s: nenhuma caixa deste pedido o explica' % f for f in fechadas if ideia and caixas_de(f) and not set(caixas_de(f)) & set(ideia) and not (os.path.exists(os.path.join(RAIZ_, f)) and any(re.search(r'\b%s\b' % re.escape(n), _LIDO(os.path.join(RAIZ_, f))) for n in citam))]
    if not erro:
        for f in fechadas: J['selos'].pop(f, None); J['abertas'][f] = {'ideia': ideia, 'quando': time.strftime('%d/%m %H:%M'), 'assunto': assunto, 'dono': frases[0][2:], 'caixas': caixas_de(f)}
        J['tentou'].pop(ch, None); _porta(J); tranca(); _chave(fechadas, '-'); return True, 'A CONFERIDORA ABRIU: %s%s' % (', '.join(os.path.basename(f) for f in fechadas), '\n  sem caixa no circuito, e sai só com a dela escrita: ' + ', '.join(sem) if sem else '') + '\n'.join(['\n  O DONO DISSE · ' + frases[0][2:], *entrega(fechadas), *('  A REGRA DO PROJETO QUE FALA DISTO · ' + l.strip()[:300] for l in _LIDO(os.path.join(RAIZ_, 'CLAUDE.md')).split('\n') if len(_palavras(l) & _palavras(' '.join([assunto, *(x for v in ideia.values() for x in v)]))) >= 3)])
    _chave(fechadas, '+')   # recusou, tranca na hora, mesmo o que outro trabalho tinha aberto (dono 01/01 16:07)
    if respostas: J['tentou'][ch] = vez + 1; _porta(J); PG = perguntas(assunto, fechadas, vez + 1)
    return False, '\n'.join(['A PORTA ESTÁ FECHADA: %s' % ', '.join(os.path.basename(f) for f in fechadas), *('  ' + e for e in (erro if respostas else ())), '  Leia o Guia:  python3 ' + os.path.relpath(EU) + ' --le <página>   (onde mora: --onde %s)' % os.path.splitext(os.path.basename(fechadas[0]))[0], '  E responda, no mesmo comando, com --sei "A: …":', *('    %s · %s' % (l, p) for l, p, _ in PG), '    D · em que caixa (página.caixa) já está escrito o que o dono pediu, e a hora da frase dele no caderno (dd/mm hh:mm)?'])


# ---------- O CÓDIGO (dono 31/12 20:28): o que nunca sai daqui. Ela lê o código da Stella inteiro, sem rodar nada
_LE, _NOS, _PALAVRAS = UMA_VEZ(ast.parse), UMA_VEZ(lambda t: list(ast.walk(t))), UMA_VEZ(lambda x: collections.Counter(re.findall(r'[A-Za-z_]\w*', x)))


def _arvores(troca=()):
    """{arquivo: a árvore do código}, do código inteiro da Stella. troca = {arquivo: outro texto}, para provar uma mudança sem gravá-la"""
    troca = {os.path.join(RAIZ_, f): x for f, x in dict(troca).items() if f.endswith(PY)}; A = {c: troca.get(c) for cs in os_modulos().values() for c in cs}; A.update({os.path.join(RAIZ_, f): None for f in os_arquivos() if f.startswith('work/stella/') and f.endswith('.pyw')}); A.update(troca)
    return {c: _LE(x if x is not None else open(c, encoding='utf-8').read()) for c, x in A.items()}


@UMA_VEZ
def _tem(t):
    """os nomes que um arquivo define ou traz"""
    N = set()
    for n in _NOS(t):
        if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)) or isinstance(n, ast.ExceptHandler) and n.name: N.add(n.name)
        elif isinstance(n, ast.Name) and isinstance(n.ctx, ast.Store): N.add(n.id)
        elif isinstance(n, (ast.Import, ast.ImportFrom)): N.update((a.asname or a.name).split('.')[0] for a in n.names)
        elif isinstance(n, ast.Global): N.update(n.names)
    return N


def _pede(t, M, PASTAS):
    """o que um arquivo traz dos outros → (os apelidos {o nome aqui: o módulo}, [(o módulo, a função, a linha)] trazidas pelo nome)"""
    L, R = {}, []
    for n in _NOS(t):
        if isinstance(n, ast.Import): L.update({a.asname or a.name: a.name.split('.')[-1] for a in n.names if a.name.split('.')[-1] in M and (a.asname or '.' not in a.name)})
        elif isinstance(n, ast.ImportFrom):
            m = (n.module or '').split('.')[-1]
            for a in n.names:
                if a.name in M and (not m or m in PASTAS): L[a.asname or a.name] = a.name
                elif m in M and a.name != '*': R.append((m, a.name, n.lineno))
    return L, R


def quebrado(F, troca=()):
    """O QUE JÁ NÃO EXISTE: quem chama uma função destes arquivos que saiu, ou o que eles chamam e não há, ou que outro nome esconde → ['arquivo:linha chama modulo.nome, que não existe']"""
    A = _arvores(troca); N = {c: _tem(t) for c, t in A.items()}; M = {}; [M.setdefault(os.path.splitext(os.path.basename(c))[0], []).append(c) for c in A]; meus = {os.path.join(RAIZ_, f) for f in F}; R = []; rel = lambda c: os.path.relpath(c, STELLA).replace(os.sep, '/')
    PASTAS = {os.path.basename(os.path.dirname(c)) for c in A}; GERAL = set(dir(builtins)) | {'__builtins__', '__file__', '__name__', '__doc__', '__spec__', '__path__'}; falta = lambda m, n: not n.startswith('__') and not any(n in N[x] for x in M[m])
    def diz(c, l, m, n):
        if c in meus or meus & set(M.get(m, ())): R.append('%s:%d chama %s, que não existe' % (rel(c), l, (m + '.' if m else '') + n))
    for c, t in A.items():
        (L, traz), aqui = _pede(t, M, PASTAS), {n.id for n in _NOS(t) if isinstance(n, ast.Name) and isinstance(n.ctx, ast.Store)} | {a.arg for n in _NOS(t) if isinstance(n, ast.arguments) for a in n.args + n.kwonlyargs + n.posonlyargs}
        for m, n, l in traz:
            if falta(m, n): diz(c, l, m, n)
        for n in _NOS(t):
            if isinstance(n, ast.Attribute) and isinstance(n.value, ast.Name) and n.value.id in L and n.value.id not in aqui and falta(L[n.value.id], n.attr): diz(c, n.lineno, L[n.value.id], n.attr)
        if c in meus:   # o nome que veio de outro arquivo e é definido de novo aqui: um esconde o outro, e só quebra na hora de usar
            fora = {(a.asname or a.name).split('.')[0]: n.lineno for n in t.body if isinstance(n, (ast.Import, ast.ImportFrom)) for a in n.names}; R += ['%s:%d define %s, que já veio de outro arquivo na linha %d: um esconde o outro' % (rel(c), n.lineno, n.name, fora[n.name]) for n in t.body if getattr(n, 'name', '') in fora]
        if c in meus:   # um nome solto: usado aqui, e ninguém o definiu
            P = [compile(t, c, 'exec')]
            while P:
                k = P.pop(); P += [x for x in k.co_consts if isinstance(x, types.CodeType)]
                for i in dis.get_instructions(k):
                    if i.opname in ('LOAD_GLOBAL', 'LOAD_NAME') and i.argval not in N[c] | GERAL: diz(c, i.positions.lineno or 0, '', i.argval)
    return list(dict.fromkeys(R))


@UMA_VEZ
def _corpo(n):
    """uma função sem o nome e sem a explicação, com as variáveis contadas pela ordem: duas que fazem a mesma coisa ficam iguais"""
    b, L = n.body, {}; b = b[1:] if isinstance(b[0], ast.Expr) and isinstance(b[0].value, ast.Constant) and isinstance(b[0].value.value, str) else b
    meus = {x.arg if isinstance(x, ast.arg) else x.id for x in ast.walk(n) if isinstance(x, ast.arg) or isinstance(x, ast.Name) and isinstance(x.ctx, ast.Store)}; eu = lambda x: L.setdefault(x, 'v%d' % len(L)) if x in meus else x
    def diz(x):
        if isinstance(x, list): return '[%s]' % ', '.join(map(diz, x))
        if not isinstance(x, ast.AST): return repr(x)
        if isinstance(x, ast.arg): return 'arg(%r)' % eu(x.arg)
        if isinstance(x, ast.Name): return 'Name(%r, %s())' % (eu(x.id), type(x.ctx).__name__)
        return '%s(%s)' % (type(x).__name__, ', '.join(diz(y) for y in (getattr(x, f, None) for f in x._fields) if y is not None and y != []))
    return 'f(%s, %s)' % (diz(n.args), diz(b))


def _era(f): a = os.path.join(RAIZ_, f); return subprocess.run(['git', '-C', os.path.dirname(a), 'show', 'HEAD:./' + os.path.basename(a)], capture_output=True, text=True).stdout   # o arquivo como está no GitHub


def _novas(F, A):
    """as funções que estes arquivos ganharam desde o que está no GitHub → [(arquivo, a função)]. A que só mudou de arquivo, igual por dentro, não é nova"""
    DEF = (ast.FunctionDef, ast.AsyncFunctionDef); R = []
    def de_antes(f):
        try: return [n for n in ast.walk(ast.parse(_era(f))) if isinstance(n, DEF)]
        except SyntaxError: return []
    saiu_ = {(n.name, _corpo(n)) for f in F if f.endswith(PY) and not os.path.exists(os.path.join(RAIZ_, f)) for n in de_antes(f)}
    for f in F:
        c = os.path.join(RAIZ_, f)
        if c in A: antes_ = {n.name for n in de_antes(f)}; R += [(c, n) for n in _NOS(A[c]) if isinstance(n, DEF) and n.name not in antes_ and (n.name, _corpo(n)) not in saiu_]
    return R


FUNCAO_JS = re.compile(r'^ {0,4}(?:async )?function (\w+)\(|^ {0,4}(?:var|let|const) (\w+) = (?:async )?(?:function\b|\([^()]*\) =>|\w+ =>)', re.M)


def _do_app(X):
    """das telas que são dela, as funções que outro arquivo pede → {(arquivo, função)}"""
    W = {c: _PALAVRAS(t) for c, t in X.items()}; R = set()
    for f in do_codigo([d for d in TELAS[:2] if os.path.isdir(os.path.join(RAIZ_, d))]):
        c = os.path.join(RAIZ_, f); R |= {(c, n) for a in FUNCAO_JS.findall(X.get(c, '')) for n in a if n and any(n in w for d, w in W.items() if d != c and ('lafouch-app' in d) == ('lafouch-app' in c))}
    return R


def sem_caixa(A, pelo_nome=False, telas=()):
    """O OUTRO LADO (dono 01/01 05:35): a função que um arquivo pede a outro é um passo, e todo passo tem a sua caixa. A que só serve dentro do próprio arquivo, e a ferramenta que não é um passo, são da casa dele (casa_de) → ({(arquivo,
    função)} que não têm caixa nem casa, quantas são ao todo). pelo_nome: a casa não basta, que é o que se pede da função nova"""
    M, P = {}, set(); [M.setdefault(os.path.splitext(os.path.basename(c))[0], []).append(c) for c in A]; PASTAS = {os.path.basename(os.path.dirname(c)) for c in A}; tem = {c: {n.name for n in t.body if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef))} for c, t in A.items()}
    for c, t in A.items():
        L, traz = _pede(t, M, PASTAS); P |= {(d, n) for m, n in [(m, n) for m, n, _ in traz] + [(L[x.value.id], x.attr) for x in _NOS(t) if isinstance(x, ast.Attribute) and isinstance(x.value, ast.Name) and x.value.id in L] for d in M[m] if d != c and n in tem[d]}
    P |= _do_app(_telas(telas)); diz = {c: ' · '.join(onde(caixa(x)) for x in caixas_de(os.path.relpath(c, RAIZ_).replace(os.sep, '/'))) for c in {c for c, _ in P}}
    return {(c, n) for c, n in P if not re.search(r'(?<!\w)%s(?!\w)' % re.escape(n), diz[c]) and (pelo_nome or not casa_de(os.path.relpath(c, RAIZ_).replace(os.sep, '/')))}, len(P)


def de_quem(A, quais):
    """DE QUE CAIXA É (dono 01/01 06:14): sobe por quem chama a função até achar quem já tem caixa. Se todos são da mesma, é a dela; se ninguém sabe e o arquivo só tem uma caixa, é essa → {(arquivo, função): as caixas possíveis, a mais provável primeiro}"""
    M = {}; [M.setdefault(os.path.splitext(os.path.basename(c))[0], []).append(c) for c in A]; PASTAS = {os.path.basename(os.path.dirname(c)) for c in A}; DEF = (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef); tem = {c: {n.name for n in t.body if isinstance(n, DEF)} for c, t in A.items()}; CHAMA = {}
    texto = {c: [(x, onde(caixa(x))) for x in caixas_de(os.path.relpath(c, RAIZ_).replace(os.sep, '/'))] for c in A}; dela = lambda c, n: {x for x, o in texto[c] if n and re.search(r'(?<!\w)%s(?!\w)' % re.escape(n), o)}
    for c, t in A.items():   # quem chama quem
        L, traz = _pede(t, M, PASTAS); nome = {}; [nome.setdefault(n, []).extend(d for d in M[m] if n in tem[d]) for m, n, _ in traz]
        for n in t.body:
            eu = (c, n.name if isinstance(n, DEF) else '')
            for x in _NOS(n):
                if isinstance(x, ast.Name): U = [(c, x.id)] if x.id in tem[c] else [(d, x.id) for d in nome.get(x.id, ())]
                elif isinstance(x, ast.Attribute) and isinstance(x.value, ast.Name) and x.value.id in L: U = [(d, x.attr) for d in M[L[x.value.id]] if x.attr in tem[d]]
                else: continue
                for u in U:
                    if u != eu: CHAMA.setdefault(u, set()).add(eu)
    R = {}
    for f in quais:
        vi, fila, acha = {f}, [f], collections.Counter()
        while fila:
            prox = []
            for g in (g for x in fila for g in CHAMA.get(x, ()) if g not in vi): vi.add(g); d = dela(*g) or (set(x for x, _ in texto[g[0]]) if not g[1] and len(texto[g[0]]) == 1 else ()); acha.update(d); prox += [] if d else [g]
            fila = prox
        minhas = [x for x, _ in texto[f[0]]]; R[f] = list(acha) if len(acha) == 1 else minhas if len(minhas) == 1 else sorted({*acha, *minhas}, key=lambda x: (-(x in minhas and x in acha), -acha[x], x))
    return R


def sobrando(F, troca=()):
    """O QUE NÃO PODE SOBRAR (CLAUDE.md, regras 12c e 12d): a função nova que já existe noutro lugar, igual ou quase, a que ninguém chama, e a que nenhuma caixa cita → (o que barra, o que só avisa)"""
    A = _arvores(troca); T = [(c, n) for c, t in A.items() for n in _NOS(t) if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef))]; rel = lambda c: os.path.relpath(c, STELLA if c.startswith(STELLA) else os.path.dirname(RAIZ_)).replace(os.sep, '/'); barra, avisa = [], []; novas = _novas(F, A); X = _telas(troca); no_app = [(os.path.join(RAIZ_, f), n) for f in F if f.endswith('.js') and os.path.join(RAIZ_, f) in X for n in {n for a in FUNCAO_JS.findall(X[os.path.join(RAIZ_, f)]) for n in a if n} - {n for a in FUNCAO_JS.findall(_era(f)) for n in a if n}]
    fora = sem_caixa(A, True, troca)[0] if novas or no_app else set(); fora &= {(c, n.name) for c, n in novas} | set(no_app); D = de_quem(A, [x for x in fora if x[0] in A]) if fora else {}
    barra += ['%s: outro arquivo usa %s, que é nova, e nenhuma caixa do circuito a cita%s' % (rel(c), n, ' (talvez %s)' % ', '.join(D[c, n][:3]) if D.get((c, n)) else '') for c, n in sorted(fora)] + ['%s: ninguém chama %s' % (rel(c), n) for c, n in no_app if sum(_PALAVRAS(t)[n] for t in X.values()) < 2]
    de_fora = {m for t in A.values() for k in _NOS(t) if isinstance(k, ast.ClassDef) and k.bases for m in k.body}
    ped = lambda t: (lambda x: {tuple(x[i:i + 6]) for i in range(len(x) - 5)})(re.findall(r"\w+|'[^']*'", t)); texto = None
    for c, n in novas:
        eu = _corpo(n); p = ped(eu)
        if len(eu) > 160:
            for d, m in T:
                if (d, m.lineno) == (c, n.lineno): continue
                t = _corpo(m)
                if t == eu: barra.append('%s: %s já existe, igual, em %s: %s' % (rel(c), n.name, rel(d), m.name))
                elif len(p) >= 45 and .6 < len(t) / len(eu) < 1.7:
                    o = ped(t); s = len(p & o) / len(p | o)
                    if s > .4: avisa.append('%s: %s parece repetir %s: %s (%d%% igual)' % (rel(c), n.name, rel(d), m.name, 100 * s))
        if n.decorator_list or n.name.startswith('__') or n in de_fora: continue      # quem chama o passo de uma classe alheia é ela (o treino chama on_step_end)
        if texto is None:
            V = subprocess.run(['git', '-C', RAIZ_, 'ls-files', '-co', '--exclude-standard', 'work/stella', 'tools', 'functions', '.github'], capture_output=True, text=True).stdout.split('\n'); D = dict(troca)
            texto = collections.Counter(); [texto.update(_PALAVRAS(D[f] if f in D else open(a, encoding='utf-8', errors='ignore').read())) for f in V if re.search(r'\.(py|pyw|js|mjs|yml|sh|bat|ps1|html)$', f) and '/provas/' not in f and '/teste-' not in f for a in [os.path.join(RAIZ_, f)] if f in D or os.path.exists(a)]
        if texto[n.name] <= sum(m.name == n.name for _, m in T): barra.append('%s: ninguém chama %s' % (rel(c), n.name))
    return barra, avisa


CAMINHO = re.compile(r'(?<![\w/.<>*-])((?:work|tools|docs|functions|src|tests|\.github|\.claude|central|cerebro|memoria|escola|robos|base)/[\w./-]*[\w-]\.(?:pyw?|js|mjs|yml|sh|bat|md|json|rules|html))(?![\w*])')


def nos_textos(saiu=()):
    """O ENDEREÇO ESCRITO EM TEXTO (dono 01/01 06:14): nas regras, nos robôs do GitHub, nas ferramentas, nos documentos vivos e no próprio código → ['arquivo:linha diz caminho'] do que já não existe. saiu = só o que este trabalho tirou do lugar, dito com a pasta ou só pelo nome"""
    APP = os.path.join(os.path.dirname(RAIZ_), 'lafouch-app'); L = [os.path.join(RAIZ_, 'CLAUDE.md'), *(x for r in (RAIZ_, APP) for x in glob.glob(os.path.join(r, '.github', 'workflows', '*.yml'))), *glob.glob(os.path.join(RAIZ_, '.claude', '**', '*.md'), recursive=True), *glob.glob(os.path.join(RAIZ_, 'tools', '*.*')), *(os.path.join(RAIZ_, 'docs', x + '.md') for x in ('APP-MAPA', 'APP-BOTOES', 'APP-COMO-FUNCIONA', 'SITE-COMO-FUNCIONA', 'ATLAS-SITE'))]
    L += [os.path.join(d, f) for d, _, fs in os.walk(STELLA) if not re.search(r'provas|__pycache__|obsoletos', d) for f in fs if f.endswith((*PY, '.mjs', '.sh', '.bat', 'Dockerfile')) or f == 'LEIA.md']; há = UMA_VEZ(lambda x: any(os.path.exists(os.path.join(r, x)) for r in (RAIZ_, APP, STELLA))); R = []
    nomes = collections.Counter(os.path.basename(c) for cs in MODULOS.values() for c in cs if os.path.relpath(c, RAIZ_).replace(os.sep, '/') not in saiu)
    E = re.compile('|'.join(r"(?<![\w.-])%s(?!\w)" % (r"%s(?:/|',\s*')" % re.escape(f.split('/')[-2]) * (nomes[os.path.basename(f)] > 0) + re.escape(os.path.basename(f))) for f in saiu)) if saiu else CAMINHO
    for a in L:
        for n, l in enumerate(_LIDO(a).split('\n') if os.path.isfile(a) else (), 1): R += ['%s:%d diz %s, que %s' % (os.path.relpath(a, RAIZ_).replace(os.sep, '/'), n, x, 'saiu do lugar' if saiu else 'não existe') for x in dict.fromkeys(m.group(0) for m in E.finditer(l)) if saiu or not há(x)]
    return R


def enxerga():
    """ELA PROVA QUE AINDA ENXERGA (dono 01/01 06:14; o conferidor do app faz o mesmo, em motor/autoprova.py): estragos postos de propósito, só na memória, antes de cada selo → [(o estrago, ela viu?)]. Um que ela não veja, e nenhum selo vale"""
    Z = 'estrago'   # o nome dos estragos se monta na hora: escrito inteiro aqui, ela acharia que alguém o chama
    A = _arvores(); M = {os.path.splitext(os.path.basename(x))[0]: x for x in A}; PASTAS = {os.path.basename(os.path.dirname(x)) for x in A}; R = []; texto = lambda x: open(x, encoding='utf-8').read(); rel = lambda x: os.path.relpath(x, RAIZ_).replace(os.sep, '/')
    # o palco: uma função de verdade, com caixa, que outro arquivo pede
    def palco():
        for b in sorted(A):
            for ap, m in sorted(_pede(A[b], {k: [v] for k, v in M.items()}, PASTAS)[0].items()):
                for n in A[M[m]].body:
                    if isinstance(n, ast.FunctionDef) and not n.decorator_list and len(_corpo(n)) > 400 and caixas_de(rel(M[m])) and re.search(r'(?<!\w)%s\.%s\(' % (ap, n.name), texto(b)): return M[m], b, ap, m, n
    a, b, ap, m, n = palco(); igual = ast.get_source_segment(texto(a), n).replace('def %s(' % n.name, 'def %s_igual(' % Z, 1)
    E = {rel(a): texto(a) + '\n\n%s\n\n\ndef Z_solto():\n    return 1\n\n\ndef Z_sem_caixa():\n    return Z_nome\n\n\nimport json as Z_fora\n\n\ndef Z_fora():\n    return 1\n\n\nESTRAGO = Z_igual, Z_fora\n'.replace('Z_', Z + '_') % igual, rel(b): texto(b) + '\n\nESTRAGO = lambda: (%s.Z_sem_caixa(), %s.Z_que_nao_ha())\n'.replace('Z_', Z + '_') % (ap, ap)}
    barra, quebra = ' | '.join(sobrando(list(E), E)[0]), ' | '.join(quebrado(list(E), E))
    R += [('a função repetida', Z + '_igual já existe, igual' in barra), ('a função que ninguém chama', 'ninguém chama %s_solto' % Z in barra), ('o passo novo sem caixa', 'outro arquivo usa %s_sem_caixa' % Z in barra),
          ('a chamada para o que não existe', '%s.%s_que_nao_ha, que não existe' % (m, Z) in quebra), ('o nome solto', Z + '_nome, que não existe' in quebra), ('o nome que esconde outro', 'define %s_fora, que já veio' % Z in quebra), ('a função que mudou por dentro', a_marca(texto(a), n.name) != a_marca(texto(a).replace(igual.split('\n')[-1], igual.split('\n')[-1] + '  # mudou'), n.name))]
    js = sorted(f for f in do_codigo([TELAS[1]])) if os.path.isdir(os.path.join(RAIZ_, TELAS[1])) else []   # o mesmo, numa tela dela no app
    if js: tela = {js[0]: texto(os.path.join(RAIZ_, js[0])) + '\n  function %s_tela() {}\n' % Z, js[1]: texto(os.path.join(RAIZ_, js[1])) + '\n  %s_tela();\n' % Z}; R.append(('a função nova numa tela do app, sem caixa', 'outro arquivo usa %s_tela' % Z in ' | '.join(sobrando(list(tela), tela)[0])))
    regra = re.search(r'work/stella/[\w/]+\.py', _LIDO(os.path.join(RAIZ_, 'CLAUDE.md'))).group(0); R.append(('o endereço velho, escrito nas regras', any(x.startswith('CLAUDE.md') for x in nos_textos([regra]))))
    k, i = caixas_de(rel(a))[0].split('.'); p = Q.QUADROS[k]['pecas'][i][6]; era = (p.get('onde'), list(ERROS), dict(AVISOS))
    try:
        p['onde'] = (era[0] or '') + ' · %s.%s_que_nao_ha' % (m, Z); conferencia(avisa=True, grava=False); R.append(('a caixa que aponta para o que não existe', any(x[0] == k and Z + '_que_nao_ha' in ' '.join(x[1]) for x in ERROS)))
        p['onde'] = (era[0] or '') + ' · central/%s_arquivo.py' % Z; conferencia(avisa=True, grava=False); R.append(('a caixa que cita um arquivo que não existe', any(x[0] == k and Z + '_arquivo.py' in ' '.join(x[1]) for x in ERROS)))
        novo = next('%s.%s' % (k2, n.name) for k2 in sorted(M) for n in A[M[k2]].body if isinstance(n, ast.FunctionDef) and len(MODULOS.get(k2, ())) == 1 and len(k2) > 3 and k2.replace('_', '').isalpha() and '%s.%s' % (k2, n.name) not in ' '.join(onde(x) for x in Q.QUADROS[k]['pecas'].values()))
        p['onde'] = (era[0] or '') + ' · ' + novo; AVISOS.clear(); conferencia(avisa=True, grava=False); R.append(('o endereço novo numa caixa, sem ninguém o ler', novo in AVISOS.get(k, ()))); p['onde'] = era[0]
        Q.QUADROS[Z] = Q.QUADROS[k]; AVISOS.clear(); conferencia(avisa=True, grava=False); R.append(('a página sem marca, que ninguém leu', bool(AVISOS.get(Z))))
    finally: Q.QUADROS.pop(Z, None); p['onde'] = era[0]; ERROS[:] = era[1]; AVISOS.clear(); AVISOS.update(era[2])
    def mente(acha, muda):   # o desenho que mente: numa cópia das páginas, uma caixa passa a parecer pronta
        Z = {k: dict(q, pecas={i: (*p[:6], dict(p[6])) for i, p in q['pecas'].items()}, ligacoes=list(q['ligacoes'])) for k, q in Q.QUADROS.items() if k != 'cerebro'}; antes_ = len(nao_e_verdade(Z)[0]); muda(Z, next(x for k in Z if k not in por_nascer() for x in acha(k, Z[k]))); return len(nao_e_verdade(Z)[0]) > antes_
    R += [('a caixa que diz que falta, desenhada como pronta', mente(lambda k, q: ((k, i) for i, p in q['pecas'].items() if p[6].get('falta') and p[6].get('faltam') and not p[6].get('errado')), lambda Z, x: Z[x[0]]['pecas'][x[1]][6].pop('falta'))),
          ('a caixa sem código, desenhada como pronta', mente(lambda k, q: ((k, i) for i, p in q['pecas'].items() if p[6].get('onde') and not any(p[6].get(c) for c in ('falta', 'errado', 'faltam'))), lambda Z, x: Z[x[0]]['pecas'][x[1]][6].update(onde='ainda não existe'))),
          ('a caixa que diz que não existe o que já existe', mente(lambda k, q: ((k, i) for i, p in q['pecas'].items() if p[6].get('onde') and 'ainda não existe' not in onde(p)), lambda Z, x: Z[x[0]]['pecas'][x[1]][6].update(onde='%s.%s' % (m, n.name), nota='ainda não existe'))),
          ('a falta que ninguém confirmou, com o código mudado', bool((lambda k: por_confirmar(k, {}, {Z: '1'}, {}) and not por_confirmar(k, {Z: '1'}, {Z: '1'}, {}))(next(k for k, q in Q.QUADROS.items() if k != 'cerebro' and any(a_fazer(k + '.' + i) for i in q['pecas']))))),
          ('a linha cheia para quem não nasceu', mente(lambda k, q: ((k, n) for n, g in enumerate(q['ligacoes']) if g[3] == Q.FALTA and q['pecas'][g[1]][5] in por_nascer() and q['pecas'][g[1]][6].get('em') != 'jeito' and not q['pecas'][g[1]][6].get('onde')), lambda Z, x: Z[x[0]]['ligacoes'].__setitem__(x[1], (*Z[x[0]]['ligacoes'][x[1]][:3], Q.SIM, *Z[x[0]]['ligacoes'][x[1]][4:]))))]
    pyw = next(f for f in do_codigo(['work/stella/central']) if f.endswith('.pyw')); E = {pyw: texto(os.path.join(RAIZ_, pyw)) + '\n\nESTRAGO = S.%s_que_nao_ha\n' % Z}; R.append(('o estrago no escudinho do PC, que não é .py', 'saude.%s_que_nao_ha, que não existe' % Z in ' | '.join(quebrado(list(E), E)) and all(do_codigo([os.path.join('work/stella', x)]) for x in ('central/presenca.mjs', 'central/instalar_wsl.sh', 'robos/argus/motor/js/base.js'))))
    R.append(('o robô do envio fora da guarda', {'tools/envia.py', '.github/workflows/publicar-app.yml'} <= set(do_codigo(['tools', '.github/workflows']))))
    meu, dele = next((f, c) for f in do_codigo(['work/stella']) for c in caixas_de(f) if a_fazer(c)); alheio = next(f for f in do_codigo(['work/stella/base']) if dele not in caixas_de(f) and f != meu); S = [l + ': ' + (' '.join(x) if isinstance(x, list) else x) for l, _, x in perguntas(Z, sorted([meu, alheio]), _porta()['tentou'].get(' '.join(sorted([meu, alheio])), 0))]
    _chave([alheio], '-'); abriu, diz = antes(Z, [meu, alheio], [*S, 'D: %s 00/00 00:00' % dele]); J = _porta(); J['tentou'].pop(' '.join(sorted([meu, alheio])), None); _porta(J); R += [('o pedido sem a frase do dono', not abriu and 'falta a hora da frase do dono' in diz), ('o arquivo que o dono não pediu', not abriu and 'o dono não pediu ' + alheio in diz), ('o arquivo aberto depois de a porta recusar', not abriu and alheio not in destrancados())]; _chave([x for x in (meu, alheio) if x in J['abertas']], '-')
    f = next(f for f in do_codigo(['work/stella/base']) if f not in _porta()['abertas'])
    try: _chave([f], '-'); R.append(('o arquivo sem tranca', f in destrancados()))
    finally: _chave([f], '+')
    return R + [('o envio sem selo', bool(saida([f]))), ('o circuito indo ao GitHub', bool(saida([os.path.join(CIRCUITO, 'circuito.txt')]))), ('a tranca de volta', f not in destrancados())]


def _sha(f): a = os.path.join(RAIZ_, f); return hashlib.sha1(open(a, 'rb').read()).hexdigest() if os.path.exists(a) else 'apagado'


def depois(arquivos):
    """DEPOIS DE MEXER → o que falta para o selo; nada faltando, cada arquivo ganha o selo do que ele é agora (mudou uma letra, o selo não vale)"""
    F = do_codigo(arquivos) if TEM else []; falta = []
    if not F: return falta
    J = _porta(); conferencia(avisa=True); ruins = {k: x for k, x in ERROS}; M = {os.path.splitext(os.path.basename(f))[0]: f for f in F}
    for f in F:
        if f not in J['abertas'] and J['selos'].get(f) != _sha(f): falta.append('%s: mexido sem passar pela porta' % f)
        if not caixas_de(f) and os.path.exists(os.path.join(RAIZ_, f)): falta.append('%s: nenhuma caixa do circuito o explica' % f)
        if f.endswith(PY) and os.path.exists(os.path.join(RAIZ_, f)):
            try: compile(open(os.path.join(RAIZ_, f), encoding='utf-8').read(), f, 'exec')
            except SyntaxError as e: falta.append('%s: não abre (linha %s: %s)' % (f, e.lineno, e.msg))
        if f.endswith(('.js', '.mjs')) and os.path.exists(os.path.join(RAIZ_, f)):
            r = subprocess.run(['node', '--check', os.path.join(RAIZ_, f)], capture_output=True, text=True)
            if r.returncode: falta.append('%s: não abre (%s)' % (f, r.stderr.strip().split('\n')[-1][:160]))
    if not any('não abre' in x for x in falta):
        barra, avisa = sobrando(F); falta += quebrado(F) + barra; [print('OLHAR: ' + x) for x in avisa]; saiu_ = [f for f in F if not os.path.exists(os.path.join(RAIZ_, f))]; falta += nos_textos(saiu_) if saiu_ else []
    for k, x in sorted(AVISOS.items()):
        y = [c for c in x if c.split('.')[0] in M or c.endswith('.*') and any(f[:-3].endswith(c[:-2]) for f in F) or any(c.startswith('@') and f.endswith(c[1:].split('#')[0]) for f in F)]
        if y: falta.append('a página %s fala de %s, que mudou: releia e diga --conferi %s' % (k, ', '.join(y), k))
    falta += ['a página %s aponta para o que já não existe: %s' % (k, ' · '.join(x)) for k, x in sorted(ruins.items())]
    for c, era in {c: x for f in F for c, x in J['abertas'].get(f, {}).get('ideia', {}).items()}.items():
        if all(x in a_fazer(c) for x in era): falta.append('%s ainda diz o que ia mudar (%s). Ficou pronto? Tire de lá, e escreva como ficou' % (c, era[0][:110]))
    falta += ['o desenho não diz a verdade: ' + x for x in nao_e_verdade()[0]]
    if not falta: falta += ['ELA NÃO VIU O ESTRAGO, e nenhum selo vale: ' + x for x, viu in enxerga() if not viu]   # só acredita no resultado quem prova que enxerga
    if not falta: J['selos'].update({f: _sha(f) for f in F}); _porta(J)
    return falta


def inteira():
    """O CÓDIGO INTEIRO, E NÃO SÓ O QUE MUDOU → o que o impede de ter o selo do Argus (setor_codigo/porta): o que está quebrado, sem caixa ou fora do lugar, e onde o circuito não é igual a ele"""
    conferencia(avisa=True, grava=False); A = _arvores(); F = [os.path.relpath(c, RAIZ_).replace(os.sep, '/') for c in A]
    return quebrado(F) + ['%s: %s não tem caixa no circuito' % (os.path.relpath(c, RAIZ_), n) for c, n in sorted(sem_caixa(A)[0])] + ['%s: nenhuma caixa do circuito o explica' % f for f in do_codigo(['work/stella']) if not caixas_de(f)] + ['%s: %s tem que ir para %s' % x for x in fora_do_lugar()] + ['a página %s: %s' % (k, ' · '.join(x)) for k, x in ERROS] + \
        ['a página %s ficou velha: mudou %s' % (k, ', '.join(x)) for k, x in sorted(AVISOS.items())] + ['dito duas vezes: ' + x for x in repetidas()] + ['o desenho não diz a verdade: ' + x for x in nao_e_verdade()[0]] + as_fichas()


def saida(arquivos):
    """NA SAÍDA → por que estes arquivos não podem ir ('' = podem): o circuito não sai nunca, que o projeto é público; e o que ela guarda só sai com o selo do que é agora. O robô do envio pergunta antes de preparar, e o git pergunta em TODO
    commit, aqui e no app, venha de onde vier (GANCHO)"""
    meu = [f for f in arquivos if os.path.relpath(os.path.abspath(f), CIRCUITO).split(os.sep)[0] != '..']; F = do_codigo(arquivos) if TEM else []; S = _porta()['selos'] if F else {}; sem = [f for f in F if S.get(f) != _sha(f)]
    if meu: return 'o circuito não vai ao GitHub (o projeto é público; ele fica só na máquina do Claudinho e na página do dono): %s' % ', '.join(meu)
    return 'sem o selo da conferidora: %s\n  python3 %s depois %s' % (', '.join(sem), EU, ' '.join(sem)) if sem else ''


GANCHO = '#!/bin/sh\nexec python3 %s --saida\n' % EU   # .git/hooks/pre-commit


def saiu(arquivos):
    """o que foi enviado fecha a porta atrás de si: o próximo trabalho passa por ela de novo"""
    F = do_codigo(arquivos) if TEM else []
    if F: J = _porta(); [J[x].pop(f, None) for x in ('abertas', 'selos') for f in F]; _porta(J); tranca()


def fora_do_lugar():
    """ONDE CADA COISA TEM QUE IR (dono 01/01 03:46): → [(a caixa, a coisa, o lugar certo)] do que ainda não está lá. Chegou ao lugar certo, sai da lista sozinho"""
    R = []; MOD = {os.path.relpath(c, STELLA).replace(os.sep, '/'): c for cs in os_modulos().values() for c in cs}
    for k, q in Q.QUADROS.items():
        for i, p in q['pecas'].items():
            for x in (p[6].get('ir') or '').split(' · '):
                m = re.match(r'(\S+) → (\S+\.py)(?:: (\w+))?$', x)
                if m and not (m[2] in MOD and re.search(r'\b%s\b' % re.escape(m[3] or m[1].split('.')[1]), open(MOD[m[2]], encoding='utf-8').read())): R.append((k + '.' + i, m[1], m[2] + (': ' + m[3] if m[3] else '')))
    return R


def repetidas():
    """CADA COISA DITA UMA VEZ SÓ (dono 01/01): o mesmo defeito, a mesma falta ou o mesmo cuidado em duas caixas, pelas palavras, e não letra por letra (01/01: eram 98 cuidados, e 90 repetiam um defeito já escrito) → ['a.b = c.d: a frase']"""
    pouco = {'quando', 'ainda', 'senhor', 'depois', 'antes', 'porque', 'outra', 'outro', 'cada', 'fala', 'para', 'pela', 'pelo', 'mais', 'esta', 'este', 'está'}; pal = lambda d: {w for w in re.findall(r'\w{4,}', d.lower())} - pouco
    L = [(k + '.' + i, d, pal(d)) for k, q in Q.QUADROS.items() if k != 'cerebro' for i, p in q['pecas'].items() for c in ('defeito', 'faltam', 'cuidado') for d in ([p[6][c]] if isinstance(p[6].get(c), str) else p[6].get(c) or ())]
    return ['%s = %s: %s' % (a, b, d[:110]) for n, (a, d, x) in enumerate(L) for b, _, y in L[n + 1:] if len(x & y) >= 4 and len(x & y) >= .55 * min(len(x), len(y))]


def por_nascer():
    """os robôs que têm ficha, e ainda não conversam: quem diz quem já nasceu é o código (casa.CONVERSAM)"""
    nasceu = re.findall(r"'(\w+)'", re.search(r'^CONVERSAM = \((.*?)\)', _LIDO(os.path.join(STELLA, 'casa.py')), re.M).group(1))
    return {r for r in os.listdir(os.path.join(STELLA, 'robos')) if os.path.isdir(os.path.join(STELLA, 'robos', r, 'identidade'))} - set(nasceu)


def por_confirmar(k, era, e_hoje, disse):
    """A LINHA QUE PODE TER ENVELHECIDO (dono 02/01 05:38: "ela devia acusar"; o circuito dizia que faltava o que já estava feito). O código da página mudou desde a última releitura: cada falta e cada defeito dela volta a ser perguntado. Se foi mesmo resolvido, quem vê é o Claudinho, no código → ['página.caixa: a linha']"""
    if all(era.get(c) == h for c, h in e_hoje.items()): return []
    return ['%s.%s: %s' % (k, i, ' · '.join(a_fazer(k + '.' + i))) for i in Q.QUADROS[k]['pecas'] if a_fazer(k + '.' + i) and len(disse.get(k + '.' + i, '')) < 15]


def nao_e_verdade(Z=None):
    """O DESENHO DIZ A VERDADE? (dono 31/12 14:27 e 01/01 14:54: ela garante a qualidade do circuito.) → (o que parece pronto, e não está: barra; o que entra por linha cheia e só sai por tracejada: só avisa, que o caminho pode acabar ali). A linha para a ficha
    de um robô (.jeito) é verdade: a ficha já existe"""
    Z, R, V, N = Z or Q.QUADROS, [], [], por_nascer()
    for k, q in Z.items():
        if k == 'cerebro' or k in N: continue   # a página de quem vai nascer é toda ela plano, e diz isso no alto
        P, G = q['pecas'], q['ligacoes']
        for i, p in P.items():
            m = p[6]; diz = lambda x, onde=R: onde.append('%s.%s (%s): %s' % (k, i, p[3].strip('› '), x))
            ja = [x[0] + '.' + x[1] for x in re.findall(r'\b([a-z_]{3,})\.(_?[a-zA-Z]\w*)', onde(p)) if any(re.search(r'\b%s\b' % x[1], _LIDO(c)) for c in MODULOS.get(x[0], ()))] if 'ainda não existe' in onde(p) else []
            if ja: diz('diz que ainda não existe, e já existe: %s' % ', '.join(ja[:3]))
            if m.get('falta') or m.get('errado'): continue
            if m.get('faltam'): diz('diz que falta “%s”, e está desenhada como pronta' % m['faltam'][0][:90])
            if 'ainda não existe' in (m.get('onde') or ''): diz('o código ainda não existe, e está desenhada como pronta')
            sai = [g for g in G if g[0] == i and not p[5]]
            if sai and all(g[3] == Q.FALTA for g in sai) and any(g[1] == i and g[3] == Q.SIM for g in G): diz('entra por linha cheia, e só sai por tracejada: acaba ali mesmo?', V)
        R += ['%s.%s → %s: linha cheia para quem ainda não nasceu' % (k, g[0], g[1]) for g in G if g[3] == Q.SIM and P[g[1]][5] in N and P[g[1]][6].get('em') != 'jeito' and not P[g[1]][6].get('onde')]
    return R, V


def na_tela(D, F, G, ONDE):
    """ELA OLHA A TELA TAMBÉM (dono 01/01 04:48: no texto as nove portas estavam certas, e o desenho mostrava duas). D = as páginas desenhadas · F = as fichas · G = as páginas do Guia · ONDE = onde cada caixa está desenhada →
    o que está escrito no texto e não chega aos olhos do dono. Com isto na lista, o circuito não monta"""
    import quadro; R = []; L = {(q['inteira'], a, b) for q in D.values() if q.get('inteira') for a, b, _, _ in q['ligacoes']}; campos = {'oque': 'q', 'entra': 'e', 'sai': 's', 'quando': 'w', 'decisao': 'd', 'defeito': 'x', 'cuidado': 'c', 'faltam': 'f', 'onde': 'o', 'ir': 'i', 'nota': 'n'}
    for k, q in Q.QUADROS.items():
        if k == 'cerebro': continue
        lado = q.get('lado', ()); casa = {i: 'parte%d' % (n + 1) for n, r in enumerate(q.get('partes') or ()) for i in r['ids']}; guia = {i for d, g in G.items() if g.get('i') == k for _, I in g['b'] for i in I}
        if G[k].get('e', '') != ' · '.join(q.get('exemplo') or ()) or G[k].get('l', []) != q['diz']: R.append(k + ': o Guia não diz o exemplo, ou a frase, desta página')
        for i, p in q['pecas'].items():
            c, d = k + '.' + i, ONDE.get((k, i)); f = F[k][i]
            if not d or i not in D[d]['pecas']: R.append(c + ': a caixa não está no desenho'); continue
            if i not in guia: R.append(c + ': a caixa não está na lista do Guia')
            if frase(p) != f['p']: R.append(c + ': o Guia não diz a frase inteira')
            R += ['%s: o Guia não mostra o campo "%s"' % (c, a) for a, b in campos.items() if p[6].get(a) and f.get(b) != p[6][a]]
            if len(quadro.cabe(D[d]['pecas'][i], D[d].get('col', 300))[1]) > 2: R.append(c + ': a frase da caixa passa de duas linhas; no desenho fica a primeira linha ">", e o resto desce para outra')
            alvo = D[d]['pecas'][i][5]
            if alvo in G and alvo != d and not d.startswith(alvo + '/') and d not in {o for o, _, _ in G[alvo].get('v', ())}: R.append('%s: abre %s, e lá o Guia não diz que se chega por aqui' % (c, alvo))
        for a, b, t, _ in q['ligacoes']:
            if (a, b) not in lado and not {(k, a, b), (k, a, 'v_' + b), (k, a, casa.get(b))} & L: R.append('%s.%s → %s: a linha não está no desenho' % (k, a, b))
            if not any(x[2] == b and x[3] == t for x in F[k][a].get('pv', ())) or not any(x[2] == a for x in F[k][b].get('vd', ())): R.append('%s.%s → %s: o Guia não mostra este caminho' % (k, a, b))
    return R


def numeros_velhos(dias=7):
    """O NÚMERO QUE ENVELHECE (31/12: os quadros traziam contagens de dias antes, como se fossem de hoje): o que se conta no PC leva a data, na frase, "6.132 (01/01)", ou no endereço, "visto no PC em 01/01"; com mais de uma semana, ela pede para contar de novo → ['página.caixa (a data): a frase']"""
    hoje, R = datetime.date.today(), []
    for k, q in Q.QUADROS.items():
        for i, p in q['pecas'].items() if k != 'cerebro' else ():
            V = [datetime.date(hoje.year, int(m), int(d)) for d, m in re.findall(r'\b\d[\d.]*\s[^()]*\((\d\d)/(\d\d)[,)]', frase(p)) + re.findall(r'visto no PC em (\d\d)/(\d\d)', onde(p))]; V = [x if x <= hoje else x.replace(year=x.year - 1) for x in V]
            if V and (hoje - max(V)).days > dias: R.append('%s.%s (%s): %s' % (k, i, max(V).strftime('%d/%m'), p[3].strip('› ') + ' · ' + frase(p)[:90]))
    return R


def main(A):
    if not TEM: print('o circuito não mora nesta máquina: nada a conferir'); return 0
    if '--le' in A: print('\n'.join(Q.pagina(k) for k in A[A.index('--le') + 1:])); return 0
    if '--onde' in A: [onde_mora(a) for a in A[A.index('--onde') + 1:]]; return 0
    if '--tela' in A:   # abre o circuito como o dono, no PC e no celular
        r = subprocess.run(['node', os.path.join(CIRCUITO, 'olha.js'), os.path.join(CIRCUITO, 'circuito.html')], capture_output=True, text=True, env={**os.environ, 'NODE_PATH': subprocess.run(['npm', 'root', '-g'], capture_output=True, text=True).stdout.strip()}); print((r.stdout + r.stderr[-600:]).strip()); return r.returncode
    if '--enxerga' in A: R = enxerga(); print('\n'.join(('viu       ' if v else 'NÃO VIU   ') + x for x, v in R)); return not all(v for _, v in R)
    if '--sem-caixa' in A:
        D = {}; [D.setdefault(os.path.relpath(c, STELLA).replace(os.sep, '/'), []).append(n) for c, n in sorted(sem_caixa(_arvores())[0])]; print('\n'.join('%s: %s' % (f, ' · '.join(v)) for f, v in sorted(D.items(), key=lambda x: -len(x[1])))); return 0
    if '--textos' in A: print('\n'.join(nos_textos())); return 0
    if '--mapa' in A: print('\n'.join(entrega(A[A.index('--mapa') + 1:]))); return 0
    if '--saida' in A:   # o git, antes de um commit
        topo = subprocess.run(['git', 'rev-parse', '--show-toplevel'], capture_output=True, text=True).stdout.strip(); diz = saida([os.path.join(topo, f) for f in subprocess.run(['git', 'diff', '--cached', '--name-only', '-z'], capture_output=True, text=True).stdout.split('\0') if f]); print(diz, end='\n' if diz else '', file=sys.stderr); return bool(diz)
    if A[:1] == ['depois']: f = depois(A[1:]); print('SEM SELO:\n  ' + '\n  '.join(f) if f else 'SELADO: pode enviar'); return bool(f)
    for f in tranca(): print('ESTAVA SEM TRANCA, e tranquei: ' + f)
    print(conferencia(avisa=True)); S = nada_some(avisa='--guarda' not in A)   # --guarda: responder a ela (--saiu, --pagina) e guardar o mapa
    if S: print('SUMIU OU MUDOU, e ninguém disse onde ficou (%d): %s%s' % (len(S), ' · '.join(S[:6]), ' …' if len(S) > 6 else ''))
    for x in NAO_SEI and ['NÃO SEI PARA ONDE FOI: ' + ' · '.join(NAO_SEI)] or []: print(x)
    for x in as_fichas(): print('A REVER: ' + x)
    L = fora_do_lugar()
    if L: print('FORA DO LUGAR: %d coisas, em %d caixas (cada caixa diz para onde)' % (len({x[1] for x in L}), len({x[0] for x in L})))
    X, n = sem_caixa(_arvores()); print('NO CÓDIGO, E EM CAIXA NENHUMA: %d das %d funções que um arquivo pede a outro (--sem-caixa diz quais)' % (len(X), n))
    V = nos_textos()
    if V: print('ENDEREÇO VELHO, ESCRITO EM TEXTO: %d (--textos diz quais)' % len(V))
    for x in repetidas(): print('DITO DUAS VEZES: ' + x)
    for t, L in zip(('O DESENHO NÃO DIZ A VERDADE: ', 'OLHAR NO DESENHO: '), nao_e_verdade()): [print(t + x) for x in L]
    for x in numeros_velhos(): print('NÚMERO VELHO, contar de novo no PC: ' + x)
    return 0


if __name__ == '__main__': sys.exit(main(sys.argv[1:]))
