import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
# O ESTUDO DA STELLA · AS TRÊS FAIXAS (dono 08/12: "nada impede a Stella de estudar TUDO, tudo que os 6 robôs precisam, ao mesmo tempo…
# Claude (Haiku, Sonnet, Opus, alternando conforme necessário) + Groq + PC… acabou o Groq, usa Claude + PC… mas não pode ficar presa no PC
# quando o Groq e o Claude voltam — tem que ser algo SUPER inteligente, não uma escada travada"; "a STELLA é o cérebro").
# O estudo é DELA; os robôs são as ÁREAS dela (Argus = conferências e conversa · Titan = finanças · Semp = marketing · Elia · Lulinet e
# Laulinet = atendimento). Desenho: work/esbocos/stella-estudo/ESBOCO.md §AS TRÊS FAIXAS. Prova: work/stella/provas/prova_estudo.py.
#   · TRÊS FAIXAS AO MESMO TEMPO: claude (Haiku → Sonnet → Opus, sobe só na dúvida) · groq · pc — cada uma pega um item por vez.
#   · NADA FICA PRESO: a cada item, ela olha de novo o que está ABERTO agora (o Groq voltou no dia novo, o Claude no ciclo novo ou no
#     orçamento do dia: já usa). Nenhuma decisão vale "até o fim".
#   · CADA ITEM NA FAIXA CERTA: difícil → claude (se fechado, groq; por último, pc) · médio → groq → claude → pc · repetitivo → pc → groq
#     → claude. Fechou a faixa no meio do item: o item VOLTA à fila (sem contar como tentativa) e outra faixa pega.
#   · O CLAUDE REPARTIDO PELOS DIAS: o estudo só usa a SOBRA dos créditos do mês (o que o dono ainda deve usar fica guardado, pelo ritmo
#     do ciclo, com folga; o último pedaço é dele), dividida pelos dias até renovar — não acaba na segunda e deixa a semana sem estudo.
#     O dono mandou "usa tudo": a sobra inteira, sem dividir. A reserva NUNCA estuda.
#   · RODÍZIO DAS ÁREAS: dentro da mesma prioridade, a área que estudou há mais tempo vai primeiro (nenhum robô fica sem estudar).
#   · O DONO CHAMOU: para na hora (o item volta à fila, guardando onde parou).
#   · A LIÇÃO SÓ ENTRA SE A PROVA DA ÁREA NÃO PIORAR (quem faz o item devolve 'feito' só depois do exame; 'caiu' = volta mais difícil).
import os, re, json, time, threading, datetime, zlib
sys.path.insert(0, casa.cerebro()); import cotas

# + a FAIXA DO PLANO (dono 08/12: "se vocês são parte do Argus, são parte da STELLA — os robôs podem aprender usando o limite de uso da
# semana também"): o próprio Claude Code no PC (os olhos do Argus — work/esbocos/argus-claude-code), com a SOBRA da semana do plano.
# Já está paga e expira na virada: no difícil vem antes do Claude da API. Só abre quando a leitura da página de uso diz quanto sobra.
FAIXAS = ('plano', 'claude', 'groq', 'pc')
PREFERE = {'dificil': ('plano', 'claude', 'groq', 'pc'), 'medio': ('groq', 'plano', 'claude', 'pc'), 'repetitivo': ('pc', 'groq', 'plano', 'claude')}
SOBE = {'repetitivo': 'medio', 'medio': 'dificil', 'dificil': 'dificil'}   # caiu no exame: na próxima vez, mais cabeça
DEGRAUS = {'plano': ('Claude Code',), 'claude': ('Haiku', 'Sonnet', 'Opus'), 'groq': ('Groq',), 'pc': ('PC',)}
SEMANA_DONO = 0.15   # da semana do plano, o fim é sempre do dono (as sessões trabalham para ele) — o estudo só usa o que passa disso
TENTATIVAS = 3
PASTA = None   # a prova troca por uma pasta de mentira


def _arq():
    p = PASTA or casa.pc_central('aprendizado'); os.makedirs(p, exist_ok=True); return os.path.join(p, 'estudo.jsonl')


def le():
    """a fila do estudo (mora na nuvem, como o resto do cérebro — guarda.py; a cópia desta máquina se a internet cair). Só itens da fila
    (com 'pergunta'): as notas dos exercícios do Argus que caíram aqui quando os dois usavam o nome estudo.jsonl (até 08/12) voltam ao
    placar deles (exercicios.jsonl, a mesma pasta) e saem da fila — uma vez, sem perder nenhuma."""
    import guarda, json
    L = [x for x in guarda.le('stellaAprendizado', 'estudo', _arq()) if isinstance(x, dict)]
    fila = [x for x in L if 'pergunta' in x]; outros = [x for x in L if 'pergunta' not in x]
    if outros:
        with open(os.path.join(os.path.dirname(_arq()), 'exercicios.jsonl'), 'a', encoding='utf-8') as f:
            for x in outros: f.write(json.dumps(x, ensure_ascii=False) + '\n')
        grava(fila)
    return fila


def grava(fila):
    import guarda; guarda.grava('stellaAprendizado', 'estudo', _arq(), fila)


def poe(fila, area, pergunta, dificuldade='medio', prioridade=3, de='', assunto=''):
    """um item novo na lista do que ela NÃO sabe (o mesmo pergunta+área não entra duas vezes). assunto = o nome curto da coisa que
    o item estuda, nas palavras do dono ("descubra seu formato", "formato de rosto"): a lição herda o nome, e é por ele que
    mudou() sabe o que cai quando a coisa muda."""
    if dificuldade not in PREFERE: raise ValueError('dificuldade: %s' % ', '.join(PREFERE))
    if any(x['area'] == area and x['pergunta'] == pergunta and x['estado'] != 'feito' for x in fila): return None
    it = {'id': '%s-%d' % (area, int(time.time() * 1000) % 10 ** 9 + len(fila)), 'area': area, 'pergunta': pergunta, 'dificuldade': dificuldade,
          'prioridade': prioridade, 'de': de, 'assunto': assunto, 'estado': 'fila', 'tentativas': 0, 'onde_parou': None}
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
    a = _normal(assunto); L = aprende._le('licoes.jsonl'); fila = le(); sai, dono, voltam = [], [], []
    if not a: return {'aposentadas': sai, 'do_dono': dono, 'voltam': voltam}
    for l in L:
        if _normal(l.get('assunto')) != a or l.get('estado') not in ('aprovada', 'provada', 'pendente'): continue
        if l.get('de') == 'dono': dono.append(l); continue
        l['estado_antes'], l['estado'] = l['estado'], 'aposentada'
        l['aposentada_em'], l['mudou'] = time.strftime('%Y-%m-%dT%H:%M:%S'), (nota or '')[:200]; sai.append(l)
    for x in fila:
        if _normal(x.get('assunto')) != a: continue
        if nota: x['mudou'] = nota[:200]
        if x['estado'] in ('feito', 'dono'): x['estado'], x['tentativas'], x['onde_parou'] = 'fila', 0, None; voltam.append(x)
    if sai: aprende._grava('licoes.jsonl', L)
    if voltam or (nota and any(_normal(x.get('assunto')) == a for x in fila)): grava(fila)
    return {'aposentadas': sai, 'do_dono': dono, 'voltam': voltam}


# ---- o CLAUDE no estudo: a sobra do mês repartida pelos dias -------------------------------------------------------------------------
def orcamento_claude(agora=None, tudo=False):
    """US$ do Claude que o ESTUDO pode usar HOJE: a sobra dos créditos do mês (sem o que o dono ainda deve usar pelo ritmo, com folga,
    e sem o último pedaço dele), dividida pelos dias até renovar. tudo=True (o dono mandou "usa tudo"): a sobra inteira, sem dividir."""
    p = cotas.plano(agora); lim = p['credito_mes']
    if not lim or not cotas.pode('claude_mes_usd', 0, agora): return 0.0
    hoje = datetime.datetime.utcfromtimestamp(agora or time.time()).date()
    ini = datetime.date.fromisoformat(cotas._ciclo(agora, p['dia'])); fim = cotas._proximo_ciclo(agora, p['dia'])
    faltam, passaram = max((fim - hoje).days, 1), max((hoje - ini).days, 1)
    try: usado = cotas._cad().le(cotas.periodo('claude_mes_usd', agora)).get('claude_mes_usd', 0)
    except IOError: return 0.0
    livre = lim - usado - usado / passaram * faltam * cotas.FOLGA_RITMO
    if tudo: return max(livre, 0.0)
    return max(livre - lim * cotas.ULTIMO, 0.0) / faltam


def gasto_estudo_hoje(agora=None):
    try: return cotas._cad().le(cotas.periodo('estudo_claude_usd', agora)).get('estudo_claude_usd', 0)
    except IOError: return None


# ---- as faixas abertas AGORA (sempre de novo; nada fica decidido) ---------------------------------------------------------------------
def pc_vivo():
    """o PC responde? (o Ollama do PC do dono)"""
    import escada
    d = next((x for x in escada.cfg()['degraus'] if x['tipo'] == 'ollama'), None)
    if not d: return False
    try:
        import urllib.request; urllib.request.urlopen(d['url'] + '/api/tags', timeout=3); return True
    except Exception: return False


SEM_SIM = 'sem o sim do dono (os pagos só estudam com a sobra que ele liberou)'
def abertas(agora=None, tudo=False, pc=None, semana=None, pagos=None):
    """{faixa: motivo} das ABERTAS agora e {faixa: por que fechada} das fechadas — perguntado de novo a cada item.
    pagos = os US$ do Claude que o dono LIBEROU para o estudo (cotas.sobra_estudo 'pode'; 0 = sem o sim dele: o Claude e o plano
    fecham — os pagos NUNCA estudam sem o sim, dono 07–08/12); None = quem chama já decidiu (as provas da faixa).
    semana = a leitura da página de uso do plano: {'livre': fração da semana que sobra, 'dias': dias até virar, 'dono_ocupado': bool}
    (None = não lida — a faixa do plano fica fechada: sem ler, não usa)."""
    a, f = {}, {}; sem_sim = pagos is not None and pagos <= 0
    if sem_sim: f['plano'] = SEM_SIM
    elif not semana: f['plano'] = 'a semana do plano não foi lida (o Argus lê a página de uso no PC)'
    elif semana.get('dono_ocupado'): f['plano'] = 'o dono e as sessões estão usando o plano agora (eles primeiro)'
    elif semana.get('dias', 9) > 2: f['plano'] = 'a sobra da semana só perto da virada (faltam %d dias)' % semana['dias']
    elif (semana.get('livre') or 0) <= SEMANA_DONO: f['plano'] = 'não sobra da semana além da parte do dono'
    elif not (pc_vivo() if pc is None else pc): f['plano'] = 'o PC está desligado (o Claude Code roda nele)'
    else: a['plano'] = '%d%% da semana sobrando' % int((semana['livre'] - SEMANA_DONO) * 100)
    orc, gasto = orcamento_claude(agora, tudo), gasto_estudo_hoje(agora)
    if pagos: orc = min(orc, pagos)
    if sem_sim: f['claude'] = SEM_SIM
    elif gasto is None: f['claude'] = 'sem o caderno das cotas'
    elif orc <= gasto: f['claude'] = 'o Claude do estudo de hoje acabou (sobra do mês repartida pelos dias)' if orc else 'sem sobra dos créditos do mês'
    else: a['claude'] = 'US$ %.2f para hoje' % (orc - gasto)
    if cotas.pode('groq', 0, agora): a['groq'] = 'aberto'
    else: f['groq'] = 'a cota do Groq de hoje acabou (volta no dia novo)'
    if (pc_vivo() if pc is None else pc): a['pc'] = 'aberto'
    else: f['pc'] = 'o PC está desligado'
    return a, f


def escolhe(fila, faixa, abertas_, ocupados=()):
    """o próximo item para ESTA faixa: o de maior prioridade cuja PRIMEIRA faixa aberta (pela dificuldade dele) é esta; no empate, a área
    que estudou há mais tempo (o rodízio)."""
    ult = {}
    for x in fila:
        if x.get('quando'): ult[x['area']] = max(ult.get(x['area'], 0), x['quando'])
    cand = [x for x in fila if x['estado'] == 'fila' and x['id'] not in ocupados
            and next((fx for fx in PREFERE[x['dificuldade']] if fx in abertas_), None) == faixa]
    return min(cand, key=lambda x: (x['prioridade'], ult.get(x['area'], 0), x['id']), default=None)


def rodada(fila, fazer, agora=None, tudo=False, pc=None, dono_chamou=lambda: False, semana=None, pagos=None):
    """UMA rodada: cada faixa aberta pega o seu item e as três trabalham AO MESMO TEMPO (threads). fazer(item, faixa, degraus) →
    {'estado': 'feito' | 'caiu' | 'pulou', 'onde_parou': …, 'gasto_usd': …}. Volta {faixa: id} do que rodou e as fechadas."""
    if dono_chamou(): return {'rodou': {}, 'fechadas': {'todas': 'o dono chamou — o estudo para na hora'}}
    a, f = abertas(agora, tudo, pc, semana, pagos)
    pega, ocup = {}, set()
    for fx in FAIXAS:
        if fx in a:
            it = escolhe(fila, fx, a, ocup)
            if it: pega[fx] = it; ocup.add(it['id']); it['estado'] = 'estudando'
    res = {}
    def roda(fx, it):
        try: res[fx] = fazer(it, fx, DEGRAUS[fx]) or {'estado': 'pulou'}
        except Exception as e: res[fx] = {'estado': 'pulou', 'erro': str(e)[:120]}
    T = [threading.Thread(target=roda, args=(fx, it)) for fx, it in pega.items()]
    for t in T: t.start()
    for t in T: t.join()
    for fx, it in pega.items():
        r = res.get(fx, {'estado': 'pulou'}); it['onde_parou'] = r.get('onde_parou', it.get('onde_parou'))
        if fx == 'claude' and r.get('gasto_usd'): cotas.gastou('estudo_claude_usd', r['gasto_usd'], agora)
        if r['estado'] == 'feito': it['estado'] = 'feito'; it['quando'] = agora or time.time(); it['faixa'] = fx
        elif r['estado'] == 'dono': it['estado'] = 'dono'; it['quando'] = agora or time.time()   # bate com uma lição do dono: ele decide
        elif r['estado'] == 'caiu':   # a lição piorou a prova: volta com mais cabeça; 3 vezes = fica para o dono olhar
            it['tentativas'] += 1; it['dificuldade'] = SOBE[it['dificuldade']]; it['quando'] = agora or time.time()
            it['estado'] = 'dono' if it['tentativas'] >= TENTATIVAS else 'fila'
        else: it['estado'] = 'fila'   # a faixa fechou no meio (cota, PC caiu, o dono chamou): volta sem contar tentativa
    return {'rodou': {fx: it['id'] for fx, it in pega.items()}, 'fechadas': f}


def estuda(fazer, agora=None, tudo=False, pc=None, dono_chamou=lambda: False, rodadas=1000, espera=lambda s: None, semana=None, pagos=None):
    """estuda até acabar a fila ou até nenhuma faixa poder (aí diz quando tentar de novo) — guardando a fila a cada rodada."""
    fila = le()
    for _ in range(rodadas):
        if not any(x['estado'] == 'fila' for x in fila): grava(fila); return {'fim': 'a fila acabou', 'fila': fila}
        r = rodada(fila, fazer, agora, tudo, pc, dono_chamou, semana, pagos); grava(fila)
        if 'todas' in r['fechadas']: return {'fim': r['fechadas']['todas'], 'fila': fila}
        if not r['rodou']: return {'fim': 'nenhuma faixa pode agora: ' + '; '.join('%s — %s' % kv for kv in r['fechadas'].items()), 'fila': fila}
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
    C = casos if casos is not None else aprende._le('casos.jsonl')
    ja = {x.get('de') for x in fila}; novos = 0
    def entra(c, sinal, pergunta, dif, pri, busca=''):
        nonlocal novos
        de = 'caso:%s:%s' % (c.get('id'), sinal)
        if de in ja: return
        it = poe(fila, c.get('robo') or 'argus', pergunta, dif, pri, de)
        if it: it['busca'] = (busca or c.get('pedido') or '')[:300]; novos += 1; ja.add(de)   # o que procurar: a frase do caso
    for i, c in enumerate(C):
        pedido, resp = c.get('pedido', ''), c.get('resposta', '')
        if c.get('veredito') == 'ruim':
            entra(c, 'ruim', 'O dono pediu "%s" e eu respondi "%s"; ele disse: "%s". O que ele queria e como eu devia ter respondido?'
                  % (pedido[:160], resp[:160], c.get('porque', '')[:120]), 'dificil', 1)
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
        if any(n in resp.lower() for n in NAO_SEI):
            entra(c, 'nao_sei', 'Não soube responder "%s". Onde está a resposta (a casa, o cérebro, os dados da área) — ou era uma conversa e não uma pergunta de dados?'
                  % pedido[:200], 'medio', 2)
    return novos


# ---- P3 · COMO ESTUDAR UM ITEM (o esboço §3; o dono 07/12: o estudo VALE SOZINHO, segurado pelas TRAVAS) ----------------------------------
#   a) a pergunta do item · b) as FONTES de dentro (a casa: o índice da memória; o cérebro: as lições e os casos) · c) responde 3 VEZES
#   pela faixa (os degraus dela) — só vale se as 3 concordarem e o trecho que ela cita EXISTE nas fontes (sem fonte não vira lição)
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
        import aprende; t = aprende.para_o_cerebro(item['area'], item['pergunta'], conta=False)   # o estudo lendo as fontes não é uso
        if t: out.append(t[:1200])
    except Exception: pass
    return out


PERGUNTA_ESTUDO = ('Você é a Stella, o cérebro de seis robôs, estudando a área "%s". A pergunta do estudo: %s\n\nAS FONTES (só vale o que está '
                   'nelas; copie o TRECHO que prova, palavra por palavra):\n%s\n\nResponda SÓ com JSON: {"licao": "uma regra curta (no máximo 30 '
                   'palavras), concreta: o que fazer da próxima vez", "trecho": "o trecho das fontes que prova", "toca": [as OUTRAS áreas que '
                   'esta lição também muda, se mudar — senão vazio], "certeza": 0 a 1} — sem fonte que '
                   'prove, {"licao": "", "trecho": "", "certeza": 0}.')


def _normal(t): return ' '.join(re.findall(r'\w+', (t or '').lower()))


def faz(item, faixa, degraus, pensa=None, exame=None, fontes_=None):
    """estuda UM item na faixa (degraus = os dela). Volta {'estado': 'feito' | 'caiu' | 'pulou', 'licao', 'onde_parou', 'gasto_usd'}."""
    import escada, aprende
    F = (fontes_ or fontes)(item)
    if not F: return {'estado': 'caiu', 'onde_parou': 'nenhuma fonte de dentro responde'}
    pergunta = item['pergunta'] + (' (ATENÇÃO — isto MUDOU, o que valia antes não vale mais: %s)' % item['mudou'] if item.get('mudou') else '')
    texto = PERGUNTA_ESTUDO % (item['area'], pergunta, '\n---\n'.join(F))
    try: antes = cotas._cad().le(cotas.periodo('claude_mes_usd')).get('claude_mes_usd', 0)
    except IOError: antes = None
    pen = pensa or (lambda t: escada.pensa(t, (), ordem=degraus, aceita=lambda j: bool((j.get('licao') or '').strip()), prazo=90))
    R = []
    for _ in range(VEZES):
        r = pen(texto); j = r.get('resposta') if isinstance(r, dict) and 'resposta' in r else r
        if not j: return {'estado': 'pulou', 'onde_parou': 'a faixa não respondeu (%s)' % ' | '.join((r or {}).get('caminho', [])[-2:]) if isinstance(r, dict) else ''}
        R.append(j)
    gasto = 0.0
    if antes is not None:
        try: gasto = max(cotas._cad().le(cotas.periodo('claude_mes_usd')).get('claude_mes_usd', 0) - antes, 0.0)
        except IOError: pass
    licoes_ = {_normal(x.get('licao')) for x in R}
    juntas = ' '.join(_normal(f) for f in F)
    if len(licoes_) != 1 or not next(iter(licoes_)):   # as 3 não concordaram (ou não acharam fonte): não vira lição
        return {'estado': 'caiu', 'onde_parou': 'as 3 respostas não concordaram', 'gasto_usd': gasto}
    trecho = _normal(R[0].get('trecho'))
    if not trecho or trecho not in juntas:              # o trecho citado não existe nas fontes: inventou
        return {'estado': 'caiu', 'onde_parou': 'o trecho citado não está nas fontes', 'gasto_usd': gasto}
    licao = R[0]['licao'].strip()[:300]
    toca = [a for a in (R[0].get('toca') or []) if isinstance(a, str) and a in AREAS and a != item['area']][:3]   # outra área só se TOCA
    nova = {'robo': item['area'], 'toca': toca, 'texto': licao, 'de': 'stella', 'estado': 'pendente', 'fonte': R[0]['trecho'][:300],
            'item': item['id'], 'assunto': item.get('assunto', ''), 'em': time.strftime('%Y-%m-%dT%H:%M:%S')}
    # (c) A LIÇÃO NOVA APRIMORA A VELHA (dono 07/12: "é aprimorar o conhecimento, e remover informações incorretas"): a parecida da MESMA
    # área é juntada — fica o que a velha tinha de certo + o novo; sai só o que a fonte prova errado. A do DONO manda: nunca é trocada.
    L = aprende._le('licoes.jsonl')
    velha = parecida(L, item['area'], licao)
    if velha and velha.get('de') == 'dono':
        return {'estado': 'dono', 'onde_parou': 'parece com uma lição do dono ("%s") — ela manda; o dono decide' % velha['texto'][:80], 'gasto_usd': gasto}
    if velha:
        j = pen(JUNTA % (velha['texto'], velha.get('fonte', ''), licao, R[0]['trecho']))
        j = j.get('resposta') if isinstance(j, dict) and 'resposta' in j else j
        if not (j and (j.get('licao') or '').strip()): return {'estado': 'pulou', 'onde_parou': 'não consegui juntar com a lição parecida', 'gasto_usd': gasto}
        nova['texto'] = j['licao'].strip()[:300]; nova['aprimora'] = velha['texto']; nova['fonte'] = (velha.get('fonte', '') + ' | ' + nova['fonte'])[:500]
    ex = exame or exame_area
    areas = [item['area']] + toca
    antes_n = {a: ex(a) for a in areas}
    if all(v is None for v in antes_n.values()):        # nenhuma área tocada tem prova: fica pendente para o dono olhar de manhã
        aprende._grava('licoes.jsonl', L + [nova]); return {'estado': 'feito', 'licao': nova['texto'], 'onde_parou': 'pendente: a área sem prova', 'gasto_usd': gasto}
    nova['estado'] = 'provada'
    if velha: velha['estado_antes'], velha['estado'] = velha.get('estado'), 'aprimorada'   # a velha sai de uso, mas fica guardada (o bruto)
    aprende._grava('licoes.jsonl', L + [nova])
    depois_n = {a: ex(a) for a in areas if antes_n[a] is not None}
    piorou = [a for a, d in depois_n.items() if d is None or d < antes_n[a]]
    if piorou:                                           # piorou a prova de ALGUMA área que ela toca: a lição sai e a velha volta
        L2 = [l for l in aprende._le('licoes.jsonl') if l.get('item') != item['id'] or l.get('texto') != nova['texto']]
        for l in L2:
            if velha and l.get('texto') == velha['texto'] and l.get('estado') == 'aprimorada': l['estado'] = l.pop('estado_antes', 'provada')
        aprende._grava('licoes.jsonl', L2)
        return {'estado': 'caiu', 'onde_parou': 'a prova piorou em %s' % ', '.join('%s (%s → %s)' % (a, antes_n[a], depois_n[a]) for a in piorou), 'gasto_usd': gasto}
    return {'estado': 'feito', 'licao': nova['texto'], 'onde_parou': 'provada (%s)' % ', '.join('%s %s → %s' % (a, antes_n[a], depois_n[a]) for a in depois_n), 'gasto_usd': gasto}


AREAS = ('argus', 'titan', 'semp', 'elia', 'lulinet', 'laulinet', 'app', 'site', 'nuvem', 'pc', 'esboco', 'todos')   # os robôs, os olhos e o saber de todos (o ofício de cada lição)
JUNTA = ('Junte as duas lições numa só (no máximo 30 palavras): fique com TUDO o que a velha tinha de certo e com o novo; tire só o que a fonte '
         'nova prova errado.\nVELHA: %s (fonte: %s)\nNOVA: %s (fonte: %s)\nResponda SÓ com JSON: {"licao": "…"}')


def parecida(L, area, texto, minimo=0.5):
    """a lição VALENDO da mesma área que fala da mesma coisa (palavras em comum) — a candidata a ser aprimorada."""
    import aprende
    q = aprende.palavras(texto)
    if not q: return None
    cands = [(len(q & aprende.palavras(l.get('texto'))) / max(len(q), 1), l) for l in L
             if l.get('robo') == area and l.get('estado') in ('aprovada', 'provada', 'pendente')]
    cands = [c for c in cands if c[0] >= minimo]
    return max(cands, key=lambda c: c[0])[1] if cands else None


def exame_area(area):
    """a nota da prova da área (a prova de raciocínio — só existe a do Argus, e só roda com o cérebro de verdade: o PC ou a nuvem).
    None = a área não tem prova ou não deu para rodar aqui."""
    import subprocess
    if not os.path.exists(os.path.join(casa.cerebro('prova'), area + '.json')): return None
    try: s = subprocess.run([sys.executable, casa.provas('prova_raciocinio.py'), area], capture_output=True, text=True, timeout=900).stdout
    except Exception: return None
    m = re.search(r'NOTA: (\d+) de (\d+)', s)
    return int(m.group(1)) / int(m.group(2)) if m else None
