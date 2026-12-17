import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
sys.path[:0] = [casa.memoria(), casa.cerebro()]   # a memória mora em memoria/ (12/12, a casa arrumada); o cérebro ao lado
# O APRENDIZADO DA STELLA (B5 do plano aprovado 06/12 20:56; dono 23:55: "sim, imediatamente… se consertarmos todos os bugs ele fica
# sem coisas para consertar"). É da Stella, não do Argus nem do Groq: MORA NA NUVEM (dono 07/12 04:47, guarda.py — stellaAprendizado);
# a máquina onde ela está (PC ou nuvem) guarda a cópia em <central>/aprendizado.
#   PARTE 1 · O DIÁRIO DE CASOS: cada pedido do dono vira um caso (o pedido, a tela, o que ele respondeu, o que a mão fez, o resultado)
#             e a mensagem seguinte do dono dá o VEREDITO (bom / ruim). Ao responder, ele relê os casos parecidos que deram certo
#             (e os que deram errado, para não repetir). O caso MORA NA CONVERSA (a gaveta CONVERSAS, dono 14/12: memoria/conversa.py —
#             a fala do robô leva o caso); até 14/12 era o caderno stellaAprendizado/casos, que repetia o pedido e a resposta.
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


# LER A FRASE é do INTELECTO (cerebro/intelecto — dono 12/12: "você pode fazer, esta livre"; as abreviações, o plural, o sem-acento, o erro de uma
# letra e as palavras vazias moravam aqui até 12/12): a memória só GUARDA e acha a ficha com o que o intelecto leu.
sys.path.insert(0, casa.cerebro()); from intelecto import lista as _lista, palavras, por_extenso, perto as _perto, chave as _chave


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
    """PARA QUEM: a regra é da casa (casa.VE_O_CLIENTE) — o dono vê tudo; o cliente, só o que é para ele ou para os dois."""
    return quem == 'dono' or x.get('para') in casa.VE_O_CLIENTE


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
    no_jeito = {l['de_colhida'] for l in V if l.get('de_colhida')}   # as colhidas que este robô já disse no JEITO DELE (no_jeito): a dele vale, a crua sai
    for l in L:   # A COLHIDA (a colheita, 12/12) vale SÓ como resposta pronta: fora do texto que o motor lê, da busca e das listas
        if l.get('estado') == 'colhida' and l.get('resposta') and l.get('assunto') and _de_quem(l, robo) and l.get('texto') not in no_jeito: resp.setdefault(_chave(l['assunto']), []).append((l, []))
    M = {'V': V, 'pal': pal, 'por': por, 'assunto': assunto, 'resp': resp, 'dono': [i for i, l in enumerate(V) if l.get('de') == 'dono']}
    _MAPA[('licoes', robo)] = (v, M)
    if len(_PAL) > 4 * (sum(len(x[1].get('V', ())) + len(x[1].get('A', ())) for x in _MAPA.values()) + 1000): _PAL.clear()   # não cresce sem fim
    return M


def _intelecto_lista(pergunta):
    """as palavras da pergunta, na ordem, com o ERRO DE DIGITAÇÃO perdoado: a palavra de 5+ letras que não é de nenhuma ficha mas está a
    uma letra de um nome das fichas vale como ele. Só contra os nomes das fichas (do mapa, pelo tamanho: só as de uma letra a mais ou a
    menos) e nunca palavra curta."""
    M = _mapa_fichas(); V, T = M['V5'], M['tam']
    perto = lambda w: min((v for n in (len(w) - 1, len(w), len(w) + 1) for v in T.get(n, ()) if _perto(w, v)), default=w) if len(w) >= 5 and w not in V else w
    return [perto(w) for w in _lista(pergunta)]


def _intelecto(pergunta): return set(_intelecto_lista(pergunta))


# ── parte 1 · o diário de casos ─────────────────────────────────────────────────────────────────────────────────────────────────
def _conversa():
    """a gaveta CONVERSAS (memoria/conversa.py), ao lado — NA MESMA CAIXA: a caixa de quem chamou é <caixa>/aprendizado, a conversa é
    <caixa>/memoria (a prova que passa uma caixa de mentira nunca lê nem escreve a conversa de verdade)."""
    import conversa
    if PASTA: conversa.PASTA = os.path.join(os.path.dirname(PASTA), 'memoria')
    return conversa


def caso(robo, pedido, tela, resposta, acao=None, resultado=None, em=None, estranhos=None, degrau=None, juntou=None, lugar='reuniao', consultas=None, gaveta=None, herdou=False, tipo=None, hesitou=None):
    """um pedido do dono e o que aconteceu, guardado NA CONVERSA (a fala do robô leva o caso). resposta = o que ele disse; resultado = o
    que a mão contou ('toquei em …') ou o 'Não toquei' — a verdade do app. estranhos = o que a conferência não achou na fonte (pensar e
    conferir = exercício, dono 07/12): o caso fica marcado PARA ESTUDO."""
    agora = time.time(); c = {'id': '%s-%d' % (robo, int(agora * 1000)), 'tela': tela, 'acao': acao, 'resultado': (resultado or '')[:200], 'veredito': None}
    if estranhos: c['estudar'] = list(estranhos)[:6]
    if degrau: c['degrau'] = str(degrau)[:40]   # quem respondeu (Memória · Groq · Haiku…): o aprender com o uso só conta o que foi PENSADO
    if juntou: c['juntou'] = [str(x)[:200] for x in juntou][:6]
    if tipo: c['tipo'] = str(tipo)[:20]   # o tipo que o motor disse (pessoas · conta · tela…): o veredito ensina a escada neste tipo (G3)
    if consultas: c['consultas'] = [str(x)[:40] for x in consultas][:6]   # as consultas que a resposta usou (G1): resposta que muda com o dia
    if gaveta and herdou: c['herdou'] = True   # F3: a gaveta veio da conversa de antes (a frase não é um jeito de dizê-la)
    if hesitou: c['hesitou'] = [str(x)[:120] for x in hesitou][:2]   # as duas fichas entre as quais o intelecto hesitou: vira o estudo "é a X ou a Y?" (estudo.lista)
    if gaveta: c['gaveta'] = str(gaveta)[:120]   # a ficha que o intelecto leu no pedido: o veredito do dono ensina a ela o jeito que resolveu   # A JUNÇÃO (12/12): os pedaços que ela juntou — o veredito do dono logo depois é o gabarito dela
    em = em or time.strftime('%Y-%m-%dT%H:%M:%S', time.localtime(agora)) + '.%03d' % (int(agora * 1000) % 1000)   # o momento, em milésimos (como o id): dois casos nunca são o mesmo
    _conversa().lembra(robo, lugar, em, (pedido or '')[:300], (resposta or '')[:500], caso=c); return c['id']


NINGUEM = 'ninguém'   # o 'degrau' do caso em que o cérebro não respondeu (estava fora): dito no caso, nunca deduzido (14/12)
SEM_MOTOR = ('Memória', NINGUEM, 'Escada', 'Ferramenta')   # quem respondeu SEM pensar (a memória, ninguém, a escada que mandou à sessão, o código de uma ferramenta): não ensina motor nem vira resposta pronta


def casos(robo=None):
    """os casos (os de um robô, ou os de todos os que conversam — casa.CORPOS), na ordem: {id, robo, em, pedido, resposta, tela, acao, resultado, veredito…}"""
    return sorted((c for r in ([robo] if robo else casa.CORPOS) for c in _conversa().casos(r)), key=lambda c: c.get('em') or '')


BOM = ('exatamente', 'excelente', 'perfeito', 'muito bem', 'isso mesmo', 'isso aí', 'certo', 'ótimo', 'otimo', 'parabéns', 'gostei', 'maravilha')
RUIM = ('não fez', 'nao fez', 'não é isso', 'nao e isso', 'errado', 'errou', 'mentira', 'inventou', 'me ignora', 'ignorando', 'não apertou',
        'nao apertou', 'não tocou', 'nao tocou', 'não funcionou', 'nao funcionou', 'burro', 'pior', 'bugado', 'bugou',
        'não entendeu', 'nao entendeu', 'não entendi o que', 'burrinho')   # 08/12: "Você não entendeu, Argus" (o caso da mãe) não virava veredito


def julga(texto, robo=None):
    """O VEREDITO NA FALA DO DONO → 'bom' · 'ruim' · 'misto' · None. PELO INTELECTO primeiro (dono 14/12 08:32–08:37: a lista de palavras é
    remendo): ele lê a frase inteira e a ficha que ele leu diz o veredito (as situações de elogio e reclamação da colheita, marcadas bom /
    ruim / misto; a reclamação do JEITO — "falou demais" — não é veredito: vai ao jeito de falar). 'misto' ("obrigado, mas ainda não
    resolveu") não ensina nada — é a ponte: ele pergunta o que falta e o caso fica para estudo. O intelecto leu uma ficha sem veredito (um "bom
    dia") = None. Sem o intelecto (a nuvem) ou na dúvida dele: a reserva, as palavras (BOM/RUIM): 'ruim' ganha de 'bom'."""
    f = lida(texto, robo) if robo else None
    if f: return f.get('veredito')
    t = ' %s ' % (texto or '').lower()
    if any(r in t for r in RUIM): return 'ruim'
    if any(re.search(r'\b%s\b' % re.escape(b), t) for b in BOM): return 'bom'
    return None


def veredito(robo, texto_do_dono, cita=None):
    """a mensagem do dono logo depois de um caso dá o veredito do ÚLTIMO caso dele ainda sem veredito (uma vez só). cita = a hora da fala que
    o dono CITOU (arrastou para responder, como no WhatsApp — dono 14/12 09:12): o veredito vai ao caso daquela fala (o último até aquela hora).
    A VOZ (o item 7, dono 14/12 16:3x): a reclamação ou o elogio da VOZ ("sua voz tá robótica", "gostei da sua voz" — as situações marcadas
    da_voz na colheita) não é veredito do que ele disse: vai ao banco de erros da Voz (fala_julgada) e o caso fica sem veredito."""
    f_ = lida(texto_do_dono, robo) if robo else None
    if f_ and f_.get('da_voz'):
        C = casos(robo)
        if cita: C = [c for c in C if (c.get('em') or '') <= cita][-1:]
        return fala_julgada(robo, C[-1] if C else None, f_['da_voz'], texto_do_dono)
    v = julga(texto_do_dono, robo)
    if not v: return None
    C = casos(robo)
    if cita: C = [c for c in C if (c.get('em') or '') <= cita][-1:]   # a fala citada: o caso mais novo até a hora dela
    for c in reversed(C):
        if c.get('veredito') is not None: return None
        _conversa().julgou(robo, c['id'], v, (texto_do_dono or '')[:200])
        if v == 'ruim' and c.get('degrau') == 'Memória': desaprende(robo, c.get('pedido'))   # a reclamação desfaz o que aprendi sozinha
        if v == 'bom' and c.get('gaveta') and not c.get('herdou') and c.get('pedido'):   # F1 (dono 14/12 09:03 "Sim"): A CONVERSA VIRA JEITO
            ensina_gaveta(sem_nome(robo, c['pedido']), c['gaveta'])
        if v == 'ruim' and c.get('gaveta') and not c.get('herdou') and c.get('pedido') and (lida(texto_do_dono, robo) or {}).get('erro') == 'entendeu':
            # F2 (dono 14/12 09:05 "Sim"): "VOCÊ ENTENDEU ERRADO" = a frase NÃO É desta gaveta — a aula "parece mas não é" do intelecto. Só quando a
            # bronca é de ENTENDER (a ficha da bronca diz erro='entendeu'): "você inventou" ou "errou a conta" é a resposta que saiu errada, não a gaveta
            ensina_gaveta(sem_nome(robo, c['pedido']), nao=[c['gaveta']])
        if v in ('bom', 'ruim') and c.get('degrau') not in (None,) + SEM_MOTOR:   # G3 (dono 14/12: "uma lição da ESCOLA ensina toda a stella"):
            # o MESMO veredito ensina a ESCADA — o dono é o conferente de cima do degrau que pensou (o caderno dela, o placar 'escada')
            try: sys.path.insert(0, casa.cerebro()); import escada; escada.anota_dono(c['degrau'], c.get('tipo'), v == 'bom')
            except Exception: pass   # sem o caderno: o resto do veredito vale (nunca para a conversa)
        if c.get('gaveta') and c.get('consultas'):   # O JEITO QUE RESOLVEU (C, o fim; dono 14/12 08:11 "Sim"): o veredito vai à ficha
            A = fichas(); f = _ficha(A, c['gaveta']); r = (f or {}).get('resolve') or {}
            if f and v == 'bom': f['resolve'] = {'ferramenta': c['consultas'][-1], 'em': (c.get('em') or '')[:10], 'caso': c['id']}; _grava('assuntos.jsonl', A)
            elif f and v == 'ruim' and r.get('ferramenta') in c['consultas']: f.pop('resolve'); _grava('assuntos.jsonl', A)   # errou com ela: a ficha esquece (o misto não mexe)
        return v
    return None


def resolve_de(f):
    """O QUE RESOLVE A SITUAÇÃO (dono 15/12 01:07–01:14, juntar o Argus: "a memória sabe qual ferramenta resolve"; o circuito: a escada
    segue a memória) → ('ferramenta', o nome) · ('sessao', None) · ('conversa', None) · (None, None) sem marca. A marca do professor vem da
    colheita (resolve.por); a do veredito do dono (o jeito que resolveu: resolve.ferramenta com o caso) é uma ferramenta e vale mais."""
    r = (f or {}).get('resolve') or {}
    if r.get('ferramenta'): return 'ferramenta', r['ferramenta']
    return (r['por'], None) if r.get('por') in ('sessao', 'conversa') else (None, None)


def sem_nome(robo, texto):
    """a frase sem o nome do robô no começo ("Argus, confere a tela" → "confere a tela"): é ela que vira jeito de dizer a gaveta"""
    return re.sub(r'^\s*%s[\s,:]+' % re.escape(robo or ''), '', (texto or '').strip(), flags=re.I).strip(' ?!.') if robo else (texto or '').strip(' ?!.')


def escolhas(nomes):
    """AS OPÇÕES DE UMA DÚVIDA DO INTELECTO, numeradas para quem responde (a escada na conversa e o Estuda): "1) <assunto> — como dizem:
    …". → (o texto, as fichas na ordem) ou (None, []) se alguma ficha não existe mais"""
    A = fichas(); F = [_ficha(A, n) for n in nomes]
    if not F or not all(F): return None, []
    return '\n'.join('%d) %s — como dizem: %s' % (k + 1, f['assunto'], '; '.join(f.get('nomes', [])[:4]) or '—') for k, f in enumerate(F)), F


def ensina_gaveta(frase, certa=None, nao=()):
    """O CAMINHO ÚNICO QUE ENSINA AS GAVETAS DO INTELECTO (dono 14/12 23:58: "o meu próprio veredito seria um ensinamento, é tudo um só
    sistema"): a frase É da ficha certa (mais um jeito de dizê-la — o nome da ficha, F1) e NÃO É das fichas em nao (o "parece mas não é",
    F2). Quem ensina: o veredito do dono e a dúvida respondida no Estuda (estudo.faz_escolha). O próximo estudo do intelecto lê os dois
    (escola/treina.material). Só fichas que existem; a frase vazia ou comprida demais (o corte do nome: 60) não ensina. → quantas mudaram"""
    fr = (frase or '').strip()[:120]
    if not fr: return 0
    A = fichas(); n = 0
    f = _ficha(A, certa) if certa else None
    if f and len(fr) < 60 and _chave(fr) not in {_chave(x) for x in f['nomes']} and _chave(fr) != _chave(f['assunto']):
        f['nomes'] = sorted({*f['nomes'], fr.lower()}); f['aulas'] = f.get('aulas', 0) + 1; n += 1
    for g in nao:
        f = _ficha(A, g)
        if f and fr not in (f.get('nao_e') or []): f['nao_e'] = ((f.get('nao_e') or []) + [fr])[-30:]; f['aulas'] = f.get('aulas', 0) + 1; n += 1
    if n: _grava('assuntos.jsonl', A)
    return n


def aulas_pendentes():
    """quantas aulas da conversa o intelecto ainda não estudou (o 'aulas' de cada ficha, contado por ensina_gaveta) — o motivo do estudo
    dele (cerebro/ciclo.py)"""
    return sum(f.get('aulas', 0) for f in fichas())


def aulas_estudadas():
    """o estudo do intelecto terminou (entregue ou barrado pela trava): a conta zera — o próximo estudo espera aulas novas"""
    A = fichas(); mexeu = [f.pop('aulas') for f in A if f.get('aulas')]
    if mexeu: _grava('assuntos.jsonl', A)


def hesitou(robo, quem='dono'):
    """AS DUAS FICHAS ENTRE AS QUAIS O INTELECTO HESITOU na última frase que ele leu (intelecto.hesitou → a ficha da colheita de cada
    gaveta: _nome_colhido), ou None (o maior, desde 16/12, ainda não diz a segunda: sempre None). A conversa guarda no caso (caso(hesitou=…)); o Estuda pergunta "é a X ou a Y?"."""
    try: import intelecto; H = intelecto.hesitou()
    except Exception: return None
    if not H: return None
    M = _mapa_fichas()
    F = [M['chave'].get(_chave(_nome_colhido({'situacao': g['situacao'], 'area': g['oficio'], 'lingua': g['lingua'], 'para': g['para']}))) for g in H]
    F = [f['assunto'] for f in F if f and _de_quem(f, robo) and _para(f, quem)]
    return F if len(F) == 2 and F[0] != F[1] else None


def fala_julgada(robo, caso_, v, texto_do_dono):
    """O DONO JULGOU A VOZ de uma resposta (bom · ruim): cada frase dela que está no banco de falas (caixa/voz/banco-falas.json) vai ao
    BANCO DE ERROS da Voz como um pedido 'ensina' na caixa (o setor voz: cerebro/intelecto/voz/aprende.ensina → a escola: o Intelecto reaprende
    a julgar a voz com o ouvido do dono). Volta None (não é veredito do que ele disse); sem a caixa (a nuvem, as provas): nada."""
    if not caso_ or v not in ('bom', 'ruim') or not PASTA: return None
    CX = os.path.dirname(PASTA); resp = caso_.get('resposta') or ''
    try: B = json.load(open(os.path.join(CX, 'voz', 'banco-falas.json'), encoding='utf-8'))
    except (OSError, ValueError): return None
    os.makedirs(os.path.join(CX, 'pedidos'), exist_ok=True)
    for et, e in B.items():
        w = os.path.join(CX, 'resultados', str(e.get('pedido') or ''), 'fala.wav')
        if e.get('robo') == robo and e.get('frase') and e['frase'] in resp and os.path.isfile(w):
            i = 'voz-ensina-%s-%d' % (et[:12], int(time.time() * 1000))
            json.dump({'id': i, 'setor': 'voz', 'ensina': {'arquivo': w, 'texto': e['frase'], 'lingua': e.get('lingua') or 'pt', 'fala': v,
                       'motivo': (texto_do_dono or '')[:200], 'robo': robo}}, open(os.path.join(CX, 'pedidos', i + '.json'), 'w', encoding='utf-8'), ensure_ascii=False)
    return None


def exemplos(robo, pergunta, n=3):
    """os casos PARECIDOS (palavras do pedido em comum) com veredito: os bons como exemplo a seguir, os ruins como erro a não repetir."""
    q = palavras(pergunta)
    if not q: return ''
    C = [c for c in casos(robo) if c.get('veredito') in ('bom', 'ruim')]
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
    sys.path.insert(0, casa.memoria()); import estudo   # o estudo da memória, ao lado (13/12)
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
    C = [c for c in casos(robo) if c.get('veredito') == 'ruim']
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
        C = casos(robo)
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
    L = _intelecto_lista(pergunta); q = set(L); out = []; M = _mapa_fichas(); lg = (_lingua(pergunta) or 'pt') if robo else None   # empate = português (a regra da ponte: a língua em que o dono mais fala)
    f = _do_intelecto(pergunta, robo, quem, M) if robo else None
    if f: return [(0, f, q)]   # O INTELECTO ENTENDEU A FRASE INTEIRA (C2): a gaveta dele cobre todas as palavras
    for i in sorted({i for w in q for i in M['por'].get(w, ())}):   # só as fichas que têm alguma palavra dita (pelo mapa)
        if robo and not (_de_quem(M['A'][i], robo) and _para(M['A'][i], quem)): continue
        if lg and M['A'][i].get('lingua') not in (None, lg): continue   # a língua da frase (quando ela diz; a ficha do dono não tem língua)
        p = max((p for p in M['nomes'][i] if p <= q), key=len, default=None)
        if p: out.append((min(L.index(w) for w in p), M['A'][i], set(p)))
    return sorted(out, key=lambda x: x[0])


def _mais_perto(F, entendeu, pergunta, M, n):
    """das fichas F (posições no mapa), as n que mais têm em comum — no nome ou num jeito de dizer — com as palavras da INTERPRETAÇÃO do
    intelecto e as da frase que ele leu; a ordem das palavras só desempata dentro do que o ENDEREÇO já escolheu (_pelo_endereco)."""
    q = _intelecto(entendeu) | _intelecto(pergunta)
    return [M['A'][i] for _, i in sorted((-max((len(q & p) / len(q | p) for p in M['nomes'][i]), default=0), i) for i in F)[:n]]


def _pelo_endereco(entendeu, pergunta, robo, quem, M):
    """A MEMÓRIA PROCURADA PELO ENDEREÇO (dono 17/12: a biblioteca — "para achar fichas parecidas devia ser pelo contexto e não pela palavra";
    a 1ª decisão, convívio ou trabalho, e depois a gaveta; antes: as 6 fichas com mais palavras em comum, e "hoy" trazia "só por hoje"). Das
    fichas de quem vai responder e para quem fala, na língua da frase, o INTELECTO escolhe pelo SENTIDO, descendo o endereço que a colheita
    deu a cada uma (DA_COLHEITA): a CATEGORIA → o GRUPO dela → as situações do grupo. → as fichas candidatas (até intelecto.maior.ENDERECO)
    ou None (nenhuma categoria ou grupo é o da frase: vale a reserva, as palavras). A ficha sem endereço (a que o dono ensinou, a que nasceu
    do uso) entra junto com as do grupo quando tem palavra do que foi dito: não se perde."""
    import intelecto
    lg = _lingua(pergunta) or 'pt'; teto = intelecto.maior.ENDERECO
    E = [i for i, f in enumerate(M['A']) if _de_quem(f, robo) and _para(f, quem) and f.get('lingua') in (None, lg)]
    def escolhe(F, campo, nivel, dentro):
        """o intelecto escolhe, entre os valores do campo nas fichas F, o da frase → as fichas dele (um valor só: é ele, sem perguntar)"""
        V = {}
        for i in F:
            if M['A'][i].get(campo): V.setdefault(M['A'][i][campo], []).append(i)
        N = sorted(V, key=lambda v: (-len(V[v]), v))[:teto]
        if len(N) < 2: return V.get(N[0]) if N else None, N[0] if N else None
        k = intelecto.gaveta(pergunta, [(v, ' · '.join(dentro(V[v]))[:150]) for v in N], teto=teto, nivel=nivel)
        return (V[N[k]], N[k]) if k is not None else (None, None)
    grupos = lambda F: [g for g, _ in __import__('collections').Counter(M['A'][i].get('grupo') for i in F if M['A'][i].get('grupo')).most_common(5)]
    nomes = lambda F: [str(M['A'][i].get('situacao') or M['A'][i]['assunto']).replace('-', ' ') for i in F[:3]]
    F, cat = escolhe(E, 'categoria', 'a categoria', grupos)
    if not F or cat == TRABALHO: return None   # AS ORDENS DE TRABALHO FICAM FORA DO INTELECTO ATÉ A AULA DAS ORDENS (dono 16/12 21:59 "É uma boa idéia"):
    # os livros dele são de atendimento — "Toque em peças" (21:20) virou "o cliente quer ver as peças" e ele conferiu a tela em vez de tocar.
    # A ordem segue o caminho de antes (o cérebro escolhe a ferramenta). Sai com a aula.
    G, g = escolhe(F, 'grupo', 'o grupo', nomes)
    if G is None:
        if any(M['A'][i].get('grupo') for i in F): return None   # a categoria tem grupos e nenhum é o da frase (conferido 17/12: sem isto, "Que podemos hacer hoy?" caía numa ficha solta)
        G = F                                                    # a categoria ainda sem grupos: as fichas dela
    q = _intelecto(entendeu) | _intelecto(pergunta)
    soltas = [i for i in E if not M['A'][i].get('categoria') and any(q & p for p in M['nomes'][i])]   # a ficha sem endereço só entra se FALA do que foi dito
    return _mais_perto(G + soltas, entendeu, pergunta, M, teto) or None


def _do_intelecto(pergunta, robo, quem, M):
    """O INTELECTO PRIMEIRO (a regra A do dono; desde 16/12 o MAIOR — 19:15 "instalar o intelecto maior no lugar do intelecto menor"), NESTA
    ORDEM (16/12 21:16): 1 ele lê a frase sozinho e diz o que ela quer (intelecto.interpreta) · 2 a memória é procurada pelo ENDEREÇO, com o
    que ele entendeu (_pelo_endereco: a categoria, o grupo) · 3 ele diz qual das situações do grupo é a da frase (intelecto.gaveta) → a ficha.
    Nenhuma bate, a memória não trouxe nada ou sem o maior (a nuvem, o PC com ele desligado) → None: vale a reserva, as palavras (o resto de _achados).
    POR ENQUANTO SÓ A CONVERSA DO DONO (dono 16/12 20:14): o cliente do site continua como estava até ele mandar."""
    if quem != 'dono': return None
    try:
        import intelecto
        e = intelecto.interpreta(pergunta)
        if not e: return None
        C = _pelo_endereco(e[0], pergunta, robo, quem, M)
        if not C: return None
        i = intelecto.gaveta(pergunta, [(f.get('situacao') or f['assunto'], ' · '.join(list(f.get('nomes') or [])[:2])) for f in C], teto=intelecto.maior.ENDERECO)
    except Exception: return None
    return C[i] if i is not None else None


def segue(robo, f, quem='dono'):
    """A CONVERSA DE ANTES PELO INTELECTO (dono 14/12 11:04: "assim o contexto não se perde na conversa"): a frase que o intelecto leu COM CERTEZA
    como continuação (a ficha da colheita marcada 'continua': "sim", "quis dizer X", "é a Y", "não, espera, falei errado") segue o ASSUNTO do
    caso anterior, qualquer que seja (trabalho ou conversa) → a ficha dele, ou None. Quem decide é o intelecto, não a dúvida."""
    if not (f and f.get('continua')): return None
    C = casos(robo); c = C[-1] if C else {}
    g = _ficha(fichas(), c['gaveta']) if c.get('gaveta') else None
    return g if g and _de_quem(g, robo) and _para(g, quem) else None


def lida(pergunta, robo, quem='dono'):
    """a ficha que o INTELECTO leu na frase (com certeza) e que a memória tem — ou None. A conversa usa para saber o que a frase pede (G1)."""
    return _do_intelecto(pergunta, robo, quem, _mapa_fichas())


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


TRABALHO = 'trabalho'   # a categoria da colheita que é PEDIDO DE TRABALHO (olhar uma tela, abrir o Teste, o preço): pede FAZER, não falar


def _so_faz(f, l):
    """O PEDIDO DE TRABALHO NÃO SE RESPONDE COM TEXTO PRONTO (G1, dono 14/12 07:44 "Sim"; "Argus, resume tudo que você avisou hoje" →
    "Certo, senhor. Desde onde?"): a ficha colhida da categoria trabalho só confirma — quem resolve é a ferramenta, que o cérebro escolhe.
    O que o DONO ensinou nessa ficha continua valendo (a lição dele não é colhida)."""
    return f.get('categoria') == TRABALHO and l.get('de') == 'colheita'


def _crua(l, robo):
    """a resposta COLHIDA para todos que este robô ainda não disse no jeito dele (a ficha única, 0b)"""
    return bool(l.get('estado') == 'colhida' and l.get('robo') != robo and casa.personalidade(robo))


def _intelecto_monta(pergunta, f, licoes):
    """a fala que o INTELECTO monta com as respostas da ficha que ele leu → (a fala, o tipo) · False (subir) · None (sem o maior)"""
    try: import intelecto; return intelecto.monta(pergunta, f.get('situacao') or f['assunto'], [l['resposta'] for l in licoes])
    except Exception: return None


def pronta(robo, pergunta, minimo=0.6, conta=True, quem='dono'):
    """A MEMÓRIA RESPONDE POR PEDAÇOS (dono 10/12 10:03: "Bom dia" · "Oi, cade você?" · "Salve, kd vc?" — "tudo isso são interações que
    um ser humano faz"): a frase é desmontada nos assuntos que a memória reconhece (cumprimento + onde você está), cada um responde com
    a lição dele e as respostas saem juntas, na ordem em que foi dito. Só responde se entendeu a frase TODA (sobrar mais que uma palavra
    solta = não é com a memória: vai pensar). {nome} na resposta = um fato da loja ou uma resposta viva.
    A VARIAÇÃO (dono 12/12 05:48, a colheita valendo — parte 1): de cada pedaço, TODAS as respostas que servem — as das fichas daquele
    pedaço, a do dono junto com as colhidas (fala 330) — e uma sorteada, nunca a mesma da última vez (se só há uma, ela). Desde 16/12, quando
    o INTELECTO leu a frase inteira, é ele quem MONTA a fala com essas respostas (intelecto.monta) em vez do sorteio — ou manda subir. conta=False:
    só conferir (aprender com o uso) — não conta uso nem a última. quem = quem fala ('dono' · 'cliente': o site e o modo visita).
    → {'resposta': texto, 'licao'} · {'resposta': None, 'falta': [fatos que a loja ainda não sabe], 'licao'} · None (não há pronta)"""
    achados = _achados(pergunta, robo, quem)
    if not achados: return None
    q0 = _intelecto(pergunta); q = q0 | {w for _, f, _ in achados for w in palavras(f['assunto'])}   # disse "frete": vale como "entrega"
    R = _mapa_licoes(robo)['resp']; usadas, cobre, de = [], set(), []
    lido = lida(pergunta, robo, quem) if len(achados) == 1 else None; montada = {}   # a ficha que o INTELECTO leu na frase inteira (a mesma leitura do _achados: não pergunta de novo)
    if lido is not achados[0][1]: lido = None
    for _, F, p, k in _pedacos(achados):
        boas = []
        for l, P in (x for f in F for x in R.get(_chave(f['assunto']), ()) if not _so_faz(f, x[0])):
            nota, w = max(((len(q & w) / len(w), w) for w in P), key=lambda x: x[0]) if P else (minimo, frozenset())   # sem perguntas: a resposta geral do assunto
            if nota >= minimo: boas.append((nota, l, w))
        if not boas: return None   # reconheceu o assunto mas não tem a resposta DESTA pergunta: não inventa
        ult = (_ULTIMA.get((robo, k)) or {}).get('resposta')
        suas = [b[1] for b in boas if not _crua(b[1], robo) and b[1].get('resposta') != ult] if lido else []   # o INTELECTO MONTA a fala com as respostas
        random.shuffle(suas)                                                    # da situação que ele leu (16/12, parte 3) — A VARIAÇÃO CONTINUA (dono 16/12 20:59:
        m = _intelecto_monta(pergunta, lido, suas) if suas else None           # "ele repete demais as frases em vez de variar"): as peças são sorteadas e nunca a da
                                                                                # última vez; sem peça nova dele, vale o sorteio de sempre (as colhidas de todos: a ficha única)
        if m is False: return None   # SUBIR: a memória tem a situação mas não as palavras DESTA frase — vai pensar (a escada)
        l = suas[0] if m else random.choice([b[1] for b in boas if b[1].get('resposta') != ult] or [b[1] for b in boas])   # sem o maior: o sorteio de sempre
        if m: montada[id(l)] = m[0]
        cobre |= p; cobre.update(*(b[2] for b in boas))
        if l not in usadas: usadas.append(l); de.append((k, l))
    resto = q0 - cobre - _ENCHE
    if len(resto) > 1 or len(resto) > 0.25 * len(q0): return None   # sobrou coisa que a memória não entendeu
    F = {_chave(n): v for n, v in fatos(pergunta, robo).items()}; falta = []
    def poe(m):
        k = _chave(m.group(1)); v = F.get(k)
        if v is None:   # não é fato da loja: é uma RESPOSTA VIVA? (as consultas do cérebro, ferramentas.py — um mecanismo só)
            from fonte import ferramentas; v = ferramentas.viva(m.group(1), robo)
        if v is None: falta.append(m.group(1).strip())
        return str(v or '')
    pedacos = [re.sub(r'\{([^{}]+)\}', poe, montada.get(id(l)) or l['resposta']) for l in usadas]
    if falta: return {'resposta': None, 'falta': falta, 'licao': usadas[0]}
    # A FICHA ÚNICA (0b, dono 14/12 14:00): a resposta COLHIDA para todos que este robô ainda não disse no jeito dele não sai crua — volta
    # como 'crua' (quem chama a passa pela ficha uma vez e guarda: no_jeito); juntada com outros pedaços, a memória não responde (vai pensar)
    crua = [l for l in usadas if _crua(l, robo)]
    if crua and len(usadas) > 1: return None
    if crua: return {'resposta': None, 'crua': crua[0], 'texto_cru': pedacos[0], 'licao': crua[0]}
    texto = junta(pedacos, {'lingua': _lingua(pergunta)})
    if not texto: return None   # os pedaços são de línguas diferentes: a memória não mistura — vai pensar
    if conta:
        _usou(usadas)
        for k, l in de: _ULTIMA[(robo, k)] = l
    return {'resposta': texto, 'licao': usadas[0], 'juntou': pedacos if len(pedacos) > 1 else None}


# A JUNÇÃO e a LÍNGUA DA FRASE são do sistema de comunicação (cerebro/intelecto — dono 12/12, fala 344: "atualmente não é uma única ferramenta?";
# a junção morou aqui de manhã até a tarde de 12/12): a memória só guarda; o intelecto lê a frase e a junção monta a resposta.
from intelecto import junta, lingua as _lingua


# O CONTADOR DE USO (dono 10/12 08:10, com os três cuidados): cada lição sabe quantas vezes foi para uma resposta (`usos`) e quando
# (`usada_em`). (1) GRAVA JUNTANDO: as contagens ficam na máquina e vão ao caderno de uma vez (JUNTA usos ou ESPERA segundos) — o corpo
# que cai antes perde só esses minutos de contagem, nunca uma lição. (2) Mostra USO, não qualidade: muito usada não quer dizer certa (o
# "acertou" é o veredito do dono). (3) NUNCA apaga nem tira de uso sozinho: paradas() só LISTA as que ninguém usou, para o dono olhar.
_USOS = {}      # (ofício, texto) → vezes ainda não gravadas
_DESDE = [0]    # quando a primeira dessas contagens chegou
JUNTA, ESPERA = 20, 600


def no_jeito(robo, colhida, resposta):
    """A COLHIDA NO JEITO DO ROBÔ (a ficha única, 0b, dono 14/12 14:00: "o novo que deu certo vira memória"): a resposta colhida para
    todos, que o motor reescreveu UMA vez com a ficha de personalidade deste robô, vira lição DELE no mesmo assunto (de='ficha'; a crua
    sai do caminho dele: _mapa_licoes). Daí em diante a memória responde no jeito dele, sem motor."""
    resposta = (resposta or '').strip()[:400]
    if not resposta: return None
    L = _le('licoes.jsonl')
    if any(l.get('robo') == robo and l.get('de_colhida') == colhida.get('texto') for l in L): return None   # já está no jeito dele
    l = {'robo': robo, 'texto': resposta, 'de': 'ficha', 'estado': 'provada', 'assunto': colhida['assunto'], 'perguntas': [], 'resposta': resposta,
         'de_colhida': colhida.get('texto'), 'em': time.strftime('%Y-%m-%dT%H:%M:%S')}
    L.append(l); _grava('licoes.jsonl', L)
    _ULTIMA[(robo, _chave(colhida['assunto']))] = l   # é a resposta que acabou de sair: conta como "a da última vez" (16/12 21:07: sem isto a
    return l                                          # seguinte repetia esta — a pronta() devolve a crua antes de anotar a última)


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
# entrada ÚNICA do material colhido — a colheita juntada e o estudo de frases (memoria/estudo.junta_colhido chama esta) — no MESMO caderno
# de sempre, sem caderno à parte: a SITUAÇÃO vira a FICHA (os jeitos de dizer = os nomes dela; as etiquetas ofício · língua · para quem ·
# categoria · grupo) e cada RESPOSTA uma lição COLHIDA, que vale só como resposta pronta (_mapa_licoes). Em lote: lê e grava uma vez.
# O jeito que está em DUAS situações que o mesmo robô vê (a dele e a de todos, na mesma língua — medido na entrada de 12/12: sem isso,
# "Argus, tudo bem?" respondia com a situação "parar a conferência") NÃO vira nome de nenhuma: volta como DÚVIDA para o Estuda (a escola é
# que aprende a separar). O "{robo}" dos jeitos (o nome do robô em aberto) sai do jeito.
LINGUAS = {'pt': 'português', 'es': 'espanhol'}


def _nome_colhido(x):   # o nome da ficha leva o ofício, a língua e o para quem por extenso: "pt"/"es" (2 letras) a memória não lê
    return '%s (%s · %s · para %s)' % (x.get('situacao') or x.get('assunto'), x['area'], LINGUAS.get(x.get('lingua'), x.get('lingua') or '?'), x.get('para') or 'todos')


DA_COLHEITA = ('lingua', 'para', 'categoria', 'grupo', 'situacao', 'veredito', 'erro', 'continua', 'da_voz', 'resolve')   # o que a colheita passa à ficha, num lugar só (a junção e a ficha leem daqui)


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
        f.update({c: x[c] for c in DA_COLHEITA if x.get(c) and not (c == 'resolve' and (f.get('resolve') or {}).get('caso'))}); f['de'] = 'colheita'   # o que resolve: o que o veredito do dono ensinou (tem o caso) vale mais que a marca do professor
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
    from fonte import confere
    diz = set(confere.palavras(_sem_numero(resposta)))
    return bool(diz) and not re.search(r'\d', resposta or '') and diz <= (set(confere.palavras(por_extenso(pedido))) | _CORTESIA)
_NAO_SOUBE = ('nao sei', 'nao possuo', 'nao tenho', 'nao consegui', 'nao consigo', 'nao encontrei', 'nao achei', 'no se', 'no estoy')


def _pedido(t): return ' '.join(sorted(palavras(t) - _ENCHE))   # a mesma pergunta, dita com ou sem "Argus", "agora", "tá"/"está"


def _sem_numero(t): return re.sub(r'\S*\d\S*', '#', t or '').strip()


def aprende_do_uso(robo, pedido):
    """chamada depois de cada caso → a lição nova (dict) se ESTA pergunta acabou de virar resposta da memória; None se ainda não."""
    k = _pedido(pedido)
    if not k: return None
    C = casos(robo)
    if any(c.get('veredito') == 'ruim' and _pedido(c.get('pedido')) == k for c in C): return None
    vezes = [c for c in C if _pedido(c.get('pedido')) == k and c.get('degrau') not in SEM_MOTOR]   # (sem motor = não pensou: nunca vira resposta)
    U = vezes[-APRENDE_EM:]
    if len(U) < APRENDE_EM: return None
    r = (U[-1].get('resposta') or '').strip()
    if not r or len(r) >= 300 or len({_sem_numero(c.get('resposta')) for c in U}) != 1: return None
    if any(c.get('acao') for c in U): return None
    import unicodedata
    cru = ''.join(x for x in unicodedata.normalize('NFD', r.lower()) if unicodedata.category(x) != 'Mn')
    if any(n in cru for n in _NAO_SOUBE): return None
    from fonte import ferramentas, confere
    if any(c.get('consultas') for c in U): return None   # a resposta veio de uma CONSULTA (muda com o dia, com a tela): o caso diz (G1; antes, as palavras)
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
    if not alvo or alvo.get('de') not in ('uso', 'colheita', 'ficha'): return None   # ficha = a colhida dita no jeito dele (no_jeito)
    L = _le('licoes.jsonl'); achou = None; quando = time.strftime('%Y-%m-%dT%H:%M:%S')
    for l in L:
        mesma = l.get('de') == alvo.get('de') and l.get('resposta') == alvo.get('resposta') and l.get('assunto') == alvo.get('assunto')
        mae = alvo.get('de') == 'ficha' and l.get('estado') == 'colhida' and l.get('texto') == alvo.get('de_colhida')   # a ideia foi recusada: a colhida de onde veio sai junto (não volta crua)
        if (mesma or mae) and l.get('estado') != 'aposentada':
            l['estado'], l['aposentada_em'], l['motivo'] = 'aposentada', quando, 'o dono reclamou da resposta'
            achou = achou or (l if mesma else None)
    if achou: _grava('licoes.jsonl', L)
    return achou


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
