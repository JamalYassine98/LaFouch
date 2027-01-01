"""✎ AS LIÇÕES: o que a memória aprendeu, uma por linha. A regra (“ao cliente, diga o prazo”) vai ao motor de fora que for pensar; a resposta pronta (as perguntas e a resposta
já escrita) sai sem motor nenhum (atendimento).

    quem ensina: o dono → ensina, ensina_resposta · um livro do projeto → le_livros · o elogio dele → aprende_do_elogio · a colheita (atendimento.colhe)
    quem tira:   o dono, com “esquece: …” (ordens_do_dono) · a reclamação dele → desaprende
    quem lê:     a pergunta → escolhe → para_o_motor

Cada uma diz de quem é, quem a ensinou e se vale; quantas vezes foi usada também, mas isso só conta: nada sai de uso sozinho."""
import glob, os, re, time, zlib
import casa, atendimento, cadernos, casos_da_conversa, fatos_da_loja, fichas
from intelecto import chave, palavras, por_extenso

CADERNO = 'licoes.jsonl'
VALE = ('aprovada', 'provada')      # o dono a ensinou, ou ela passou na prova
COLHIDA = 'colhida'                 # veio da colheita: vale só como resposta pronta, fora do que o motor lê, da busca e das contas


# ── O MAPA ──────────────────────────────────────────────────────────────────────────────────────

_MAPA = {}          # robô → (a versão do caderno, o mapa)


def mapa(robo):
    """as lições que valem para este robô (as dele, as que o tocam, as de todos) → {'V': elas · 'pal': as palavras de cada uma · 'por': palavra → lições · 'assunto':
    assunto → lições · 'resp': assunto → [(a que tem resposta pronta, as palavras de cada pergunta)] · 'dono': as que ele ensinou}"""
    L = cadernos.le(CADERNO); v = cadernos.versao(CADERNO); m = _MAPA.get(robo)
    if m and m[0] == v and v[1] is not None: return m[1]
    V = [l for l in L if fichas.do_robo(l, robo) and l.get('estado') in VALE]; pal, por, assunto, resp = [], {}, {}, {}
    for i, l in enumerate(V):
        p = palavras(l.get('texto') or ''); pal.append(p)
        for w in p: por.setdefault(w, []).append(i)
        if l.get('assunto'):
            k = chave(l['assunto']); assunto.setdefault(k, []).append(i)
            if l.get('resposta'): resp.setdefault(k, []).append((l, [w for w in (palavras(x) for x in l.get('perguntas') or []) if w]))
    for l in L:
        if l.get('estado') == COLHIDA and l.get('resposta') and l.get('assunto') and fichas.do_robo(l, robo): resp.setdefault(chave(l['assunto']), []).append((l, []))
    M = {'V': V, 'pal': pal, 'por': por, 'assunto': assunto, 'resp': resp, 'dono': [i for i, l in enumerate(V) if l.get('de') == 'dono']}
    _MAPA[robo] = (v, M); return M


def valendo(robo): return list(mapa(robo)['V'])
def aprendidas(robo): return [l for l in valendo(robo) if l.get('de') == 'uso']        # as que o elogio do dono ensinou


# ── QUEM ENSINA ─────────────────────────────────────────────────────────────────────────────────

def _agora(): return time.strftime('%Y-%m-%dT%H:%M:%S')


def ensina(robo, texto, *, de, assunto='', fonte='', L=None, **mais):
    """UMA LIÇÃO, já valendo. de = quem ensina (dono · professor · livro · stella…), sempre dito. A mesma lição, ensinada de novo, troca a anterior. L = as linhas do
    caderno, para quem já está na vez de gravar (um livro inteiro, a folha) → a lição"""
    texto = (texto or '').strip()[:400]
    l = dict({'robo': robo, 'texto': texto, 'de': de, 'estado': 'aprovada', 'em': _agora()}, **mais)
    if assunto: l['assunto'] = assunto
    if fonte: l['fonte'] = fonte[:300]
    def poe(L): L[:] = [x for x in L if not (x.get('robo') == robo and x.get('texto', '').lower() == texto.lower())] + [l]; return L
    if L is None: cadernos.muda(CADERNO, poe)
    else: poe(L)
    return l


def ensina_resposta(robo, pergunta, resposta, *, de, prova=None, assunto=None):
    """UMA RESPOSTA PRONTA. A mesma resposta com outra pergunta soma a pergunta. O assunto: a ficha que já se sabe qual é (assunto), a que a pergunta acha, ou a própria
    pergunta, que vira ficha; e o jeito de perguntar vira um nome dela → a lição"""
    pergunta, resposta = pergunta.strip()[:120], resposta.strip()[:400]
    def acha(L): return next((x for x in L if x.get('de') == de and x.get('robo') == robo and x.get('resposta') == resposta and x.get('estado') != 'aposentada'), None)
    l = acha(cadernos.le(CADERNO)); feita = []
    a = l['assunto'] if l else ((assunto if assunto and fichas.acha(fichas.todas(), assunto) else None) or next(iter(atendimento.do_assunto(pergunta)), None) or pergunta)
    fichas.completa(a, None if fichas.acha(fichas.todas(), a) else robo, nomes=[pergunta])
    def poe(L):
        l = acha(L)
        if not l:
            l = {'robo': robo, 'texto': 'Quando disserem "%s", responda: %s' % (pergunta, resposta), 'de': de, 'estado': 'aprovada' if de == 'dono' else 'provada',
                 'assunto': a, 'perguntas': [], 'resposta': resposta, 'em': _agora(), **({'prova': prova} if prova else {})}; L.append(l)
        if not any(chave(p) == chave(pergunta) for p in l['perguntas']): l['perguntas'].append(pergunta)
        feita[:] = [l]; return L
    cadernos.muda(CADERNO, poe); return feita[0]


# ── OS LIVROS DO PROJETO ────────────────────────────────────────────────────────────────────────

LIVRO_OFICIO = re.compile(r'^_Of[ií]cio:\s*([a-z]+)', re.I | re.M)                  # a página que diz de quem é: só ela é livro
LIVRO_LINHA = re.compile(r'^- (.*?)\s*(?:_\(fonte: (.*)\)_)?\s*$')


def le_livros(pasta=None):
    """CADA LINHA DE UM LIVRO (memoria/conhecimentos) VIRA UMA LIÇÃO do ofício dele, com a fonte, e é lida uma vez só: a ficha do livro anota as que já leu. Por isso a que o dono
    mandou esquecer não volta; a linha que mudou é lição nova, e a que saiu do livro é apagada. As lições entram primeiro, e só depois a ficha diz que as
    leu: parou no meio, lê-se de novo → {'novas', 'sairam', 'livros'}"""
    livros = _os_livros(pasta or casa.memoria('conhecimentos')); feito = {'novas': 0, 'sairam': 0, 'livros': len(livros)}
    def nas_licoes(L):
        feito.update(novas=0, sairam=0)
        for nome, oficio, assunto, linhas, lidas in livros:
            for h, (txt, fonte) in linhas.items():
                if h not in lidas: ensina(oficio, txt, de='livro', assunto=assunto, fonte=('%s — %s' % (nome, fonte)).strip(' —'), L=L, livro=nome, linha=h); feito['novas'] += 1
            fica = [l for l in L if not (l.get('livro') == nome and l.get('linha') not in linhas and l.get('estado') in VALE)]
            feito['sairam'] += len(L) - len(fica); L[:] = fica
        return L if feito['novas'] or feito['sairam'] else None
    def nas_fichas(A):
        for nome, oficio, assunto, linhas, _ in livros:
            f = fichas.acha(A, assunto) or fichas.nasce(A, assunto); f.update(oficio=oficio, fonte='livro: %s' % nome, lidas=sorted({*(f.get('lidas') or []), *linhas}))
        return A
    if nas_licoes(cadernos.le(CADERNO)) is None: return feito       # nada mudou nos livros: não pede a vez
    cadernos.muda(CADERNO, nas_licoes); fichas.muda(nas_fichas); return feito


def _os_livros(pasta):
    """→ [(o nome, o ofício, o assunto, {a linha: (o texto, a fonte)}, as linhas que a ficha dele já leu)]"""
    livros, A = [], fichas.todas()
    for p in sorted(glob.glob(os.path.join(pasta, '*.md'))):
        t = open(p, encoding='utf-8').read(); m = LIVRO_OFICIO.search(t)
        if not m: continue
        nome = os.path.basename(p)[:-3]; titulo = next((l.lstrip('# ').strip() for l in t.splitlines() if l.startswith('#')), nome)
        assunto = (titulo.split('(')[0].strip().lower() or nome)[:60]; linhas = {}
        for l in t.splitlines():
            x = LIVRO_LINHA.match(l)
            if x and len(x.group(1)) > 10: linhas[str(zlib.crc32(x.group(1).encode()))] = (x.group(1), x.group(2) or '')
        livros.append((nome, m.group(1).lower(), assunto, linhas, set((fichas.acha(A, assunto) or {}).get('lidas') or [])))
    return livros


# ── O QUE SE APRENDE DO ELOGIO ──────────────────────────────────────────────────────────────────

VIVAS = ('onde estou',)             # as consultas que respondem sem termo de busca: a resposta guarda a pergunta delas, e não o que disseram
NAO_MUDA = palavras('agora então entao hein mesmo viu favor pfv aqui cara mano amigo querido querida')         # o que não muda o pedido
_NAO_SOUBE = ('nao sei', 'nao possuo', 'nao tenho', 'nao consegui', 'nao consigo', 'nao encontrei', 'nao achei', 'no se', 'no estoy')
_CORTESIA = set('senhor senhora ola oie bom boa dia tarde noite tudo bem como posso ajudar ajudo ajuda servir sirvo ordens disposicao disponha obrigado nada imagina aqui presente claro pois nao prazer '
                'hola buen buena buenos buenas dias tardes noches todo bien puedo ayudar ayudo ayuda servirle sirvo sus ordenes usted disposicion gracias muchas nada claro gusto placer igualmente senor senora aqui presente'.split())       # palavras que não afirmam fato nenhum


def _pedido(t): return ' '.join(sorted(palavras(t) - NAO_MUDA))         # a mesma pergunta, dita com ou sem "Argus", "agora", "tá"
def _sem_numero(t): return re.sub(r'\S*\d\S*', '#', t or '').strip()


def cortesia(resposta, pedido=''):
    """A TRAVA DO FATO: a resposta é só cortesia? Sem número, e sem afirmar nada além do que o pedido disse e das palavras de cortesia (português e espanhol)"""
    from fonte import confere
    diz = set(confere.palavras(_sem_numero(resposta)))
    return bool(diz) and not re.search(r'\d', resposta or '') and diz <= (set(confere.palavras(por_extenso(pedido))) | _CORTESIA)


def aprende_do_elogio(robo, pedido):
    """o dono gostou da resposta que um motor pensou para esta pergunta: ela vira resposta pronta, se não envelhece → a lição, ou None (e por quê, em cada linha)"""
    k = _pedido(pedido); C = [c for c in casos_da_conversa.todos(robo) if _pedido(c.get('pedido')) == k] if k else []
    if any(c.get('veredito') == 'ruim' for c in C): return None                         # já levou um "errado": essa, só ele ensina
    c = next((c for c in reversed(C) if c.get('degrau') not in casos_da_conversa.SEM_MOTOR and c.get('veredito') == 'bom'), None)
    r = ((c or {}).get('resposta') or '').strip()
    if not r or len(r) >= 300 or c.get('acao'): return None                             # não foi um motor que pensou; é comprida; ou foi um gesto no app
    if any(n in casa.sem_acento(r.lower()) for n in _NAO_SOUBE): return None            # ele disse que não sabe
    if c.get('consultas'): return None                                                  # veio de uma consulta: muda com o dia, com a tela
    resposta = _a_que_nao_envelhece(robo, pedido, r)
    if not resposta or atendimento.pronta(robo, pedido, conta=False, quem='dono'): return None          # envelhece; ou a memória já responde a isto
    return ensina_resposta(robo, fichas.sem_nome(robo, (pedido or '').strip()) or pedido, resposta, de='uso', assunto=None if c.get('herdou') else c.get('gaveta'),
                           prova='o dono disse que serviu: "%s" (%s)' % ((c.get('porque') or '')[:80], c.get('em', '')[:16]))


def _a_que_nao_envelhece(robo, pedido, r):
    """a resposta como se guarda: a cortesia, como foi dita · a que é o que uma consulta diz agora, só o nome da consulta ("{onde estou}") · o fato sem número · None: envelhece"""
    from fonte import confere, ferramentas
    if not confere.palavras(_sem_numero(r)): return None
    if cortesia(r, pedido): return r
    viva = next((n for n in VIVAS if confere.tem_fonte(_sem_numero(r), ferramentas.viva(n, robo) or '', 0.8)), None)
    return '{%s}' % viva if viva else None if re.search(r'\d', r) else r


# ── O QUE A RECLAMAÇÃO TIRA ─────────────────────────────────────────────────────────────────────

def nome(l): return [str(l.get('assunto'))[:120], str(l.get('texto') or l.get('resposta') or '')[:400]]         # o nome de uma lição dentro de um caso


def desaprende(robo, caso):
    """o dono reclamou de uma resposta da memória: a lição que a deu (a que o caso guardou na hora) sai de uso, se foi aprendida do elogio ou colhida. Fica guardada, e a que
    ele ensinou ninguém tira → a lição, ou None"""
    k = (caso or {}).get('licao'); alvo = []
    if not k: return None
    def tira(L):
        alvo[:] = [l for l in L if fichas.do_robo(l, robo) and l.get('de') in ('uso', 'colheita') and l.get('estado') != 'aposentada' and nome(l) == list(k)][:1]
        for l in alvo: l.update(estado='aposentada', aposentada_em=_agora(), motivo='o dono reclamou da resposta')
        return L if alvo else None
    cadernos.muda(CADERNO, tira); return alvo[0] if alvo else None


# ── QUANTO CADA UMA É USADA ─────────────────────────────────────────────────────────────────────

_USOS = {}                          # (ofício, texto) → vezes ainda não gravadas
_DESDE = [0]                        # quando a primeira delas chegou
JUNTA, ESPERA = 20, 600             # leva a conta ao caderno de uma vez: tantos usos, ou tantos segundos. Se a máquina cai antes, perde-se a conta, nunca uma lição
PARADA = 60                         # dias sem ninguém usar


def usou(L):
    for l in L:
        if l.get('estado') == COLHIDA: continue
        k = (l.get('robo'), l.get('texto')); _USOS[k] = _USOS.get(k, 0) + 1; _DESDE[0] = _DESDE[0] or time.time()


def usos_cheios(): return sum(_USOS.values()) >= JUNTA or bool(_USOS) and time.time() - _DESDE[0] >= ESPERA         # é hora de levar a conta ao caderno?


def guarda_usos():
    """a conta vai às lições, depois da resposta: o caderno é grande, e ninguém espera por isso (ciclo.conversa_guardada) → quantas lições mudaram"""
    if not _USOS: return 0
    U = {}; _DESDE[0] = 0; hoje = time.strftime('%Y-%m-%d'); n = [0]
    while _USOS: k, v = _USOS.popitem(); U[k] = v       # uma a uma: a que a conversa contar agora fica para a próxima
    def conta(L):
        n[0] = 0
        for l in L:
            v = U.get((l.get('robo'), l.get('texto')))
            if v: l['usos'], l['usada_em'] = l.get('usos', 0) + v, hoje; n[0] += 1
        return L if n[0] else None
    cadernos.muda(CADERNO, conta); return n[0]


def paradas():
    """as que ela estudou e ninguém usou há PARADA dias: só a lista, para o dono olhar. A que ele ensinou nunca entra"""
    corte = time.strftime('%Y-%m-%d', time.localtime(time.time() - PARADA * 86400))
    return [l for l in cadernos.le(CADERNO) if l.get('estado') in VALE and l.get('de') != 'dono' and (l.get('usada_em') or l.get('em', '')[:10] or '9999') < corte]


# ── AS QUE VÃO AO MOTOR DE FORA ─────────────────────────────────────────────────────────────────

QUANTAS = 6                         # quantas vão com uma pergunta


def escolhe(robo, pergunta='', *, quem):
    """as lições para esta pergunta: primeiro as do assunto dela, depois as que têm palavra em comum, e as mais novas na frente. Sem assunto achado, as do dono
    entram sempre; a dos livros e a do estudo, só com alguma relação → (as QUANTAS primeiras, quantas delas têm mesmo a ver)"""
    M = mapa(robo); V = M['V']; q = palavras(pergunta); A = {chave(a) for a in atendimento.do_assunto(pergunta, robo, quem)}
    dele = {i for a in A for i in M['assunto'].get(a, ())}
    def comum(i): return len(q & M['pal'][i])
    I = dele | {i for w in q for i in M['por'].get(w, ())} | (set() if A else set(M['dono']))
    I = sorted(sorted(I), key=lambda i: (i in dele, comum(i), V[i].get('em', '')), reverse=True)[:QUANTAS]
    return [V[i] for i in I], sum(1 for i in I if i in dele or comum(i))


def da_pergunta(robo, pergunta='', conta=False, *, quem):
    """o texto das escolhidas, uma por linha. conta = é para responder a alguém: as que têm a ver contam um uso"""
    L, k = escolhe(robo, pergunta, quem=quem)
    if conta: usou(L[:k])
    return '\n'.join('- ' + l['texto'] for l in L)


def para_o_motor(robo, pergunta, conta=True, *, quem):
    """O QUE A MEMÓRIA MANDA COM A PERGUNTA: as lições, os fatos da loja e os casos parecidos. conta = False: ninguém está sendo respondido (o estudo lendo as fontes)"""
    partes = []
    l = da_pergunta(robo, pergunta, conta=conta, quem=quem)
    if l: partes.append('O QUE O DONO TE ENSINOU (vale sempre):\n' + l)
    F = fatos_da_loja.da_pergunta(pergunta, robo, quem)
    if F: partes.append('OS FATOS DA LOJA (só estes valem; o que está "ainda não sei" você NÃO inventa: diga que vai confirmar e passe para o '
                        'WhatsApp do dono):\n' + '\n'.join('- %s: %s' % (n, v if v is not None else 'ainda não sei') for n, v in sorted(F.items())))
    e = casos_da_conversa.exemplos(robo, pergunta)
    if e: partes.append('CASOS PARECIDOS QUE VOCÊ JÁ VIVEU:\n' + e)
    return '\n\n'.join(partes)
