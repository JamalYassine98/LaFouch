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
import os, re, json, time, threading, datetime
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
    """a fila do estudo (mora na nuvem, como o resto do cérebro — guarda.py; a cópia desta máquina se a internet cair)."""
    import guarda; return [x for x in guarda.le('stellaAprendizado', 'estudo', _arq()) if isinstance(x, dict)]


def grava(fila):
    import guarda; guarda.grava('stellaAprendizado', 'estudo', _arq(), fila)


def poe(fila, area, pergunta, dificuldade='medio', prioridade=3, de=''):
    """um item novo na lista do que ela NÃO sabe (o mesmo pergunta+área não entra duas vezes)."""
    if dificuldade not in PREFERE: raise ValueError('dificuldade: %s' % ', '.join(PREFERE))
    if any(x['area'] == area and x['pergunta'] == pergunta and x['estado'] != 'feito' for x in fila): return None
    it = {'id': '%s-%d' % (area, int(time.time() * 1000) % 10 ** 9 + len(fila)), 'area': area, 'pergunta': pergunta, 'dificuldade': dificuldade,
          'prioridade': prioridade, 'de': de, 'estado': 'fila', 'tentativas': 0, 'onde_parou': None}
    fila.append(it); return it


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


def abertas(agora=None, tudo=False, pc=None, semana=None):
    """{faixa: motivo} das ABERTAS agora e {faixa: por que fechada} das fechadas — perguntado de novo a cada item.
    semana = a leitura da página de uso do plano: {'livre': fração da semana que sobra, 'dias': dias até virar, 'dono_ocupado': bool}
    (None = não lida — a faixa do plano fica fechada: sem ler, não usa)."""
    a, f = {}, {}
    if not semana: f['plano'] = 'a semana do plano não foi lida (o Argus lê a página de uso no PC)'
    elif semana.get('dono_ocupado'): f['plano'] = 'o dono e as sessões estão usando o plano agora (eles primeiro)'
    elif semana.get('dias', 9) > 2: f['plano'] = 'a sobra da semana só perto da virada (faltam %d dias)' % semana['dias']
    elif (semana.get('livre') or 0) <= SEMANA_DONO: f['plano'] = 'não sobra da semana além da parte do dono'
    elif not (pc_vivo() if pc is None else pc): f['plano'] = 'o PC está desligado (o Claude Code roda nele)'
    else: a['plano'] = '%d%% da semana sobrando' % int((semana['livre'] - SEMANA_DONO) * 100)
    orc, gasto = orcamento_claude(agora, tudo), gasto_estudo_hoje(agora)
    if gasto is None: f['claude'] = 'sem o caderno das cotas'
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


def rodada(fila, fazer, agora=None, tudo=False, pc=None, dono_chamou=lambda: False, semana=None):
    """UMA rodada: cada faixa aberta pega o seu item e as três trabalham AO MESMO TEMPO (threads). fazer(item, faixa, degraus) →
    {'estado': 'feito' | 'caiu' | 'pulou', 'onde_parou': …, 'gasto_usd': …}. Volta {faixa: id} do que rodou e as fechadas."""
    if dono_chamou(): return {'rodou': {}, 'fechadas': {'todas': 'o dono chamou — o estudo para na hora'}}
    a, f = abertas(agora, tudo, pc, semana)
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
        elif r['estado'] == 'caiu':   # a lição piorou a prova: volta com mais cabeça; 3 vezes = fica para o dono olhar
            it['tentativas'] += 1; it['dificuldade'] = SOBE[it['dificuldade']]; it['quando'] = agora or time.time()
            it['estado'] = 'dono' if it['tentativas'] >= TENTATIVAS else 'fila'
        else: it['estado'] = 'fila'   # a faixa fechou no meio (cota, PC caiu, o dono chamou): volta sem contar tentativa
    return {'rodou': {fx: it['id'] for fx, it in pega.items()}, 'fechadas': f}


def estuda(fazer, agora=None, tudo=False, pc=None, dono_chamou=lambda: False, rodadas=1000, espera=lambda s: None, semana=None):
    """estuda até acabar a fila ou até nenhuma faixa poder (aí diz quando tentar de novo) — guardando a fila a cada rodada."""
    fila = le()
    for _ in range(rodadas):
        if not any(x['estado'] == 'fila' for x in fila): grava(fila); return {'fim': 'a fila acabou', 'fila': fila}
        r = rodada(fila, fazer, agora, tudo, pc, dono_chamou, semana); grava(fila)
        if 'todas' in r['fechadas']: return {'fim': r['fechadas']['todas'], 'fila': fila}
        if not r['rodou']: return {'fim': 'nenhuma faixa pode agora: ' + '; '.join('%s — %s' % kv for kv in r['fechadas'].items()), 'fila': fila}
    return {'fim': 'o teto de rodadas', 'fila': fila}


# ---- P1 · A LISTA DO QUE ELA NÃO SABE nasce SOZINHA das conversas (dono 08/12: "para não ter essas interações burrinhas como no print do
# Argus" — "Não possuo dados sobre sua mãe… abra a tela correspondente", duas vezes). Três sinais, do diário de casos (aprende.py):
#   · o dono disse que foi RUIM ("você não entendeu", "errado"…) ............................... difícil · prioridade 1
#   · ela respondeu A MESMA COISA duas vezes seguidas (o dono repetiu porque não foi entendido) .. difícil · prioridade 1
#   · ela disse que NÃO SABE / não tem os dados ..................................................... médio · prioridade 2
# Cada caso entra uma vez só (o id do caso vai no 'de'); a área é o robô que respondeu.
NAO_SEI = ('não sei', 'nao sei', 'não possuo', 'nao possuo', 'não tenho dados', 'não consigo', 'não encontrei')


def _norma(t): return ' '.join(re.findall(r'\w+', (t or '').lower()))


def lista(fila, casos=None):
    """põe na fila o que os casos mostram que ela não sabe; volta quantos itens novos entraram."""
    import aprende
    C = casos if casos is not None else aprende._le('casos.jsonl')
    ja = {x.get('de') for x in fila}; novos = 0
    def entra(c, sinal, pergunta, dif, pri):
        nonlocal novos
        de = 'caso:%s:%s' % (c.get('id'), sinal)
        if de in ja: return
        if poe(fila, c.get('robo') or 'argus', pergunta, dif, pri, de): novos += 1; ja.add(de)
    for i, c in enumerate(C):
        pedido, resp = c.get('pedido', ''), c.get('resposta', '')
        if c.get('veredito') == 'ruim':
            entra(c, 'ruim', 'O dono pediu "%s" e eu respondi "%s"; ele disse: "%s". O que ele queria e como eu devia ter respondido?'
                  % (pedido[:160], resp[:160], c.get('porque', '')[:120]), 'dificil', 1)
        ant = next((x for x in reversed(C[:i]) if x.get('robo') == c.get('robo')), None)
        if ant and resp and _norma(ant.get('resposta')) == _norma(resp):
            entra(c, 'repetiu', 'Respondi a mesma coisa duas vezes ("%s") — primeiro a "%s", depois a "%s". Por que o dono repetiu e o que eu não entendi?'
                  % (resp[:140], ant.get('pedido', '')[:120], pedido[:120]), 'dificil', 1)
        if any(n in resp.lower() for n in NAO_SEI):
            entra(c, 'nao_sei', 'Não soube responder "%s". Onde está a resposta (a casa, o cérebro, os dados da área) — ou era uma conversa e não uma pergunta de dados?'
                  % pedido[:200], 'medio', 2)
    return novos
