import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
sys.path[:0] = [casa.memoria(), casa.cerebro()]   # O ESTUDO DA MEMÓRIA mora na memória (dono 13/12: a escola forma as ferramentas; a memória
# guarda o que a Stella sabe e aprende com o uso — este estudo é a memória estudando a fila dela; até 13/12 morava em escola/ com o nome trocado)
# O ESTUDO DA STELLA · AS SESSÕES DE ESTUDO (dono 08/12: "nada impede a Stella de estudar TUDO, tudo que os 6 robôs precisam"; "a STELLA é
# o cérebro"). O estudo é DELA; os robôs são as ÁREAS dela (Argus = conferências e conversa · Titan = finanças · Semp = marketing · Elia ·
# Lulinet e Laulinet = atendimento). Desenho: work/esbocos/stella-estudo/ESBOCO.md. Prova: work/stella/provas/prova_estudo.py.
#   · QUEM ESCOLHE O MOTOR É A ESCADA (dono 11/12 13:44–13:45: "as sessões de estudo, que não adianta usar groq, por que vai acabar a cota e
#     assim o cliente não consegue falar com a IA sem ser pelo claude"; "essa escada ser responsável do uso correto de cada motor"). O
#     estudo só diz o USO — 'estudo', ou 'estudo difícil' para o item difícil (escada.USO) — e não tem mais faixas nem lista de motores.
#     O que o Groq e o Haiku respondem NA CONVERSA já é estudo (o caso guardado: lista(), abaixo); a sessão de estudo é outra coisa.
#   · UM ITEM POR VEZ, o de maior prioridade; no empate, o RODÍZIO DAS ÁREAS (a que estudou há mais tempo vai primeiro).
#   · SÓ PELO PLANO DA SEMANA (dono 18/12): o estudo segue a hierarquia da escada e para no 1º bolso (escada.SO_PLANO) — o plano livre,
#     estuda; cheio, espera. Nunca os créditos pagos nem a reserva. (Até 18/12: a sobra dos créditos do mês com o "sim" do dono, que não
#     tinha onde ser dado — nunca rodou.)
#   · O DONO CHAMOU: para na hora (o item volta à fila, guardando onde parou).
#   · A REGRA ACHADA ESPERA NA FOLHA (19/12): o item fica em 'folha' com o 'novo'; só entra() a põe na memória, e SÓ SE A PROVA DA ÁREA
#     NÃO PIORAR ('caiu' = volta mais difícil).
import os, re, json, time, zlib
sys.path.insert(0, casa.cerebro())
SOBE = {'repetitivo': 'medio', 'medio': 'dificil', 'dificil': 'dificil'}   # caiu no exame: na próxima vez, mais cabeça
DIFICULDADES = tuple(SOBE)
TENTATIVAS = 3
PASTA = None   # a prova troca por uma pasta de mentira


def _arq():
    p = PASTA or casa.pc_central('aprendizado'); os.makedirs(p, exist_ok=True); return os.path.join(p, 'estudo.jsonl')


def le():
    """a fila do estudo (mora na nuvem, como o resto do cérebro — guarda.py; a cópia desta máquina se a internet cair). Só itens da fila
    (com 'pergunta'): as notas dos exercícios do Argus que caíram aqui quando os dois usavam o nome estudo.jsonl (até 08/12) voltam ao
    placar da escola (o único, 13/12: as linhas de 'exercicio') e saem da fila — uma vez, sem perder nenhuma."""
    import guarda
    L = [x for x in guarda.le('stellaAprendizado', 'estudo', _arq()) if isinstance(x, dict)]
    fila = [x for x in L if 'pergunta' in x]; outros = [x for x in L if 'pergunta' not in x]
    if outros:
        sys.path.insert(0, casa.escola()); import placar
        placar.anota('exercicio', 'argus', *outros)   # numa gravação só
        muda(lambda F: [x for x in F if isinstance(x, dict) and 'pergunta' in x])
    return fila


def muda(mudanca):
    """O ÚNICO JEITO DE GRAVAR A FILA: PELA VEZ (guarda.muda) — mudanca(a fila de agora) → a nova, ou None. O que outro mexeu no meio fica"""
    import guarda; return guarda.muda('stellaAprendizado', 'estudo', _arq(), mudanca)


TIPOS = ('regra', 'frase')   # O MOLDE DO ESTUDO (1b, dono 12/12 05:32 "Sim"): 'regra' = uma regra/fato, com as travas de 07/12 (item sem tipo =
# 'regra': os de antes continuam valendo) · 'frase' = uma SITUAÇÃO de conversa num ofício e numa língua — aqui respostas DIFERENTES são o
# que se quer (fala 162: "eu gosto quando geram algumas frases variadas"): o motor devolve os jeitos de dizer e as respostas, e isso fica
# COLHIDO (1d), não vira lição — quem promove é a régua das frases (as Aulas).


def poe(fila, area, pergunta, dificuldade='medio', prioridade=3, de='', assunto='', tipo='regra'):
    """um item novo na lista do que ela NÃO sabe (o mesmo pergunta+área não entra duas vezes). assunto = o nome curto da coisa que
    o item estuda, nas palavras do dono ("descubra seu formato", "formato de rosto"): a lição herda o nome, e é por ele que
    mudou() sabe o que cai quando a coisa muda. tipo: 'regra' ou 'frase' (TIPOS)."""
    if dificuldade not in DIFICULDADES: raise ValueError('dificuldade: %s' % ', '.join(DIFICULDADES))
    if tipo not in TIPOS: raise ValueError('tipo: %s' % ', '.join(TIPOS))
    if any(x['area'] == area and x['pergunta'] == pergunta and x['estado'] != 'feito' for x in fila): return None
    it = {'id': '%s-%d' % (area, int(time.time() * 1000) % 10 ** 9 + len(fila)), 'area': area, 'pergunta': pergunta, 'dificuldade': dificuldade,
          'prioridade': prioridade, 'de': de, 'assunto': assunto, 'tipo': tipo, 'estado': 'fila', 'tentativas': 0, 'onde_parou': None}
    fila.append(it); return it


def assuntos():
    """os nomes de assunto que a Stella tem (as fichas, a fila do estudo e as lições)"""
    import aprende
    return sorted({x['assunto'] for x in aprende.fichas() + le() + aprende._le('licoes.jsonl') if isinstance(x, dict) and x.get('assunto')})


def mudou(assunto, nota=''):
    """O ASSUNTO MUDOU (dono 10/12: "se mudar esse estudo, ela reaprende somente esse assunto"; o "descubra seu formato" virou o
    provador virtual): as lições DELE que a Stella estudou saem de uso — 'aposentada', guardadas como a 'aprimorada' (o bruto fica) —
    e os itens dele voltam à fila levando a nota do que mudou. Só esse assunto: o resto da memória não é tocado. A lição que o DONO
    ensinou não cai sozinha (ele manda): volta na lista 'do_dono' para ele decidir. → {'aposentadas', 'do_dono', 'voltam'}"""
    import aprende
    a = _normal(assunto); sai, dono, voltam = [], [], []
    if not a: return {'aposentadas': sai, 'do_dono': dono, 'voltam': voltam}
    def aposenta(L):
        sai.clear(); dono.clear()
        for l in L:
            if _normal(l.get('assunto')) != a or l.get('estado') not in ('aprovada', 'provada', 'pendente'): continue
            if l.get('de') == 'dono': dono.append(l); continue
            l['estado_antes'], l['estado'] = l['estado'], 'aposentada'
            l['aposentada_em'], l['mudou'] = time.strftime('%Y-%m-%dT%H:%M:%S'), (nota or '')[:200]; sai.append(l)
        return L if sai else None
    def volta(F):
        dele = [x for x in F if _normal(x.get('assunto')) == a]; voltam.clear()
        for x in dele:
            if nota: x['mudou'] = nota[:200]
            if x['estado'] in ('feito', 'dono', 'folha'): x['estado'], x['tentativas'], x['onde_parou'] = 'fila', 0, None; x.pop('novo', None); voltam.append(x)   # o que esperava na folha era do assunto velho: sai
        return F if voltam or nota and dele else None
    aprende._muda('licoes.jsonl', aposenta); muda(volta)
    return {'aposentadas': sai, 'do_dono': dono, 'voltam': voltam}


# ---- a sessão de estudo pode rodar AGORA? (perguntado de novo a cada item; nada fica decidido) --------------------------------------
def aberto():
    """→ (True, por onde) | (False, por que não): o estudo usa só o PLANO DA SEMANA — livre, estuda; cheio, espera (escada.plano_livre)."""
    sys.path.insert(0, casa.cerebro()); import escada
    return (True, 'pelo plano da semana') if escada.plano_livre() else (False, 'o plano da semana não está livre')


def uso(item):
    """o que o estudo diz à escada (escada.USO): é sessão de estudo; o item difícil começa um degrau acima."""
    return 'estudo difícil' if item['dificuldade'] == 'dificil' else 'estudo'


def escolhe(fila):
    """o próximo item: o de maior prioridade; no empate, a área que estudou há mais tempo (o rodízio)."""
    ult = {}
    for x in fila:
        if x.get('quando'): ult[x['area']] = max(ult.get(x['area'], 0), x['quando'])
    return min((x for x in fila if x['estado'] == 'fila'), key=lambda x: (x['prioridade'], ult.get(x['area'], 0), x['id']), default=None)


def rodada(fila, fazer, agora=None, dono_chamou=lambda: False):
    """UMA rodada = um item. fazer(item) → {'estado': 'feito' | 'folha' (com 'novo') | 'caiu' | 'pulou' | 'dono', 'onde_parou': …}.
    Volta {'rodou': o id do item (ou None), 'fechado': por que não rodou (ou None)}."""
    if dono_chamou(): return {'rodou': None, 'fechado': 'o dono chamou — o estudo para na hora'}
    pode, motivo = aberto()
    if not pode: return {'rodou': None, 'fechado': motivo}
    it = escolhe(fila)
    if not it: return {'rodou': None, 'fechado': None}
    it['estado'] = 'estudando'
    try: r = fazer(it) or {'estado': 'pulou'}
    except Exception as e: r = {'estado': 'pulou', 'onde_parou': 'erro: %s' % str(e)[:120]}
    it['onde_parou'] = r.get('onde_parou', it.get('onde_parou'))
    if r['estado'] in ('feito', 'dono', 'folha'):   # 'dono' = bate com uma lição dele: ele decide · 'folha' = o que ela achou espera na folha (novo)
        it['estado'] = r['estado']; it['quando'] = agora or time.time()
        if r['estado'] == 'folha': it['novo'] = r['novo']
    elif r['estado'] == 'caiu':   # a lição piorou a prova: volta com mais cabeça; 3 vezes = fica para o dono olhar
        it['tentativas'] += 1; it['dificuldade'] = SOBE[it['dificuldade']]; it['quando'] = agora or time.time()
        it['estado'] = 'dono' if it['tentativas'] >= TENTATIVAS else 'fila'
    else: it['estado'] = 'fila'   # o motor fechou no meio (cota, caiu, o dono chamou): volta sem contar tentativa
    return {'rodou': it['id'], 'fechado': None}


def estuda(fazer, agora=None, dono_chamou=lambda: False, rodadas=1000):
    """estuda até acabar a fila ou até não poder (aí diz por quê). A cada rodada lê a fila DE AGORA e devolve à memória SÓ o item que
    estudou, pela vez (muda): o que outro mexeu enquanto ela estudava fica, e o item que saiu da fila no meio não volta. (Até 18/12 a fila
    era lida uma vez no começo e gravada inteira a cada item, por horas: desfez uma limpeza de 170 itens feita no meio.)"""
    fila = le()
    for _ in range(rodadas):
        if not any(x['estado'] == 'fila' for x in fila): return {'fim': 'a fila acabou', 'fila': fila}
        r = rodada(fila, fazer, agora, dono_chamou)
        if r['rodou']:
            it = next(x for x in fila if x['id'] == r['rodou'])
            fila = muda(lambda F: [it if x.get('id') == it['id'] else x for x in F] if any(x.get('id') == it['id'] for x in F) else None)
        if r['fechado']: return {'fim': r['fechado'] if dono_chamou() else 'o estudo não pode agora: ' + r['fechado'], 'fila': fila}
        if not r['rodou']: fila = le()
    return {'fim': 'o teto de rodadas', 'fila': fila}


# ---- P1 · A LISTA DO QUE ELA NÃO SABE nasce SOZINHA das conversas (dono 08/12: "para não ter essas interações burrinhas como no print do
# Argus" — "Não possuo dados sobre sua mãe… abra a tela correspondente", duas vezes). Três sinais, do diário de casos (aprende.py):
#   · o dono disse que foi RUIM ("você não entendeu", "errado"…) ............................... difícil · prioridade 1
#   · ela respondeu A MESMA COISA duas vezes seguidas (o dono repetiu porque não foi entendido) .. difícil · prioridade 1
#   · ela disse que NÃO SABE / não tem os dados ..................................................... médio · prioridade 2
# Cada caso entra uma vez só (o id do caso vai no 'de'); a área é o robô que respondeu.
NAO_SEI = ('não sei', 'nao sei', 'não possuo', 'nao possuo', 'não tenho dados', 'não consigo', 'não encontrei', 'não tenho certeza',
           'nao tenho certeza', 'no estoy seguro', 'no sé')   # (g) a dúvida dita ao dono também vira estudo




def lista(fila, casos=None):
    """põe na fila o que os casos mostram que ela não sabe; volta quantos itens novos entraram."""
    import aprende
    C = casos if casos is not None else aprende.casos()   # os casos moram na conversa (14/12)
    ja = {x.get('de') for x in fila}; novos = 0
    def entra(c, sinal, pergunta, dif, pri, busca=''):
        nonlocal novos
        de = 'caso:%s:%s' % (c.get('id'), sinal)
        if de in ja: return
        it = poe(fila, c.get('robo') or 'argus', pergunta, dif, pri, de)
        if it: it['busca'] = (busca or c.get('pedido') or '')[:300]; novos += 1; ja.add(de)   # o que procurar: a frase do caso
    for i, c in enumerate(C):
        # a RESPOSTA que se estuda é a do CÉREBRO: o caso em que NINGUÉM respondeu (o cérebro fora) traz só o aviso da queda ("não consegui pensar
        # agora") — uma queda não é o que ela não sabe (14/12: o caso passou a morar na conversa, com a fala inteira)
        pedido, resp = c.get('pedido', ''), ('' if c.get('degrau') == aprende.NINGUEM else c.get('resposta', ''))
        v = c.get('veredito')
        if v in ('ruim', 'misto'):   # F3 (dono 14/12 09:32 "Sim"): o MISTO ("obrigado, mas ainda não resolveu") também vai ao estudo — ajudou, faltou algo
            entra(c, v, 'O dono pediu "%s" e eu respondi "%s"; ele disse: "%s". %s' % (pedido[:160], resp[:160], c.get('porque', '')[:120],
                  'O que ele queria e como eu devia ter respondido?' if v == 'ruim' else 'Ajudou, mas não resolveu tudo: o que faltou?'),
                  'dificil' if v == 'ruim' else 'medio', 1 if v == 'ruim' else 2)
        ant = next((x for x in reversed(C[:i]) if x.get('robo') == c.get('robo')), None)
        if ant and resp and _normal(ant.get('resposta')) == _normal(resp):
            entra(c, 'repetiu', 'Respondi a mesma coisa duas vezes ("%s") — primeiro a "%s", depois a "%s". Por que o dono repetiu e o que eu não entendi?'
                  % (resp[:140], ant.get('pedido', '')[:120], pedido[:120]), 'dificil', 1)
        # (10/12: esta linha tinha um "%" a mais e ESTOURAVA em todo caso com fato estranho — o ciclo do cérebro morria aqui, no 1º passo, desde
        # 08/12 15:08: nem a lista, nem o estudo, nem o resumo do dia, nem o Titan. E o hash() muda a cada vez que o programa nasce: o número do
        # sinal agora é estável (crc32), para o mesmo fato não entrar de novo na fila a cada religada.)
        for f in (c.get('estudar') or [])[:3]:   # PENSAR E CONFERIR = EXERCÍCIO (07/12): o fato que a conferência estranhou → o ESTUDO QUIETO
            entra(c, 'estranho-%d' % (zlib.crc32(str(f.get('diz')).encode()) % 997), 'Eu disse "%s" (fonte: %s) ao responder "%s". De onde veio isso de verdade? '
                  'Se não tem fonte, era invenção: qual a regra para não repetir?' % (str(f.get('diz'))[:160], f.get('fonte'), pedido[:120]), 'medio', 2, '%s %s' % (pedido, f.get('diz')))
        H = c.get('hesitou') or []
        fr = aprende.sem_nome(c.get('robo'), pedido)
        if H and fr:   # A DÚVIDA DO INTELECTO (dono 14/12 23:56): "é a X ou a Y?" — ou, com uma ficha só, "é a X ou nenhuma?" (18/12) — a resposta volta a ele como aula (faz_escolha)
            entra(c, 'hesitou', ('O dono disse "%s" e eu fiquei em dúvida entre "%s" e "%s". Qual das duas é?' % (fr[:160], H[0], H[1])) if len(H) > 1
                  else 'O dono disse "%s" e eu pensei em "%s", sem certeza. É ela ou nenhuma?' % (fr[:160], H[0]), 'medio', 2, fr)
            it = next((x for x in reversed(fila) if x.get('de') == 'caso:%s:hesitou' % c.get('id')), None)
            if it: it.update(tipo='frase', jeito=fr[:120], fichas=list(H))
        if any(n in resp.lower() for n in NAO_SEI):
            entra(c, 'nao_sei', 'Não soube responder "%s". Onde está a resposta (a casa, o cérebro, os dados da área) — ou era uma conversa e não uma pergunta de dados?'
                  % pedido[:200], 'medio', 2)
    return novos


# ---- P3 · COMO ESTUDAR UM ITEM (o esboço §3; o dono 07/12: o estudo VALE SOZINHO, segurado pelas TRAVAS) ----------------------------------
#   a) a pergunta do item · b) as FONTES de dentro (a casa: o índice da memória; o cérebro: as lições e os casos) · c) responde 3 VEZES
#   pelo motor que a escada dá ao uso dele — só vale se as 3 concordarem e o trecho que ela cita EXISTE nas fontes (sem fonte não vira lição)
#   · d) a LIÇÃO ("Quando …, …, porque …") · e) o EXAME: a prova da área antes × depois — piorou, a lição cai ('caiu'); igual ou melhor,
#   entra VALENDO ('provada'); sem prova da área, fica PENDENTE para o dono (de manhã).
VEZES = 3


def do_que_fala(item):
    """o que procurar nas fontes: a FRASE do caso (o que o dono disse, o que ela respondeu), não o molde da pergunta do estudo — as
    palavras do molde ("a casa, o cérebro, os dados da área") puxavam o próprio desenho do estudo em vez da resposta (10/12)."""
    if item.get('busca'): return item['busca']
    ditos = re.findall(r'"([^"]{3,})"', item.get('pergunta') or '')
    return ' '.join(ditos) if ditos else (item.get('pergunta') or '')


SABER_N = 3   # dos n trechos, até SABER_N vêm das páginas de SABER (os conhecimentos, as lições que valem): a regra tem lugar garantido


def fontes(item, n=6):
    """os trechos de DENTRO que podem responder: o SABER (o que fazer), a HISTÓRIA do projeto (o que foi dito e feito) e o que o
    cérebro já sabe da área. O trecho vai INTEIRO (o estudo precisa copiá-lo palavra por palavra)."""
    out = []
    try:
        sys.path.insert(0, casa.memoria()); import indice
        q = do_que_fala(item)
        S = indice.busca(q, SABER_N, onde='saber') or []
        for r in S + (indice.busca(q, n - len(S), onde='historia') or []): out.append('[%s:%s] %s' % (r['arq'], r['linha'], r['texto'][:indice.TAM]))
    except Exception: pass
    try:
        import aprende; t = aprende.para_o_cerebro(item['area'], item['pergunta'], conta=False, quem='dono')   # o estudo lendo as fontes não é uso
        if t: out.append(t[:1200])
    except Exception: pass
    return out


PERGUNTA_ESTUDO = ('Você é a Stella, o cérebro de seis robôs, estudando a área "%s". A pergunta do estudo: %s\n\nAS FONTES (só vale o que está '
                   'nelas; copie o TRECHO que prova, palavra por palavra):\n%s\n\nResponda SÓ com JSON: {"licao": "uma regra curta (no máximo 30 '
                   'palavras), concreta: o que fazer da próxima vez", "trecho": "o trecho das fontes que prova", "toca": [as OUTRAS áreas que '
                   'esta lição também muda, se mudar — senão vazio], "certeza": 0 a 1} — sem fonte que '
                   'prove, {"licao": "", "trecho": "", "certeza": 0}.')


def _normal(t): return ' '.join(re.findall(r'\w+', (t or '').lower()))


def faz(item, pensa=None, fontes_=None):
    """estuda UM item. Volta {'estado': 'folha' (o que ela achou, em 'novo') | 'caiu' | 'pulou' | 'dono', 'onde_parou'}.
    O QUE ELA ACHA (a regra, a frase, a resposta da dúvida) NÃO ENTRA NA MEMÓRIA AQUI: ESPERA NA FOLHA (dono 18/12 "1. Sim" · 19/12: "em vez de ele pôr diretamente na memória
    → ele passa pela escola… se ela passar entra na memória e esvazia a folha"). Até 19/12 cada lição entrava na hora e rodava a prova do
    Argus inteira antes e depois (2 × 21 conversas pelo plano: 3.531 chamadas ao Haiku em 15 h). Quem a põe na memória é entra()."""
    import escada
    if item.get('tipo') == 'frase': return faz_escolha(item, pensa) if item.get('jeito') and item.get('fichas') else faz_frase(item, pensa)
    F = (fontes_ or fontes)(item)
    if not F: return {'estado': 'caiu', 'onde_parou': 'nenhuma fonte de dentro responde'}
    pergunta = item['pergunta'] + (' (ATENÇÃO — isto MUDOU, o que valia antes não vale mais: %s)' % item['mudou'] if item.get('mudou') else '')
    texto = PERGUNTA_ESTUDO % (item['area'], pergunta, '\n---\n'.join(F))
    pen = pensa or (lambda t: escada.pensa(t, (), uso=uso(item), aceita=lambda j: bool((j.get('licao') or '').strip()), prazo=90))
    R = []
    for _ in range(VEZES):
        r = pen(texto); j = r.get('resposta') if isinstance(r, dict) and 'resposta' in r else r
        if not j: return {'estado': 'pulou', 'onde_parou': 'o motor não respondeu (%s)' % ' | '.join((r or {}).get('caminho', [])[-2:]) if isinstance(r, dict) else ''}
        R.append(j)
    juntas = ' '.join(_normal(f) for f in F)
    # AS 3 CONCORDAM = DIZEM A MESMA COISA (o molde 1b, dono 12/12 05:32 "Sim"): pela medida das palavras em comum (mesma_coisa), não letra
    # por letra — 108 de 109 itens caíam aqui porque um motor que escreve livre não repete a frase. A trava continua; só para de exigir o impossível.
    if not all((x.get('licao') or '').strip() for x in R) or not all(mesma_coisa(R[0]['licao'], x['licao']) for x in R[1:]):
        return {'estado': 'caiu', 'onde_parou': 'as 3 respostas não disseram a mesma coisa'}
    trecho = _normal(R[0].get('trecho'))
    if not trecho or trecho not in juntas:              # o trecho citado não existe nas fontes: inventou
        return {'estado': 'caiu', 'onde_parou': 'o trecho citado não está nas fontes'}
    toca = [a for a in (R[0].get('toca') or []) if isinstance(a, str) and a in AREAS and a != item['area']][:3]   # outra área só se TOCA
    return {'estado': 'folha', 'onde_parou': 'na folha: espera a escola',
            'novo': {'tipo': 'regra', 'de': 'stella', 'texto': R[0]['licao'].strip()[:300], 'fonte': R[0]['trecho'][:300], 'toca': toca}}


def folha(fila=None, lidas=None):
    """A FOLHA: o que é novo e espera a escola antes de entrar na memória — os itens em 'folha', cada um com o 'novo' dele
    ({'tipo': 'regra', 'de': o carimbo, …, 'lido': 'serve' depois de o professor ler). Mora na fila do estudo: o Estuda só pega 'fila',
    então o que espera aqui ele não toca. lidas = True: só as que o professor leu e servem · False: só as que ele ainda não leu."""
    F = [x for x in (le() if fila is None else fila) if x.get('estado') == 'folha' and x.get('novo')]
    return F if lidas is None else [x for x in F if (x['novo'].get('lido') == 'serve') == lidas]


def poe_aula(pid, titulo, material, de='stella'):
    """O MATERIAL ESCOLAR APROVADO PELO DONO ESPERA NA FOLHA, como tudo o que é novo (o desenho do dono, 19/12: "de onde vem o novo: … os livros";
    21/12 23:15: "ela preparou o material escolar, mas não conseguiu guardar na folha"). material = {'materia', 'nome', 'arquivo': onde a aula
    está guardada no PC}. A mesma aula corrigida entra NO LUGAR da que esperava. → True, ou False se ela já estava"""
    novo = dict(material, tipo='aula', de=de, titulo=titulo); eid = 'aula-' + pid; pos = [False]
    def poe_(F):
        pos[0] = False
        if any(x.get('id') == eid and x.get('estado') != 'recusada' for x in F): return None
        F[:] = [x for x in F if x.get('id') != eid]   # a que tinha saído da folha e ele pôs de novo: a linha é uma só
        for x in folha(F):
            if x['novo'].get('tipo') == 'aula' and (x['novo']['materia'], x['novo']['nome']) == (novo['materia'], novo['nome']): x['estado'] = 'recusada'; x['onde_parou'] = 'trocada pelo rascunho novo'
        F.append({'id': eid, 'area': de, 'pergunta': titulo, 'assunto': titulo, 'tipo': 'aula', 'dificuldade': 'medio', 'prioridade': 1, 'de': 'aprovada pelo dono',
                  'estado': 'folha', 'tentativas': 0, 'onde_parou': 'na folha: espera a escola', 'quando': time.time(), 'novo': novo}); pos[0] = True
        return F
    muda(poe_); return pos[0]


def leu(ids, serve=True, guarda=None):
    """O PROFESSOR LEU a folha (dono 18/12: "ele encher até certo ponto, e dali você faz"): os itens que SERVEM ficam marcados (só eles vão à
    entrada da escola); o que não serve sai da folha ('recusada': fica guardado, não entra). guarda = {o id do item: o que o professor
    decidiu sobre o LUGAR dele} — o que a bibliotecária precisa de quem lê para guardar pelas 4 regras do dono (bibliotecaria.guarda_regra:
    {'regra': 1–4, 'texto': a regra única, 'vale': 'nova' | 'velha'} · guarda_frase: {'ficha': a ficha que cresce}); o que ela mostra a
    quem lê: bibliotecaria.lugar(item). → quantos marcou"""
    ids = set(ids); n = [0]
    def marca(F):
        n[0] = 0
        for x in F:
            if x.get('id') in ids and x.get('estado') == 'folha' and x.get('novo'):
                n[0] += 1
                if serve: x['novo'] = dict(x['novo'], lido='serve', **({'guarda': guarda[x['id']]} if guarda and x.get('id') in guarda else {})); x['novo'].pop('errou', None)
                else:   # o porquê de quem leu fica na linha (guarda = {o id: o motivo}). O MATERIAL ESCOLAR o dono aprovou: não some — volta à folha com o motivo, para ela corrigir
                    motivo = (guarda or {}).get(x['id']); x['onde_parou'] = 'o professor leu: não serve' + (' — %s' % motivo if motivo else '')
                    if x['novo'].get('tipo') == 'aula': x['novo'] = dict(x['novo'], errou=[{'caso': 'o professor', 'disse': motivo or 'não serve'}])
                    else: x['estado'] = 'recusada'
        return F if n[0] else None
    muda(marca); return n[0]


CHEIA = 100   # A FOLHA ENCHEU (dono 19/12: "você prepara a escola, e espera a folha encher 100"): com estas linhas esperando a leitura, o professor lê tudo de uma vez


NOVO = 4   # a situação de conversa só é nova se trouxer pelo menos estes jeitos e estas respostas que a memória não tem


def _so_letras(t): return casa.sem_acento(' '.join(re.findall(r'\w+', re.sub(r'\{robo\}', ' ', t or '').lower())))   # a mesma frase, com outra vírgula ou sem o acento, é a mesma


def _ja_tem():
    """o que a memória já diz → ({(a língua, um jeito)}, {(a língua, uma resposta)}), de todas as fichas"""
    import aprende
    A = aprende.fichas(); lg = {aprende._chave(a['assunto']): a.get('lingua') for a in A}
    return ({(a.get('lingua'), _so_letras(j)) for a in A for j in a.get('nomes') or []},
            {(lg.get(aprende._chave(l.get('assunto'))), _so_letras(l['resposta'])) for l in aprende._le('licoes.jsonl') if l.get('resposta')})


def limpa():
    """A LIMPEZA AUTOMÁTICA DA FOLHA, antes de o professor ler: O REPETIDO SAI — duas linhas que ainda esperam a leitura, do mesmo tipo e da
    mesma área, dizendo a mesma coisa: fica a primeira; a outra sai da folha ('recusada': fica guardada, não entra). O fato inventado já
    não chega aqui: quem escreve na folha o barra ao escrever (faz: o trecho tem de estar nas fontes · faz_frase: aprende.cortesia).
    A FRASE (24/12, dono: "se certificar de não ter coisa REPETIDA na memória"): da situação nova sai o jeito e a resposta que a MEMÓRIA já tem
    (em qualquer ficha da mesma língua) ou que outra linha da folha já traz; sobrou pouco (menos de NOVO jeitos ou respostas) = não é nova: sai.
    → quantas saíram"""
    n = [0]; tem = _ja_tem() if any(x['novo'].get('tipo') == 'frase' for x in folha(lidas=False)) else None
    def diz(v): return v.get('texto') if v.get('tipo') == 'regra' else '%s = %s' % (v.get('jeito'), v.get('certa')) if v.get('tipo') == 'gaveta' else None
    def tira(F):
        n[0] = 0; vistas = []; mexeu = False; ja = tuple(set(c) for c in tem or ((), ()))
        for x in folha(F, lidas=False):
            if x['novo'].get('tipo') == 'frase':
                C = x['novo']['colhido']; D = {}
                for c, S in zip(('jeitos', 'respostas'), ja):
                    D[c] = []
                    for t in C.get(c) or []:
                        k_ = (x.get('lingua'), _so_letras(t))
                        if k_[1] and k_ not in S: S.add(k_); D[c].append(t)
                if D != {c: C.get(c) for c in D}: x['novo'] = dict(x['novo'], colhido=dict(C, **D)); mexeu = True
                if min(map(len, D.values())) < NOVO: x['estado'] = 'recusada'; x['onde_parou'] = 'a limpeza da folha: a memória já tem quase tudo isto'; x.pop('novo'); n[0] += 1
                continue
            k, d = (x['novo'].get('tipo'), x.get('area')), diz(x['novo'])
            if not d: continue
            if any(k == k2 and (d == d2 or (k[0] == 'regra' and mesma_coisa(d, d2))) for k2, d2 in vistas):
                x['estado'] = 'recusada'; x['onde_parou'] = 'a limpeza da folha: repetida'; n[0] += 1
            else: vistas.append((k, d))
        return F if n[0] or mexeu else None
    muda(tira); return n[0]


def desle():
    """O DONO CANCELOU o estudo da folha (os Controles da Stella): o que o professor já leu e ainda NÃO entrou volta a esperar a leitura (a
    marca 'lido' e o lugar que ele decidiu saem). O que já entrou na memória fica: passou na prova. → quantas voltaram"""
    n = [0]
    def volta(F):
        n[0] = 0
        for x in folha(F, lidas=True): x['novo'] = {k: v for k, v in x['novo'].items() if k not in ('lido', 'guarda')}; n[0] += 1
        return F if n[0] else None
    muda(volta); return n[0]


def tira_da_fila(porque, sai=lambda x: x.get('estado') == 'fila'):
    """O DONO LIMPOU A FILA DO ESTUDA (19/12: "Limpa esses 106 itens, eu vou fazer um novo material para ela"): o que esperava o Estuda ('fila')
    sai da vez dele ('recusada', com o porquê) — a linha FICA guardada, com o 'de' dela: é por ele que a lista() sabe que aquele caso já
    virou item e não o põe de novo. Antes de mexer, a fila inteira é copiada ao lado (backup-estudo-<a hora>.jsonl, só nesta máquina).
    sai = quais saem (dono 30/12 10:16: "só falta eliminar os livros inúteis em branco… tem aulas pendentes desses livros": aula_sem_materia).
    → {'antes': {estado: quantos}, 'depois': {…}, 'tirados', 'copia'}"""
    import collections
    conta = lambda F: dict(collections.Counter(x.get('estado') for x in F))
    F = le(); antes = conta(F); copia = os.path.join(os.path.dirname(_arq()), 'backup-estudo-%s.jsonl' % time.strftime('%Y-%m-%d-%H%M%S'))
    open(copia, 'w', encoding='utf-8').writelines(json.dumps(x, ensure_ascii=False) + '\n' for x in F)
    n = [0]
    def tira(F):
        n[0] = 0
        for x in F:
            if sai(x): x['estado'] = 'recusada'; x['onde_parou'] = porque; n[0] += 1
        return F if n[0] else None
    depois = conta(muda(tira) if any(map(sai, F)) else F)
    return {'antes': antes, 'depois': depois, 'tirados': n[0], 'copia': copia}


def entra(item, estado='provada'):
    """O QUE ESPERAVA NA FOLHA (item['novo']: uma regra, uma frase ou uma dúvida respondida) ENTRA NA MEMÓRIA — a que estiver valendo (a de
    verdade, ou a de ENSAIO da escola). Quem diz ONDE e COMO é a BIBLIOTECÁRIA DA STELLA (memoria/bibliotecaria.py, 19/12), pelas 4 regras do
    dono: diz o mesmo → não entra · outra ideia → separada · a mesma ideia com um detalhe → uma só (a regra única é do professor:
    novo['guarda']) · corrige → fica a certa. A do dono e a de livro nunca são trocadas. (Até 19/12 um motor juntava sozinho a regra nova com
    a "parecida" por palavra — saiu.) Volta {'estado': 'feito' | 'recusada' (não entra: a memória já diz isso) | 'pulou' (volta ao
    professor) | 'dono', 'licao', 'onde_parou'}. NÃO prova nada: quem prova, antes, é a entrada da escola (escola/entrada.py).
    estado = 'provada' (a escola provou) ou 'pendente' (a área não tem prova: o dono olha)."""
    import aprende, bibliotecaria
    novo = item['novo']
    if novo.get('tipo') == 'aula':      # o material escolar: a aula mora na pasta da matéria (as provas e o caderno a leem ali) E o que ela ensina entra na
        # MEMÓRIA pelo caminho do desenho do dono (24/12 21:05): as situações de conversa que a aula traz ("conversa", no formato da colheita — o que ele
        # pergunta sobre o assunto e o que se responde) vão para a FOLHA e, passando na prova da frase, a bibliotecária as guarda. Até aqui a aula parava na pasta
        sys.path.insert(0, casa.escola()); import entrada
        onde = entrada.guarda_aula(novo); n = poe_frases([dict(x, prioridade=1) for x in json.load(open(novo['arquivo'], encoding='utf-8')).get('conversa') or []], de=novo.get('de') or 'stella')
        return {'estado': 'feito', 'onde_parou': 'na escola: %s%s' % (onde, ' · %d situações de conversa na folha' % n if n else '')}
    if novo.get('tipo') == 'frase':     # a situação de conversa (uma; a escola entra com várias de uma vez: entra_frases)
        r = entra_frases([item])
        return {'estado': 'feito', 'onde_parou': 'na memória: %d jeitos, %d respostas colhidas (só como resposta pronta)' % (len(novo['colhido'].get('jeitos') or []), r['licoes'])}
    if novo.get('tipo') == 'gaveta':    # a dúvida respondida: a aula ao intelecto (a frase É da certa e NÃO É das outras)
        n = aprende.ensina_gaveta(novo['jeito'], novo.get('certa'), list(novo.get('nao') or []), de=novo['de'])
        return {'estado': 'feito', 'onde_parou': '%s — %d aula(s) ao intelecto' % ('é "%s"' % novo['certa'] if novo.get('certa') else 'nenhuma delas', n)}
    r = {}
    def guarda_(L):
        faz, velha, texto, porque = bibliotecaria.guarda_regra(L, item['area'], novo['texto'], novo.get('guarda')); r.clear()
        if faz != 'entra' and faz != 'troca': r.update(estado={'fica': 'recusada', 'dono': 'dono'}.get(faz, 'pulou'), onde_parou=porque); return None
        fonte, mais = novo.get('fonte', ''), {}
        if faz == 'troca':   # a nova entra no lugar da velha: o texto da velha segue na nova ('aprimora' — dá para desfazer) e a fonte nova vem primeiro
            mais['aprimora'] = velha['texto']; fonte = fonte + ' | ' + velha.get('fonte', '')
            if estado == 'provada': L[:] = [l for l in L if l is not velha]
        nova = aprende.ensina(item['area'], texto, de=novo['de'], assunto=item.get('assunto', ''), fonte=fonte, L=L, toca=list(novo.get('toca') or []), item=item['id'], estado=estado, **mais)
        r.update(estado='feito', licao=nova['texto'], onde_parou=('pendente: a área sem prova' if estado == 'pendente' else 'provada pela escola') + ' · ' + porque); return L
    aprende._muda('licoes.jsonl', guarda_); return r


def entra_frases(itens):
    """AS SITUAÇÕES DE CONVERSA DA FOLHA ENTRAM NA MEMÓRIA, todas numa gravação só (24/12: os cadernos têm dezenas de MB — uma gravação por
    situação levaria horas): pela entrada única da frase (aprende.colhe), cada uma no lugar que a bibliotecária deu; o que ela não decide
    vira dúvida do Estuda. → o que o colhe contou ({'fichas', 'licoes', 'duvidas', 'estudo'})"""
    import bibliotecaria
    return junta_colhido([bibliotecaria.guarda_frase(dict({k: v for k, v in it.items() if k != 'novo'}, colhido=it['novo']['colhido'], de_onde='estudo', em=time.strftime('%Y-%m-%dT%H:%M:%S')), it['novo'].get('guarda')) for it in itens])


def poe_frases(linhas, de='colheita'):
    """A COLHEITA ESPERA NA FOLHA (o desenho do dono: "as sessões, a colheita em quantidade" → o carimbo → A FOLHA; até 24/12 ela entrava direto).
    linhas = as situações no formato da colheita {oficio, lingua, para, categoria, grupo, situacao, assunto, jeitos, respostas}. A mesma
    situação (ofício · língua · para quem · nome) não espera duas vezes; a que voltou da prova dá o lugar à corrigida. → quantas ficaram na folha"""
    import aprende; n = [0]
    def poe_(F):
        n[0] = 0; tem = {x.get('id') for x in F if (x.get('estado') == 'folha' and not (x.get('novo') or {}).get('errou')) or (x.get('estado') == 'feito' and str(x.get('id')).startswith('frase-'))}
        for x in linhas:
            if x.get('oficio') not in AREAS or not x.get('respostas') or not x.get('jeitos'): continue
            i = 'frase-%d' % (zlib.crc32(('%s|%s|%s|%s' % (x['oficio'], x.get('lingua'), x.get('para'), x.get('situacao'))).encode()) % 10 ** 9)
            if i in tem: continue
            tem.add(i); F[:] = [y for y in F if y.get('id') != i]
            F.append({'id': i, 'area': x['oficio'], 'pergunta': x.get('assunto') or x['situacao'], 'assunto': x.get('assunto') or '', 'tipo': 'frase', 'dificuldade': 'medio', 'prioridade': x.get('prioridade') or 3, 'de': de,
                      **{c: x.get(c) for c in aprende.DA_COLHEITA}, 'em_palavras': (x.get('assunto') or '').strip()[:120] or None, 'estado': 'folha', 'tentativas': 0,   # (até 25/12 a lista era outra, e o que resolve a situação se perdia na folha)
                      'onde_parou': 'na folha: espera a escola', 'quando': time.time(), 'novo': {'tipo': 'frase', 'de': de, 'colhido': {'jeitos': x['jeitos'], 'respostas': x['respostas']}}}); n[0] += 1
        return F if n[0] else None
    muda(poe_); return n[0]


# ---- O MOLDE 1c–1d · a FRASE estudada e a COLHEITA NA MEMÓRIA (dono 12/12 05:32 "Sim"; a memória: 12/12, "colocar a colheita na memória
# devidamente organizado", "você não vai criar função duplicada") --------------------------------------------------------------------------
# O item 'frase' é uma situação de conversa: o motor devolve os JEITOS de dizer e N RESPOSTAS diferentes; a TRAVA DO FATO (aprende.cortesia —
# a mesma do aprender com o uso) tira a resposta com número ou que afirma o que não é cortesia nem {resposta viva}. O que sobra entra na
# MEMÓRIA pela entrada única (aprende.colhe): a situação vira a ficha e as respostas lições COLHIDAS, que valem só como resposta pronta.
# (Até 12/12 ficava num caderno à parte, stellaAprendizado/colhido — saiu: a memória é uma só.) O que a memória não decide sozinha vai ao
# ESTUDA, fora da roda do estudo: o jeito que serve a duas situações e a situação sem etiqueta = 'duvida' (a escola aprende a separar); a
# marcada para o dono = 'dono'.
FRASE_N = 10
PERGUNTA_FRASE = ('Você é a Stella, o cérebro de seis robôs, estudando uma situação de CONVERSA do ofício "%s", em %s: %s\n\nResponda SÓ com '
                  'JSON: {"jeitos": [até 15 jeitos DIFERENTES de a pessoa dizer isso, como gente fala e escreve], "respostas": [%d respostas '
                  'DIFERENTES do robô, curtas, naturais, sem número, sem afirmar nenhum fato da loja nem do sistema]}.')


def junta_colhido(novos):
    """as situações colhidas → a memória (aprende.colhe) e o que ela não decide → o Estuda. → {'fichas', 'licoes', 'duvidas', 'estudo'}"""
    import aprende
    fica = [x for x in novos if not x.get('ao_dono') and x.get('categoria') != 'sem-etiqueta']
    r = aprende.colhe(fica); fora = [x for x in novos if x not in fica]; n = [0]
    def poe_(fila):
        n[0] = 0
        for d in r['duvidas']:
            it = poe(fila, d['area'], 'O jeito "%s" serve a %d situações (%s): %s. Qual é a certa?' % (d['jeito'], len(d['fichas']), d['lingua'], ' · '.join(d['fichas'])[:400]),
                     'medio', 3, 'colheita', tipo='frase')
            if it: it.update(estado='duvida', jeito=d['jeito'], lingua=d['lingua'], fichas=d['fichas']); n[0] += 1
        for x in fora:
            it = poe(fila, x['area'], 'A situação colhida "%s" (%s, para %s) %s.' % (x.get('situacao') or x.get('assunto'), x.get('lingua'), x.get('para'),
                     'foi marcada para o dono olhar' if x.get('ao_dono') else 'não tem etiqueta: a que categoria ela pertence?'), 'medio', 3, 'colheita',
                     x.get('assunto') or '', tipo='frase')
            if it: it.update(estado='dono' if x.get('ao_dono') else 'duvida', lingua=x.get('lingua'), para=x.get('para'), colhido=x.get('colhido')); n[0] += 1
        return fila if n[0] else None
    if r['duvidas'] or fora: muda(poe_)
    r['estudo'] = n[0]; return r


def faz_frase(item, pensa=None):
    """estuda UM item 'frase': o motor devolve jeitos e respostas; a trava do fato filtra; o que sobra ESPERA NA FOLHA (19/12) — o entra()
    o põe na memória como COLHIDO."""
    import escada, aprende
    lingua = item.get('lingua') or 'pt'
    texto = PERGUNTA_FRASE % (item['area'], 'espanhol' if lingua == 'es' else 'português', item.get('assunto') or item['pergunta'], FRASE_N)
    pen = pensa or (lambda t: escada.pensa(t, (), uso=uso(item), aceita=lambda j: bool(j.get('respostas')), prazo=90))
    r = pen(texto); j = r.get('resposta') if isinstance(r, dict) and 'resposta' in r else r
    if not j: return {'estado': 'pulou', 'onde_parou': 'o motor não respondeu'}
    jeitos = [t.strip() for t in (j.get('jeitos') or []) if isinstance(t, str) and t.strip()][:15]   # inteiros: quem diz o que serve de jeito é a memória (aprende._jeito)
    pedido = item.get('assunto') or item['pergunta']
    respostas = [t.strip()[:300] for t in (j.get('respostas') or []) if isinstance(t, str) and aprende.cortesia(t, ' '.join([pedido] + jeitos))]
    if not respostas: return {'estado': 'caiu', 'onde_parou': 'nenhuma resposta passou na trava do fato'}
    return {'estado': 'folha', 'onde_parou': 'na folha: %d jeitos, %d respostas esperam a escola' % (len(jeitos), len(respostas)),
            'novo': {'tipo': 'frase', 'de': 'stella', 'colhido': {'jeitos': jeitos, 'respostas': respostas}}}


ESCOLHA = ('Você é a Stella, o cérebro de seis robôs. Na conversa (ofício "%s") a pessoa disse: "%s"\nO seu entendedor ficou em dúvida entre estas '
           'situações:\n%s\nQual delas é o que a frase quer dizer? Leia a frase inteira, o sentido e não palavras soltas. Se nenhuma for, responda 0.\n'
           'Responda SÓ com JSON: {"certa": <o número>, "porque": "a diferença entre elas, em até 20 palavras"}')


def faz_escolha(item, pensa=None):
    """ESTUDA UMA DÚVIDA DO INTELECTO ("é a X ou a Y?" — dono 14/12 23:56–23:58: "quando ele diz dúvida, você atende as dúvidas dele?"; "é
    tudo um só sistema"): o motor que a escada dá ao estudo responde 3 VEZES (a mesma trava do faz: só vale se as 3 escolherem a mesma);
    a resposta ESPERA NA FOLHA (19/12) e o entra() a leva ao intelecto como aula, pelo mesmo caminho do veredito do dono
    (aprende.ensina_gaveta): a frase É da certa e NÃO É da outra — o próximo estudo dele lê (escola/treina.material). As 3 discordaram: o dono decide ('dono'). Nenhuma delas (0): a frase vira
    "parece mas não é" das fichas da dúvida (18/12: a resposta do adulto também ensina quando é "não")."""
    import escada, aprende
    opcoes, F = aprende.escolhas(item['fichas'])
    if not opcoes: return {'estado': 'caiu', 'onde_parou': 'uma das fichas da dúvida não existe mais'}
    texto = ESCOLHA % (item['area'], item['jeito'], opcoes)
    pen = pensa or (lambda t: escada.pensa(t, (), uso=uso(item), aceita=lambda j: str(j.get('certa', '')).isdigit(), prazo=90))
    R = []
    for _ in range(VEZES):
        r = pen(texto); j = r.get('resposta') if isinstance(r, dict) and 'resposta' in r else r
        if not j or not str(j.get('certa', '')).isdigit(): return {'estado': 'pulou', 'onde_parou': 'o motor não respondeu'}
        R.append(j)
    k = int(R[0]['certa'])
    if any(int(x['certa']) != k for x in R[1:]): return {'estado': 'dono', 'onde_parou': 'as 3 respostas não escolheram a mesma: o dono decide'}
    certa = F[k - 1]['assunto'] if 1 <= k <= len(F) else None   # nenhuma delas (0): a frase vira "parece mas não é" das fichas da dúvida
    return {'estado': 'folha', 'onde_parou': 'na folha: %s (%s)' % ('é "%s"' % certa if certa else 'nenhuma delas', (R[0].get('porque') or '')[:120]),
            'novo': {'tipo': 'gaveta', 'de': 'stella', 'jeito': item['jeito'], 'certa': certa, 'nao': [f['assunto'] for f in F if f['assunto'] != certa]}}


def junta_colheita(pasta):
    """A COLHEITA DE 11/12 (dono 11/12 22:05, "alimentar MUITO a memória da Stella"; 12/12: "colocar a colheita na memória devidamente
    organizado") entra na memória: os arquivos <pasta>/<ofício>/<categoria>.jsonl (work/stella/escola/intelecto/colheita — já
    conferidos pelos olhos: fato inventado tirado), pela entrada única (junta_colhido). Só as do ATENDIMENTO (para cliente e para todos) e as de perigo: com o dono os robôs não usam ficha de situação. Roda onde há o crachá (o PC ou o corpo da nuvem)."""
    import glob, aprende, bibliotecaria
    N = []
    for p in sorted(glob.glob(os.path.join(pasta, '*', '*.jsonl'))):
        if os.path.basename(os.path.dirname(p)) == 'estudo': continue   # os vereditos do passo 2 não são frase
        for l in open(p, encoding='utf-8'):
            x = json.loads(l)
            if x.get('oficio') not in AREAS or not x.get('respostas'): continue
            if x.get('para') == 'dono' and x.get('grupo') != bibliotecaria.PERIGO: continue   # as fichas de situação são do ATENDIMENTO (dono 31/12 08:08): a "para dono" não entra mais, só a de perigo. Até aqui, cada vez que a ponte nascia, a colheita do disco devolvia à memória as que tinham sido guardadas (28/12 e 31/12 09:15: 6.215 fichas)
            N.append({'id': 'colheita-%d' % (zlib.crc32(('%s|%s|%s' % (x['oficio'], x.get('lingua'), x.get('situacao'))).encode()) % 10 ** 9),
                      'area': x['oficio'], 'pergunta': x.get('assunto') or x.get('situacao'), 'assunto': x.get('assunto') or '', 'situacao': x.get('situacao'),
                      **{c: x.get(c) for c in aprende.DA_COLHEITA},   # o que a colheita passa à ficha (um lugar só: a marca "o que resolve" e a "da voz" ficavam de fora)
                      'em_palavras': (x.get('assunto') or '').strip()[:120] or None,   # o assunto em palavras da linha colhida (na ficha, 'assunto' é o nome dela)
                      'colhido': {'jeitos': x.get('jeitos') or [], 'respostas': x['respostas']}, 'de': 'colheita', 'de_onde': x.get('de_onde'),
                      'julgado': False, 'ao_dono': x.get('ao_dono'), 'em': time.strftime('%Y-%m-%dT%H:%M:%S')})
    return junta_colhido(N)


AREAS = casa.oficios()   # os robôs, a Stella e o saber de todos (o ofício de cada lição) — a lista é a da casa, uma só
sys.path.insert(0, casa.cerebro()); from intelecto import mesma_coisa   # "dizem a mesma coisa" é do INTELECTO (12/12; antes aqui). A regra parecida e o juntar (parecida · JUNTA) são da BIBLIOTECÁRIA desde 19/12: memoria/bibliotecaria.vizinha · guarda_regra


def aula_sem_materia(x):
    """a aula que espera na folha e é de uma matéria que saiu da escola (não tem pasta em escola/<intelecto|voz>/base): não tem para onde entrar"""
    n = x.get('novo') or {}
    return x.get('estado') == 'folha' and n.get('tipo') == 'aula' and not any(os.path.isdir(casa.escola(e, 'base', str(n.get('materia')))) for e in ('intelecto', 'voz'))


def copia(porque):
    """a cópia da memória antes de uma mudança grande (só nesta máquina), em dia com a nuvem → a pasta"""
    import shutil, aprende; onde = os.path.join(os.path.dirname(_arq()), 'copias', time.strftime('%Y-%m-%d-%H%M-') + porque); le(); aprende.fichas(); aprende._le('licoes.jsonl')
    if not os.path.isdir(onde):
        os.makedirs(onde)
        for f_ in ('assuntos.jsonl', 'licoes.jsonl', 'estudo.jsonl'): shutil.copy2(os.path.join(os.path.dirname(_arq()), f_), onde)
    return onde


def na_memoria(linhas):
    """AS SITUAÇÕES QUE O PROGRAMA CUMPRE (as da Bíblia da Elia: cerebro/fonte/biblia.FAZ) entram na memória na hora, sem esperar a vez na folha: sem elas o Intelecto não tem o que
    reconhecer. O formato é o da colheita; a que já existe soma o que é novo. Quem as confere é a conferência da conversa (escola/medir.py le)."""
    import bibliotecaria
    return junta_colhido([bibliotecaria.guarda_frase({**{c: x.get(c) for c in ('situacao', 'lingua', 'para', 'categoria', 'grupo', 'resolve')}, 'id': 'na-hora-%d' % (zlib.crc32((x['oficio'] + x['lingua'] + x['situacao']).encode()) % 10 ** 9), 'area': x['oficio'],
                          'pergunta': x['assunto'], 'assunto': x['assunto'], 'em_palavras': x['assunto'][:120], 'colhido': {'jeitos': x['jeitos'], 'respostas': x['respostas']}, 'de': 'colheita', 'de_onde': 'o que a fonte faz', 'em': time.strftime('%Y-%m-%dT%H:%M:%S')}) for x in linhas])


if __name__ == '__main__':   # python3 estudo.py limpa-fila "o porquê"  (roda no PC, como pedido 'estuda')
    if sys.argv[1:2] == ['limpa-fila'] and len(sys.argv) > 2: print(json.dumps(tira_da_fila(sys.argv[2]), ensure_ascii=False))
    if sys.argv[1:2] == ['limpa-folha'] and len(sys.argv) > 2: print(json.dumps(tira_da_fila(sys.argv[2], aula_sem_materia), ensure_ascii=False))   # as aulas das matérias que saíram da escola
    elif sys.argv[1:2] == ['tira-fichas'] and len(sys.argv) > 2:   # as fichas COLHIDAS de nome <…> saem da memória, com cópia antes (aprende.tira_colhida)
        import aprende; print(json.dumps(aprende.tira_colhida(sys.argv[2:]), ensure_ascii=False))
    elif sys.argv[1:2] == ['para-a-folha'] and len(sys.argv) > 2:   # a colheita (*.jsonl) e as aulas (<matéria>/<nome>.json) de uma pasta do projeto vão para a FOLHA, com cópia da memória antes; "estuda" no fim = o dono mandou estudar já (o mesmo estado do botão INICIAR)
        import glob, shutil, aprende
        de = casa.raiz() + '/' + sys.argv[2]; r = {'copia': copia('antes-da-folha'), 'frases': 0, 'aulas': []}
        for p in sorted(glob.glob(de) if '*' in de or de.endswith('.jsonl') else glob.glob(de + '/*.jsonl')): r['frases'] += poe_frases([json.loads(l) for l in open(p, encoding='utf-8') if l.strip()])
        for p in sorted(glob.glob(de + '/*/*.json'), key=lambda p: (json.load(open(p, encoding='utf-8')).get('_ordem', 99), p)):   # na ordem em que se ensina
            m, nome = os.path.basename(os.path.dirname(p)), os.path.basename(p)[:-5]; arq = casa.pc_central('aulas', 'material', '%s-%s.json' % (m, nome)); os.makedirs(os.path.dirname(arq), exist_ok=True); shutil.copy2(p, arq); arq = re.sub(r'^([A-Za-z]):', lambda d: '/mnt/' + d[1].lower(), arq).replace('\\', '/')   # quem lê é o professor, no Ubuntu do PC
            r['aulas'].append((m, nome, poe_aula('claude-%s-%s-%08x' % (m, nome, zlib.crc32(open(p, 'rb').read())), json.load(open(p, encoding='utf-8'))['aula'], {'materia': m, 'nome': nome, 'arquivo': arq}, de='stella')))
        if sys.argv[3:4] == ['estuda']: sys.path.insert(0, casa.central()); import estuda; r['estudo'] = estuda.folha(casa.pc_central(), 'estudando', 'dono').get('estado'); casa.acorda()
        r['folha'] = len(folha()); print(json.dumps(r, ensure_ascii=False))
    elif sys.argv[1:2] == ['na-memoria'] and len(sys.argv) > 2:   # as situações que o programa cumpre (na_memoria), com cópia antes
        c_ = copia('antes-de-entrar'); L_ = [json.loads(l) for l in open(casa.raiz() + '/' + sys.argv[2], encoding='utf-8') if l.strip()]; print(json.dumps(dict(na_memoria(L_), copia=c_), ensure_ascii=False)[:1500])
    else: print('uso: estudo.py limpa-fila "o porquê"  |  estudo.py tira-fichas "<o nome inteiro da ficha>" …')
