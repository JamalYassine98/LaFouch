import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
# O APRENDIZADO DA STELLA (B5 do plano aprovado 06/12 20:56; dono 23:55: "sim, imediatamente… se consertarmos todos os bugs ele fica
# sem coisas para consertar"). É da Stella, não do Argus nem do Groq: MORA NA NUVEM (dono 07/12 04:47, guarda.py — stellaAprendizado);
# a máquina onde ela está (PC ou nuvem) guarda a cópia em <central>/aprendizado.
#   PARTE 1 · O DIÁRIO DE CASOS: cada pedido do dono vira um caso (o pedido, a tela, o que ele respondeu, o que a mão fez, o resultado)
#             e a mensagem seguinte do dono dá o VEREDITO (bom / ruim). Ao responder, ele relê os casos parecidos que deram certo
#             (e os que deram errado, para não repetir). O caso MORA NA CONVERSA (a gaveta CONVERSAS, dono 14/12: memoria/conversa.py —
#             a fala do robô leva o caso); até 14/12 era o caderno stellaAprendizado/casos, que repetia o pedido e a resposta.
#   PARTE 2 · "Argus, aprende: …" / "Argus, esquece: …" — o dono ensina e desensina direto (a lição dele já nasce aprovada).
#   PARTE 3 · SAIU em 18/12 (dono: "sabe esse argus aprova argus recusa? Tira isso"): o caso que dava errado virava um rascunho de lição
#             do próprio Argus, que ele pedia ao dono para aprovar na hora. Agora o erro só fica no caso (o veredito "ruim") e vai ao
#             Estuda sozinho. O comando "aprova / recusa" (decide) saiu de vez em 19/12 (dono: "como eu interajo com você?" — ninguém
#             aprova o que não viu; aprovar é responder ao que acabou de ser mostrado, não uma palavra solta). A lição que o Estuda
#             deixa 'pendente' (área sem prova) fica guardada sem valer; mostrá-la ao dono e ouvir a resposta dele é parte a fazer.
# Prova: work/stella/provas/prova_aprende.py
import json, os, re, time, random, threading
import aviso

PASTA = None   # a prova troca por uma pasta de mentira


def pasta(*m):
    p = PASTA or casa.pc_central('aprendizado'); os.makedirs(p, exist_ok=True); return os.path.join(p, *m)


def _le(nome):   # o cérebro mora na NUVEM (guarda.py; dono 07/12 04:47); o arquivo de sempre é a cópia desta máquina
    import guarda; return guarda.le('stellaAprendizado', nome.replace('.jsonl', ''), pasta(nome))


def _muda(nome, mudanca):
    """O ÚNICO JEITO DE GRAVAR UM CADERNO: PELA VEZ (guarda.muda) — mudanca(as linhas de AGORA) → as novas, ou None (nada a mudar). A conversa, a escola
    e o Estuda gravam os mesmos cadernos: o que outro mexeu no meio fica. (Até 26/12 havia também um _grava, que punha o caderno inteiro por cima.)"""
    import guarda; return guarda.muda('stellaAprendizado', nome.replace('.jsonl', ''), pasta(nome), mudanca)


def _soma(nome, x): _muda(nome, lambda L: L + [x])   # pela vez: a linha de outro que entrou no meio não se perde


# LER A FRASE é do INTELECTO (cerebro/intelecto — dono 12/12: "você pode fazer, esta livre"; as abreviações, o plural, o sem-acento, o erro de uma
# letra e as palavras vazias moravam aqui até 12/12): a memória só GUARDA e acha a ficha com o que o intelecto leu.
from intelecto import lista as _lista, palavras, por_extenso, perto as _perto, chave as _chave


# O MAPA DA MEMÓRIA (dono 12/12, a colheita valendo — parte 1, o peso: com a colheita, 10.909 fichas e ~100 mil lições, só LER a memória
# levava ~10 s por mensagem — as palavras de todos os nomes e de todas as lições eram refeitas a cada "oi"). Num lugar só: o mapa é feito
# UMA vez e refeito só quando o caderno muda (guarda.versao, o carimbo); quem busca pergunta ao mapa e olha só o que tem as palavras ditas.
_MAPA = {}    # 'fichas' → (versão, mapa) · ('licoes', robo) → (versão, mapa); a frase já lida não se lê de novo: quem lembra é a porta de ler (intelecto.palavras)


def _versao(nome): import guarda; return (pasta(nome), guarda.versao('stellaAprendizado', nome.replace('.jsonl', ''), pasta(nome)))


def _mapa_fichas():
    """as fichas, os nomes de cada uma (em palavras), palavra → fichas que a têm num nome, as palavras de 5+ letras por tamanho
    (o erro de digitação) e a chave → ficha"""
    A = fichas(); v = _versao('assuntos.jsonl'); m = _MAPA.get('fichas')
    if m and m[0] == v and v[1] is not None: return m[1]
    nomes, por, V5 = [], {}, set()
    for i, a in enumerate(A):
        N = [w for w in (palavras(n) for n in [a['assunto']] + list(a.get('nomes') or [])) if w]; nomes.append(N)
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
    D = casa.donos(robo)   # robo = um nome, ou a MESA inteira (a leitura em que o assunto diz quem responde: pela_mesa)
    return (x.get('robo') or x.get('oficio')) in D or any(r in (x.get('toca') or []) for r in D[:-1])


def _para(x, quem):
    """PARA QUEM: a regra é da casa (casa.ve) — quem fala só recebe o que foi escrito para ele ou para todos (o dono nunca recebe a ficha do cliente)."""
    return x.get('para') in casa.ve(quem)


def _mapa_licoes(robo):
    """as lições valendo deste robô (a área dele, a que ele TOCA, o saber de todos), as palavras de cada uma, palavra → lições, assunto →
    lições e, das que têm resposta pronta, as palavras de cada pergunta"""
    L = _le('licoes.jsonl'); v = _versao('licoes.jsonl'); m = _MAPA.get(('licoes', robo))
    if m and m[0] == v and v[1] is not None: return m[1]
    V = [l for l in L if _de_quem(l, robo) and l.get('estado') in ('aprovada', 'provada')]
    pal, por, assunto, resp = [], {}, {}, {}
    for i, l in enumerate(V):
        p = palavras(l.get('texto') or ''); pal.append(p)
        for w in p: por.setdefault(w, []).append(i)
        if l.get('assunto'):
            k = _chave(l['assunto']); assunto.setdefault(k, []).append(i)
            if l.get('resposta'): resp.setdefault(k, []).append((l, [w for w in (palavras(x) for x in l.get('perguntas') or []) if w]))
    for l in L:   # A COLHIDA (a colheita, 12/12) vale SÓ como resposta pronta: fora do texto que o motor lê, da busca e das listas
        if l.get('estado') == 'colhida' and l.get('resposta') and l.get('assunto') and _de_quem(l, robo): resp.setdefault(_chave(l['assunto']), []).append((l, []))
    M = {'V': V, 'pal': pal, 'por': por, 'assunto': assunto, 'resp': resp, 'dono': [i for i, l in enumerate(V) if l.get('de') == 'dono']}
    _MAPA[('licoes', robo)] = (v, M)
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


def na_caixa(CX):
    """a memória é a da caixa de quem atende: a central do PC, o trabalho da nuvem, ou a de mentira de uma prova (que nunca escreve no PC). Esta e a
    das conversas, ao lado (_conversa)"""
    global PASTA
    if CX: PASTA = os.path.join(CX, 'aprendizado'); _conversa()


def caso(robo, pedido, tela, resposta, acao=None, resultado=None, em=None, estranhos=None, degrau=None, juntou=None, lugar='reuniao', consultas=None, gaveta=None, herdou=False, tipo=None, hesitou=None, licao=None, pensou=None, *, quem):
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
    if hesitou: c['hesitou'] = [str(x)[:120] for x in hesitou][:2]   # as fichas da dúvida do intelecto (uma = "é esta ou nenhuma?"): vira o estudo "é a X ou a Y?" (estudo.lista)
    c['quem'] = str(quem)[:20]   # O CARIMBO DA PORTA (dono 18/12): por onde a fala chegou ('dono' = o app dele; 'cliente' = o site) — dito por quem recebeu a mensagem, nunca tirado do texto
    if pensou: c['pensou'] = str(pensou)[:700]   # o que a Stella pensou antes de falar (vontade.responde): volta com a fala, só para ela (bibliotecaria.fio)
    if licao: c['licao'] = _chave_licao(licao)   # a lição que RESPONDEU (a memória): a reclamação do dono desfaz ESTA (desaprende) — fica no caso, vale depois de religar e nos dois corpos
    try:   # O ASSUNTO DA CONVERSA (dono 21/12 16:11–16:24, ponto 2: o fio é o assunto): o que o Intelecto leu NESTA fala — o assunto e se ela o
        import intelecto   # continua (intelecto.assunto, a aula 05 da situação). É com ele que a bibliotecária faz o fio (bibliotecaria.fio)
        a_ = intelecto.assunto(pedido)
        if a_: c['assunto'] = [str(a_[0])[:80], bool(a_[1])]
    except Exception: pass
    if gaveta: c['gaveta'] = str(gaveta)[:120]   # a ficha que o intelecto leu no pedido: o veredito do dono ensina a ela o jeito que resolveu   # A JUNÇÃO (12/12): os pedaços que ela juntou — o veredito do dono logo depois é o gabarito dela
    em = em or time.strftime('%Y-%m-%dT%H:%M:%S', time.localtime(agora)) + '.%03d' % (int(agora * 1000) % 1000)   # o momento, em milésimos (como o id): dois casos nunca são o mesmo
    _conversa().lembra(robo, lugar, em, pedido or '', resposta or '', caso=c); return c['id']   # inteiras, numa gravação só (até 31/12 iam cortadas aqui, e a conversa inteira era gravada de novo por cima)


NINGUEM = 'ninguém'   # o 'degrau' do caso em que o cérebro não respondeu (estava fora): dito no caso, nunca deduzido (14/12)
SEM_MOTOR = ('Memória', NINGUEM, 'Escada', 'Ferramenta', 'Vontade')   # quem respondeu SEM motor (a memória, ninguém, a escada que mandou à sessão, o código de uma ferramenta, a Stella pela vontade dela): não ensina motor nem vira resposta pronta


def casos(robo=None):
    """os casos (os de um robô, ou os de todos os que ensinam — casa.ensinam: a conversa que é só do dono fica fora), na ordem: {id, robo, em, pedido, resposta, tela, acao, resultado, veredito…}"""
    return sorted((c for r in ([robo] if robo else casa.ensinam()) for c in _conversa().casos(r)), key=lambda c: c.get('em') or '')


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
    f = lida(texto, robo, quem='dono') if robo else None   # o veredito é do DONO: o atendimento só julga com o carimbo dele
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
    f_ = lida(texto_do_dono, robo, quem='dono') if robo else None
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
        if v == 'ruim' and c.get('degrau') == 'Memória': desaprende(robo, c)   # a reclamação desfaz o que aprendi sozinha
        if v == 'bom' and c.get('gaveta') and not c.get('herdou') and c.get('pedido'):   # F1 (dono 14/12 09:03 "Sim"): A CONVERSA VIRA JEITO
            ensina_gaveta(sem_nome(robo, c['pedido']), c['gaveta'], de='dono')
        if v == 'bom' and (f_ or {}).get('veredito') == 'bom' and c.get('pedido') and c.get('degrau') not in (None,) + SEM_MOTOR:
            # E A RESPOSTA QUE AGRADOU VIRA MEMÓRIA (dono 18/12: o que a memória nunca viu "devia alimentar caso responder corretamente") — só com o
            # elogio que o INTELECTO leu (a ficha do elogio): a reserva das palavras ("Argus, tudo certo?" tem "certo") não cria memória
            aprende_do_uso(robo, c['pedido'])
        if v == 'ruim' and c.get('gaveta') and not c.get('herdou') and c.get('pedido') and (lida(texto_do_dono, robo, quem='dono') or {}).get('erro') == 'entendeu':
            # F2 (dono 14/12 09:05 "Sim"): "VOCÊ ENTENDEU ERRADO" = a frase NÃO É desta gaveta — a aula "parece mas não é" do intelecto. Só quando a
            # bronca é de ENTENDER (a ficha da bronca diz erro='entendeu'): "você inventou" ou "errou a conta" é a resposta que saiu errada, não a gaveta
            ensina_gaveta(sem_nome(robo, c['pedido']), nao=[c['gaveta']], de='dono')
        if v in ('bom', 'ruim') and c.get('degrau') not in (None,) + SEM_MOTOR:   # G3 (dono 14/12: "uma lição da ESCOLA ensina toda a stella"):
            # o MESMO veredito ensina a ESCADA — o dono é o conferente de cima do degrau que pensou (o caderno dela, o placar 'escada')
            try: import escada; escada.anota_dono(c['degrau'], c.get('tipo'), v == 'bom')
            except Exception: pass   # sem o caderno: o resto do veredito vale (nunca para a conversa)
        if c.get('gaveta') and (c.get('consultas') or c.get('acao')):   # O JEITO QUE RESOLVEU (C, o fim; dono 14/12 08:11 "Sim"): o veredito vai à ficha
            # — com O COMO FEZ (dono 21/12 18:53, work/esbocos/como-fez): o que ele FEZ (as mãos, em ordem) e não só a consulta que leu
            P = como_fez(c)
            def na_ficha(A):
                f = _ficha(A, c['gaveta']); r = (f or {}).get('resolve') or {}
                if f and v == 'bom': f['resolve'] = dict({'ferramenta': 'maos', 'passos': P} if P else {'ferramenta': c['consultas'][-1]}, em=(c.get('em') or '')[:10], caso=c['id']); return A
                if f and v == 'ruim' and r.get('caso') and (r.get('ferramenta') in (c.get('consultas') or []) or r.get('passos')): f.pop('resolve'); return A   # errou com ela: a ficha esquece (o misto não mexe)
            if v == 'bom' or v == 'ruim' and ((_ficha(fichas(), c['gaveta']) or {}).get('resolve') or {}).get('caso'): _muda_fichas(na_ficha)
        return v
    return None


def como_fez(c):
    """O COMO FEZ de um caso (dono 21/12 18:53: a aula ensina o que dizer E o como fazer): o que ele FEZ, em ordem — os gestos do corpo que o
    caso guardou (a ação: um ou vários) e as consultas que leu antes —, como os passos de uma ficha "resolve com as mãos". O alvo que veio da
    frase do dono vira "<frase>" (da próxima vez, o alvo é o que ele disser); o que não estava na frase fica o nome. → [passos] ou [] (só leu)."""
    a = c.get('acao'); G = [g for g in (a if isinstance(a, list) else [a]) if isinstance(g, dict) and g.get('faz')]
    if not G: return []
    import unicodedata
    n = lambda t: ' '.join(''.join(x for x in unicodedata.normalize('NFD', str(t or '').lower()) if unicodedata.category(x) != 'Mn').split())
    frase = n(c.get('pedido'))
    P = [{'ferramenta': x} for x in (c.get('consultas') or []) if x != 'maos']
    for g in G:
        g = {k: v for k, v in g.items() if k in ('faz', 'tela', 'texto')}
        for k in ('tela', 'texto'):
            if g.get(k) and n(g[k]) and n(g[k]) in frase: g[k] = '<frase>'
        P.append(g)
    return P


def resolve_de(f, frase=None, dito=None):
    """O QUE RESOLVE A SITUAÇÃO (dono 15/12 01:07–01:14, juntar o Argus: "a memória sabe qual ferramenta resolve"; o circuito: a escada
    segue a memória) → ('ferramenta', o nome) · ('sessao', None) · ('conversa', None) · ('fio', None) · ('sobe', None) · (None, None) sem marca. 'fio' =
    ele pede alguma coisa do que já foi dito ("me explica", "repete", "não foi isso que perguntei"): está na conversa, e uma frase pronta ("vou explicar") não a cumpre (dono 25/12 21:56). 'sobe' também é marca: as palavras da ficha
    só prometem ("Aviso na hora"), e ninguém as cumpre (dono 26/12 02:38: dizer que faz, e não fazer) → quem pensa. A marca do professor vem da
    colheita (resolve.por); a do veredito do dono (o jeito que resolveu: resolve.ferramenta com o caso) é uma ferramenta e vale mais.
    frase = a fala do dono: QUEM DIZ O QUE FAZER É O INTELECTO, na leitura (dono 26/12 00:37, em todos os robôs; intelecto.decidiu), e a marca é só a dica —
      · ele disse uma ferramenta → é ela · ele disse "outra coisa" → sobe (a ficha marcada "sessão" ainda traz o "recebido") · ele disse "conversar" → as palavras da ficha, com o que ela manda
        consultar; se ela é de um TRABALHO (marcada com uma ferramenta que faz, ou com a sessão), as palavras dela só prometem: sobe também;
      · ele pede alguma coisa do que já foi dito (a ficha é do fio) e disse uma ferramenta da SESSÃO → é do fio: ninguém abre um trabalho para dizer melhor o que acabou de dizer;
      · a RECEITA que o dono aprovou para esta situação (resolve.passos) é a ferramenta dela, e vale sempre; só a que MEXE (vai, toca) não anda quando ele disse uma ferramenta que consulta: "para que serve o
        botão Registrar troca?" quer saber, e a receita apertava · ele não leu (a nuvem, o PC sem ele): vale a marca;
      · a ficha PRÓPRIA de quem é só do dono (as da Elia, escritas uma a uma com o que as resolve: sem marca, são as palavras dela que respondem). A que já é a resposta (as dúvidas, por onde começar, quem ela é) sabe mais
        do que a lista: "por onde eu começo a ler?" tem resposta escrita, e não é mostrar um versículo. A do DIA A DIA (biblia.DIA_A_DIA: triste, não entendi) cede à ferramenta que ele disse: "estou triste, lê alguma coisa
        para mim" pede um versículo (26/12). A marcada 'conversa' nunca cede: quem cumprimenta, agradece ou diz amém não pediu nada, nem respondeu à aula. Fora dessa, a resposta dele à aula aberta passa na
        frente. Entre as ferramentas dela, vale a que ele disse; menos quando a ficha que ele achou é a de quem pede AJUDA com a pergunta da aula ("me dá uma pista" recebia a resposta inteira, 26/12).
    dito = o que o Intelecto disse, quando quem pergunta já o tem (a escola: treina.aula)."""
    r = (f or {}).get('resolve') or {}; dela = bool(f) and f.get('oficio') in casa.SO_DO_DONO
    marca = ('ferramenta', r['ferramenta']) if r.get('ferramenta') else (r['por'], None) if r.get('por') in ('sessao', 'conversa', 'fio', 'sobe') else ('conversa', None) if dela else (None, None)
    import intelecto; from fonte import biblia, ferramentas
    if frase is None and dito is None or ferramentas.so_le(r.get('passos')): return marca
    d = dito or intelecto.decidiu(frase)
    if r.get('passos') and not (d and ferramentas.so_consulta(d)): return marca
    if not d or marca[0] == 'sessao' and d in (ferramentas.CONVERSAR, ferramentas.OUTRA) or marca[0] == 'fio' and ferramentas.da_sessao(d) or dela and marca[0] != 'ferramenta' and not d.startswith('aula-duvida-') and (
            r.get('por') == 'conversa' or d in (ferramentas.CONVERSAR, ferramentas.OUTRA) or f.get('categoria') not in biblia.DIA_A_DIA and d not in biblia.A_RESPOSTA): return marca
    if dela and f.get('situacao') == biblia.A_RESPOSTA[1] and d != biblia.A_RESPOSTA[0]: return 'ferramenta', f['situacao']
    if dela and marca[0] == 'ferramenta' and d in (ferramentas.CONVERSAR, ferramentas.OUTRA): return ('ferramenta', f['situacao']) if f.get('situacao') in biblia.FAZ else ('sobe', None)
    if d == ferramentas.OUTRA or d == ferramentas.CONVERSAR and marca[0] == 'ferramenta' and not ferramentas.so_consulta(marca[1]): return 'sobe', None
    return marca if d == ferramentas.CONVERSAR else ('ferramenta', d)


JEITO = 200   # o tamanho máximo de um jeito de dizer: uma frase INTEIRA. O que passa disso não é jeito e não entra — frase nunca é cortada ao meio


def _jeito(t):
    """UM JEITO DE DIZER como a ficha o guarda — a regra num lugar só (até 18/12 cada entrada tinha a sua: a colheita cortava em 60 letras,
    "ey {robo}, olha" virava "ey , olha", a aula recusava o de 60 ou mais): sem o lugar do nome do robô ({robo}, com a vírgula dele), os
    espaços arrumados, em minúsculas. None = não serve de jeito (vazio, só o nome do robô, ou comprido demais)."""
    t = re.sub(r'\s+', ' ', re.sub(r'\s*\{robo\}\s*[,:]?\s*', ' ', t or '')).strip(' ,.').lower()
    return t if _chave(t) and len(t) <= JEITO else None


def _poe_jeitos(f, jeitos):
    """PÕE JEITOS DE DIZER NA FICHA — o lugar único (a colheita, o que o dono ensina, a aula do "é esta ficha") → quantos entraram. Não
    entra o que a ficha já tem (as mesmas palavras) nem o que é o próprio nome dela."""
    tem = {_chave(n) for n in f['nomes']} | {_chave(f['assunto'])}; novos = []
    for j in map(_jeito, jeitos):
        if j and _chave(j) not in tem: tem.add(_chave(j)); novos.append(j)
    if novos: f['nomes'] = sorted({*f['nomes'], *novos})
    return len(novos)


def sem_nome(robo, texto):
    """a frase sem o nome do robô no começo ("Argus, confere a tela" → "confere a tela"): é ela que vira jeito de dizer a gaveta"""
    return re.sub(r'^\s*%s[\s,:]+' % re.escape(robo or ''), '', (texto or '').strip(), flags=re.I).strip(' ?!.') if robo else (texto or '').strip(' ?!.')


def escolhas(nomes):
    """AS OPÇÕES DE UMA DÚVIDA DO INTELECTO, numeradas para quem responde (a escada na conversa e o Estuda): "1) <assunto> — como dizem:
    …". → (o texto, as fichas na ordem) ou (None, []) se alguma ficha não existe mais"""
    A = fichas(); F = [_ficha(A, n) for n in nomes]
    if not F or not all(F): return None, []
    return '\n'.join('%d) %s — como dizem: %s' % (k + 1, f['assunto'], '; '.join(f.get('nomes', [])[:4]) or '—') for k, f in enumerate(F)), F


def _aula(f, de):
    """a ficha recebeu uma aula: conta de quem (o carimbo) e, se é gaveta da escola, a aula pendente que o próximo estudo do intelecto lê"""
    f['aulas_de'] = dict(f.get('aulas_de') or {}, **{de: (f.get('aulas_de') or {}).get(de, 0) + 1})
    if na_escola(f): f['aulas'] = f.get('aulas', 0) + 1


def ensina_gaveta(frase, certa=None, nao=(), *, de):
    """O CAMINHO ÚNICO QUE ENSINA AS GAVETAS DO INTELECTO (dono 14/12 23:58: "o meu próprio veredito seria um ensinamento, é tudo um só
    sistema"): a frase É da ficha certa (mais um jeito de dizê-la — o nome da ficha, F1) e NÃO É das fichas em nao (o "parece mas não é",
    F2). Quem ensina: o veredito do dono e a dúvida respondida no Estuda (estudo.faz_escolha). O próximo estudo do intelecto lê os dois
    (escola/treina.material). Só fichas que existem; a frase vazia ou que não serve de jeito (_jeito) não ensina. de = O CARIMBO de quem deu a
    aula ('dono' = o veredito dele · 'stella' = o Estuda · 'motor' = quem pensou a resposta na conversa): a ficha conta as aulas de cada um
    (aulas_de). → quantas mudaram"""
    fr = (frase or '').strip()[:120]
    if not fr: return 0
    n = [0]
    def nas_fichas(A):
        f = _ficha(A, certa) if certa else None; n[0] = 0
        if f and _poe_jeitos(f, [fr]): n[0] += 1; _aula(f, de)
        for g in nao:
            f = _ficha(A, g)
            if f and fr not in (f.get('nao_e') or []): f['nao_e'] = ((f.get('nao_e') or []) + [fr])[-30:]; n[0] += 1; _aula(f, de)
        return A if n[0] else None
    _muda_fichas(nas_fichas); return n[0]


def na_escola(f): return bool(f.get('de') == 'colheita' and f.get('situacao'))   # as fichas que são GAVETA na escola do intelecto (escola/treina._da_conversa lê só estas): a aula só conta onde ele estuda


def aulas_pendentes():
    """quantas aulas da conversa o intelecto ainda não estudou (o 'aulas' de cada ficha, contado por ensina_gaveta) — o motivo do estudo
    dele (cerebro/ciclo.py)"""
    return sum(f.get('aulas', 0) for f in fichas())


def aulas_estudadas():
    """o estudo do intelecto terminou (entregue ou barrado pela trava): a conta zera — o próximo estudo espera aulas novas"""
    _muda_fichas(lambda A: A if [f.pop('aulas') for f in A if f.get('aulas')] else None)


_HESITOU = {}   # robô → as duas fichas entre as quais o intelecto hesitou na última frase que leu para ele (_do_intelecto anota)


def hesitou(robo):
    """AS FICHAS DA DÚVIDA DO INTELECTO na última frase que ele leu para este robô — a que escolheu sem certeza e, se houve, a outra mais
    forte (intelecto.hesitou dá as posições na mesa; quem pôs a mesa, _do_intelecto, sabe que fichas são); uma só = "é esta ou nenhuma?"
    (dono 18/12: a criança pergunta ao adulto também quando só pensou em uma) — ou None: não houve dúvida. A conversa guarda no caso
    (caso(hesitou=…)); quem pensa responde "qual" na mesma chamada, ou o Estuda pergunta (estudo.lista → faz_escolha)."""
    F = list(dict.fromkeys(_HESITOU.get(robo) or []))
    return F[:2] or None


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
            aviso.acorda()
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
ORDEM = re.compile(r'^\s*(?:argus[\s,:]+)?(aprende|aprenda|esquece|esqueça|esqueca)\s*[:\-–]\s*(.+)$', re.I | re.S)   # com os dois-pontos, como o "mudou": "esquece o trabalho por enquanto" é conversa (dono 24/12 13:08)


MUDOU = re.compile(r'^\s*(?:argus[\s,:]+)?mudou\s*[:\-–]\s*(.+)$', re.I | re.S)   # com os dois-pontos: "o que mudou hoje?" é conversa


def _mudou(o_que):
    """'Argus, mudou: o descubra seu formato virou provador virtual' (dono 10/12): todo ASSUNTO estudado cujo nome está inteiro na
    frase cai e volta ao estudo (estudo.mudou) — de todos os robôs, a memória é uma só. Sempre diz o que caiu."""
    import estudo   # o estudo da memória, ao lado (13/12)
    q = palavras(o_que); A = [a for a in estudo.assuntos() if palavras(a) and palavras(a) <= q]
    if not A: return 'Não tenho nada estudado com esse nome, senhor. Os assuntos que estudei: %s.' % (', '.join(estudo.assuntos()[:20]) or 'nenhum ainda')
    R = [(a, estudo.mudou(a, o_que)) for a in A]
    n, v = sum(len(r['aposentadas']) for _, r in R), sum(len(r['voltam']) for _, r in R)
    suas = [l['texto'][:100] for _, r in R for l in r['do_dono']]
    return ('Anotado, senhor: mudou %s. Aposentei %d lição(ões) e %d item(ns) voltam ao estudo; o resto da memória fica como está.'
            % (', '.join('"%s"' % a for a in A), n, v)
            + (' O que o senhor mesmo me ensinou continua valendo: %s — diga "esquece: …" se também mudou.' % '; '.join(suas)[:300] if suas else ''))


def ensina(robo, texto, *, de, assunto='', fonte='', L=None, **mais):
    """UMA LIÇÃO ENSINADA, já valendo — o caminho único de quem ensina: o DONO ("Argus, aprende: …") e o PROFESSOR (dono 10/12 11:58:
    "seus conhecimentos de IA… você ser como uma espécie de professor para ele" — a sessão escreve a lição a partir de um caso real da
    fila do estudo e o dono aprova o texto antes: de='professor', com a fonte). A mesma lição ensinada de novo troca a anterior.
    de = O CARIMBO de quem ensina (dono · professor · livro · stella…): obrigatório — até 18/12 quem esquecia de dizer virava 'dono'."""
    texto = (texto or '').strip()[:400]
    l = dict({'robo': robo, 'texto': texto, 'de': de, 'estado': 'aprovada', 'em': time.strftime('%Y-%m-%dT%H:%M:%S')}, **mais)
    if assunto: l['assunto'] = assunto
    if fonte: l['fonte'] = fonte[:300]
    def poe(L): L[:] = [x for x in L if not (x.get('robo') == robo and x.get('texto', '').lower() == texto.lower())] + [l]; return L
    if L is None: _muda('licoes.jsonl', poe)
    else: poe(L)   # L dado = quem chamou já está na vez de gravar (as linhas de um livro, uma regra da folha)
    return l


# OS LIVROS PASSAM PARA A MEMÓRIA (dono 10/12 12:15: "isso" — as páginas de conhecimento eram um manual na gaveta: 102 regras escritas
# que o robô só via se pedisse a consulta, e a memória, que vai sozinha a cada pergunta, com 2 lições; a regra da mãe ficou dois dias
# escrita sem ser usada). O LIVRO é a página que diz o OFÍCIO (conhecimentos/gera.py OFICIO; amanhã, os livros do professor): o cérebro
# lê e guarda cada linha como LIÇÃO daquele ofício — de='livro', com a fonte da linha, no assunto da página (a ficha nasce junto).
# Uma vez só: a ficha do assunto anota as linhas já lidas (`lidas`) — a lição que o dono mandar esquecer NÃO volta. A linha que mudou
# no livro é lição nova, e a que saiu do livro é APAGADA (dono 19/12: "se deixam de valer, por que não apagar?" — até aí ficava guardada
# como 'aposentada', sem ninguém ler; `lidas` continua lembrando a linha, então ela não volta). Quem chama: o ciclo do cérebro, no corpo de verdade.
LIVRO_OFICIO = re.compile(r'^_Of[ií]cio:\s*([a-z]+)', re.I | re.M)
LIVRO_LINHA = re.compile(r'^- (.*?)\s*(?:_\(fonte: (.*)\)_)?\s*$')


def le_livros(pasta_=None):
    """→ {'novas': n, 'sairam': n, 'livros': n}. As lições entram primeiro e só depois a ficha diz que a linha foi lida: parou no meio, a linha se lê de novo (e troca a igual)"""
    import glob, zlib
    livros, A = [], fichas()   # cada livro: (o nome, o ofício, o assunto, as linhas dele, as que a ficha já leu)
    for p in sorted(glob.glob(os.path.join(pasta_ or casa.memoria('conhecimentos'), '*.md'))):
        t = open(p, encoding='utf-8').read(); m = LIVRO_OFICIO.search(t)
        if not m: continue
        nome = os.path.basename(p)[:-3]; oficio = m.group(1).lower()
        titulo = next((l.lstrip('# ').strip() for l in t.splitlines() if l.startswith('#')), nome)
        assunto = (titulo.split('(')[0].strip().lower() or nome)[:60]
        linhas = {}
        for l in t.splitlines():
            x = LIVRO_LINHA.match(l)
            if x and len(x.group(1)) > 10: linhas[str(zlib.crc32(x.group(1).encode()))] = (x.group(1), x.group(2) or '')
        livros.append((nome, oficio, assunto, linhas, set((_ficha(A, assunto) or {}).get('lidas') or [])))
    feito = {'novas': 0, 'sairam': 0, 'livros': len(livros)}
    def nas_licoes(L):
        feito.update(novas=0, sairam=0)
        for nome, oficio, assunto, linhas, lidas in livros:
            for h, (txt, fonte) in linhas.items():
                if h not in lidas: ensina(oficio, txt, de='livro', assunto=assunto, fonte=('%s — %s' % (nome, fonte)).strip(' —'), L=L, livro=nome, linha=h); feito['novas'] += 1
            fica = [l for l in L if not (l.get('livro') == nome and l.get('linha') not in linhas and l.get('estado') in ('aprovada', 'provada'))]
            feito['sairam'] += len(L) - len(fica); L[:] = fica   # a linha que saiu do livro é APAGADA (19/12)
        return L if feito['novas'] or feito['sairam'] else None
    if nas_licoes(_le('licoes.jsonl')) is None: return feito   # nada mudou nos livros: não pede a vez
    def nas_fichas(A):
        for nome, oficio, assunto, linhas, _ in livros:
            f = _ficha(A, assunto) or _nasce(A, assunto); f.update(oficio=oficio, fonte='livro: %s' % nome, lidas=sorted({*(f.get('lidas') or []), *linhas}))
        return A
    _muda('licoes.jsonl', nas_licoes); _muda_fichas(nas_fichas); return feito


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
        if not U: return 'Por conta própria, ainda nada, senhor: eu guardo a resposta que o senhor diz que serviu.'
        return ('Aprendi por conta própria, senhor, %d resposta(s): %s. Se alguma estiver errada, é só reclamar logo depois dela que eu desfaço.'
                % (len(U), '; '.join('"%s" → "%s"' % (' / '.join(l.get('perguntas') or [])[:60], l['resposta'][:70]) for l in U[:8])))[:900]
    rpt = RESPOSTA.match(texto or '')
    if rpt:
        l = ensina_pronta(robo, rpt.group(1), rpt.group(2), de='dono')   # o comando é do dono: só ele chega aqui (a porta do app)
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
        ensina(robo, o_que, de='dono'); return 'Aprendi, senhor: %s' % o_que[:200]
    q = palavras(o_que); saiu = []
    def tira(L):
        fica = []; saiu.clear()
        for l in L:
            igual = l.get('robo') == robo and (o_que.lower() in l.get('texto', '').lower() or (q and len(q & palavras(l.get('texto'))) >= max(2, int(.6 * len(q)))))
            (saiu if igual else fica).append(l)
        return fica if saiu else None
    _muda('licoes.jsonl', tira)
    if not saiu: return 'Não achei essa lição, senhor. Diga com as palavras dela.'
    return 'Esqueci, senhor: %s' % '; '.join(l['texto'][:120] for l in saiu)[:300]


# ── parte 4 · OS TRÊS ANDARES DO CONHECIMENTO (aprovado pelo dono 10/12 08:07): OFÍCIO (de quem é; 'todos' = saber comum, como óculos e
# lentes) → ASSUNTO (o nome da coisa, com a FICHA) → LIÇÃO. A ficha do assunto (assuntos.jsonl): {assunto, oficio, nomes (os outros nomes
# que o cliente usa: frete = entrega = envio), muda (a coisa muda ou é fixa), fonte}. A busca acha primeiro o ASSUNTO — pelo nome ou por
# um dos outros nomes, sem IA — e só depois escolhe entre as lições dele: a lição certa não se perde entre milhares.
TODOS = casa.TODOS   # o que vale para os seis: a palavra é a da casa, uma só




def _so_fichas(L): return [a for a in L if isinstance(a, dict) and a.get('assunto')]
def fichas(): return _so_fichas(_le('assuntos.jsonl'))
def _muda_fichas(mudanca): return _muda('assuntos.jsonl', lambda L: mudanca(_so_fichas(L)))   # muda as fichas pela vez: mudanca(as de agora) → as novas, ou None


def _ficha(A, nome): return next((a for a in A if _chave(a['assunto']) == _chave(nome)), None)
def _nasce(A, nome, oficio=TODOS, fonte=''):   # a ficha nova, num lugar só: entra em A e volta
    if not _chave(nome): raise ValueError('o assunto precisa de um nome')
    A.append({'assunto': nome, 'oficio': oficio, 'nomes': [], 'muda': False, 'fonte': fonte, 'fatos': {}, 'em': time.strftime('%Y-%m-%dT%H:%M:%S')}); return A[-1]


def ficha(nome, oficio=None, nomes=(), muda=None, fonte='', endereco=None):
    """a FICHA do assunto: cria, ou completa a que já existe (o mesmo assunto não entra duas vezes; os outros nomes se somam; o que
    não foi dito fica como estava). Nova: de todos, fixa. endereco = (a categoria, o grupo): a ESTANTE que a bibliotecária deu à ficha que
    nasceu do uso (memoria/bibliotecaria.arruma, 19/12) — fica dito que foi ela ('estante_de'), para se poder rever. Pela vez (_muda): o que a
    escola pôs enquanto isso fica (26/12: a ponte religou e, dando estante a uma ficha, gravou por cima quatro que tinham acabado de entrar)."""
    feita = {}
    def poe(A):
        f = _ficha(A, nome) or _nasce(A, nome.strip()[:60])
        if oficio is not None: f['oficio'] = oficio
        if muda is not None: f['muda'] = bool(muda)
        if fonte: f['fonte'] = fonte[:300]
        if endereco: f['categoria'], f['grupo'], f['estante_de'] = endereco[0], endereco[1], 'bibliotecaria'
        _poe_jeitos(f, nomes); feita['f'] = f; return A
    _muda_fichas(poe); return feita['f']


def _achados(pergunta, robo=None, quem=None, aula=None):
    """os PEDAÇOS da frase que a memória reconhece, na ordem em que foram ditos → [(posição, ficha, as palavras do nome que casou)].
    Cada ficha entra uma vez, pelo nome mais comprido dela que está INTEIRO na frase. robo = quem vai responder: só as fichas dele e de
    todos (o filtro do ofício aprovado em 10/12, que só as lições tinham), na língua da frase; quem = quem fala (_para). robo None = todas
    (o dono ensinando)."""
    if robo and quem is None: raise TypeError('diga QUEM FALA (quem=): quem sabe é a porta por onde a fala chegou — ninguém vira dono por esquecimento')
    import bibliotecaria; L = _intelecto_lista(pergunta); q = set(L); out = []; M = _mapa_fichas(); lg = (_lingua(pergunta, bibliotecaria.fio(robo)) or 'pt') if robo else None   # a mesma conta da mesa (bibliotecaria.proximas)
    f = _do_intelecto(pergunta, robo, quem, M, aula=aula) if robo else None
    if f: return [(0, f, q)]   # O INTELECTO ENTENDEU A FRASE INTEIRA (C2): a gaveta dele cobre todas as palavras
    for i in sorted({i for w in q for i in M['por'].get(w, ())}):   # só as fichas que têm alguma palavra dita (pelo mapa)
        if f is False and _le_o_maior(M['A'][i]): continue   # ELE LEU E NÃO ESCOLHEU (nenhuma bate, ou a dúvida — 18/12): as palavras não escolhem no lugar dele o que ele leu; a frase sobe
        if robo and not (_de_quem(M['A'][i], robo) and _para(M['A'][i], quem)): continue
        if lg and M['A'][i].get('lingua') not in (None, lg): continue   # a língua da frase (quando ela diz; a ficha do dono não tem língua)
        p = max((p for p in M['nomes'][i] if p <= q), key=len, default=None)
        if p: out.append((min(L.index(w) for w in p), M['A'][i], set(p)))
    return sorted(out, key=lambda x: x[0])


def _a_mesa_do_dono(f):
    """NA CONVERSA COM O DONO, A FICHA DE SITUAÇÃO SÓ VAI À MESA SE PROTEGE OU SE É RECEITA DELE (dono 31/12 08:08: "O Argus, a Elia e a Stella têm um mesmo intelecto. O sistema de como vai utilizar
    as fichas é um só quando falam comigo. A ficha para clientes é o que a Laulinet e a Lulinet vão usar"; o desenho: o circuito, A MEMÓRIA, casa 7): a estante de PERIGO (a fala de perigo não vai à
    vontade: caminho_da_fala.pensa) e a que leva a marca dele no que a resolve (a receita que virou ferramenta: ferramentas.ganha_de). As outras são jeitos de dizer e frases prontas, do atendimento:
    com elas na mesa, 1.509 leituras de falas dele saíram "O cliente…" (medido em 31/12)."""
    import bibliotecaria; r = f.get('resolve'); return f.get('grupo') == bibliotecaria.PERIGO or isinstance(r, dict) and r.get('de') == 'dono'


def mesa(pergunta, robo, quem, M=None, da_conversa=True):
    """A MESA DO INTELECTO, um lugar só (a conversa — _do_intelecto — e a escola, que monta a prova como a conversa: escola/supergerar.
    gerar_situacao): as fichas que a BIBLIOTECÁRIA traz, as mais próximas da frase pelo sentido (bibliotecaria.proximas), só as que vão à mesa
    do maior (_le_o_maior), de quem vai responder (_de_quem) e para quem fala (_para), a mais perto primeiro — até o dobro do que ele lê
    (quem chama corta). NA CONVERSA COM O DONO só vão as que protegem ou são receita dele (_a_mesa_do_dono); a escola (da_conversa = False) e o cliente recebem todas as suas. [] = sem a bibliotecária nesta máquina ou nenhuma por perto. UMA SITUAÇÃO, UMA FICHA: a que um robô diz do jeito dele (a_dele)
    não vai — vai a de todos, com o mesmo nome. da_conversa = False: a escola (bibliotecaria.proximas)."""
    import intelecto, bibliotecaria; M = M or _mapa_fichas()
    return [f for f in (M['chave'].get(_chave(a)) for a in bibliotecaria.proximas(pergunta, robo, quem, 2 * intelecto.ouvir.DO_CATALOGO, da_conversa) or ())
            if f and f.get('de') != bibliotecaria.VIVEU and _le_o_maior(f) and _de_quem(f, robo) and _para(f, quem) and (f.get('oficio') == TODOS or _gemea(f, TODOS, M) is None)
            and (quem != 'dono' or not da_conversa or _a_mesa_do_dono(f))]   # a ficha do que ela viveu não é candidata: a bibliotecária a acha para a fala (bibliotecaria.candidatas)


def _gemea(f, oficio, M=None):
    """a ficha da MESMA situação (o nome e a língua) noutro ofício, ou None (a chave não leva o nome do robô: quem diz de quem é ela é o ofício). Para quem pode
    mudar: a de todos serve a qualquer um ("quem é você?"), e a de quem é só do dono é para ele"""
    C = (M or _mapa_fichas())['chave']
    for p in dict.fromkeys((f.get('para'), 'dono', 'todos')) if f.get('situacao') else ():
        g = C.get(_chave(_nome_colhido(dict(f, area=oficio, para=p))))
        if g and g.get('oficio') == oficio: return g


def a_dele(f, robo):
    """A MESMA SITUAÇÃO, NAS PALAVRAS DE QUEM RESPONDE (25/12, a Elia: "você acredita em Deus?" para a professora da Bíblia não se responde com as palavras do
    segurança): a ficha que o Intelecto leu é a de todos e quem responde tem a dele, com o mesmo nome → a dele; senão, a que ele leu"""
    return (f.get('oficio') == TODOS and _gemea(f, robo) or f) if f else f


def candidata(f):
    """a ficha como o Intelecto a lê na mesa, como a ESCOLA mostra: (o nome, o assunto em palavras) — a ficha sem ele (a que o dono ensinou)
    mostra dois jeitos, como antes"""
    return f.get('situacao') or f['assunto'], f.get('em_palavras') or ' · '.join(list(f.get('nomes') or [])[:2])


_DA_MESA = {}   # {a frase: a leitura que a mesa fez dela}, as últimas (duas falas quase juntas não se apagam: 26/12) — em cada uma, {'leu': ((a frase, quem fala), a mesa, a ficha | False | None, quem estava falando: com as ferramentas dele), 'pegas': as respostas da ficha que alguém já pegou para montar a sua (pronta)}
_PEGA = threading.Lock()   # um de cada vez só para ESCOLHER as palavras; montar, todos juntos


def pela_mesa(pergunta, robo, na_mesa, *, quem, aula=None):
    """QUEM RESPONDE, DITO PELA LEITURA (a conversa de mesa, dono 20/12: "o intelecto é mais que suficiente para entender com quem eu estou
    falando" — nada de comando por palavra): o Intelecto lê a frase UMA vez com as fichas de quem está na mesa (`na_mesa`: os nomes) e as de
    todos, sabendo quem estava falando (`robo`: a ficha e o fio dele), e diz A QUEM o dono fala (intelecto.para_quem) e qual é a situação.
    A ordem: 1 a quem ele FALA (um, vários ou todos — na ordem da mesa) · 2 ninguém em especial: quem estava falando (dono 29/12: "obviamente
    eu ainda tô falando com ela" — o assunto não troca quem responde: quem troca é ele, chamando ou arrastando a fala). A leitura fica guardada para esta frase: quem responde — e quem mais entrar — usa a mesma
    (_do_intelecto), sem ler de novo. na_mesa com um nome só (o dono arrastou a fala dele: só ele responde) = a leitura de sempre.
    aula = a da Elia aberta na tela dele (cerebro/fonte/biblia.aula): ele está com ela, e só um NOME o leva a outro — o assunto da ficha, não.
    → (quem responde, na ordem — o primeiro pelo circuito inteiro; a quem o dono falou: () = ninguém em especial)."""
    na_mesa = tuple(na_mesa); _DA_MESA.pop(pergunta, None)
    f = _do_intelecto(pergunta, robo, quem, _mapa_fichas(), de=na_mesa, aula=aula)
    _DA_MESA[pergunta] = {'leu': ((pergunta, quem), na_mesa, f, robo)}
    while len(_DA_MESA) > 12: _DA_MESA.pop(next(iter(_DA_MESA)), None)
    para, volta = (), None
    if len(na_mesa) > 1:
        try: import intelecto; para = tuple(n for n in na_mesa if n.capitalize() in (intelecto.para_quem() or ())); volta = intelecto.anotou(pergunta).get('volta')
        except Exception: para = ()
    if robo in casa.SO_DO_DONO or volta:   # O QUE ELE CONTA À ELIA NÃO VAI AOS OUTROS, e A RESPOSTA É DE QUEM PERGUNTOU: só entra quem ele chama pelo NOME ("mostra de novo" e "sim", lidos como para a mesa inteira, iam aos três)
        ditos = set(re.findall(r'\w+', casa.sem_acento(pergunta).lower())); para = tuple(n for n in para if n == robo or n in ditos)
    return (para or (robo,)), para


def _do_intelecto(pergunta, robo, quem, M, de=None, aula=None):
    """O INTELECTO PRIMEIRO (a regra A do dono; desde 16/12 o MAIOR — 19:15 "instalar o intelecto maior no lugar do intelecto menor"), com
    A BIBLIOTECA GUIANDO (dono 17/12 13:48: "era para ser um guia para ela ir diretamente à resposta correta, e não uma trava"): 1 o
    A BIBLIOTECÁRIA põe na mesa, na hora e sem leitura, as fichas mais próximas da frase pelo sentido (bibliotecaria.proximas: as de quem vai
    responder, para quem fala, na língua dela) · 2 ele lê UMA vez e diz qual é a da frase (intelecto.gaveta) → a ficha. Nenhuma bate, ele ficou
    em DÚVIDA (dono 18/12: a dúvida não se joga fora — a frase sobe para quem pensa e as duas fichas vão ao Estuda: hesitou) → False: as
    palavras não escolhem no lugar dele o que ele leu. Sem o catálogo ou sem o maior (a nuvem, o PC com ele desligado) → None: vale a
    reserva, as palavras (o resto de _achados).
    AS ORDENS DE TRABALHO FICAM FORA ATÉ A AULA DAS ORDENS (dono 16/12 21:59 "É uma boa idéia"): os livros dele são de atendimento — "Toque em
    peças" (21:20) virou "o cliente quer ver as peças" e ele conferiu a tela em vez de tocar; a ordem segue o caminho de antes (o cérebro
    escolhe a ferramenta). POR ENQUANTO SÓ A CONVERSA DO DONO (dono 16/12 20:14): o cliente do site continua como estava até ele mandar.
    A LEITURA É UMA SÓ POR FRASE (a conversa de mesa, 20/12): quando a mesa já leu esta frase (pela_mesa), quem responde usa a MESMA leitura.
    de = de quem são as fichas que vão à mesa dele (pela_mesa passa a mesa inteira); sem ele, as de quem responde.
    NA MESMA LEITURA ELE DIZ O QUE FAZER (dono 26/12 00:37, em todos os robôs): uma das ferramentas de quem responde, que estão na ficha dele, conversar, ou outra coisa (ferramentas.saidas;
    resolve_de junta com a marca da ficha). A Elia tem as dela, a Bíblia e a aula: chamada pelo nome no meio da conversa de outro (ou outro no meio da dela), a leitura que disse uma ferramenta que
    não é de quem responde não serve, e ele lê outra vez com as dele.
    aula = a da Elia, aberta na tela dele: as ferramentas da pergunta de hoje (ele respondeu · ele pede ajuda · as dúvidas que ela espera) vão com as outras — quem sabe se aquilo foi a resposta é
    ele, que lê. pensada = a última fala deste robô, quando foi de QUEM PENSA (a cabeça, um motor: o degrau do caso), e não da memória nem de uma ferramenta: o que ele responde volta a quem está
    elaborando com ele (ferramentas.conclui)."""
    import intelecto, bibliotecaria; from fonte import biblia, ferramentas; dela = robo in casa.SO_DO_DONO; L_ = (_DA_MESA.get(pergunta) or {}).get('leu')
    if not de and L_ and L_[0] == (pergunta, quem) and robo in L_[1] and (not L_[2] or _de_quem(L_[2], robo)) and (intelecto.decidiu(pergunta) in (None, ferramentas.CONVERSAR) or dela == (L_[3] in casa.SO_DO_DONO)): return a_dele(L_[2], robo)
    _HESITOU.pop(robo, None)
    if quem != 'dono': return None
    try:
        ela_ = casa.STELLA in (de or (robo,))   # o que ela viveu vai pelas fichas que a bibliotecária acha para a fala (bibliotecaria.candidatas)
        # UM JEITO SÓ PARA OS TRÊS (dono 31/12): até aqui a Stella sozinha ouvia sem ficha nenhuma (nem a de perigo) e, com o Argus ou a Elia, vinham 14 de situação. Agora, para todos, só as que protegem e as receitas dele (mesa)
        C = mesa(pergunta, de or robo, quem, M)[:intelecto.ouvir.DO_CATALOGO]; fio = bibliotecaria.fio(robo, aula=aula, citou=pergunta); u = (casos(robo) or [{}])[-1]
        import vontade   # UM CÉREBRO SÓ (dono 27/12 03:52): a Stella entende com o que viveu e com o que lhe importa
        P_ = {}   # DE QUEM É O FATO desta fala (a ficha da pessoa, 30/12): uma leitura curta, ao mesmo tempo que a leitura da fala (o servidor lê as duas juntas); a Elia fica de fora, com a leitura dela
        def _pessoa():
            try: P_.update(intelecto.de_quem(pergunta, bibliotecaria.conhecidas()) or {})
            except Exception: pass
        t_ = None if dela else threading.Thread(target=_pessoa, daemon=True)
        if t_: t_.start()
        # COM QUEM ELE FALA, ANTES DE TUDO (dono 30/12: "os robôs ainda não entenderam perfeitamente com quem eu estou falando"): a leitura curta só disso (0,3 s), e a conversa fica sabendo o nome na hora (escada.ouvinte: a ponte) —
        # até 30/12 quem dizia era a leitura grande, no meio de outras onze coisas ("Argus, me chame de senhor Jamal" saiu para a Stella), e o nome só aparecia quando a 2ª linha dela fechava
        ms_ = tuple(x.capitalize() for x in de) if de and len(de) > 1 else (); cq_ = ()
        if ms_:
            try: cq_ = intelecto.com_quem(pergunta, ms_, robo, fio)
            except Exception: cq_ = ()
            o_ = getattr(sys.modules.get('escada'), 'ouvinte', lambda: None)()
            if o_: o_('para', cq_)
        # QUEM LÊ É QUEM FOI CHAMADO (dono 30/12 06:07–06:10: "dá um pensamento pra cada, em vez de pensamentos paralelos" — ele falava com a Stella, disse "Argus, quem é a Stella?", a fala foi entendida SENDO a Stella
        # (a ficha, as ferramentas e o fio dela, com o pensamento que só ela sabe), e o Argus pensou "eu já me apresentei… Eu sou a Stella"): a leitura curta já disse a quem ele fala, e a grande é feita sendo o primeiro
        # deles; ninguém em especial = quem estava falando, como sempre. A Elia fica no caminho dela (lê de novo com as dela, abaixo)
        le = next((x.lower() for x in cq_), robo); le = robo if dela or le in casa.SO_DO_DONO else le
        if le != robo: fio = bibliotecaria.fio(le, aula=aula, citou=pergunta); u = (casos(le) or [{}])[-1]
        dela_ = vontade.para_entender() if le == casa.STELLA else ''   # a Stella entende com o que viveu e com o que lhe importa (27/12 03:52): só quando quem lê é ela
        i = intelecto.gaveta(pergunta, [candidata(f) for f in C], quem_responde=bibliotecaria.quem_responde(le, aula) + dela_, teto=len(C), fio=fio, mesa=ms_, para=cq_,
                             faz=ferramentas.saidas(le, aula), anota=(tuple(biblia.leitura(aula, fio)) if dela else ()) + (bibliotecaria.ouve_dela(pergunta) if ela_ else ()), pensada=u['resposta'] if u.get('degrau') not in (None, 'Memória', 'Ferramenta') else '', quem=quem)   # a ficha do robô chega com as fichas da situação, antes de ele ler (19/12)   # sem candidata (só trabalho por perto): ele não leu
        if t_: t_.join(90); a_ = intelecto.assunto(pergunta); c_ = [str(x).lower() for x in cq_]; bibliotecaria.junta(pergunta, intelecto.anotou(pergunta), a_[0] if a_ else '', ela_, dict(P_), com=c_[0] if len(c_) == 1 else '' if c_ else robo)   # com quem ele fala: quem ele chamou; ninguém em especial = quem estava falando; vários = todos   # ele juntou: a bibliotecária acha a ficha e a separa para quem pensa
        H = intelecto.hesitou() if i is False else None   # ele ficou em DÚVIDA (18/12): a frase sobe, e as duas fichas da dúvida ficam para o Estuda
        if H and not dela: _HESITOU[robo] = [C[k]['assunto'] for k in H]
    except Exception: return None
    return i if i is None or i is False else C[i] if de else a_dele(C[i], robo)   # (a mesa inteira ouve: quem responde, com as palavras dele, só se sabe depois)


def segue(robo, f, *, quem):
    """A CONVERSA DE ANTES PELO INTELECTO (dono 14/12 11:04: "assim o contexto não se perde na conversa"): a frase que o intelecto leu COM CERTEZA
    como continuação (a ficha da colheita marcada 'continua': "sim", "quis dizer X", "é a Y", "não, espera, falei errado") segue o ASSUNTO do
    caso anterior, qualquer que seja (trabalho ou conversa) → a ficha dele, ou None. Quem decide é o intelecto, não a dúvida."""
    if not (f and f.get('continua')): return None
    C = casos(robo); c = C[-1] if C else {}
    g = _ficha(fichas(), c['gaveta']) if c.get('gaveta') else None
    return g if g and _de_quem(g, robo) and _para(g, quem) else None


def lida(pergunta, robo, *, quem, aula=None):
    """a ficha que o INTELECTO leu na frase (com certeza) e que a memória tem — ou None. A conversa usa para saber o que a frase pede (G1)."""
    return _do_intelecto(pergunta, robo, quem, _mapa_fichas(), aula=aula) or None


def do_assunto(pergunta, robo=None, quem=None):
    """os assuntos de que a pergunta fala: o nome da ficha, ou um dos outros nomes, está INTEIRO na pergunta. O que casa mais palavras
    vem primeiro ("armação para rosto redondo" é mais 'formato de rosto' que 'armação'). robo: só os dele e de todos."""
    return [a['assunto'] for _, a, p in sorted(_achados(pergunta, robo, quem), key=lambda x: -len(x[2]))]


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
    feito = []
    def na_ficha(A):
        f = _ficha(A, a) or _nasce(A, a.strip()[:60]); F = f.setdefault('fatos', {})
        k = next((n for n in F if _chave(n) == _chave(nome)), nome.strip().lower()[:60]); feito[:] = f, k
        F[k] = {'valor': (str(valor).strip()[:300] or None) if valor is not None else None, 'em': time.strftime('%Y-%m-%dT%H:%M:%S')}; return A
    _muda_fichas(na_ficha); return tuple(feito)


def fatos(pergunta, robo=None, quem=None):
    """{nome do fato: valor ou None (ainda não sei)} dos assuntos de que a pergunta fala (robo: os dele e de todos)"""
    C = _mapa_fichas()['chave']
    return {n: v.get('valor') for a in do_assunto(pergunta, robo, quem) for f in [C.get(_chave(a))] if f for n, v in (f.get('fatos') or {}).items()}


# A RESPOSTA PRONTA (dono 10/12 08:10: "Gostei"): a lição pode guardar as PERGUNTAS que ela responde e a RESPOSTA já escrita — a pergunta
# de todo dia é respondida da memória, sem IA. Só vale quando a pergunta do cliente é mesmo uma das dela (a maior parte das palavras), do
# assunto achado; e se a resposta aponta para um fato que a loja ainda não sabe, ela NÃO responde (volta o que falta).
_ENCHE = palavras('agora então entao hein mesmo viu favor pfv aqui cara mano amigo querido querida')   # o que não muda o pedido


_ULTIMA = {}   # (robô, assunto) → a lição que respondeu da última vez (a VARIAÇÃO não a repete; quem reclama desfaz ESTA)


TRABALHO = 'trabalho'   # a categoria da colheita que é PEDIDO DE TRABALHO (olhar uma tela, abrir o Teste, o preço): pede FAZER, não falar
def _le_o_maior(f): return f.get('categoria') != TRABALHO   # as fichas que vão à mesa do Intelecto maior (as ordens de trabalho ficam fora até a aula das ordens): num lugar só


def _so_faz(f, l):
    """O PEDIDO DE TRABALHO NÃO SE RESPONDE COM TEXTO PRONTO (G1, dono 14/12 07:44 "Sim"; "Argus, resume tudo que você avisou hoje" →
    "Certo, senhor. Desde onde?"): a ficha colhida da categoria trabalho só confirma — quem resolve é a ferramenta, que o cérebro escolhe.
    O que o DONO ensinou nessa ficha continua valendo (a lição dele não é colhida)."""
    return f.get('categoria') == TRABALHO and l.get('de') == 'colheita'


def _intelecto_monta(pergunta, f, licoes, robo=None, *, quem, aula=None):
    """a fala que o INTELECTO monta com o que a bibliotecária põe na mesa (bibliotecaria.para_montar: o que a ferramenta que ele disse trouxe agora, e as respostas da
    ficha que ele leu — as palavras que a memória tem, 19/12) E sabendo quem ele é (bibliotecaria.quem_responde: a ficha completa do robô que vai responder — 19/12)
    → (a fala, o tipo) · False (subir) · None (sem o maior).
    quem = quem fala ('dono' · 'cliente'): ele monta sabendo a quem responde (a conversa na mesa dele diz: intelecto.a_conversa).
    A ELIA (casa.SO_DO_DONO): a fala dela passa pela TRAVA do versículo antes de sair (biblia.trava). O QUE A FONTE JÁ TEM ESCRITO E INTEIRO
    (o versículo, a pergunta que a aula espera, a ajuda, a palavra do dia) SAI COMO ESTÁ: montada de novo, "intercede: pede por outra pessoa" virou "Deus pede
    por outra pessoa" (a conferência de 25/12, 20:16). Ele lê e escolhe; e monta a conversa, que é onde as palavras são dela. aula = a que está aberta na tela dele."""
    import intelecto, bibliotecaria
    try:
        ficha = bibliotecaria.quem_responde(robo, aula); P = bibliotecaria.para_montar(pergunta, f, [l['resposta'] for l in licoes], robo, aula, quem)
        if not P: return False   # nada na mesa responde (a ferramenta não trouxe, ou não é com ele): quem pensa responde
        sit, R, mais, certa = P; dela = robo in casa.SO_DO_DONO; fio = bibliotecaria.fio(robo, pergunta, aula)
        if dela: from fonte import biblia
        so = certa and biblia.sozinha(certa, pergunta, fio)
        if so: intelecto.ouvir.conta_a_montagem(' · a fonte já tinha a resposta escrita: saiu como está'); return so, 'resposta'
        if certa and dela: return biblia.noutra_lingua(certa, lambda t: intelecto.passa(t, 'es')), 'resposta'   # está escrita, e em português: em espanhol, a mesma, sem montar de novo
        m = intelecto.monta(pergunta, sit, R, mais=mais, quem_responde=ficha, fio=fio, quem=quem)
        if not dela or not m: return m
        t = biblia.trava(m[0], pergunta, a=aula, segue=True)
        return (t, m[1]) if t else False   # não sobrou nada da fala: sobe
    except Exception as e: intelecto.ouvir.conta_a_montagem(' · não montou (%s: %s)' % (type(e).__name__, str(e)[:120])); return None


def pronta(robo, pergunta, minimo=0.6, conta=True, *, quem, aula=None):
    """A MEMÓRIA RESPONDE POR PEDAÇOS (dono 10/12 10:03: "Bom dia" · "Oi, cade você?" · "Salve, kd vc?" — "tudo isso são interações que
    um ser humano faz"): a frase é desmontada nos assuntos que a memória reconhece (cumprimento + onde você está), cada um responde com
    a lição dele e as respostas saem juntas, na ordem em que foi dito. Só responde se entendeu a frase TODA (sobrar mais que uma palavra
    solta = não é com a memória: vai pensar). {nome} na resposta = um fato da loja ou uma resposta viva.
    A VARIAÇÃO (dono 12/12 05:48, a colheita valendo — parte 1): de cada pedaço, TODAS as respostas que servem — as das fichas daquele
    pedaço, a do dono junto com as colhidas (fala 330) — e uma sorteada, nunca a mesma da última vez (se só há uma, ela). Desde 16/12, quando
    o INTELECTO leu a frase inteira, é ele quem MONTA a fala com essas respostas (intelecto.monta) em vez do sorteio — ou manda subir. conta=False:
    só conferir (aprender com o uso) — não conta uso nem a última. quem = quem fala ('dono' · 'cliente': o site e o modo visita).
    NENHUMA FALA SAI NO LUGAR DO QUE ELE PEDIU, em nenhum robô (dono 25/12 22:06: "frase pronta mas sem resolver completamente o contexto da frase"; 26/12 00:37): o que o Intelecto disse que se
    faz com a frase (resolve_de) vem antes das palavras. Uma ferramenta que CONSULTA traz o que dizer, com ou sem ficha na memória; a que FAZ e a da sessão, quem atende as põe para rodar
    (caminho_da_fala.atende), e aqui não há fala; o que nenhuma faz sobe.
    → {'resposta': texto, 'licao', 'consultas': [a ferramenta que trouxe a resposta] | None} · {'resposta': None, 'falta': [fatos que a loja ainda não sabe], 'licao'} · None (não há pronta)"""
    achados = _achados(pergunta, robo, quem, aula)
    lido = lida(pergunta, robo, quem=quem, aula=aula) if len(achados) == 1 else None; montada = {}   # a ficha que o INTELECTO leu na frase inteira (a mesma leitura do _achados: não pergunta de novo)
    if achados and lido is not achados[0][1]: lido = None
    from fonte import ferramentas; por, nome = resolve_de(lido, pergunta) if quem == 'dono' else (None, None); R = _mapa_licoes(robo)['resp']
    if por == 'sobe' or por == 'ferramenta' and not ferramentas.so_consulta(nome, robo, aula): return None
    if por == 'ferramenta' and not (lido and R.get(_chave(lido['assunto']))):   # nenhuma ficha da memória é a da frase, e nem precisa: a ferramenta que ele disse traz o que dizer
        m = _intelecto_monta(pergunta, lido, (), robo, quem=quem, aula=aula); texto = junta([m[0]], {'lingua': _lingua(pergunta)}, pergunta) if m else None
        return {'resposta': texto, 'licao': None, 'consultas': [nome]} if texto else None
    if not achados or robo in casa.SO_DO_DONO and not lido: return None   # a Elia nunca responde pelas palavras soltas (um dia difícil lido por palavra sai errado)
    q0 = _intelecto(pergunta); q = q0 | {w for _, f, _ in achados for w in palavras(f['assunto'])}   # disse "frete": vale como "entrega"
    usadas, cobre, de = [], set(), []
    for _, F, p, k in _pedacos(achados):
        boas = []
        for l, P in (x for f in F for x in R.get(_chave(f['assunto']), ()) if not _so_faz(f, x[0])):
            nota, w = max(((len(q & w) / len(w), w) for w in P), key=lambda x: x[0]) if P else (minimo, frozenset())   # sem perguntas: a resposta geral do assunto
            if nota >= minimo: boas.append((nota, l, w))
        if not boas: return None   # reconheceu o assunto mas não tem a resposta DESTA pergunta: não inventa
        ult = (_ULTIMA.get((robo, k)) or {}).get('resposta')
        # O INTELECTO MONTA a fala com as respostas da situação que ele leu (16/12, parte 3) — A VARIAÇÃO CONTINUA (dono 16/12 20:59: "ele repete demais as
        # frases em vez de variar"): as peças são sorteadas e nunca a da última vez — as dele e as colhidas de todos, sem passar por motor nenhum (18/12: o
        # jeito fica na memória); sem peça nova, o sorteio de sempre. QUEM RESPONDE JUNTO NÃO REPETE (25/12: os da mesa montam ao mesmo tempo, sem um
        # ouvir o outro): as palavras que alguém já pegou para esta fala vão para o fim da fila
        suas = [b[1] for b in boas if b[1].get('resposta') != ult or por == 'ferramenta'] if lido else []   # (com uma ferramenta, o que se diz é o que ela trouxe: as peças só dão o jeito)
        if lido and len(boas) == 1 and por != 'ferramenta' and (casos(robo) or [{}])[-1].get('gaveta') == lido['assunto']: return None   # a única resposta desta ficha acabou de ser dada, e ele voltou ao assunto: não era ela (26/12)
        random.shuffle(suas)
        if suas and conta:
            import intelecto
            with _PEGA: J = _DA_MESA.setdefault(pergunta, {}).setdefault('pegas', set()); suas.sort(key=lambda l: l['resposta'] in J); J.update(l['resposta'] for l in suas[:intelecto.montar.PECAS])
        m = _intelecto_monta(pergunta, lido, suas, robo, quem=quem, aula=aula) if suas else None
        if m is False or por == 'ferramenta' and not m: return None   # SUBIR: a memória tem a situação mas não as palavras DESTA frase — vai pensar (a escada)
        l = suas[0] if m else random.choice([b[1] for b in boas if b[1].get('resposta') != ult] or [b[1] for b in boas])   # sem o maior: o sorteio de sempre
        if m: montada[id(l)] = m[0]
        cobre |= p; cobre.update(*(b[2] for b in boas))
        if l not in usadas: usadas.append(l); de.append((k, l))
    resto = q0 - cobre - _ENCHE
    if len(resto) > 1 or len(resto) > 0.25 * len(q0): return None   # sobrou coisa que a memória não entendeu
    F = {_chave(n): v for n, v in fatos(pergunta, robo, quem).items()}; falta = []
    def poe(m):
        k = _chave(m.group(1)); v = F.get(k)
        if v is None:   # não é fato da loja: é uma RESPOSTA VIVA? (as consultas do cérebro, ferramentas.py — um mecanismo só)
            from fonte import ferramentas; v = ferramentas.viva(m.group(1), robo)
        if v is None: falta.append(m.group(1).strip())
        return str(v or '')
    pedacos = [re.sub(r'(?<!VERSICULO)(?<!PERGUNTA)(?<!BIBLIA)\{([^{}]+)\}', poe, montada.get(id(l)) or l['resposta']) for l in usadas]   # (as marcas da Elia não são lacunas: biblia.baloes)
    if falta: return {'resposta': None, 'falta': falta, 'licao': usadas[0]}
    texto = junta(pedacos, {'lingua': None if all(l.get('de') == 'dono' for l in usadas) else _lingua(pergunta)}, pergunta)   # (o que o dono ensinou sai como ele ensinou, seja qual for a língua da fala)
    if not texto: return None   # os pedaços são de línguas diferentes: a memória não mistura — vai pensar
    if robo in casa.SO_DO_DONO and not montada: from fonte import biblia; texto = biblia.trava(texto, pergunta, a=aula, segue=True)   # sem o maior, as palavras da ficha também passam por ela
    if not texto: return None
    if conta:
        _usou(usadas)
        for k, l in de: _ULTIMA[(robo, k)] = l
    return {'resposta': texto, 'licao': usadas[0], 'juntou': pedacos if len(pedacos) > 1 else None, 'consultas': [nome] if por == 'ferramenta' else None}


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


def _usou(L):
    for l in L:
        if l.get('estado') == 'colhida': continue   # quem olha a conta (paradas) olha as lições, e não as respostas colhidas
        k = (l.get('robo'), l.get('texto')); _USOS[k] = _USOS.get(k, 0) + 1; _DESDE[0] = _DESDE[0] or time.time()


def usos_cheios(): return sum(_USOS.values()) >= JUNTA or bool(_USOS) and time.time() - _DESDE[0] >= ESPERA   # é hora de levar a conta ao caderno?


def guarda_usos():
    """as contagens juntadas vão para as lições (a que foi esquecida no meio do caminho só deixa de contar). Quem chama é quem atendeu, DEPOIS de responder
    (ciclo.conversa_guardada): o caderno tem dezenas de MB, e até 26/12 a gravação dele entrava na espera de uma resposta, a cada 10 minutos"""
    if not _USOS: return 0
    U = {}; _DESDE[0] = 0; hoje = time.strftime('%Y-%m-%d'); n = [0]
    while _USOS: k, v = _USOS.popitem(); U[k] = v   # uma a uma: a que a conversa contar agora fica para a próxima
    def conta(L):
        n[0] = 0
        for l in L:
            v = U.get((l.get('robo'), l.get('texto')))
            if v: l['usos'], l['usada_em'] = l.get('usos', 0) + v, hoje; n[0] += 1
        return L if n[0] else None
    _muda('licoes.jsonl', conta); return n[0]


def paradas(dias=60, agora=None):
    """as lições em uso que a Stella estudou e NINGUÉM usou há `dias` (nem desde que nasceram): só a lista, para o dono olhar — nada
    muda aqui. A do dono nunca entra (ele ensinou, ela vale)."""
    corte = time.strftime('%Y-%m-%d', time.localtime((agora or time.time()) - dias * 86400))
    return [l for l in _le('licoes.jsonl') if l.get('estado') in ('aprovada', 'provada') and l.get('de') != 'dono'
            and (l.get('usada_em') or l.get('em', '')[:10] or '9999') < corte]


PARADAS = re.compile(r'^\s*(?:argus[\s,:]+)?(?:quais\s+)?(?:as\s+)?li[cç][oõ]es\s+paradas\b', re.I)


def _escolhe(robo, pergunta='', n=6, *, quem):
    """as lições valendo (aprovadas pelo dono ou provadas) do ofício do robô, das que o TOCAM e do saber de todos: primeiro as do
    ASSUNTO de que a pergunta fala, depois as que têm palavra em comum. Sem assunto achado: as que mais têm a ver e, sem palavra em
    comum, as mais novas (uma lição do dono vale sempre um pouco). → (as n lições, quantas delas têm mesmo a ver com a pergunta)"""
    M = _mapa_licoes(robo); V = M['V']
    q = palavras(pergunta); A = {_chave(a) for a in do_assunto(pergunta, robo, quem)}
    dele = {i for a in A for i in M['assunto'].get(a, ())}
    comum = lambda i: len(q & M['pal'][i])
    I = dele | {i for w in q for i in M['por'].get(w, ())} | (set() if A else set(M['dono']))   # o que tem a ver; sem relação, só a lição do DONO (vale sempre um pouco) — a dos livros e do estudo não entra à toa
    I = sorted(sorted(I), key=lambda i: (i in dele, comum(i), V[i].get('em', '')), reverse=True)[:n]
    return [V[i] for i in I], sum(1 for i in I if i in dele or comum(i))


RESPOSTA = re.compile(r'^\s*(?:argus[\s,:]+)?resposta\s*[:\-–]\s*([^=]{2,120}?)\s*=\s*(.+)$', re.I | re.S)


def ensina_pronta(robo, pergunta, resposta, oficio=None, *, de, prova=None, assunto=None):
    """O DONO ENSINA A RESPOSTA PRONTA ("Argus, resposta: bom dia = Bom dia, senhor."): a lição dele, já valendo, com a pergunta e a
    resposta escritas; a mesma resposta ensinada de novo com outra pergunta soma a pergunta. O assunto é o que a pergunta acha — ou a
    própria pergunta vira o assunto (a ficha nasce com ela). assunto = a ficha que já se sabe qual é (a que o intelecto leu no caso)."""
    pergunta, resposta = pergunta.strip()[:120], resposta.strip()[:400]
    acha = lambda L: next((x for x in L if x.get('de') == de and x.get('robo') == (oficio or robo) and x.get('resposta') == resposta and x.get('estado') != 'aposentada'), None)
    l = acha(_le('licoes.jsonl')); feita = []
    a = l['assunto'] if l else ((assunto if assunto and _ficha(fichas(), assunto) else None) or next(iter(do_assunto(pergunta)), None) or pergunta)   # a mesma resposta = o mesmo assunto, dito de outro jeito
    ficha(a, None if _ficha(fichas(), a) else (oficio or robo), nomes=[pergunta])     # o jeito de dizer vira um nome da ficha
    def poe(L):
        l = acha(L)
        if not l:
            l = {'robo': oficio or robo, 'texto': 'Quando disserem "%s", responda: %s' % (pergunta, resposta), 'de': de, 'estado': 'aprovada' if de == 'dono' else 'provada',
                 'assunto': a, 'perguntas': [], 'resposta': resposta, 'em': time.strftime('%Y-%m-%dT%H:%M:%S'), **({'prova': prova} if prova else {})}; L.append(l)
        if not any(_chave(p) == _chave(pergunta) for p in l['perguntas']): l['perguntas'].append(pergunta)
        feita[:] = [l]; return L
    _muda('licoes.jsonl', poe); return feita[0]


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


DA_COLHEITA = ('lingua', 'para', 'categoria', 'grupo', 'situacao', 'veredito', 'erro', 'continua', 'da_voz', 'resolve', 'em_palavras')   # o que a colheita passa à ficha, num lugar só (a junção e a ficha leem daqui)
# em_palavras (18/12) = O ASSUNTO DA SITUAÇÃO EM PALAVRAS ("chega empolgado"; na colheita o campo chama 'assunto', nome que na ficha já é o
# nome dela). É o que o livro da aula ensina o Intelecto a ler de cada candidata ("um número, um nome e o assunto em palavras") e o que a
# escola mostra (escola/supergerar.gerar_situacao). Até 18/12 a memória não o guardava e a conversa mostrava no lugar dois jeitos quaisquer.


def colhe(itens):
    """itens = as situações colhidas {area, lingua, para, situacao, categoria, grupo, colhido: {jeitos, respostas}} →
    {'fichas': novas, 'licoes': novas, 'duvidas': [{'jeito', 'lingua', 'area', 'fichas': [...]}]}. A mesma situação de novo soma o que é novo. Pela vez
    (_muda): a conversa e a escola gravam a mesma memória, e o que uma pôs no meio fica."""
    agora = time.strftime('%Y-%m-%dT%H:%M:%S'); norma = lambda t: ' '.join(re.findall(r'\w+', (t or '').lower()))
    S = []
    for x in itens:
        J = [j for j in map(_jeito, (x.get('colhido') or {}).get('jeitos') or []) if j]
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
    novas, nome_de = {'fichas': 0, 'licoes': 0}, {}   # quantas entraram · a chave → o nome da ficha na memória
    def nas_fichas(A):
        porchave = {_chave(a['assunto']): a for a in A}; novas['fichas'] = 0
        for x, nome, J in S:
            k = _chave(nome); f = porchave.get(k)
            if not f: f = porchave[k] = _nasce(A, nome[:120], x['area'], 'colheita'); novas['fichas'] += 1
            f.update({c: x[c] for c in DA_COLHEITA if x.get(c) and not (c == 'resolve' and (f.get('resolve') or {}).get('caso'))}); f['de'] = 'colheita'   # o que resolve: o que o veredito do dono ensinou (tem o caso) vale mais que a marca do professor
            _poe_jeitos(f, [j for j in J if _chave(j) not in tira.get(nome, ())]); nome_de[k] = f['assunto']
        return A
    def nas_licoes(L):
        tem = {(l.get('robo'), _chave(l.get('assunto')), norma(l.get('resposta'))) for l in L if l.get('resposta')}; novas['licoes'] = 0
        for x, nome, _ in S:
            k = _chave(nome)
            for r in (x.get('colhido') or {}).get('respostas') or []:
                t = (x['area'], k, norma(r))
                if not r.strip() or t in tem: continue
                tem.add(t); novas['licoes'] += 1
                L.append({'robo': x['area'], 'texto': r.strip(), 'de': 'colheita', 'estado': 'colhida', 'assunto': nome_de[k], 'perguntas': [], 'resposta': r.strip(), 'em': agora})
        return L if novas['licoes'] else None
    if S: _muda_fichas(nas_fichas); _muda('licoes.jsonl', nas_licoes)
    return dict(novas, duvidas=duvidas)


def tira_colhida(nomes):
    """UMA FICHA COLHIDA SAI DA MEMÓRIA, com as respostas colhidas dela (20/12: as fichas dos PODERES entraram "da Stella" e o dono quer os
    poderes para todos — a mesma situação passou a ser "de todos"; ficar com as duas era a mesma ideia duas vezes). nomes = os nomes inteiros
    das fichas ("situação (ofício · língua · para quem)"). Só o que veio da COLHEITA sai: a ficha e a lição do dono nunca saem por aqui. Antes
    de mexer, os dois cadernos são copiados ao lado (backup-<caderno>-<a hora>.jsonl, só nesta máquina).
    → {'fichas': (antes, depois), 'licoes': (antes, depois), 'copias': [...]}"""
    K = {_chave(n) for n in nomes}; hora = time.strftime('%Y-%m-%d-%H%M%S'); copias = []
    A = fichas(); L = _le('licoes.jsonl')
    for nome, X in (('assuntos', A), ('licoes', L)):
        c = os.path.join(os.path.dirname(pasta('licoes.jsonl')), 'backup-%s-%s.jsonl' % (nome, hora)); copias.append(c)
        open(c, 'w', encoding='utf-8').writelines(json.dumps(x, ensure_ascii=False) + '\n' for x in X)
    def sem_elas(X): Y = [x for x in X if not (_chave(x.get('assunto')) in K and x.get('de') == 'colheita')]; return Y if len(Y) != len(X) else None
    return {'fichas': (len(A), len(_muda_fichas(sem_elas))), 'licoes': (len(L), len(_muda('licoes.jsonl', sem_elas))), 'copias': copias}


# APRENDER COM O USO = O ELOGIO DO DONO (dono 18/12: o "bom" que o Intelecto leu ensina a resposta — veredito()). A pergunta que o cérebro
# PENSOU e o dono disse que serviu vira resposta da memória, pelo MESMO caminho do "resposta: … = …" (ensina_pronta: ficha + lição), de='uso'
# e com a prova escrita. Guarda o que não envelhece:
#   · CORTESIA — a resposta não afirma nada além do que a pergunta disse ("Bom dia Argus" → "Bom dia, senhor.");
#   · RESPOSTA VIVA — a resposta é o que uma consulta do cérebro diz agora: guarda "{onde estou}", consultada na hora, nunca o texto parado;
#   · o fato sem número que ele elogiou. Não: resposta com número, pergunta que pede consulta, gesto no app, "não sei", e pergunta que já
#     levou um "errado" do dono (essa só ele ensina).
# A reclamação logo depois de uma resposta da memória APOSENTA a lição aprendida assim (desaprende) — a do dono ninguém tira.
# (Até 18/12 havia outra porta aqui: a resposta dada IGUAL 3 vezes sem o dono reclamar entrava sozinha, e o fato repetido virava a pergunta
# "Guardo essa resposta?". Saiu — dono 18/12: "tira esse cortesia repetida três vezes, é inútil".)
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
    """o dono disse que a resposta a ESTA pergunta serviu (veredito 'bom') → a lição nova (dict) se ela virou resposta da memória; None se não."""
    k = _pedido(pedido)
    if not k: return None
    C = casos(robo)
    if any(c.get('veredito') == 'ruim' and _pedido(c.get('pedido')) == k for c in C): return None
    U = [c for c in C if _pedido(c.get('pedido')) == k and c.get('degrau') not in SEM_MOTOR and c.get('veredito') == 'bom'][-1:]   # (sem motor = não pensou: nunca vira resposta)
    if not U: return None
    r = (U[-1].get('resposta') or '').strip()
    if not r or len(r) >= 300: return None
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
        if not viva:   # um FATO sem consulta: o "bom" do dono é quem manda guardar (número parado, nem assim: envelhece)
            if re.search(r'\d', r) or pronta(robo, pedido, conta=False, quem='dono'): return None
            resposta = r
        else: resposta = '{%s}' % viva
    ja = pronta(robo, pedido, conta=False, quem='dono')   # o elogio é do DONO (o veredito só roda com o carimbo dele)
    if ja: return None   # a memória já responde (o dono ensinou, ou aprendi antes)
    return ensina_pronta(robo, limpo, resposta, de='uso', assunto=None if U[-1].get('herdou') else U[-1].get('gaveta'),   # a ficha que o intelecto leu na frase, se leu
                         prova='o dono disse que serviu: "%s" (%s)' % ((U[0].get('porque') or '')[:80], U[0].get('em', '')[:16]))


def _chave_licao(l): return [str(l.get('assunto'))[:120], str(l.get('texto') or l.get('resposta') or '')[:400]]   # o nome de uma lição dentro do caso


def desaprende(robo, caso):
    """o dono reclamou de uma resposta que saiu da memória: a lição aprendida SOZINHA ou COLHIDA que respondeu sai de uso (fica guardada como
    aposentada; a do dono ninguém tira). A que respondeu = a que o CASO guardou na hora (caso['licao']) — não uma conferida de novo (com a
    variação, conferir de novo podia sortear outra) nem a lembrança do programa (18/12: religado, ou no outro corpo, a reclamação não desfazia nada)."""
    k = (caso or {}).get('licao')
    if not k: return None
    alvo = []
    def tira(L):
        alvo[:] = [l for l in L if _de_quem(l, robo) and l.get('de') in ('uso', 'colheita') and l.get('estado') != 'aposentada' and _chave_licao(l) == list(k)][:1]
        for l in alvo: l.update(estado='aposentada', aposentada_em=time.strftime('%Y-%m-%dT%H:%M:%S'), motivo='o dono reclamou da resposta')
        return L if alvo else None
    _muda('licoes.jsonl', tira); return alvo[0] if alvo else None


APRENDEU = re.compile(r'^\s*(?:argus[\s,:]+)?o\s+que\s+(?:voc[eê]|vc|tu|c[eê])\s+(?:j[aá]\s+)?aprendeu\b', re.I)


def aprendidas(robo): return [l for l in _valendo(robo) if l.get('de') == 'uso']


def licoes(robo, pergunta='', n=6, conta=False, *, quem):
    """o texto das lições escolhidas para a pergunta. conta=True (a resposta a alguém): as que têm a ver com a pergunta contam um uso."""
    L, k = _escolhe(robo, pergunta, n, quem=quem)
    if conta: _usou(L[:k])
    return '\n'.join('- ' + l['texto'] for l in L)


def para_o_cerebro(robo, pergunta, conta=True, *, quem):
    """o que vai na ficha a cada pergunta: as lições do dono e os casos parecidos. conta=False: quem pede não está respondendo a
    ninguém (o estudo lendo as fontes) — não conta como uso."""
    partes = []
    l = licoes(robo, pergunta, conta=conta, quem=quem)
    if l: partes.append('O QUE O DONO TE ENSINOU (vale sempre):\n' + l)
    F = fatos(pergunta, robo, quem)
    if F: partes.append('OS FATOS DA LOJA (só estes valem; o que está "ainda não sei" você NÃO inventa: diga que vai confirmar e passe para o '
                        'WhatsApp do dono):\n' + '\n'.join('- %s: %s' % (n, v if v is not None else 'ainda não sei') for n, v in sorted(F.items())))
    e = exemplos(robo, pergunta)
    if e: partes.append('CASOS PARECIDOS QUE VOCÊ JÁ VIVEU:\n' + e)
    return '\n\n'.join(partes)
