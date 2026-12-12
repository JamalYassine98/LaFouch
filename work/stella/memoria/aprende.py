import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
sys.path[:0] = [casa.memoria(), casa.cerebro()]   # a memória mora em memoria/ (12/12, a casa arrumada); o cérebro ao lado
# O APRENDIZADO DA STELLA (B5 do plano aprovado 06/12 20:56; dono 23:55: "sim, imediatamente… se consertarmos todos os bugs ele fica
# sem coisas para consertar"). É da Stella, não do Argus nem do Groq: MORA NA NUVEM (dono 07/12 04:47, guarda.py — stellaAprendizado);
# a máquina onde ela está (PC ou nuvem) guarda a cópia em <central>/aprendizado.
#   PARTE 1 · O DIÁRIO DE CASOS: cada pedido do dono vira um caso (o pedido, a tela, o que ele respondeu, o que a mão fez, o resultado)
#             e a mensagem seguinte do dono dá o VEREDITO (bom / ruim). Ao responder, ele relê os casos parecidos que deram certo
#             (e os que deram errado, para não repetir).
#   PARTE 2 · "Argus, aprende: …" / "Argus, esquece: …" — o dono ensina e desensina direto (a lição dele já nasce aprovada).
#   PARTE 3 · a lição DELE: um caso que deu errado vira um rascunho de lição escrito pelo próprio Argus (a Stella pensa), que fica
#             PENDENTE — não vale nada até o dono dizer "Argus, aprova" (ou "recusa"). O que o dono aprova passa a valer sempre.
# Prova: work/stella/provas/prova_aprende.py
import json, os, re, time, random

PASTA = None   # a prova troca por uma pasta de mentira


def pasta(*m):
    p = PASTA or casa.pc_central('aprendizado'); os.makedirs(p, exist_ok=True); return os.path.join(p, *m)


def _le(nome):   # o cérebro mora na NUVEM (guarda.py; dono 07/12 04:47); o arquivo de sempre é a cópia desta máquina
    import guarda; return guarda.le('stellaAprendizado', nome.replace('.jsonl', ''), pasta(nome))


def _grava(nome, linhas):
    import guarda; guarda.grava('stellaAprendizado', nome.replace('.jsonl', ''), pasta(nome), linhas)


def _soma(nome, x): _grava(nome, _le(nome) + [x])


# ENTENDER O JEITO DE ESCREVER (dono 10/12 09:02: o "tá" no lugar de "está" quebrou a ordem — "exemplo PERFEITO de como o atendimento da
# Lulinet pode facilmente ser quebrado"): a lista de palavras é ATALHO, nunca porta. Num lugar só, sem IA: as abreviações de quem escreve
# rápido viram a palavra inteira; e _entende() perdoa o erro de digitação contra os nomes que as fichas conhecem.
_ABREV = {'vc': 'voce', 'vcs': 'voce', 'ce': 'voce', 'q': 'que', 'pq': 'porque', 'ta': 'esta', 'to': 'estou', 'tava': 'estava', 'qnto': 'quanto',
          'qto': 'quanto', 'qnt': 'quanto', 'qnd': 'quando', 'qdo': 'quando', 'tb': 'tambem', 'tbm': 'tambem', 'hj': 'hoje', 'pra': 'para',
          'pro': 'para', 'obg': 'obrigado', 'blz': 'beleza', 'msg': 'mensagem', 'td': 'tudo', 'n': 'nao', 'eh': 'e', 'cmg': 'comigo', 'mt': 'muito',
          'mto': 'muito', 'vlw': 'valeu', 'add': 'adicionar', 'info': 'informacao', 'tel': 'telefone', 'zap': 'whatsapp', 'wpp': 'whatsapp', 'whats': 'whatsapp',
          'kd': 'cade', 'cd': 'cade', 'tu': 'voce', 'aonde': 'onde', 'ond': 'onde', 'oq': 'que', 'oie': 'oi', 'oii': 'oi', 'ola': 'oi'}
_CURTAS = {'oi', 'ok'}   # as palavras de 2 letras que dizem alguma coisa (as outras são ruído)


_PARADA = set('a o e de do da dos das que em no na um uma para com por se é não me te eu você ele ela isso esse essa tela argus senhor '
              'por favor aperte aperta toque toca abre abra'.split())
_PARADA_SA = {__import__('unicodedata').normalize('NFD', w).encode('ascii', 'ignore').decode() for w in _PARADA}
def _lista(t):
    """as palavras da frase NA ORDEM: sem o plural ("ajuste" = "ajustes"), sem acento ("inventário" = "inventario") e com a abreviação
    por extenso ("qnto" = "quanto", "kd vc" = "cade voce")"""
    import unicodedata
    t = unicodedata.normalize('NFD', (t or '').lower()); t = ''.join(c for c in t if unicodedata.category(c) != 'Mn')
    W = (_ABREV.get(w, w) for w in re.findall(r'[a-z0-9]+', t))
    return [(w[:-1] if len(w) > 4 and w.endswith('s') else w) for w in W if (len(w) > 2 or w in _CURTAS) and w not in _PARADA_SA]


def palavras(t): return set(_lista(t))


def por_extenso(t):
    """a frase de quem fala, com as abreviações escritas por inteiro e o resto como veio ("Kd vc?" → "cade voce?"): é assim que ela vai ao
    CÉREBRO — a memória já entendia o "kd"; o cérebro lia "Kd você?" como um "como vai" (10/12 11:14). O que fica guardado é o original."""
    import unicodedata
    def um(m):
        w = m.group(0); k = ''.join(c for c in unicodedata.normalize('NFD', w.lower()) if unicodedata.category(c) != 'Mn')
        return _ABREV.get(k, w)
    return re.sub(r'[^\W_]+', um, t or '')


def _perto(a, b):
    """a e b diferem em UMA letra (trocada, a mais, a menos) ou em duas vizinhas invertidas: "entrga", "entregga", "entrgea" = "entrega" """
    if a == b or abs(len(a) - len(b)) > 1: return False
    if len(a) == len(b):
        d = [i for i in range(len(a)) if a[i] != b[i]]
        return len(d) == 1 or (len(d) == 2 and d[1] == d[0] + 1 and a[d[0]] == b[d[1]] and a[d[1]] == b[d[0]])
    if len(a) > len(b): a, b = b, a
    i = next((k for k in range(len(a)) if a[k] != b[k]), len(a))
    return a[i:] == b[i + 1:]


# O MAPA DA MEMÓRIA (dono 12/12, a colheita valendo — parte 1, o peso: com a colheita, 10.909 fichas e ~100 mil lições, só LER a memória
# levava ~10 s por mensagem — as palavras de todos os nomes e de todas as lições eram refeitas a cada "oi"). Num lugar só: o mapa é feito
# UMA vez e refeito só quando o caderno muda (guarda.versao, o carimbo); quem busca pergunta ao mapa e olha só o que tem as palavras ditas.
_MAPA = {}    # 'fichas' → (versão, mapa) · ('licoes', robo) → (versão, mapa)
_PAL = {}     # frase → as palavras dela (as frases que não mudaram não são refeitas quando o mapa se refaz)


def _pal(t):
    p = _PAL.get(t)
    if p is None: p = _PAL[t] = frozenset(palavras(t))
    return p


def _versao(nome): import guarda; return (pasta(nome), guarda.versao('stellaAprendizado', nome.replace('.jsonl', ''), pasta(nome)))


def _mapa_fichas():
    """as fichas, os nomes de cada uma (em palavras), palavra → fichas que a têm num nome, as palavras de 5+ letras por tamanho
    (o erro de digitação) e a chave → ficha"""
    A = fichas(); v = _versao('assuntos.jsonl'); m = _MAPA.get('fichas')
    if m and m[0] == v and v[1] is not None: return m[1]
    nomes, por, V5 = [], {}, set()
    for i, a in enumerate(A):
        N = [w for w in (_pal(n) for n in [a['assunto']] + list(a.get('nomes') or [])) if w]; nomes.append(N)
        for w in set().union(*N) if N else ():
            por.setdefault(w, []).append(i)
            if len(w) >= 5: V5.add(w)
    T = {}
    for w in sorted(V5): T.setdefault(len(w), []).append(w)
    M = {'A': A, 'nomes': nomes, 'por': por, 'V5': V5, 'tam': T, 'chave': {_chave(a['assunto']): a for a in A}}
    _MAPA['fichas'] = (v, M); return M


def _de_quem(x, robo):
    """A REGRA "DE QUEM É", num lugar só (dono 12/12: "você não vai criar função duplicada"; antes só dentro do mapa das lições): a lição
    ou a ficha é deste robô se é do ofício dele, se o TOCA ou se é de todos. A lição diz o ofício em `robo`; a ficha, em `oficio`."""
    return (x.get('robo') or x.get('oficio')) in (robo, TODOS) or robo in (x.get('toca') or [])


def _para(x, quem):
    """PARA QUEM (a colheita, dono 12/12 falas 329 e visita): o DONO (com a digital) vê tudo; o cliente — o site e o modo visita — só o que
    é para o cliente ou para os dois. A ficha sem `para` é do dono (as que ele mesmo ensinou)."""
    return quem == 'dono' or x.get('para') in ('cliente', 'todos')


def _mapa_licoes(robo):
    """as lições valendo deste robô (a área dele, a que ele TOCA, o saber de todos), as palavras de cada uma, palavra → lições, assunto →
    lições e, das que têm resposta pronta, as palavras de cada pergunta"""
    L = _le('licoes.jsonl'); v = _versao('licoes.jsonl'); m = _MAPA.get(('licoes', robo))
    if m and m[0] == v and v[1] is not None: return m[1]
    V = [l for l in L if _de_quem(l, robo) and l.get('estado') in ('aprovada', 'provada')]
    pal, por, assunto, resp = [], {}, {}, {}
    for i, l in enumerate(V):
        p = _pal(l.get('texto') or ''); pal.append(p)
        for w in p: por.setdefault(w, []).append(i)
        if l.get('assunto'):
            k = _chave(l['assunto']); assunto.setdefault(k, []).append(i)
            if l.get('resposta'): resp.setdefault(k, []).append((l, [w for w in (_pal(x) for x in l.get('perguntas') or []) if w]))
    for l in L:   # A COLHIDA (a colheita, 12/12) vale SÓ como resposta pronta: fora do texto que o motor lê, da busca e das listas
        if l.get('estado') == 'colhida' and l.get('resposta') and l.get('assunto') and _de_quem(l, robo): resp.setdefault(_chave(l['assunto']), []).append((l, []))
    M = {'V': V, 'pal': pal, 'por': por, 'assunto': assunto, 'resp': resp, 'dono': [i for i, l in enumerate(V) if l.get('de') == 'dono']}
    _MAPA[('licoes', robo)] = (v, M)
    if len(_PAL) > 4 * (sum(len(x[1].get('V', ())) + len(x[1].get('A', ())) for x in _MAPA.values()) + 1000): _PAL.clear()   # não cresce sem fim
    return M


def _entende_lista(pergunta):
    """as palavras da pergunta, na ordem, com o ERRO DE DIGITAÇÃO perdoado: a palavra de 5+ letras que não é de nenhuma ficha mas está a
    uma letra de um nome das fichas vale como ele. Só contra os nomes das fichas (do mapa, pelo tamanho: só as de uma letra a mais ou a
    menos) e nunca palavra curta."""
    M = _mapa_fichas(); V, T = M['V5'], M['tam']
    perto = lambda w: min((v for n in (len(w) - 1, len(w), len(w) + 1) for v in T.get(n, ()) if _perto(w, v)), default=w) if len(w) >= 5 and w not in V else w
    return [perto(w) for w in _lista(pergunta)]


def _entende(pergunta): return set(_entende_lista(pergunta))


# ── parte 1 · o diário de casos ─────────────────────────────────────────────────────────────────────────────────────────────────
def caso(robo, pedido, tela, resposta, acao=None, resultado=None, em=None, estranhos=None, degrau=None, juntou=None):
    """um pedido do dono e o que aconteceu. resultado = o que a mão contou ('toquei em …') ou o 'Não toquei' — a verdade do app.
    estranhos = o que a conferência não achou na fonte (pensar e conferir = exercício, dono 07/12): o caso fica marcado PARA ESTUDO."""
    c = {'id': '%s-%d' % (robo, int(time.time() * 1000)), 'robo': robo, 'em': em or time.strftime('%Y-%m-%dT%H:%M:%S'), 'pedido': (pedido or '')[:300],
         'tela': tela, 'resposta': (resposta or '')[:300], 'acao': acao, 'resultado': (resultado or '')[:200], 'veredito': None}
    if estranhos: c['estudar'] = list(estranhos)[:6]
    if degrau: c['degrau'] = str(degrau)[:40]   # quem respondeu (Memória · Groq · Haiku…): o aprender com o uso só conta o que foi PENSADO
    if juntou: c['juntou'] = [str(x)[:200] for x in juntou][:6]   # A JUNÇÃO (12/12): os pedaços que ela juntou — o veredito do dono logo depois é o gabarito dela
    _soma('casos.jsonl', c); return c['id']


BOM = ('exatamente', 'excelente', 'perfeito', 'muito bem', 'isso mesmo', 'isso aí', 'certo', 'ótimo', 'otimo', 'parabéns', 'gostei', 'maravilha')
RUIM = ('não fez', 'nao fez', 'não é isso', 'nao e isso', 'errado', 'errou', 'mentira', 'inventou', 'me ignora', 'ignorando', 'não apertou',
        'nao apertou', 'não tocou', 'nao tocou', 'não funcionou', 'nao funcionou', 'burro', 'pior', 'bugado', 'bugou',
        'não entendeu', 'nao entendeu', 'não entendi o que', 'burrinho')   # 08/12: "Você não entendeu, Argus" (o caso da mãe) não virava veredito


def julga(texto):
    """o veredito na fala do dono: 'ruim' ganha de 'bom' (uma bronca com elogio no meio é bronca); nenhum dos dois = None."""
    t = ' %s ' % (texto or '').lower()
    if any(r in t for r in RUIM): return 'ruim'
    if any(re.search(r'\b%s\b' % re.escape(b), t) for b in BOM): return 'bom'
    return None


def veredito(robo, texto_do_dono):
    """a mensagem do dono logo depois de um caso dá o veredito do ÚLTIMO caso dele ainda sem veredito (uma vez só)."""
    v = julga(texto_do_dono)
    if not v: return None
    C = _le('casos.jsonl')
    for c in reversed(C):
        if c.get('robo') != robo: continue
        if c.get('veredito') is not None: return None
        c['veredito'], c['porque'] = v, (texto_do_dono or '')[:200]; _grava('casos.jsonl', C)
        if v == 'ruim' and c.get('degrau') == 'Memória': desaprende(robo, c.get('pedido'))   # a reclamação desfaz o que aprendi sozinha
        return v
    return None


def exemplos(robo, pergunta, n=3):
    """os casos PARECIDOS (palavras do pedido em comum) com veredito: os bons como exemplo a seguir, os ruins como erro a não repetir."""
    q = palavras(pergunta)
    if not q: return ''
    C = [c for c in _le('casos.jsonl') if c.get('robo') == robo and c.get('veredito') in ('bom', 'ruim')]
    nota = lambda c: len(q & palavras(c.get('pedido')))
    melhores = [c for c in sorted(C, key=nota, reverse=True)[:n] if nota(c) > 0]
    linhas = []
    for c in melhores:
        fez = c.get('resultado') or c.get('resposta')
        linhas.append('- %s: o dono pediu "%s" na tela %s → %s%s' % ('DEU CERTO' if c['veredito'] == 'bom' else 'DEU ERRADO (não repita)',
                      c['pedido'][:120], c.get('tela') or '?', fez[:140], ('; o dono disse: "%s"' % c.get('porque', '')[:100]) if c['veredito'] == 'ruim' else ''))
    return '\n'.join(linhas)


# ── parte 2 · "aprende" e "esquece" ────────────────────────────────────────────────────────────────────────────────────────────
ORDEM = re.compile(r'^\s*(?:argus[\s,:]+)?(aprende|aprenda|esquece|esqueça|esqueca)\s*[:,\-–]?\s*(.+)$', re.I | re.S)


MUDOU = re.compile(r'^\s*(?:argus[\s,:]+)?mudou\s*[:\-–]\s*(.+)$', re.I | re.S)   # com os dois-pontos: "o que mudou hoje?" é conversa


def _mudou(o_que):
    """'Argus, mudou: o descubra seu formato virou provador virtual' (dono 10/12): todo ASSUNTO estudado cujo nome está inteiro na
    frase cai e volta ao estudo (estudo.mudou) — de todos os robôs, a memória é uma só. Sempre diz o que caiu."""
    sys.path.insert(0, casa.escola()); import estudo   # o estudo mora em escola/ (12/12)
    q = palavras(o_que); A = [a for a in estudo.assuntos() if palavras(a) and palavras(a) <= q]
    if not A: return 'Não tenho nada estudado com esse nome, senhor. Os assuntos que estudei: %s.' % (', '.join(estudo.assuntos()[:20]) or 'nenhum ainda')
    R = [(a, estudo.mudou(a, o_que)) for a in A]
    n, v = sum(len(r['aposentadas']) for _, r in R), sum(len(r['voltam']) for _, r in R)
    suas = [l['texto'][:100] for _, r in R for l in r['do_dono']]
    return ('Anotado, senhor: mudou %s. Aposentei %d lição(ões) e %d item(ns) voltam ao estudo; o resto da memória fica como está.'
            % (', '.join('"%s"' % a for a in A), n, v)
            + (' O que o senhor mesmo me ensinou continua valendo: %s — diga "esquece: …" se também mudou.' % '; '.join(suas)[:300] if suas else ''))


def ensina(robo, texto, de='dono', assunto='', fonte='', L=None, **mais):
    """UMA LIÇÃO ENSINADA, já valendo — o caminho único de quem ensina: o DONO ("Argus, aprende: …") e o PROFESSOR (dono 10/12 11:58:
    "seus conhecimentos de IA… você ser como uma espécie de professor para ele" — a sessão escreve a lição a partir de um caso real da
    fila do estudo e o dono aprova o texto antes: de='professor', com a fonte). A mesma lição ensinada de novo troca a anterior."""
    texto = (texto or '').strip()[:400]; junto = L is not None   # L dado = várias de uma vez: quem chamou grava no fim
    if not junto: L = _le('licoes.jsonl')
    L[:] = [l for l in L if not (l.get('robo') == robo and l.get('texto', '').lower() == texto.lower())]
    l = dict({'robo': robo, 'texto': texto, 'de': de, 'estado': 'aprovada', 'em': time.strftime('%Y-%m-%dT%H:%M:%S')}, **mais)
    if assunto: l['assunto'] = assunto
    if fonte: l['fonte'] = fonte[:300]
    L.append(l)
    if not junto: _grava('licoes.jsonl', L)
    return l


# OS LIVROS PASSAM PARA A MEMÓRIA (dono 10/12 12:15: "isso" — as páginas de conhecimento eram um manual na gaveta: 102 regras escritas
# que o robô só via se pedisse a consulta, e a memória, que vai sozinha a cada pergunta, com 2 lições; a regra da mãe ficou dois dias
# escrita sem ser usada). O LIVRO é a página que diz o OFÍCIO (conhecimentos/gera.py OFICIO; amanhã, os livros do professor): o cérebro
# lê e guarda cada linha como LIÇÃO daquele ofício — de='livro', com a fonte da linha, no assunto da página (a ficha nasce junto).
# Uma vez só: a ficha do assunto anota as linhas já lidas (`lidas`) — a lição que o dono mandar esquecer NÃO volta. A linha que mudou
# no livro é lição nova, e a que saiu do livro sai de uso (aposentada). Quem chama: o ciclo do cérebro (ciclo.passo), no corpo de verdade.
LIVRO_OFICIO = re.compile(r'^_Of[ií]cio:\s*([a-z]+)', re.I | re.M)
LIVRO_LINHA = re.compile(r'^- (.*?)\s*(?:_\(fonte: (.*)\)_)?\s*$')


def le_livros(pasta_=None):
    """→ {'novas': n, 'sairam': n, 'livros': n}"""
    import glob, zlib
    feito = {'novas': 0, 'sairam': 0, 'livros': 0}; L = None; A = None
    for p in sorted(glob.glob(os.path.join(pasta_ or casa.memoria('conhecimentos'), '*.md'))):
        t = open(p, encoding='utf-8').read(); m = LIVRO_OFICIO.search(t)
        if not m: continue
        feito['livros'] += 1; nome = os.path.basename(p)[:-3]; oficio = m.group(1).lower()
        titulo = next((l.lstrip('# ').strip() for l in t.splitlines() if l.startswith('#')), nome)
        assunto = (titulo.split('(')[0].strip().lower() or nome)[:60]
        linhas = {}
        for l in t.splitlines():
            x = LIVRO_LINHA.match(l)
            if x and len(x.group(1)) > 10: linhas[str(zlib.crc32(x.group(1).encode()))] = (x.group(1), x.group(2) or '')
        if A is None: A = fichas(); L = _le('licoes.jsonl')
        f = _ficha(A, assunto)
        if not f: f = {'assunto': assunto, 'oficio': oficio, 'nomes': [], 'muda': False, 'fonte': '', 'fatos': {}, 'em': time.strftime('%Y-%m-%dT%H:%M:%S')}; A.append(f)
        f['oficio'], f['fonte'] = oficio, 'livro: %s' % nome
        lidas = set(f.get('lidas') or [])
        for h, (txt, fonte) in linhas.items():
            if h in lidas: continue
            ensina(oficio, txt, de='livro', assunto=assunto, fonte=('%s — %s' % (nome, fonte)).strip(' —'), L=L, livro=nome, linha=h)
            lidas.add(h); feito['novas'] += 1
        for l in L:
            if l.get('livro') == nome and l.get('linha') not in linhas and l.get('estado') in ('aprovada', 'provada'):
                l['estado'], l['aposentada_em'], l['motivo'] = 'aposentada', time.strftime('%Y-%m-%dT%H:%M:%S'), 'a linha saiu do livro'; feito['sairam'] += 1
        f['lidas'] = sorted(lidas)
    if feito['novas'] or feito['sairam']: _grava('assuntos.jsonl', A); _grava('licoes.jsonl', L)
    return feito


def comando(robo, texto):
    """'Argus, aprende: X' / 'esquece: X' / 'mudou: X' / 'fato: nome = valor' / 'resposta: pergunta = resposta' → a resposta para o
    dono; None = não é um desses."""
    mu = MUDOU.match(texto or '')
    if mu and len(mu.group(1).strip()) >= 3: return _mudou(mu.group(1).strip()[:400])
    if PARADAS.match(texto or ''):
        guarda_usos(); P = paradas()
        if not P: return 'Nenhuma lição parada, senhor: todas as que estudei foram usadas nos últimos 60 dias (ou são novas).'
        return ('Senhor, %d lição(ões) que estudei e ninguém usou em 60 dias: %s. Não tirei nenhuma: diga "esquece: …" para a que não serve.'
                % (len(P), '; '.join('"%s"' % l['texto'][:90] for l in P[:8]) + (' … e mais %d' % (len(P) - 8) if len(P) > 8 else '')))[:900]
    if APRENDEU.match(texto or ''):
        U = aprendidas(robo)
        if not U: return 'Sozinho, ainda nada, senhor: eu guardo o cumprimento ou a consulta que respondi igual %d vezes sem o senhor reclamar.' % APRENDE_EM
        return ('Aprendi sozinho, senhor, %d resposta(s): %s. Se alguma estiver errada, é só reclamar logo depois dela que eu desfaço.'
                % (len(U), '; '.join('"%s" → "%s"' % (' / '.join(l.get('perguntas') or [])[:60], l['resposta'][:70]) for l in U[:8])))[:900]
    rpt = RESPOSTA.match(texto or '')
    if rpt:
        l = ensina_pronta(robo, rpt.group(1), rpt.group(2))
        return 'Aprendi, senhor: a "%s" respondo "%s" — direto da memória, sem pensar.' % (l['perguntas'][-1][:80], l['resposta'][:160])
    fa = FATO.match(texto or '')
    if fa:
        import unicodedata
        v = fa.group(2).strip(); cru = ''.join(c for c in unicodedata.normalize('NFD', v.lower()) if unicodedata.category(c) != 'Mn').strip(' .!')
        f, k = fato(fa.group(1), None if cru in _NAO_SEI else v)
        if f['fatos'][k]['valor'] is None: return 'Anotado, senhor: "%s" eu ainda não sei (assunto "%s"). Não invento: digo que vou confirmar e passo para o senhor.' % (k, f['assunto'])
        return 'Anotado, senhor: %s = %s (assunto "%s"). Vale para todos os robôs a partir de agora.' % (k, f['fatos'][k]['valor'][:200], f['assunto'])
    m = ORDEM.match(texto or '')
    if not m or len(m.group(2).strip()) < 3: return None
    verbo, o_que = m.group(1).lower(), m.group(2).strip()[:400]
    if verbo.startswith('aprend'):
        ensina(robo, o_que); return 'Aprendi, senhor: %s' % o_que[:200]
    q = palavras(o_que); L = _le('licoes.jsonl'); fica, saiu = [], []
    for l in L:
        p = palavras(l.get('texto'))
        igual = l.get('robo') == robo and (o_que.lower() in l.get('texto', '').lower() or (q and len(q & p) >= max(2, int(.6 * len(q)))))
        (saiu if igual else fica).append(l)
    if not saiu: return 'Não achei essa lição, senhor. Diga com as palavras dela.'
    _grava('licoes.jsonl', fica)
    return 'Esqueci, senhor: %s' % '; '.join(l['texto'][:120] for l in saiu)[:300]


# ── parte 3 · a lição dele, pendente até o dono aprovar ──────────────────────────────────────────────────────────────────────
def ultimo_ruim(robo):
    C = [c for c in _le('casos.jsonl') if c.get('robo') == robo and c.get('veredito') == 'ruim']
    return C[-1] if C else None


def rascunha(robo, c, pensa):
    """o Argus escreve a lição do caso que deu errado (pensa = a escada da Stella; volta o JSON {'licao': '…'}). Fica PENDENTE."""
    p = ('Você é o Argus e ERROU. O dono pediu: "%s". Você estava na tela: %s. Você respondeu: "%s". O que aconteceu de verdade: %s. '
         'O dono disse: "%s". Escreva UMA lição curta (no máximo 25 palavras), em português, como uma regra para você não repetir '
         'esse erro — concreta (o que fazer da próxima vez), sem desculpa e sem inventar o que não está aqui. Responda só com JSON: '
         '{"licao": "…"}') % (c.get('pedido'), c.get('tela'), c.get('resposta'), c.get('resultado') or '(nada)', c.get('porque', ''))
    r = pensa(p)
    t = ((r or {}).get('licao') or '').strip()
    if not t: return None
    L = _le('licoes.jsonl')
    L.append({'robo': robo, 'texto': t[:300], 'de': robo, 'estado': 'pendente', 'caso': c.get('id'), 'em': time.strftime('%Y-%m-%dT%H:%M:%S')})
    _grava('licoes.jsonl', L); return t[:300]


DECIDE = re.compile(r'^\s*(?:argus[\s,:]+)?(aprova|aprovo|aprovada|recusa|recuso|recusada)\b', re.I)


SIM_NAO = re.compile(r'^\s*(?:argus[\s,:]+)?(sim|guarda|pode|isso|n[aã]o|nunca)\b[\s\w,]{0,25}[.!]*\s*$', re.I)


def decide(robo, texto):
    """'Argus, aprova' / 'Argus, recusa' → a lição pendente mais nova dele: aprovada passa a valer sempre; recusada sai."""
    m = DECIDE.match(texto or '')
    L = _le('licoes.jsonl'); pend = [l for l in L if l.get('robo') == robo and l.get('estado') == 'pendente']
    sim = None
    if not m and pend and pend[-1].get('de') == 'uso' and SIM_NAO.match(texto or ''):   # o "guardo?" que ACABEI de fazer: "sim"/"não" bastam
        C = [c for c in _le('casos.jsonl') if c.get('robo') == robo]
        if C and C[-1].get('id') == pend[-1].get('caso'): sim = not SIM_NAO.match(texto).group(1).lower().startswith('n')
    if not m and sim is None: return None
    if not pend: return 'Não há lição minha esperando o senhor.'
    l = pend[-1]
    if sim is None: sim = m.group(1).lower().startswith('aprov')
    if l.get('de') == 'uso' and l.get('pergunta'):   # a resposta repetida que perguntei se guardava (aprende_do_uso)
        if not sim:
            l['estado'], l['recusada_em'] = 'recusada', time.strftime('%Y-%m-%dT%H:%M:%S'); _grava('licoes.jsonl', L)   # fica anotada: não pergunto de novo
            return 'Certo, senhor, não guardo.'
        L.remove(l); _grava('licoes.jsonl', L)
        n = ensina_pronta(robo, l['pergunta'], l['resposta'], de='uso', prova='respondi igual %d vezes e o dono mandou guardar' % APRENDE_EM)
        return 'Guardado, senhor: a "%s" respondo "%s" direto da memória.' % (l['pergunta'][:80], n['resposta'][:160])
    if sim:
        l['estado'], l['aprovada_em'] = 'aprovada', time.strftime('%Y-%m-%dT%H:%M:%S'); _grava('licoes.jsonl', L)
        return 'Aprovada, senhor. Vale a partir de agora: %s' % l['texto'][:200]
    L.remove(l); _grava('licoes.jsonl', L); return 'Recusada, senhor. Não vale.'


# ── parte 4 · OS TRÊS ANDARES DO CONHECIMENTO (aprovado pelo dono 10/12 08:07): OFÍCIO (de quem é; 'todos' = saber comum, como óculos e
# lentes) → ASSUNTO (o nome da coisa, com a FICHA) → LIÇÃO. A ficha do assunto (assuntos.jsonl): {assunto, oficio, nomes (os outros nomes
# que o cliente usa: frete = entrega = envio), muda (a coisa muda ou é fixa), fonte}. A busca acha primeiro o ASSUNTO — pelo nome ou por
# um dos outros nomes, sem IA — e só depois escolhe entre as lições dele: a lição certa não se perde entre milhares.
TODOS = casa.TODOS   # o que vale para os seis: a palavra é a da casa, uma só


def _chave(nome): return ' '.join(sorted(palavras(nome)))   # o mesmo assunto, escrito de qualquer jeito ("Formato de Rosto" = "formato do rosto")


def fichas(): return [a for a in _le('assuntos.jsonl') if isinstance(a, dict) and a.get('assunto')]


def _ficha(A, nome): return next((a for a in A if _chave(a['assunto']) == _chave(nome)), None)


def ficha(nome, oficio=None, nomes=(), muda=None, fonte=''):
    """a FICHA do assunto: cria, ou completa a que já existe (o mesmo assunto não entra duas vezes; os outros nomes se somam; o que
    não foi dito fica como estava). Nova: de todos, fixa."""
    if not _chave(nome): raise ValueError('o assunto precisa de um nome')
    A = fichas(); f = _ficha(A, nome)
    if not f: f = {'assunto': nome.strip()[:60], 'oficio': TODOS, 'nomes': [], 'muda': False, 'fonte': '', 'fatos': {}, 'em': time.strftime('%Y-%m-%dT%H:%M:%S')}; A.append(f)
    if oficio is not None: f['oficio'] = oficio
    if muda is not None: f['muda'] = bool(muda)
    if fonte: f['fonte'] = fonte[:300]
    f['nomes'] = sorted({n.strip().lower()[:60] for n in list(f['nomes']) + list(nomes) if _chave(n) and _chave(n) != _chave(nome)})
    _grava('assuntos.jsonl', A); return f


def _achados(pergunta, robo=None, quem='dono'):
    """os PEDAÇOS da frase que a memória reconhece, na ordem em que foram ditos → [(posição, ficha, as palavras do nome que casou)].
    Cada ficha entra uma vez, pelo nome mais comprido dela que está INTEIRO na frase. robo = quem vai responder: só as fichas dele e de
    todos (o filtro do ofício aprovado em 10/12, que só as lições tinham), na língua da frase; quem = quem fala (_para). robo None = todas
    (o dono ensinando)."""
    L = _entende_lista(pergunta); q = set(L); out = []; M = _mapa_fichas(); lg = (_lingua(pergunta) or 'pt') if robo else None   # empate = português (a regra da ponte: a língua em que o dono mais fala)
    for i in sorted({i for w in q for i in M['por'].get(w, ())}):   # só as fichas que têm alguma palavra dita (pelo mapa)
        if robo and not (_de_quem(M['A'][i], robo) and _para(M['A'][i], quem)): continue
        if lg and M['A'][i].get('lingua') not in (None, lg): continue   # a língua da frase (quando ela diz; a ficha do dono não tem língua)
        p = max((p for p in M['nomes'][i] if p <= q), key=len, default=None)
        if p: out.append((min(L.index(w) for w in p), M['A'][i], set(p)))
    return sorted(out, key=lambda x: x[0])


def do_assunto(pergunta, robo=None):
    """os assuntos de que a pergunta fala: o nome da ficha, ou um dos outros nomes, está INTEIRO na pergunta. O que casa mais palavras
    vem primeiro ("armação para rosto redondo" é mais 'formato de rosto' que 'armação'). robo: só os dele e de todos."""
    return [a['assunto'] for _, a, p in sorted(_achados(pergunta, robo), key=lambda x: -len(x[2]))]


def _pedacos(achados):
    """as fichas achadas, juntas por PEDAÇO da frase: duas fichas que casaram as MESMAS palavras (a do dono "bom dia" e a da colheita
    "dono-diz-bom-dia") são um pedaço só — respondem juntas, num sorteio (dono 12/12, fala 330: a resposta dele entra no sorteio com as
    colhidas) — e não duas respostas coladas. → [(posição, [fichas], as palavras do pedaço, a chave do pedaço)], na ordem dita."""
    P = []
    for pos, f, p in sorted(achados, key=lambda x: -len(x[2])):
        g = next((g for g in P if p <= g[2]), None)
        if g and p == g[2]: g[1].append(f)          # as MESMAS palavras: o mesmo pedaço
        elif not g: P.append([pos, [f], set(p)])   # um pedaço de palavras que nenhum maior cobre (o que casou MENOS palavras dentro de um maior sai:
                                                   # "para tudo" não responde a "tudo bem" — o que casa mais palavras vale, como no do_assunto)
    return [(pos, F, p, '|'.join(sorted(_chave(f['assunto']) for f in F))) for pos, F, p in sorted(P, key=lambda g: g[0])]


def _valendo(robo):   # as lições em uso para este robô: a área dele, a que ele TOCA (08/12: as áreas não se misturam) ou o saber de todos
    return list(_mapa_licoes(robo)['V'])


# OS FATOS DA LOJA NUM LUGAR SÓ (dono 10/12 08:10): o fato (prazo de entrega, troca, pagamento, garantia) mora na FICHA do assunto dele
# — {nome: {valor, em}} —, é o dono quem diz ("Argus, fato: troca = até 7 dias com a nota") e as lições APONTAM para ele ({troca}) em
# vez de copiar: mudou o fato, troca-se num lugar e nada se reestuda. valor None = AINDA NÃO SEI (dono: "alguns fatos não dá para saber
# ainda" — o prazo e o frete dependem da API das transportadoras): ninguém inventa; a resposta é confirmar e passar ao WhatsApp dele.
FATO = re.compile(r'^\s*(?:argus[\s,:]+)?fato\s*[:\-–]\s*([^=]{2,60}?)\s*=\s*(.+)$', re.I | re.S)
_NAO_SEI = ('nao sei', 'ainda nao sei', 'nao sei ainda', '?', '')


def fato(nome, valor=None, assunto=None):
    """guarda UM fato na ficha do assunto dele (o assunto dito; senão o que o nome do fato acha; senão um assunto com o nome do fato).
    valor None = ainda não sei. Volta (ficha, nome do fato)."""
    a = assunto or next(iter(do_assunto(nome)), None) or nome
    if not _ficha(fichas(), a): ficha(a)
    A = fichas(); f = _ficha(A, a); F = f.setdefault('fatos', {})
    k = next((n for n in F if _chave(n) == _chave(nome)), nome.strip().lower()[:60])
    F[k] = {'valor': (str(valor).strip()[:300] or None) if valor is not None else None, 'em': time.strftime('%Y-%m-%dT%H:%M:%S')}
    _grava('assuntos.jsonl', A); return f, k


def fatos(pergunta, robo=None):
    """{nome do fato: valor ou None (ainda não sei)} dos assuntos de que a pergunta fala (robo: os dele e de todos)"""
    C = _mapa_fichas()['chave']
    return {n: v.get('valor') for a in do_assunto(pergunta, robo) for f in [C.get(_chave(a))] if f for n, v in (f.get('fatos') or {}).items()}


# A RESPOSTA PRONTA (dono 10/12 08:10: "Gostei"): a lição pode guardar as PERGUNTAS que ela responde e a RESPOSTA já escrita — a pergunta
# de todo dia é respondida da memória, sem IA. Só vale quando a pergunta do cliente é mesmo uma das dela (a maior parte das palavras), do
# assunto achado; e se a resposta aponta para um fato que a loja ainda não sabe, ela NÃO responde (volta o que falta).
_ENCHE = palavras('agora então entao hein mesmo viu favor pfv aqui cara mano amigo querido querida')   # o que não muda o pedido


_ULTIMA = {}   # (robô, assunto) → a lição que respondeu da última vez (a VARIAÇÃO não a repete; quem reclama desfaz ESTA)


def pronta(robo, pergunta, minimo=0.6, conta=True, quem='dono'):
    """A MEMÓRIA RESPONDE POR PEDAÇOS (dono 10/12 10:03: "Bom dia" · "Oi, cade você?" · "Salve, kd vc?" — "tudo isso são interações que
    um ser humano faz"): a frase é desmontada nos assuntos que a memória reconhece (cumprimento + onde você está), cada um responde com
    a lição dele e as respostas saem juntas, na ordem em que foi dito. Só responde se entendeu a frase TODA (sobrar mais que uma palavra
    solta = não é com a memória: vai pensar). {nome} na resposta = um fato da loja ou uma resposta viva.
    A VARIAÇÃO (dono 12/12 05:48, a colheita valendo — parte 1): de cada pedaço, TODAS as respostas que servem — as das fichas daquele
    pedaço, a do dono junto com as colhidas (fala 330) — e uma sorteada, nunca a mesma da última vez (se só há uma, ela). conta=False:
    só conferir (aprender com o uso) — não conta uso nem a última. quem = quem fala ('dono' · 'cliente': o site e o modo visita).
    → {'resposta': texto, 'licao'} · {'resposta': None, 'falta': [fatos que a loja ainda não sabe], 'licao'} · None (não há pronta)"""
    achados = _achados(pergunta, robo, quem)
    if not achados: return None
    q0 = _entende(pergunta); q = q0 | {w for _, f, _ in achados for w in palavras(f['assunto'])}   # disse "frete": vale como "entrega"
    R = _mapa_licoes(robo)['resp']; usadas, cobre, de = [], set(), []
    for _, F, p, k in _pedacos(achados):
        boas = []
        for l, P in (x for f in F for x in R.get(_chave(f['assunto']), ())):
            nota, w = max(((len(q & w) / len(w), w) for w in P), key=lambda x: x[0]) if P else (minimo, frozenset())   # sem perguntas: a resposta geral do assunto
            if nota >= minimo: boas.append((nota, l, w))
        if not boas: return None   # reconheceu o assunto mas não tem a resposta DESTA pergunta: não inventa
        ult = (_ULTIMA.get((robo, k)) or {}).get('resposta')
        l = random.choice([b[1] for b in boas if b[1].get('resposta') != ult] or [b[1] for b in boas])
        cobre |= p; cobre.update(*(b[2] for b in boas))
        if l not in usadas: usadas.append(l); de.append((k, l))
    resto = q0 - cobre - _ENCHE
    if len(resto) > 1 or len(resto) > 0.25 * len(q0): return None   # sobrou coisa que a memória não entendeu
    F = {_chave(n): v for n, v in fatos(pergunta, robo).items()}; falta = []
    def poe(m):
        k = _chave(m.group(1)); v = F.get(k)
        if v is None:   # não é fato da loja: é uma RESPOSTA VIVA? (as consultas do cérebro, ferramentas.py — um mecanismo só)
            import ferramentas; v = ferramentas.viva(m.group(1), robo)
        if v is None: falta.append(m.group(1).strip())
        return str(v or '')
    pedacos = [re.sub(r'\{([^{}]+)\}', poe, l['resposta']) for l in usadas]
    if falta: return {'resposta': None, 'falta': falta, 'licao': usadas[0]}
    texto = junta(pedacos, {'lingua': _lingua(pergunta)})
    if not texto: return None   # os pedaços são de línguas diferentes: a memória não mistura — vai pensar
    if conta:
        _usou(usadas)
        for k, l in de: _ULTIMA[(robo, k)] = l
    return {'resposta': texto, 'licao': usadas[0], 'juntou': pedacos if len(pedacos) > 1 else None}


# A JUNÇÃO (dono 12/12, falas 324–328; esboço: work/esbocos/stella-estudo/ESBOCO.md "A JUNÇÃO"): entre a memória (ou o motor) e a resposta,
# monta a fala dos pedaços como gente fala — medido na colheita: 76% das respostas ao dono têm "senhor" e 934 que não são cumprimento
# começam com um; coladas, saía "senhor" duas vezes e o bom-dia repetido. UM lugar só, para a memória e para o motor:
#   1 um tratamento (o "senhor" que chama fica no 1º pedaço que o tem) · 2 um cumprimento · 3 a mesma língua (pedaço com marca de outra
#   língua = a memória não responde; a do motor não se recusa) · 4 a ordem e o "nada sobrando" são da pronta() · 5 cada pedaço uma frase
#   inteira · e as frases de conferência saem da conversa (antes vigia.sem_conferencia — a PERSONALIDADE-ARGUS, 02/12: "Nunca diz
#   'Conferi' sem uma conferência que rodou agora"; 10/12: "Bom dia, senhor. Presente, senhor. Conferido."). Ligações mais naturais e o
#   tom do sentimento: quando a escola tiver aprendido (o caso guarda os pedaços, `juntou`, e o veredito do dono é o gabarito).
_TRATA = r'(?:senhor|senhora|se[ñn]or|se[ñn]ora)'
_VOCATIVO = re.compile(r'(?:^\s*|,\s*)%s\s*(?=[,.!?…]|$)' % _TRATA, re.I)
_SAUDA = re.compile(r'^\s*¡?\s*(?:bom dia|boa tarde|boa noite|ol[aá]|oi[eê]?|hola|buen[oa]s?(?:\s+(?:d[ií]as|tardes|noches))?|buen d[ií]a)\b[\s,!.]*(?:%s\b[\s,!.]*)?' % _TRATA, re.I)
_DE_CONFERENCIA = ('conferido', 'selo dado', 'sem selo', 'confiro de novo')


def _lingua(t):
    """'pt', 'es' ou None (a frase não tem marca de língua nenhuma) — a conta das marcas é a da ponte (ponte_stella.lingua_marcas), uma só"""
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'central')); import ponte_stella
    es, pt = ponte_stella.lingua_marcas(t); return 'es' if es > pt else 'pt' if pt > es else None


def _inteira(t):
    t = t.strip(' ,')
    return (t[0].upper() + t[1:] + ('' if re.search(r'[.!?…]$', t) else '.')) if t else ''


def junta(pedacos, ficha=None):
    """→ a fala. pedacos = as respostas de cada pedaço do pedido, na ordem (a memória: ficha = {'lingua'}; volta None se os pedaços são de
    línguas diferentes) ou o TEXTO do motor (ficha None: as frases dele são os pedaços, e nada se recusa)."""
    if ficha is None:
        F = [f for f in re.split(r'(?<=[.!?])\s+', (pedacos or '').strip()) if f]
        P = [f for f in F if f.strip(' .!').lower() not in _DE_CONFERENCIA and not f.lower().startswith('encontrei isto')]
        if not P: return pedacos   # a fala era SÓ a expressão: fica como veio (melhor que mudo)
    else:
        P = [str(p) for p in pedacos if str(p).strip()]
        L = {x for x in [ficha.get('lingua')] + [_lingua(p) for p in P] if x}
        if len(L) > 1: return None
    out, tratou, saudou = [], False, False
    for p in P:
        t = p.strip(); m = _SAUDA.match(t)
        if m and saudou: t = t[m.end():]
        elif m: saudou = True
        if tratou: t = _VOCATIVO.sub('', t)
        elif _VOCATIVO.search(t): tratou = True
        t = _inteira(t)
        if t: out.append(t)
    return ' '.join(out)


# O CONTADOR DE USO (dono 10/12 08:10, com os três cuidados): cada lição sabe quantas vezes foi para uma resposta (`usos`) e quando
# (`usada_em`). (1) GRAVA JUNTANDO: as contagens ficam na máquina e vão ao caderno de uma vez (JUNTA usos ou ESPERA segundos) — o corpo
# que cai antes perde só esses minutos de contagem, nunca uma lição. (2) Mostra USO, não qualidade: muito usada não quer dizer certa (o
# "acertou" é o veredito do dono). (3) NUNCA apaga nem tira de uso sozinho: paradas() só LISTA as que ninguém usou, para o dono olhar.
_USOS = {}      # (ofício, texto) → vezes ainda não gravadas
_DESDE = [0]    # quando a primeira dessas contagens chegou
JUNTA, ESPERA = 20, 600


def _usou(L):
    for l in L: k = (l.get('robo'), l.get('texto')); _USOS[k] = _USOS.get(k, 0) + 1
    if L and not _DESDE[0]: _DESDE[0] = time.time()
    if sum(_USOS.values()) >= JUNTA or (_DESDE[0] and time.time() - _DESDE[0] >= ESPERA): guarda_usos()


def guarda_usos():
    """as contagens juntadas vão para as lições (a que foi esquecida no meio do caminho só deixa de contar)"""
    import guarda
    if not _USOS: return 0
    with guarda._TRAVA:
        L = _le('licoes.jsonl'); hoje = time.strftime('%Y-%m-%d'); n = 0
        for l in L:
            v = _USOS.get((l.get('robo'), l.get('texto')))
            if v: l['usos'], l['usada_em'] = l.get('usos', 0) + v, hoje; n += 1
        _USOS.clear(); _DESDE[0] = 0
        if n: _grava('licoes.jsonl', L)
    return n


def paradas(dias=60, agora=None):
    """as lições em uso que a Stella estudou e NINGUÉM usou há `dias` (nem desde que nasceram): só a lista, para o dono olhar — nada
    muda aqui. A do dono nunca entra (ele ensinou, ela vale)."""
    corte = time.strftime('%Y-%m-%d', time.localtime((agora or time.time()) - dias * 86400))
    return [l for l in _le('licoes.jsonl') if l.get('estado') in ('aprovada', 'provada') and l.get('de') != 'dono'
            and (l.get('usada_em') or l.get('em', '')[:10] or '9999') < corte]


PARADAS = re.compile(r'^\s*(?:argus[\s,:]+)?(?:quais\s+)?(?:as\s+)?li[cç][oõ]es\s+paradas\b', re.I)


def _escolhe(robo, pergunta='', n=6):
    """as lições valendo (aprovadas pelo dono ou provadas) do ofício do robô, das que o TOCAM e do saber de todos: primeiro as do
    ASSUNTO de que a pergunta fala, depois as que têm palavra em comum. Sem assunto achado: as que mais têm a ver e, sem palavra em
    comum, as mais novas (uma lição do dono vale sempre um pouco). → (as n lições, quantas delas têm mesmo a ver com a pergunta)"""
    M = _mapa_licoes(robo); V = M['V']
    q = palavras(pergunta); A = {_chave(a) for a in do_assunto(pergunta, robo)}
    dele = {i for a in A for i in M['assunto'].get(a, ())}
    comum = lambda i: len(q & M['pal'][i])
    I = dele | {i for w in q for i in M['por'].get(w, ())} | (set() if A else set(M['dono']))   # o que tem a ver; sem relação, só a lição do DONO (vale sempre um pouco) — a dos livros e do estudo não entra à toa
    I = sorted(sorted(I), key=lambda i: (i in dele, comum(i), V[i].get('em', '')), reverse=True)[:n]
    return [V[i] for i in I], sum(1 for i in I if i in dele or comum(i))


RESPOSTA = re.compile(r'^\s*(?:argus[\s,:]+)?resposta\s*[:\-–]\s*([^=]{2,120}?)\s*=\s*(.+)$', re.I | re.S)


def ensina_pronta(robo, pergunta, resposta, oficio=None, de='dono', prova=None):
    """O DONO ENSINA A RESPOSTA PRONTA ("Argus, resposta: bom dia = Bom dia, senhor."): a lição dele, já valendo, com a pergunta e a
    resposta escritas; a mesma resposta ensinada de novo com outra pergunta soma a pergunta. O assunto é o que a pergunta acha — ou a
    própria pergunta vira o assunto (a ficha nasce com ela)."""
    pergunta, resposta = pergunta.strip()[:120], resposta.strip()[:400]; L = _le('licoes.jsonl')
    l = next((x for x in L if x.get('de') == de and x.get('robo') == (oficio or robo) and x.get('resposta') == resposta and x.get('estado') != 'aposentada'), None)
    a = l['assunto'] if l else (next(iter(do_assunto(pergunta)), None) or pergunta)   # a mesma resposta = o mesmo assunto, dito de outro jeito
    ficha(a, None if _ficha(fichas(), a) else (oficio or robo), nomes=[pergunta])     # o jeito de dizer vira um nome da ficha
    if not l:
        l = {'robo': oficio or robo, 'texto': 'Quando disserem "%s", responda: %s' % (pergunta, resposta), 'de': de, 'estado': 'aprovada' if de == 'dono' else 'provada',
             'assunto': a, 'perguntas': [], 'resposta': resposta, 'em': time.strftime('%Y-%m-%dT%H:%M:%S')}; L.append(l)
        if prova: l['prova'] = prova
    if not any(_chave(p) == _chave(pergunta) for p in l['perguntas']): l['perguntas'].append(pergunta)
    _grava('licoes.jsonl', L); return l


# A COLHEITA NA MEMÓRIA (dono 12/12: "colocar a colheita na memória devidamente organizado"; "você não vai criar função duplicada"): a
# entrada ÚNICA do material colhido — a colheita juntada e o estudo de frases (escola/estudo.junta_colhido chama esta) — no MESMO caderno
# de sempre, sem caderno à parte: a SITUAÇÃO vira a FICHA (os jeitos de dizer = os nomes dela; as etiquetas ofício · língua · para quem ·
# categoria · grupo) e cada RESPOSTA uma lição COLHIDA, que vale só como resposta pronta (_mapa_licoes). Em lote: lê e grava uma vez.
# O jeito que está em DUAS situações que o mesmo robô vê (a dele e a de todos, na mesma língua — medido na entrada de 12/12: sem isso,
# "Argus, tudo bem?" respondia com a situação "parar a conferência") NÃO vira nome de nenhuma: volta como DÚVIDA para o Estuda (a escola é
# que aprende a separar). O "{robo}" dos jeitos (o nome do robô em aberto) sai do jeito.
LINGUAS = {'pt': 'português', 'es': 'espanhol'}


def _nome_colhido(x):   # o nome da ficha leva o ofício, a língua e o para quem por extenso: "pt"/"es" (2 letras) a memória não lê
    return '%s (%s · %s · para %s)' % (x.get('situacao') or x.get('assunto'), x['area'], LINGUAS.get(x.get('lingua'), x.get('lingua') or '?'), x.get('para') or 'todos')


def colhe(itens):
    """itens = as situações colhidas {area, lingua, para, situacao, categoria, grupo, colhido: {jeitos, respostas}} →
    {'fichas': novas, 'licoes': novas, 'duvidas': [{'jeito', 'lingua', 'area', 'fichas': [...]}]}. A mesma situação de novo soma o que é novo."""
    agora = time.strftime('%Y-%m-%dT%H:%M:%S'); A = fichas(); L = _le('licoes.jsonl')
    porchave = {_chave(a['assunto']): a for a in A}
    norma = lambda t: ' '.join(re.findall(r'\w+', (t or '').lower()))
    tem = {(l.get('robo'), _chave(l.get('assunto')), norma(l.get('resposta'))) for l in L if l.get('resposta')}
    S = []
    for x in itens:
        J = [j for j in (re.sub(r'\s+', ' ', re.sub(r'\{robo\}', ' ', t or '')).strip(' ,.') for t in (x.get('colhido') or {}).get('jeitos') or []) if _chave(j)]
        S.append((x, _nome_colhido(x), J))
    onde = {}
    for x, nome, J in S:
        for j in J: onde.setdefault((x.get('lingua'), _chave(j)), {}).setdefault((x['area'], nome), j)
    tira, duvidas = {}, []
    for (lg, k), O in onde.items():
        if len(O) < 2: continue
        juntos = set()
        for r in casa.ROBOS:   # o que um robô vê junto: as fichas dele e as de todos (o dono, com a digital, vê os dois "para quem")
            ve = {n for (of, n) in O if of in (r, TODOS)}
            if len(ve) > 1: juntos |= ve
        for n in juntos: tira.setdefault(n, set()).add(k)
        if juntos: duvidas.append({'jeito': next(iter(O.values())), 'lingua': lg, 'area': next((of for of, n in O if of != TODOS), TODOS), 'fichas': sorted(juntos)})
    nf = nl = 0
    for x, nome, J in S:
        k = _chave(nome); f = porchave.get(k)
        if not f:
            f = {'assunto': nome[:120], 'oficio': x['area'], 'nomes': [], 'muda': False, 'fonte': 'colheita', 'fatos': {}, 'em': agora}
            A.append(f); porchave[k] = f; nf += 1
        f.update({c: x[c] for c in ('lingua', 'para', 'categoria', 'grupo', 'situacao') if x.get(c)}); f['de'] = 'colheita'
        f['nomes'] = sorted({n.strip().lower()[:60] for n in list(f['nomes']) + [j for j in J if _chave(j) not in tira.get(nome, ())] if _chave(n) and _chave(n) != k})
        for r in (x.get('colhido') or {}).get('respostas') or []:
            t = (x['area'], k, norma(r))
            if not r.strip() or t in tem: continue
            tem.add(t); nl += 1
            L.append({'robo': x['area'], 'texto': r.strip()[:400], 'de': 'colheita', 'estado': 'colhida', 'assunto': f['assunto'], 'perguntas': [], 'resposta': r.strip()[:400], 'em': agora})
    if nf or S: _grava('assuntos.jsonl', A)
    if nl: _grava('licoes.jsonl', L)
    return {'fichas': nf, 'licoes': nl, 'duvidas': duvidas}


# APRENDER COM O USO (dono 10/12 11:30: "verificar por que ele não está 'aprendendo' e usando a própria memória" — o "bom dia argus" foi
# respondido igual três vezes pela IA e nada ficou). A pergunta que o cérebro PENSOU e respondeu IGUAL nas últimas APRENDE_EM vezes vira
# resposta da memória — pelo MESMO caminho do "resposta: … = …" (ensina_pronta: ficha + lição), só que de='uso' e com a prova escrita.
# O SILÊNCIO DO DONO NÃO É APROVAÇÃO (os casos de 10/12: "Estou na Sala do Argus, na nuvem" saiu igual quatro vezes, estando no PC, e
# ele reclamou comigo, não com o Argus). Por isso SOZINHA ela só guarda o que não pode estar errado:
#   · CORTESIA — a resposta não afirma nada além do que a pergunta disse ("Bom dia Argus" → "Bom dia, senhor.");
#   · RESPOSTA VIVA — a resposta é o que uma consulta do cérebro diz agora: guarda "{onde estou}", consultada na hora, nunca o texto parado.
# Resposta que afirma um fato sem consulta (número, lugar, estado da loja) NÃO é guardada sozinha, por mais que se repita. Também não:
# pergunta que pede consulta, gesto no app, "não sei", e pergunta que já levou um "errado" do dono (essa só ele ensina).
# A reclamação logo depois de uma resposta da memória APOSENTA a lição aprendida sozinha (desaprende) — a do dono ninguém tira.
APRENDE_EM = 3
VIVAS_SEM_BUSCA = ('onde estou',)   # as consultas do cérebro (ferramentas.py) que respondem sem termo de busca
_CORTESIA = set('senhor senhora ola oie bom boa dia tarde noite tudo bem como posso ajudar ajudo ajuda servir sirvo ordens disposicao disponha obrigado nada imagina aqui presente claro pois nao prazer '
                # o espanhol (molde do estudo 1c, dono 12/12 05:32 "Sim": a lista era só português — uma das raízes achadas no teste de 11/12)
                'hola buen buena buenos buenas dias tardes noches todo bien puedo ayudar ayudo ayuda servirle sirvo sus ordenes usted disposicion gracias muchas nada claro gusto placer igualmente senor senora aqui presente'.split())   # palavras que não afirmam fato nenhum


def cortesia(resposta, pedido=''):
    """A TRAVA DO FATO, num lugar só (o molde do estudo 1c, dono 12/12 05:32 "Sim"; antes só dentro de aprende_do_uso): a resposta é só
    cortesia — sem número e sem afirmar nada além do que o pedido disse e das palavras de cortesia (pt e es)? Quem usa: o aprender com o uso
    e o estudo das frases (estudo.faz, item 'frase'). Resposta que afirma alguma coisa só vale como {resposta viva} — isso quem decide é quem chama."""
    import confere
    diz = set(confere.palavras(_sem_numero(resposta)))
    return bool(diz) and not re.search(r'\d', resposta or '') and diz <= (set(confere.palavras(por_extenso(pedido))) | _CORTESIA)
_NAO_SOUBE = ('nao sei', 'nao possuo', 'nao tenho', 'nao consegui', 'nao consigo', 'nao encontrei', 'nao achei', 'no se', 'no estoy')


def _pedido(t): return ' '.join(sorted(palavras(t) - _ENCHE))   # a mesma pergunta, dita com ou sem "Argus", "agora", "tá"/"está"


def _sem_numero(t): return re.sub(r'\S*\d\S*', '#', t or '').strip()


def aprende_do_uso(robo, pedido):
    """chamada depois de cada caso → a lição nova (dict) se ESTA pergunta acabou de virar resposta da memória; None se ainda não."""
    k = _pedido(pedido)
    if not k: return None
    C = [c for c in _le('casos.jsonl') if c.get('robo') == robo]
    if any(c.get('veredito') == 'ruim' and _pedido(c.get('pedido')) == k for c in C): return None
    vezes = [c for c in C if _pedido(c.get('pedido')) == k and c.get('degrau') != 'Memória']
    U = vezes[-APRENDE_EM:]
    if len(U) < APRENDE_EM: return None
    r = (U[-1].get('resposta') or '').strip()
    if not r or len(r) >= 300 or len({_sem_numero(c.get('resposta')) for c in U}) != 1: return None
    if any(c.get('acao') for c in U): return None
    import unicodedata
    cru = ''.join(x for x in unicodedata.normalize('NFD', r.lower()) if unicodedata.category(x) != 'Mn')
    if any(n in cru for n in _NAO_SOUBE): return None
    import ferramentas, confere
    if ferramentas.antecipa(pedido): return None   # a resposta depende de uma consulta (muda com o dia, com a tela)
    limpo = re.sub(r'^\s*%s[\s,:]+' % re.escape(robo), '', (pedido or '').strip(), flags=re.I).strip(' ?!.') or pedido
    if not confere.palavras(_sem_numero(r)): return None
    if cortesia(r, pedido): resposta = r   # cortesia: nada além do que foi dito
    else:   # afirma alguma coisa: só se for o que uma consulta viva diz AGORA
        viva = next((n for n in VIVAS_SEM_BUSCA if confere.tem_fonte(_sem_numero(r), ferramentas.viva(n, robo) or '', 0.8)), None)
        if not viva:   # um FATO sem consulta: não guardo sozinha — PERGUNTO ao dono, uma vez só (número parado nem pergunto: envelhece)
            if re.search(r'\d', r) or pronta(robo, pedido, conta=False): return None
            L = _le('licoes.jsonl')
            if any(l.get('de') == 'uso' and l.get('chave') == k and l.get('robo') == robo for l in L): return None   # já perguntei (esperando, recusada)
            l = {'robo': robo, 'texto': 'Quando disserem "%s", responda: %s' % (limpo, r), 'de': 'uso', 'estado': 'pendente', 'chave': k, 'pergunta': limpo,
                 'resposta': r, 'caso': U[-1].get('id'), 'em': time.strftime('%Y-%m-%dT%H:%M:%S')}
            L.append(l); _grava('licoes.jsonl', L); return l
        resposta = '{%s}' % viva
    ja = pronta(robo, pedido, conta=False)
    if ja: return None   # a memória já responde (o dono ensinou, ou aprendi antes)
    return ensina_pronta(robo, limpo, resposta, de='uso', prova='respondi igual %d vezes (a última em %s) e o dono não reclamou' % (APRENDE_EM, U[-1].get('em', '')[:16]))


def desaprende(robo, pedido):
    """o dono reclamou de uma resposta que saiu da memória: a lição aprendida SOZINHA ou COLHIDA que respondeu sai de uso (fica guardada como
    aposentada). A que respondeu = a que SAIU de verdade (_ULTIMA), não uma conferida de novo: com a variação, conferir de novo podia sortear outra."""
    try: P = _pedacos(_achados(pedido, robo))
    except Exception: P = None
    alvo = _ULTIMA.get((robo, P[0][3])) if P else None
    if not alvo or alvo.get('de') not in ('uso', 'colheita'): return None
    L = _le('licoes.jsonl')
    for l in L:
        if l.get('de') == alvo.get('de') and l.get('resposta') == alvo.get('resposta') and l.get('assunto') == alvo.get('assunto') and l.get('estado') != 'aposentada':
            l['estado'], l['aposentada_em'], l['motivo'] = 'aposentada', time.strftime('%Y-%m-%dT%H:%M:%S'), 'o dono reclamou da resposta'
            _grava('licoes.jsonl', L); return l
    return None


APRENDEU = re.compile(r'^\s*(?:argus[\s,:]+)?o\s+que\s+(?:voc[eê]|vc|tu|c[eê])\s+(?:j[aá]\s+)?aprendeu\b', re.I)


def aprendidas(robo): return [l for l in _valendo(robo) if l.get('de') == 'uso']


def licoes(robo, pergunta='', n=6, conta=False):
    """o texto das lições escolhidas para a pergunta. conta=True (a resposta a alguém): as que têm a ver com a pergunta contam um uso."""
    L, k = _escolhe(robo, pergunta, n)
    if conta: _usou(L[:k])
    return '\n'.join('- ' + l['texto'] for l in L)


def para_o_cerebro(robo, pergunta, conta=True):
    """o que vai na ficha a cada pergunta: as lições do dono e os casos parecidos. conta=False: quem pede não está respondendo a
    ninguém (o estudo lendo as fontes) — não conta como uso."""
    partes = []
    l = licoes(robo, pergunta, conta=conta)
    if l: partes.append('O QUE O DONO TE ENSINOU (vale sempre):\n' + l)
    F = fatos(pergunta, robo)
    if F: partes.append('OS FATOS DA LOJA (só estes valem; o que está "ainda não sei" você NÃO inventa: diga que vai confirmar e passe para o '
                        'WhatsApp do dono):\n' + '\n'.join('- %s: %s' % (n, v if v is not None else 'ainda não sei') for n, v in sorted(F.items())))
    e = exemplos(robo, pergunta)
    if e: partes.append('CASOS PARECIDOS QUE VOCÊ JÁ VIVEU:\n' + e)
    return '\n\n'.join(partes)
