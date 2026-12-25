# O CÉREBRO DA STELLA · a ESCADA DE IA (Fase A6 aprovada 02/12 00:59; mudou para a casa da Stella 05/12 14:33 — dono: "um cérebro
# só": a Stella é a IA e os seis robôs pedem a ela, cada um do seu jeito; uma escada, uma fila, um caderno, um gasto).
# Quem pede manda a pergunta (com a identidade e o ofício dele) e diz o que conta como resposta certa; a escada sobe só quando o
# degrau de baixo não resolve ("não sei", pouca certeza, sem chave, sem crédito, fora do ar):
#   Groq (grátis) → Haiku → Sonnet → Opus (pagos, conta da LOJA, crédito pré-pago).
# O MODELO DE PENSAR DO PC (Ollama, qwen3-vl:8b) SAIU DE VEZ (dono 11/12: "em vez de economizar o esforço, ele aumenta, e ainda por cima
# é 'burro', realmente não compensa manter, pode remover"; 11/12 20:18: "EU SOLICITEI A REMOÇÃO DO PC na escada, o ARGUS NÃO TEM MAIS O
# MOTOR DO PC"). Saíram o degrau, a conversa no formato dele, os tetos dele e a "vez da placa" (cerebro/placa.py → work/obsoletos/
# motor-do-pc-11-12/). O PC continua sendo o CORPO onde a Stella roda quando está ligado (um Argus só, no PC e na nuvem) — não um motor.
# Os degraus pagos só com o dono autorizando (regra 23): quem pede diz até onde pode subir (ate='Groq' = só os grátis).
# A HIERARQUIA DA STELLA (dono 13/12 12:56–13:01: "a stella pega a hierarquia e passa ao Argus"; aprovado 13:01): o Claude sai PRIMEIRO
# DO PLANO DA SEMANA (o Claude Code com o login do plano, `claude -p`, sem chave nenhuma — _pelo_plano); o plano no limite, sem o Claude
# Code ou sem o login nesta máquina → os CRÉDITOS DO MÊS (a chave); a RESERVA só com emergencia=True (cotas.py — 08/12). Uma regra só,
# no PC e na nuvem, para a conversa, o trabalho de dentro e o estudo — a mesma do Argus e dos olhos (central/trabalho.py pergunta aqui: plano_cheio, claude_bin, anota_plano).
# A IA NUNCA dá nem tira o selo de nada: ela explica; quem decide é a regra e o dono.
# As chaves moram SÓ no PC do dono (variáveis GROQ_API_KEY, ANTHROPIC_API_KEY e ANTHROPIC_RESERVA_API_KEY; regra 22) — nunca no projeto.
# DUAS CONTAS ANTHROPIC (dono 08/12): a do PLANO (a conta pessoal, os créditos do mês do Max/Ultra) = ANTHROPIC_API_KEY; a da RESERVA (a
# conta da loja, US$ 10 de emergência) = ANTHROPIC_RESERVA_API_KEY. A chave segue o BOLSO (chave_do_bolso): o dia a dia nunca alcança a reserva.
# Os nomes dos modelos e as datas em que as chaves vencem ficam em ~/.argus/escada.json (sem segredo nenhum), para trocar sem mexer no código.
# Prova: work/stella/provas/prova_cerebro.py
import os, re, sys, json, time, shutil, base64, datetime, urllib.request, urllib.error
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); import casa   # a casa traz a base comum (as cotas, a porta da nuvem)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import cotas
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'memoria'))   # a porta da memória (guarda) mora em memoria/ (12/12)   # o caderno único das cotas (06/12 00:12)
CFG_ARQ = os.path.join(os.path.expanduser('~'), '.argus', 'escada.json')
PADRAO = {
    'degraus': [
        {'nome': 'Groq', 'tipo': 'openai', 'modelo': 'qwen/qwen3.8-27b',   # o único do Groq que enxerga (lista do Groq no PC, 05/12 14:35; plano Free = sem cobrança)
         'modelo_texto': 'openai/gpt-oss-120b',   # pergunta sem imagem (a conversa): o de visão recusou no plano grátis (429 'request too large', 05/12 15:23)
         'url': 'https://api.groq.com/openai/v1', 'chave': 'GROQ_API_KEY'},
        {'nome': 'Haiku', 'tipo': 'anthropic', 'modelo': 'claude-haiku-5-5', 'url': 'https://api.anthropic.com', 'chave': 'ANTHROPIC_API_KEY', 'usd_mtok': [0.10, 0.50]},
        {'nome': 'Sonnet', 'tipo': 'anthropic', 'modelo': 'claude-sonnet-5-6', 'url': 'https://api.anthropic.com', 'chave': 'ANTHROPIC_API_KEY', 'usd_mtok': [2.0, 10.0]},
        {'nome': 'Opus', 'tipo': 'anthropic', 'modelo': 'claude-opus-5-6', 'url': 'https://api.anthropic.com', 'chave': 'ANTHROPIC_API_KEY', 'usd_mtok': [4.0, 20.0]},
    ],
    # preços por milhão de palavras-pedaço (entrada, saída), da tabela da Anthropic em 21/12/2026 (Opus e Sonnet 5.6: os mesmos preços do 5.5; Haiku 5.5 até 100 mil pedaços).
    # Pelo PLANO quem diz a versão é o Claude Code do PC: o apelido (opus · sonnet) vira o 5.6 a partir da 2.1.354
    'certeza_minima': 0.7,
    'vence': {'ANTHROPIC_API_KEY': '2027-12-15', 'ANTHROPIC_RESERVA_API_KEY': '2027-12-03'},   # a do Groq: o dono escreve a data que escolheu
}


def cfg():
    c = json.loads(json.dumps(PADRAO))
    try: c.update(json.load(open(CFG_ARQ)))
    except Exception: pass
    return c


# a MEMÓRIA RÁPIDA do Claude (o cache de prompt) tem preço próprio: escrever = 1,25 × a entrada; ler = 0,1 × a entrada (tabela da
# Anthropic). Hoje não usamos, mas entra na conta para nenhum gasto escapar (dono 08/12: "para não ter nenhuma surpresa").
CACHE_ESCREVE, CACHE_LE = 1.25, 0.10
def custo(d, uso):
    """US$ de uma resposta: uso = (entrada, saída, escrita na memória rápida, leitura da memória rápida), em palavras-pedaço."""
    e, s = d['usd_mtok']; u = tuple(uso) + (0, 0)
    return (u[0] * e + u[1] * s + u[2] * e * CACHE_ESCREVE + u[3] * e * CACHE_LE) / 1e6


def _anota_gasto(d, uso, b):   # o gasto vai ao CADERNO ÚNICO na nuvem (cotas.py, aprovado 06/12 00:12), no bolso de onde saiu
    if not d.get('usd_mtok') or not uso: return
    cotas.gastou_claude(custo(d, uso), b)


def avisos(hoje=None):
    """Os avisos da escada que não são cota (as cotas avisam sozinhas, como Pendência — cotas.py): chave perto de vencer (≤ 15 dias)."""
    c = cfg(); out = []; hoje = hoje or datetime.date.today()
    for k, d in c.get('vence', {}).items():
        dias = (datetime.date.fromisoformat(d) - hoje).days
        if dias < 0: out.append('a chave %s VENCEU em %s — crie outra (a Stella guia)' % (k, d))
        elif dias <= 15: out.append('a chave %s vence em %d dia(s) (%s) — renove antes (a Stella guia)' % (k, dias, d))
    return out


AGENTE = 'LaFouch-Stella/1.0'


def _post(url, corpo, cab, tempo=90, resp=None):
    # o nome de quem pede: o Cloudflare do Groq barra o nome padrão do Python (403 "error code: 1010" — caso real no PC, 05/12 15:10)
    req = urllib.request.Request(url, data=json.dumps(corpo).encode(), headers={'content-type': 'application/json', 'user-agent': AGENTE, **cab})
    with urllib.request.urlopen(req, timeout=tempo) as r:
        if resp is not None: resp.update({k.lower(): v for k, v in r.headers.items()})
        return json.loads(r.read())


def _bytes(img): return open(img, 'rb').read() if isinstance(img, str) else img
def _b64(img): return base64.b64encode(_bytes(img)).decode()
def _tipo(img): return 'image/jpeg' if _bytes(img)[:3] == b'\xff\xd8\xff' else 'image/png'   # a foto marcada do relatório é JPG


RESERVA_CHAVE = 'ANTHROPIC_RESERVA_API_KEY'
def chave_do_bolso(d, b):
    """o NOME da chave de um degrau: o pago que sai da reserva usa a chave da conta da reserva; o resto, a do degrau."""
    return RESERVA_CHAVE if b == 'reserva' and d.get('usd_mtok') else d.get('chave')


# DE ONDE O OLHO TRABALHA (dono 08/12 18:5x: "o certo é ele usar o plano de uso primeiro E DEPOIS os créditos" — as sessões SÃO os
# olhos do Argus): PRIMEIRO O LOGIN DO PLANO; quando o plano bate no limite (o Claude Code diz), o MESMO trabalho continua na mesma
# pasta pelos CRÉDITOS DE API (a chave), e os próximos vão direto aos créditos ATÉ A HORA QUE O CLAUDE CODE DISSE que o plano volta
# (o rate_limit_event do stream-json; sem a hora, PLANO_DESCANSA). Qualquer outra falha do plano também segue uma vez pelos créditos.
PLANO_CHEIO = os.path.join(os.path.expanduser('~'), '.stella', 'sessoes', 'plano.json')   # o que o Claude Code disse do plano na última vez (o uso e até quando está cheio)
PLANO_DESCANSA = 3600   # s: limite sem a hora da volta (só pela frase) → os novos trabalhos vão aos créditos por este tempo
_LIMITE = re.compile(r"usage limit|limit reached|hit your (usage )?limit|out of (extra )?usage|weekly limit|limite de uso", re.I)
SEM_CHAVES = ('ANTHROPIC_API_KEY', 'ANTHROPIC_RESERVA_API_KEY', 'ANTHROPIC_AUTH_TOKEN')   # saem do ambiente do Claude Code do plano (nunca gasta os créditos)


def _plano_aqui(): return bool(os.environ.get('CLAUDE_CODE_OAUTH_TOKEN')) or os.path.isfile(os.path.expanduser('~/.claude/.credentials.json'))   # há um login do plano nesta máquina


def claude_bin():
    """onde está o Claude Code nesta máquina (o instalador põe em ~/.local/bin, que o plantão — aberto pela Stella — pode não ter no
    caminho). None = não está instalado. Um lugar só: a escada (pensar pelo plano) e o Argus (trabalho.comeca) usam este."""
    return os.environ.get('STELLA_CLAUDE') or shutil.which('claude') or next(
        (c for c in (os.path.expanduser('~/.local/bin/claude'), os.path.expanduser('~/.claude/local/claude')) if os.access(c, os.X_OK)), None)


def plano_livre(agora=None):
    """o PLANO DA SEMANA pode pagar um pensamento agora? (há o Claude Code, o login do plano e ele não está no limite) — o 1º bolso
    da hierarquia da Stella (dono 13/12 13:01: plano → créditos do mês → reserva só em emergência)."""
    return bool(claude_bin()) and _plano_aqui() and not plano_cheio(agora)


def anota_plano(saida, j=None, conta_='plano'):
    """guarda o retrato do plano que o Claude Code mandou (o uso da semana e das 5 h, e até quando está cheio): é ele que decide o
    próximo pensamento e o próximo trabalho. Bateu no limite sem dizer a hora = cheio por PLANO_DESCANSA. Volta o retrato ({} = não veio)."""
    rl = le_plano(saida)
    cheio = conta_ == 'plano' and bateu_limite(j or {}, saida, rl)
    if rl and not rl['cheio_ate'] and cheio: rl['cheio_ate'] = time.time() + PLANO_DESCANSA
    if not rl and cheio: rl = {'em': time.time(), 'estado': 'rejected', 'cheio_ate': time.time() + PLANO_DESCANSA}
    if rl: os.makedirs(os.path.dirname(PLANO_CHEIO), exist_ok=True); json.dump(rl, open(PLANO_CHEIO, 'w'))
    return rl


def plano(arq=None):
    """o último retrato do plano que o próprio Claude Code mandou (rate_limit_event): o uso da semana e das 5 h, e até quando está cheio."""
    try: return json.load(open(arq or PLANO_CHEIO, encoding='utf-8'))
    except (OSError, ValueError): return {}


def plano_cheio(agora=None, arq=None):
    """o plano está no limite agora? (cheio até a hora que o Claude Code disse que volta)"""
    return (agora or time.time()) < float(plano(arq).get('cheio_ate') or 0)


def le_plano(saida):
    """o retrato do plano na saída do Claude Code (a linha rate_limit_event do stream-json; a última vale). {} = não veio."""
    rl = {}
    for l in (saida or '').splitlines():
        if '"rate_limit_event"' not in l: continue
        try: rl = json.loads(l).get('rate_limit_info') or rl
        except ValueError: pass
    if not rl: return {}
    jan = rl.get('unifiedWindows') or {}
    fora = [w for w in jan.values() if isinstance(w, dict) and w.get('status') == 'rejected'] or ([rl] if rl.get('status') == 'rejected' else [])
    return {'em': time.time(), 'semana': (jan.get('seven_day') or {}).get('utilization'), 'cinco_horas': (jan.get('five_hour') or {}).get('utilization'),
            'estado': rl.get('status'), 'cheio_ate': max([float(w.get('resetsAt') or 0) for w in fora] or [0])}


def bateu_limite(j, saida='', rl=None):
    """o Claude Code parou porque o PLANO bateu no limite? 1º pelo que ele mesmo manda (rate_limit_event "rejected"); 2º pela frase."""
    rl = le_plano(saida) if rl is None else rl
    if rl.get('cheio_ate'): return True
    return bool((j.get('is_error') or not j) and _LIMITE.search(str(j.get('result') or '') + ' ' + (saida or '')[-3000:]))


def bolso(emergencia=False):
    """de onde sai o próximo pensamento do Claude, NA ORDEM DA HIERARQUIA: 'plano' · 'mes' (os créditos) · 'reserva' (emergência) · None."""
    return 'plano' if plano_livre() else cotas.bolso(0, emergencia)


def claude_pode():   # há Claude para conferir/decidir agora sem a reserva? (o plano ou os créditos do mês)
    return bolso() in ('plano', 'mes')


PENSA_PASTA = os.path.join(os.path.expanduser('~'), '.stella', 'pensa')   # uma pasta neutra: o pensamento não lê o projeto (nem o CLAUDE.md)


_QUENTE = globals().get("_QUENTE") or {}   # (o recarregar da ponte não perde as sessões abertas) a SESSÃO QUENTE de cada modelo (dono 14/12 12:44, 0b): um Claude Code sempre aberto — sem a partida de ~6 s a cada pergunta


_ABRE = globals().get('_ABRE') or __import__('threading').Lock()


def _sessao(modelo):
    """o Claude Code do plano SEMPRE ABERTO para este modelo (--input-format stream-json: recebe uma pergunta atrás da outra). Abre na 1ª
    vez ou quando morreu; um intelecto ao lado põe cada linha da saída numa fila. Volta a sessão ({'p', 'trava', 'linhas'})."""
    import subprocess, threading, queue
    with _ABRE:   # duas conversas ao mesmo tempo (sem fila) nunca abrem duas sessões do mesmo modelo
        return _abre(modelo, subprocess, threading, queue)


def _abre(modelo, subprocess, threading, queue):
    s = _QUENTE.get(modelo)
    if s and s['p'].poll() is None: return s
    env = {k: v for k, v in os.environ.items() if k not in SEM_CHAVES}
    p = subprocess.Popen([claude_bin(), '-p', '--input-format', 'stream-json', '--output-format', 'stream-json', '--verbose', '--model', modelo,
                          '--max-turns', '6', '--allowedTools', 'Read', '--include-partial-messages'],   # os pedaços enquanto escreve (o "escrevendo" do chat)
                         cwd=PENSA_PASTA, env=env, text=True, bufsize=1,
                         stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
    linhas = queue.Queue()
    def le():
        for l in p.stdout: linhas.put(l)
        linhas.put(None)   # a sessão fechou
    threading.Thread(target=le, daemon=True).start()
    s = _QUENTE[modelo] = {'p': p, 'trava': (s or {}).get('trava') or threading.Lock(), 'linhas': linhas}
    return s


import threading as _th
_OUVE = globals().get('_OUVE') or _th.local()   # quem quer ver a resposta enquanto o motor escreve (a conversa do chat), por conversa


def escrevendo(ouve):
    """a conversa diz quem recebe a resposta ENQUANTO o motor escreve (dono 14/12 13:22: "ele escrevendo em vez de mandar a mensagem de
    uma vez"): ouve(degrau, texto_até_aqui); None = ninguém. Vale para a conversa desta linha de execução.
    O Intelecto maior conta por aqui também, enquanto LÊ (21/12): ouve('para', os nomes a quem a pessoa fala) — intelecto/maior._entende."""
    _OUVE.f = ouve


def ouvinte():
    """quem a conversa desta linha de execução pôs para ouvir (escrevendo, acima); None = ninguém"""
    return getattr(_OUVE, 'f', None)


def _parcial(t, campo='resposta'):
    """o valor de um campo ("resposta"; a "fala" do Intelecto: maior._monta) no JSON que o motor ainda está escrevendo (o pedaço até aqui, já sem as barras de escape). '' = ainda não chegou."""
    i = t.find('"%s"' % campo)
    if i < 0: return ''
    i = t.find('"', t.find(':', i) + 1)
    if i < 0: return ''
    o, k = [], i + 1
    while k < len(t):
        c = t[k]
        if c == '"': break
        if c == '\\':
            if k + 1 >= len(t): break
            n = t[k + 1]
            if n == 'u':
                if k + 6 > len(t): break
                try: o.append(chr(int(t[k + 2:k + 6], 16)))
                except ValueError: pass
                k += 6; continue
            o.append({'n': '\n', 't': ' ', 'r': ''}.get(n, n)); k += 2; continue
        o.append(c); k += 1
    return ''.join(o)


SEM_PRAZO = float('inf')   # quem espera a resposta inteira, sem prazo (dono 21/12 20:14 "Concordo": o professor — se demorar, a Central mostra desde
                           # quando e o dono tem Pausar e Cancelar). A conversa ao vivo continua com o prazo dela (passou, sobe)


def _seg(prazo): return None if prazo == SEM_PRAZO else (prazo or 90)   # o prazo de uma espera em segundos; None = espera até vir


def _manda(s, texto, prazo, degrau=None):
    """uma mensagem à sessão quente; volta a saída daquela vez (as linhas até o 'result'). Sem resposta no prazo ou a sessão fechou =
    a sessão morre (a próxima pergunta abre outra) e levanta Pula. degrau = conta a resposta enquanto ele escreve (escrevendo)."""
    import queue
    s['p'].stdin.write(json.dumps({'type': 'user', 'message': {'role': 'user', 'content': [{'type': 'text', 'text': texto}]}}) + '\n'); s['p'].stdin.flush()
    saida, fim, ouve, escrito, contou = [], (None if prazo == SEM_PRAZO else time.time() + prazo), ouvinte() if degrau else None, [], ''
    while True:
        try: l = s['linhas'].get(timeout=None if fim is None else max(0.1, fim - time.time()))   # sem prazo: espera a linha vir
        except queue.Empty: l = False
        if not l:
            try: s['p'].kill(); s['p'].wait(5)
            except Exception: pass
            raise Pula('o plano não respondeu em %d s' % prazo if l is False else 'a sessão quente do plano fechou')
        if '"stream_event"' in l:   # um pedaço do que ele está escrevendo (não entra na saída: só o resultado inteiro conta)
            if ouve:
                try:
                    ev = json.loads(l).get('event') or {}
                    if (ev.get('delta') or {}).get('type') == 'text_delta': escrito.append(ev['delta'].get('text') or '')
                    r = _parcial(''.join(escrito))
                    if r and r != contou: contou = r; ouve(degrau, r)
                except Exception: pass   # quem ouve nunca derruba o pensamento
            continue
        saida.append(l)
        if '"type":"result"' in l.replace(' ', ''): return ''.join(saida)


def _pelo_plano(d, texto, imagens, prazo=None):
    """o degrau do Claude pelo PLANO DA SEMANA: o Claude Code sem janela, no modelo do degrau, com o login do plano (as chaves saem do
    ambiente: nunca gasta os créditos). A foto vai como arquivo, que ele lê. QUENTE (0b, dono 14/12): a pergunta vai à sessão sempre aberta
    do modelo e, depois da resposta, um /clear apaga a conversa (uma pergunta nunca vê a outra); sessão ocupada com outra conversa, ou que
    não abre = o `claude -p` de uma vez, como antes. Volta o texto; o plano no limite ou qualquer falha levanta Pula — e o MESMO degrau
    segue pelos créditos (pensa)."""
    import subprocess
    os.makedirs(PENSA_PASTA, exist_ok=True)
    fotos = []
    for k, i in enumerate(imagens):
        f = os.path.join(PENSA_PASTA, 'foto-%d-%d.%s' % (os.getpid(), k, 'jpg' if _tipo(i) == 'image/jpeg' else 'png'))
        open(f, 'wb').write(_bytes(i)); fotos.append(f)
    pedido = texto + (('\n\n(As fotos estão nestes arquivos — abra cada uma com a ferramenta Read antes de responder: %s)' % ', '.join(fotos)) if fotos else '')
    modelo, erro = d['nome'].lower(), ''
    try:
        s = None
        try: s = _sessao(modelo)
        except OSError: pass
        if s and s['trava'].acquire(blocking=False):
            try:
                saida = _manda(s, pedido, prazo if prazo == SEM_PRAZO else (prazo or 90), d['nome'])
                try: _manda(s, '/clear', 15)
                except Pula: pass   # morreu no /clear: a próxima pergunta abre outra (nunca herda esta conversa)
            finally: s['trava'].release()
        else:
            env = {k: v for k, v in os.environ.items() if k not in SEM_CHAVES}
            try:
                r = subprocess.run([claude_bin(), '-p', pedido, '--model', modelo, '--output-format', 'stream-json', '--verbose',
                                    '--max-turns', str(2 + len(fotos))] + (['--allowedTools', 'Read'] if fotos else []),   # sem janela: o que não está liberado é recusado
                                   cwd=PENSA_PASTA, env=env, capture_output=True, text=True, timeout=_seg(prazo), stdin=subprocess.DEVNULL)
            except subprocess.TimeoutExpired: raise Pula('o plano não respondeu em %d s' % (prazo or 90))
            except OSError as e: raise Pula('o Claude Code não abriu (%s)' % e)
            saida, erro = r.stdout, (r.stderr or r.stdout[-200:]) if r.returncode else ''
    finally:
        for f in fotos:
            try: os.remove(f)
            except OSError: pass
    j = {}
    for l in saida.splitlines():
        try: x = json.loads(l)
        except ValueError: continue
        if isinstance(x, dict) and x.get('type') == 'result': j = x
    anota_plano(saida, j)   # o retrato do plano (o uso da semana): o próximo pensamento sabe se o plano está cheio
    if plano_cheio(): raise Pula('o plano da semana está no limite')
    if erro or j.get('is_error') or not j.get('result'): raise Pula('o plano falhou (%s)' % str(j.get('result') or erro or saida[-200:])[:120])
    return j['result']


def _pergunta_degrau(d, texto, imagens, prazo=None, _de_novo=False, b=None):
    """Uma pergunta a UM degrau (b = o bolso de onde sai, para o pago). Volta (resposta em JSON, (tokens de entrada, de saída)) ou levanta Pula(motivo).
    b = 'plano' → pelo plano da semana (sem gasto de crédito; uso None)."""
    if b == 'plano': return _pelo_plano(d, texto, imagens, prazo), None
    nome_chave = chave_do_bolso(d, b)
    # no Argus no PC (central/trabalho.py) a chave vem como STELLA_<nome>: o Claude Code do plano não a vê, o cérebro da Stella sim (OFICINA 08/12)
    chave = (os.environ.get(nome_chave) or os.environ.get('STELLA_' + nome_chave)) if nome_chave else None
    if nome_chave and not chave: raise Pula('sem a chave %s neste computador' % nome_chave)
    try:
        if d['tipo'] == 'openai':
            cont = [{'type': 'text', 'text': texto}] + [{'type': 'image_url', 'image_url': {'url': 'data:%s;base64,%s' % (_tipo(i), _b64(i))}} for i in imagens]
            h = {}
            r = _post(d['url'] + '/chat/completions', {'model': d['modelo'] if imagens else d.get('modelo_texto', d['modelo']), 'messages': [{'role': 'user', 'content': cont if imagens else texto}],
                      'response_format': {'type': 'json_object'}}, {'authorization': 'Bearer ' + chave}, tempo=_seg(prazo), resp=h)
            try: cotas.regua('groq', int(h['x-ratelimit-remaining-requests']), int(h['x-ratelimit-limit-requests']))   # a régua DELE
            except (KeyError, ValueError): pass
            return r['choices'][0]['message']['content'], None
        if d['tipo'] == 'anthropic':
            cont = [{'type': 'image', 'source': {'type': 'base64', 'media_type': _tipo(i), 'data': _b64(i)}} for i in imagens] + [{'type': 'text', 'text': texto}]
            r = _post(d['url'] + '/v1/messages', {'model': d['modelo'], 'max_tokens': MAX_SAIDA_CLAUDE, 'messages': [{'role': 'user', 'content': cont}]},
                      {'x-api-key': chave, 'anthropic-version': '2023-06-01'}, tempo=_seg(prazo))
            u = r['usage']
            return ''.join(b.get('text', '') for b in r['content']), (u['input_tokens'], u['output_tokens'], u.get('cache_creation_input_tokens') or 0, u.get('cache_read_input_tokens') or 0)
    except urllib.error.HTTPError as e:
        corpo = e.read().decode(errors='ignore')[:300]
        if 'credit balance' in corpo.lower(): cotas.sem_credito(b or 'mes'); raise Pula('sem crédito na conta d%s' % ('a reserva' if b == 'reserva' else 'o plano'))
        if e.code == 429 and d['tipo'] == 'openai':
            # O DIA × O MINUTO (OFICINA 06/12 23:10: uma recusa por excesso no MINUTO fechava o Groq o DIA inteiro — o Argus ficou só com o PC
            # com 3 pedidos gastos). Só o limite do DIA fecha o dia; o do minuto espera o tempo que o próprio Groq pede e tenta de novo.
            if por_dia(corpo): cotas.fecha('groq'); raise Pula('a cota do %s acabou hoje' % d['nome'])
            espera = espera_429(e.headers, corpo)
            if not _de_novo and espera <= ESPERA_MAX_429:
                time.sleep(espera); return _pergunta_degrau(d, texto, imagens, prazo, _de_novo=True, b=b)
            raise Pula('o %s pediu %d s de pausa (limite por minuto)' % (d['nome'], espera))
        raise Pula('o %s respondeu %d: %s' % (d['nome'], e.code, corpo[:120]))
    except (urllib.error.URLError, OSError, TimeoutError) as e: raise Pula('o %s não respondeu (%s)' % (d['nome'], getattr(e, 'reason', e)))
    raise Pula('tipo de degrau desconhecido: %s' % d['tipo'])


class Pula(Exception): pass


# a resposta do Claude em JSON (resposta + certeza + tipo + fatos com fonte) passava de 400 pedaços e chegava CORTADA — 'resposta que não
# deu para ler' e o Haiku doente (prova do PC 08/12). O limite é só o teto: paga-se o que ele escreve.
MAX_SAIDA_CLAUDE = 1500


ESPERA_MAX_429 = 20   # segundos que a conversa ao vivo aguenta esperar o minuto do Groq virar


def por_dia(corpo):
    """o 429 é do limite do DIA? (o Groq diz qual: '... per day (TPD)' / '(RPD)'; o do minuto é '(TPM)' / '(RPM)')"""
    c = corpo.lower(); return 'per day' in c or '(tpd)' in c or '(rpd)' in c


def espera_429(headers, corpo):
    """quantos segundos o Groq pede: o cabeçalho retry-after; sem ele, o 'try again in 7.5s' do corpo; sem nada, 10 s."""
    import re
    try: return max(1, int(float((headers or {}).get('retry-after'))))
    except (TypeError, ValueError): pass
    m = re.search(r'try again in (?:(\d+)m)?([\d.]+)s', corpo.lower())
    return max(1, int((int(m.group(1) or 0) * 60) + float(m.group(2)) + 0.999)) if m else 10


GRATIS = 'Groq'   # o degrau mais alto sem gasto: o padrão de quem pede (regra 23)


# A SAÚDE DOS DEGRAUS mora na ESCADA (o circuito 13/12: "3 escolhe o motor" — o bolso e a saúde de cada degrau; as cotas só contam o gasto).
# DEGRAU DOENTE (teste da v655, 06/12 18:41: o PC devolvia resposta ilegível em TODA mensagem do Argus e cada uma perdia ~20 s antes
# do Groq): o degrau que falha 3 vezes seguidas fica pulado por 10 minutos e volta sozinho; um acerto zera a conta. Na memória do
# processo (cada máquina sabe do seu); a causa continua sendo consertada no degrau — isto só não deixa o dono esperando por ela.
FALHAS_SEGUIDAS, PAUSA_DOENTE = 3, 600
SAUDE = {}   # nome do degrau -> {'falhas': n, 'ate': instante em que volta}
# (b) A SAÚDE DOS DEGRAUS NA NUVEM (07/12, aprovada): o degrau doente numa máquina fica doente para TODAS (o PC e o Argus da nuvem não
# perdem 20 s cada um descobrindo a mesma coisa) — SAUDE_NA_NUVEM, pela guarda (sem nuvem, vale a memória desta máquina).
SAUDE_NA_NUVEM = ('stellaAprendizado', 'saude')   # o endereço na nuvem (a regra da nuvem de teste: firestore.rules · stellaAprendizado)
_SAUDE_NUVEM = [0.0, {}]   # (quando li, {degrau: até quando está doente})
def saude_arq():
    p = casa.pc_central('aprendizado'); os.makedirs(p, exist_ok=True); return os.path.join(p, 'saude.jsonl')
def saude_le():
    if time.time() - _SAUDE_NUVEM[0] > 60:
        try:
            import guarda; L = guarda.le(*SAUDE_NA_NUVEM, saude_arq())
            _SAUDE_NUVEM[1] = {x['degrau']: x['ate'] for x in L if isinstance(x, dict) and x.get('degrau')}
        except Exception: pass
        _SAUDE_NUVEM[0] = time.time()
    return _SAUDE_NUVEM[1]
def saude_grava(nome, ate):
    try:
        import guarda; L = [x for x in guarda.le(*SAUDE_NA_NUVEM, saude_arq()) if isinstance(x, dict) and x.get('degrau') != nome]
        guarda.grava(*SAUDE_NA_NUVEM, saude_arq(), L + ([{'degrau': nome, 'ate': ate}] if ate else []))
        _SAUDE_NUVEM[1][nome] = ate; _SAUDE_NUVEM[1] = {k: v for k, v in _SAUDE_NUVEM[1].items() if v}
    except Exception: pass
def culpa(nome, e):   # a falha conta para a saúde do degrau? (sem a chave neste computador = não é doença)
    if 'sem a chave' not in str(e): falhou(nome)
def doente(nome):
    s = SAUDE.get(nome) or {}
    return s.get('ate', 0) > time.time() or saude_le().get(nome, 0) > time.time()
def falhou(nome):
    s = SAUDE.setdefault(nome, {'falhas': 0, 'ate': 0}); s['falhas'] += 1
    if s['falhas'] >= FALHAS_SEGUIDAS: s['ate'] = time.time() + PAUSA_DOENTE; s['falhas'] = 0; saude_grava(nome, s['ate'])
def acertou(nome):
    if SAUDE.pop(nome, None) is not None or saude_le().get(nome): saude_grava(nome, 0)
def volta(nome):   # quando o degrau doente volta (o maior dos dois: esta máquina e a nuvem)
    return max((SAUDE.get(nome) or {}).get('ate', 0), saude_le().get(nome, 0))


# QUEM PENSA O GRÁTIS: o Groq (o modelo grande, grátis). Os de cima são o Claude — Haiku → Sonnet → Opus, pelo PLANO DA SEMANA primeiro e
# depois pelos CRÉDITOS DO MÊS (bolso; sem os dois, são pulados sozinhos; a reserva nunca na conversa). A CONVERSA começa no Groq e SÓ SOBE
# quando ele não tem certeza ou está fora (soma(), mais abaixo). Quem fala com o dono continua sendo o robô; o degrau fica por baixo.
PENSAR = ('Groq',)
# A PORTA ÚNICA DOS MOTORES (dono 11/12 13:45: "POR isso eu solicitei a escada inteligente, para essa escada ser responsável do uso correto
# de cada motor"; 13:44: "as sessões de estudo, que não adianta usar groq, por que vai acabar a cota e assim o cliente não consegue falar
# com a IA sem ser pelo claude"). Quem precisa de um motor diz o USO — o que aquilo É —, nunca o nome do motor; quais motores servem a
# cada uso, e em que ordem, está escrito SÓ AQUI:
#   conversa        o robô falando com o dono ou com o cliente: o Groq (soma() decide quando o Claude entra por cima);
#   dentro          o trabalho de dentro da Stella (a ata, o resumo do dia, o rascunho de lição, a leitura de um caso de erro): o Claude
#                   barato; o Groq só se o Claude estiver FORA (sem créditos, caído) — é disponibilidade, não o caminho;
#   estudo          a SESSÃO DE ESTUDO: o Claude, nunca o Groq (a cota do Groq é a do cliente);
#   estudo difícil  o item que o estudo marcou difícil: começa um degrau acima.
# (O que o Groq e o Haiku respondem NA CONVERSA já é estudo — o caso fica guardado; isso não passa por aqui.)
USO = {'conversa': PENSAR, 'dentro': ('Haiku', 'Groq'), 'estudo': ('Haiku', 'Sonnet', 'Opus'), 'estudo difícil': ('Sonnet', 'Opus')}
SO_PLANO = ('estudo', 'estudo difícil')   # O ESTUDO SÓ PELO PLANO DA SEMANA (dono 18/12: "ela já não tem a hierarquia de plano do claude?" · "quanto mais a stella
# estudar, MENOS eu gasto do claude"): a sessão de estudo segue a hierarquia até o 1º bolso e para ali — nunca os créditos pagos nem a reserva.
# A trava antiga (a sobra dos créditos do mês com o "sim" do dono, 07–08/12, de antes da hierarquia) saiu: era uma segunda regra de gasto.


def quem_ensina(degrau, qual, pensou=1):
    """A RESPOSTA DESTE DEGRAU À DÚVIDA DO INTELECTO ENSINA? (dono 18/12: "o groq não tem como ensinar nada? Às vezes ele acerta" · "você
    esqueceu que existe a escada inteligente?" — quem decide isto é a escada, num lugar só; até 18/12 era uma lista fixa na conversa).
    qual = o número que o degrau respondeu (0 = nenhuma); pensou = o número em que o intelecto tinha pensado, sem certeza (a 1ª da dúvida).
    O Claude (os degraus do estudo): vale. O de baixo (o Groq): vale quando CONCORDA com o que o intelecto pensou — dois que não se
    combinaram dizendo o mesmo, sem gastar o Claude. Discordou: não ensina — a dúvida segue para o Estuda, onde o Claude decide (estudo.faz_escolha)."""
    return degrau in USO['estudo'] or qual == pensou


def pensa(texto, imagens=(), aceita=None, ate=GRATIS, de=None, prazo=None, ordem=None, emergencia=False, uso=None):
    """A Stella pensa UMA pergunta. Volta {'resposta': o JSON do degrau que resolveu (ou None), 'degrau', 'caminho', 'ultima'} — 'caminho' conta
    por onde a escada passou. aceita(resposta) = True quando a resposta serve (senão sobe); ate = o degrau mais alto permitido
    (None = até o Opus: só com o dono autorizando o gasto); de = o degrau onde começa (para testar um degrau só); prazo = segundos que
    cada degrau pode demorar (a conversa ao vivo não espera 3 min: passou do prazo, sobe). Os degraus pagos gastam os créditos do mês
    do plano; acabaram, só com emergencia=True (a reserva, com teto); sem nenhum dos dois, são pulados. uso = o que este pensamento É
    (USO, acima): é ele que diz os motores; `ordem` é só da própria escada (soma, sobe) e de quem testa um degrau pelo nome."""
    if uso: ordem = USO[uso]
    so_plano = uso in SO_PLANO
    c = cfg(); caminho = []; ultima = None; g = {'usd': 0.0, 'pedacos': 0}   # g = a CONTA desta pergunta (escada inteligente, peça 4)
    nomes = [d['nome'] for d in c['degraus']]
    fila_ = [d for n in ordem for d in c['degraus'] if d['nome'] == n] if ordem else c['degraus'][nomes.index(de) if de in nomes else 0:]
    if not ordem and not de: fila_ = [d for d in fila_ if d['tipo'] in ('openai', 'anthropic')]   # um degrau antigo que ficou no escada.json do PC (o modelo do PC, tirado em 11/12) não entra na escada
    for d in fila_:   # ordem = os degraus nesta ordem e só eles (os do USO); sem ordem, a escada de sempre
        b = (('plano' if plano_livre() else None) if so_plano else bolso(emergencia)) if d.get('usd_mtok') else None   # o Claude: o plano primeiro, depois os créditos (a hierarquia da Stella); o estudo, só o plano
        if d.get('usd_mtok') and not b:
            caminho.append('%s: pulado (%s)' % (d['nome'], 'o estudo só usa o plano da semana, e ele não está livre' if so_plano else 'sem o plano, sem os créditos do mês%s, ou sem o caderno das cotas' % (' e sem reserva' if emergencia else '')))
        elif d['tipo'] == 'openai' and not cotas.pode('groq'):
            caminho.append('%s: pulado (a cota de hoje acabou)' % d['nome'])
        elif doente(d['nome']):
            caminho.append('%s: pulado (falhou %d vezes seguidas; volta às %s)' % (d['nome'], FALHAS_SEGUIDAS, time.strftime('%H:%M', time.localtime(volta(d['nome'])))))
        else:
            try:
                try: txt, uso = _pergunta_degrau(d, texto, list(imagens), prazo, b=b)
                except Pula as e:
                    if b != 'plano' or so_plano: raise
                    b2 = cotas.bolso(0, emergencia)   # o plano não deu (limite ou falha): o MESMO degrau segue pelos créditos
                    if not b2: raise Pula('%s; e sem os créditos do mês' % e)
                    caminho.append('%s: o plano não deu (%s) — segue pelos créditos' % (d['nome'], e)); b = b2
                    txt, uso = _pergunta_degrau(d, texto, list(imagens), prazo, b=b)
                if b == 'plano': caminho.append('%s: pelo plano da semana' % d['nome'])
                _anota_gasto(d, uso, b)
                if uso and d.get('usd_mtok'): g['usd'] += custo(d, uso); g['pedacos'] += sum(uso[:2])
                r = json.loads(txt[txt.find('{'):txt.rfind('}') + 1]); ultima = (r, d['nome']); acertou(d['nome'])
                if aceita is None or aceita(r):
                    return {'resposta': r, 'degrau': d['nome'], 'caminho': caminho + [d['nome'] + ': resolveu'], 'gasto': g}
                caminho.append('%s: não resolveu (%s) — sobe' % (d['nome'], str(r)[:80]))
            except Pula as e: caminho.append('%s: pulado (%s)' % (d['nome'], e)); culpa(d['nome'], e)
            except (ValueError, KeyError): caminho.append('%s: resposta que não deu para ler (%r) — sobe' % (d['nome'], (locals().get('txt') or '')[:160])); falhou(d['nome'])   # o que veio, para achar a causa (14/12 13:34)
        if ate and d['nome'] == ate and not ordem: break
    return {'resposta': None, 'degrau': None, 'caminho': caminho, 'ultima': ultima, 'gasto': g}   # ultima = (a última resposta que deu para ler, o degrau): sem certeza


# O QUE SOBE COM A PERGUNTA (da "escada que soma", dono 07/12 noite; work/esbocos/stella-raciocinio): o Claude recebe os FATOS (a pergunta
# inteira) + o rascunho do Groq MARCADO como rascunho (pode estar errado: conferir com os fatos, nunca copiar) e DECIDE; sem o Claude,
# fala a resposta do Groq — o robô nunca fica mudo.
RASCUNHOS = ('\n\nRASCUNHOS DOS COLEGAS (podem estar ERRADOS — confira cada coisa com os fatos acima; não copie a opinião deles):\n%s\n'
             'Decida a resposta certa e responda no MESMO formato JSON pedido acima.')


# (d) O ROTEADOR QUE APRENDE + A AUDITORIA POR AMOSTRA (dono 08/12: "e se … concordam mas estão errados?"): cada resposta diz o seu TIPO
# (pessoas, conta, tela, toque, regra, andamento, outro). Uma AMOSTRA das que o Groq resolveu vai ao Claude conferir (em segundo plano,
# só com os créditos do mês); o placar por tipo mora no PLACAR DA ESCOLA (escola/placar.py, as linhas de 'escada'; até 13/12 roteador). O tipo em que o Groq erra com certeza
# (< 80% em 10+ conferências) passa a subir SEMPRE para o Claude conferir — quando há créditos; sem eles, vale o Groq.
# (O placar guardado até 11/12 foi anotado quando o Groq e o PC respondiam juntos.)
AUDITA, MINIMO_AUDITADAS, ACERTO_MINIMO = 0.10, 10, 0.80
SORTE = __import__('random').random


def _placar():   # o placar ÚNICO da escola (13/12, parte 5): o que a escada aprende são as linhas de 'escada'
    sys.path.insert(0, casa.escola()); import placar as P; return P
def _linhas(): return _placar().linhas('escada')
def _anota(linha): _placar().anota('escada', 'stella', linha)


def placar(tipo=None):
    """{tipo: (conferidas, acerto do Groq)} — da auditoria guardada no placar da escola."""
    P = {}
    for x in _linhas():
        if x.get('tipo') and 'subiu' not in x: n, ok = P.get(x['tipo'], (0, 0)); P[x['tipo']] = (n + 1, ok + bool(x.get('ok')))
    P = {k: (n, ok / n) for k, (n, ok) in P.items()}
    return P.get(tipo) if tipo else P


def arriscado(tipo):
    p = placar(tipo) if tipo else None
    return bool(p and p[0] >= MINIMO_AUDITADAS and p[1] < ACERTO_MINIMO)


def _audita(texto, j, rasc, aceita, prazo, compara, cima):
    """o Claude confere uma resposta que o Groq resolveu; anota no placar do tipo se o Groq estava certo."""
    r = pensa(texto + RASCUNHOS % '\n'.join(rasc), (), aceita=aceita, prazo=prazo, ordem=cima)
    if not r['resposta']: return
    ok = compara(j, r['resposta']) if compara else True
    _anota({'tipo': j.get('tipo') or 'outro', 'ok': bool(ok)})


from intelecto import peso, ficha   # A FICHA DA FRASE vem do intelecto (cerebro/intelecto/regua.py, 13/12): a escada só lê a ficha, nunca as listas por dentro


# A ESCADA INTELIGENTE (dono 08/12: "ele decide exatamente o que precisa"; "quanto mais sobe, aproveita os níveis anteriores como suporte,
# economizando tokens"; "o Claude alterna Haiku, Sonnet e Opus de forma inteligente, usando o Groq e o PC como suporte" (o PC saiu em 11/12); "os tokens já são
# calculados antes: rotas de maior eficiência — o menor gasto para os mesmos resultados"; work/esbocos/escada-inteligente). Quatro peças:
# (1) a ROTA: antes de pagar, conta os pedaços da pergunta e escolhe o degrau do Claude onde COMEÇAR pelo menor gasto esperado
#     (o preço de cada degrau × a chance de ele resolver, que vem do peso da pergunta e é corrigida pelo que já aconteceu neste tipo);
# (2) o de baixo como SUPORTE: a consulta que o Groq pede é feita sem o Claude, e o que sobe é o rascunho RESUMIDO;
# (3) SUBIR SEM RECOMEÇAR: quem sobe recebe o que o degrau pago de baixo disse e confere;
# (4) a CONTA de cada pergunta (US$ e pedaços) volta na resposta.


# a chance de cada degrau RESOLVER (sem precisar subir), por peso, antes de haver experiência; a experiência do tipo corrige (CONFIA = quantas
# vezes valem o mesmo que o palpite). PISO: abaixo disso o degrau nem é tentado como começo (os mesmos resultados vêm antes do menor gasto).
CHANCE = {'simples': {'Groq': 0.9, 'Haiku': 0.95, 'Sonnet': 0.98, 'Opus': 1.0}, 'normal': {'Groq': 0.75, 'Haiku': 0.85, 'Sonnet': 0.95, 'Opus': 1.0},
          'pesado': {'Groq': 0.3, 'Haiku': 0.55, 'Sonnet': 0.9, 'Opus': 1.0}, 'muito': {'Groq': 0.1, 'Haiku': 0.2, 'Sonnet': 0.45, 'Opus': 1.0}}
CONFIA, PISO, SAIDA_PREVISTA = 5, 0.5, 300
# A ESCADA APRENDE PARA BAIXO TAMBÉM (a parte D, dono 13/12 23:4x: "proponho que justamente ela experimente descer o nível, então em caso de que
# não funcione, a stella aprende, ou seja não apenas ir direto ao ponto, e sim testar o nível anterior, e ver se dá conta, isso também é
# informação valiosa"). Uma frase em cada DESCE_CADA experimenta o nível ANTERIOR ao que a escada escolheu — pela conta da frase, não por
# sorte (a mesma frase decide sempre igual; as provas controlam a sorte da auditoria, não esta). O resultado vai ao mesmo caderno (o
# placar 'escada'): deu conta = a chance do de baixo sobe e, com experiência firme (CONFIA_DESCE em MINIMO_AUDITADAS vezes), ele passa a
# ser o começo; não deu = ele sobe na hora, como sempre. As travas duras (a loja oficial, publicar, o toque sem ordem) não são motor: não descem.
DESCE_CADA, CONFIA_DESCE = 10, 0.9
CERTO_PALPITE = 1.0   # antes da primeira conferência, o que o degrau aceita conta como certo (a amostra corrige)


def desce_agora(texto):
    """esta frase é a vez de experimentar o nível anterior? (uma em cada DESCE_CADA, pela conta da frase)"""
    import zlib
    return zlib.crc32(str(texto or '').encode()) % DESCE_CADA == 0


def pedacos(texto):
    """os pedaços (tokens) de uma pergunta, contados ANTES de mandar (~3,5 letras por pedaço no português; a conta real volta no uso)."""
    return int(len(texto or '') / 3.5) + 1


def chance(nome, peso_, tipo=None):
    """a chance de o degrau resolver: o palpite do peso, corrigido pelas subidas já vividas neste tipo (o placar da escola, 'escada')."""
    # = a chance de ACEITAR (não precisou subir) × a chance de estar CERTO quando aceitou (a amostra conferida pelo de cima):
    # responder com certeza e errado derruba a segunda parte — é o "o Haiku também erra" do dono.
    p0 = CHANCE.get(peso_, CHANCE['normal']).get(nome, 1.0)
    n, ok, na, certo = 0, 0, 0, 0
    if tipo:
        for x in _linhas():
            if 'subiu' in x and x.get('tipo') == tipo and x.get('degrau') == nome:
                if x.get('auditado'): na += 1; certo += not x['subiu']
                else: n += 1; ok += not x['subiu']
    return (p0 * CONFIA + ok) / (CONFIA + n) * (CERTO_PALPITE * CONFIA + certo) / (CONFIA + na)


def rota(texto, cima=('Haiku', 'Sonnet', 'Opus'), peso_='normal', tipo=None):
    """o degrau onde começar e o gasto esperado de cada começo: C(i) = custo(i) + (1 − chance(i)) × C(i+1). O menor gasto vence, entre os
    degraus com chance ≥ PISO (o Opus sempre pode). Volta (o começo, {degrau: US$ esperado})."""
    D = {d['nome']: d for d in cfg()['degraus']}; cima = [n for n in cima if n in D]
    if not cima: return None, {}
    e = pedacos(texto); C = {}; seguinte = 0.0
    for n in reversed(cima):
        C[n] = custo(D[n], (e, SAIDA_PREVISTA)) + (1 - chance(n, peso_, tipo)) * seguinte; seguinte = C[n]
    pode = [n for n in cima if chance(n, peso_, tipo) >= PISO or n == cima[-1]]
    comeca = min(pode, key=lambda n: C[n]); i = cima.index(comeca)
    if i and desce_agora(texto): comeca = cima[i - 1]   # a vez de descer: o nível anterior experimenta (o sobe anota se deu conta)
    return comeca, C


def _resumo(j):   # o rascunho que sobe: só o que decide (o JSON inteiro dobrava a pergunta)
    return json.dumps({k: j[k] for k in ('resposta', 'certeza', 'tipo', 'acao', 'consulta') if k in j}, ensure_ascii=False)[:400]


def _anota_subida(tipo, nome, subiu):
    _anota({'tipo': tipo or 'outro', 'degrau': nome, 'subiu': bool(subiu)})


# O HAIKU TAMBÉM ERRA (dono 08/12: "se até o Haiku errar fica difícil"): não basta contar quando ele sobe — o perigo é ele responder com
# certeza e ERRADO. Então uma AMOSTRA do que um degrau pago resolveu vai ao degrau de cima conferir, em segundo plano (o dono não espera):
# 30% enquanto o tipo tem menos de MINIMO_AUDITADAS conferências daquele degrau, depois 10%. Errou = conta como falha na chance dele
# (o mesmo placar das subidas) — o tipo em que o Haiku erra com certeza cai abaixo do PISO e passa a começar no Sonnet sozinho.
AUDITA_NOVO = 0.30


def _vividas(tipo, nome, auditado=False):
    """a EXPERIÊNCIA do degrau neste tipo, no caderno: (quantas vezes viveu, quantas deu conta) — só as conferidas pelo de cima, com
    auditado=True. É a experiência pura (sem o palpite da tabela): é com ela que a escada decide descer."""
    V = [x for x in _linhas() if 'subiu' in x and x.get('tipo') == tipo and x.get('degrau') == nome and (x.get('auditado') or not auditado)]
    return len(V), sum(1 for x in V if not x['subiu'])


def _confere_degrau(texto, rasc, j, nome, de_cima, aceita, prazo, compara, tipo):
    r = pensa(texto + RASCUNHOS % '\n'.join(list(rasc) + ['- %s (resolveu com certeza — confira): %s' % (nome, _resumo(j))]), (), aceita=aceita, prazo=prazo, ordem=(de_cima,))
    if not r['resposta']: return
    certo = compara(j, r['resposta']) if compara else True
    _anota({'tipo': tipo or 'outro', 'degrau': nome, 'subiu': not certo, 'auditado': True, 'por': de_cima})


def sobe(texto, rasc, aceita=None, prazo=None, cima=('Haiku', 'Sonnet', 'Opus'), comeca=None, tipo=None, compara=None, imagens=()):
    """o Claude decide, do degrau `comeca` para cima; cada um recebe os rascunhos + o que o degrau pago de baixo disse (confere, não recomeça)."""
    cima = list(cima); i = cima.index(comeca) if comeca in cima else 0
    caminho, g, ultima, primeiro = [], {'usd': 0.0, 'pedacos': 0}, None, None
    for nome in cima[i:]:
        r = pensa(texto + (RASCUNHOS % '\n'.join(rasc) if rasc else ''), imagens, aceita=aceita, prazo=prazo, ordem=(nome,))
        caminho += r['caminho']; g['usd'] += r['gasto']['usd']; g['pedacos'] += r['gasto']['pedacos']
        u = r['resposta'] or (r.get('ultima') or (None,))[0]
        if isinstance(u, dict) and primeiro is None: primeiro = nome
        if r['resposta']:
            if primeiro: _anota_subida(tipo, primeiro, primeiro != nome)
            k = cima.index(nome)
            if k + 1 < len(cima) and SORTE() < (AUDITA_NOVO if _vividas(tipo, nome, auditado=True)[0] < MINIMO_AUDITADAS else AUDITA):   # a amostra do degrau pago
                import threading; threading.Thread(target=_confere_degrau, args=(texto, rasc, r['resposta'], nome, cima[k + 1], aceita, prazo, compara, tipo), daemon=True).start()
                caminho.append('o %s confere esta resposta do %s em segundo plano (amostra)' % (cima[k + 1], nome))
            return dict(r, caminho=caminho, gasto=g)
        if isinstance(u, dict): ultima = (u, nome); rasc = list(rasc) + ['- %s (sem certeza — o de cima confere): %s' % (nome, _resumo(u))]
    if primeiro: _anota_subida(tipo, primeiro, True)
    return {'resposta': None, 'degrau': None, 'caminho': caminho, 'ultima': ultima, 'gasto': g}


# AS SESSÕES TAMBÉM ESCOLHEM O MODELO (dono 08/12: "o Claude mesmo precisa alternar entre Haiku, Sonnet e Opus de forma inteligente";
# work/esbocos/sessoes-potenciadas: o Argus no PC roda `claude -p`). A sessão gasta o LIMITE DA SEMANA do plano, que pesa como o preço do
# modelo: o trabalho do olho vem com o modelo do peso — o Opus para programar e para a lógica pesada, o Sonnet para investigar e
# comparar, o Haiku para o simples (ler, contar, resumir, conferir uma lista). Na dúvida, sobe (os mesmos resultados vêm antes do gasto).
MODELO_SESSAO = {'simples': 'haiku', 'normal': 'sonnet', 'pesado': 'sonnet', 'muito': 'opus'}



def tipo_olho(olho, peso_):
    """o TIPO do trabalho de um olho no caderno da escada (o placar da escola, 'escada'): o olho + o peso — é por ele que a escada aprende."""
    return 'olho:%s:%s' % ((olho or 'argus').lower(), peso_)


def modelo_sessao(pedido, olho=None):
    """O MOTOR de um olho (ou do Argus) para este trabalho → (haiku|sonnet|opus, o peso). UMA ESCADA SÓ (dono 12/12 13:40: "a escada existe
    para isso"): a MESMA rota da conversa — o palpite pelo peso (a lista de palavras: mexer em código = programar; ler/contar = simples)
    corrigido pelo que as CONFERÊNCIAS já mostraram neste tipo (chance: o caderno da escada). O olho que errou num tipo de trabalho e foi
    pego pela conferência faz a escada começar mais alto da próxima vez, sozinha (anota_olho). Antes: só a lista de palavras, que não aprendia."""
    f = ficha(pedido); p = 'muito' if f['mexe_no_codigo'] and str(olho).lower() not in casa.SO_DO_DONO else f['peso']   # (à Elia só se conversa: "para todo mundo que crê" lia-se como código, e ia ao Opus)
    if p == 'normal' and f['leve']: p = 'simples'
    # o palpite é o da dificuldade (a tabela); a CHANCE (a mesma conta da conversa, pelo caderno) só o faz SUBIR — num olho, errar custa
    # um trabalho inteiro, não uma frase: a conta de preço da rota da conversa (começar barato e subir) não vale aqui
    D = ['Haiku', 'Sonnet', 'Opus']; i = j = D.index(MODELO_SESSAO[p].capitalize()); t = tipo_olho(olho, p)
    try:
        while i < len(D) - 1 and chance(D[i], p, t) < PISO: i += 1
        # A DESCIDA (parte D): o de baixo começa se já mostrou que dá conta (experiência firme) — ou experimenta, na vez de descer
        n, ok = _vividas(t, D[i - 1]) if i == j and i else (0, 0)
        if i == j and i and ((n >= MINIMO_AUDITADAS and ok / n >= CONFIA_DESCE) or desce_agora(pedido)): i -= 1
    except Exception: pass   # o caderno fora do ar: fica o palpite (nunca para o trabalho)
    return D[i].lower(), p


def anota_pc(peso_, modelo, mudou):
    """O TRABALHO NO PC MUDOU ALGO? (D, o MAPA item 5: "terminou sem mudar nada (só leu) = este tipo não precisava") — no mesmo caderno
    da escada ('pc:<peso>'), para a escolha da ferramenta aprender quando o PC sobrava (quem lê: a escolha do trabalho, quando houver)."""
    _anota({'tipo': 'pc:%s' % (peso_ or 'normal'), 'degrau': str(modelo or '').capitalize(), 'mudou': int(mudou or 0)})


def anota_dono(degrau, tipo, bom):
    """G3 · O VEREDITO DO DONO ENSINA A ESCADA (dono 14/12: "uma lição da ESCOLA ensina toda a stella"): o dono é o conferente de cima.
    O Groq: a linha da auditoria (placar → arriscado); o Claude: a linha conferida da subida (chance). O mesmo caderno, a mesma conta."""
    t = tipo or 'outro'
    if degrau == GRATIS: _anota({'tipo': t, 'ok': bool(bom), 'por': 'dono'})
    elif degrau in ('Haiku', 'Sonnet', 'Opus'): _anota({'tipo': t, 'degrau': degrau, 'subiu': not bom, 'auditado': True, 'por': 'dono'})


def anota_olho(olho, peso_, modelo, passou):
    """a CONFERÊNCIA do trabalho de um olho volta à escada: passou = o degrau resolveu; não passou = precisou subir. O mesmo caderno e a
    mesma conta da conversa (_anota_subida → chance)."""
    _anota_subida(tipo_olho(olho, peso_), str(modelo or '').capitalize(), not passou)


# A ESCADA DECIDE ANTES DE GASTAR (parte 2, aprovada 11/12; o fluxograma confirmado pelo dono 13/12 14:16 —
# work/esbocos/escada-inteligente/fluxo-2-proposta.png): lê o peso e dá UM caminho de PENSAR, antes de qualquer motor:
#   'claude'   a PERGUNTA DIFÍCIL (pesada, ou de programação): o Claude que pensa, direto (o Groq não gasta a cota dele à toa);
#   'conversa' a conversa simples: o Groq (soma).
# A ESCADA SÓ ESCOLHE O MOTOR (dono 14/12, a parte A do conserto: "a porta ser pelo verbo nada mais é do que remendo puro"): o caminho
# 'argus' (a frase com verbo de ordem ia direto ao trabalho no PC, sem memória e sem ferramentas — "confere a tela" abria um trabalho
# pago) saiu. O que FAZER é do cérebro: ele escolhe a ferramenta, e o trabalho no PC é a última (robos/argus/motor/pede_stella.py).
# A régua é o peso (a lista de palavras): é o primeiro aluno da ESCOLA DA ESCADA (parte 4). Para o CLIENTE, o Claude fica no Haiku.
CLIENTE_ATE = ('Haiku',)
def tipo_peso(peso_): return 'peso:%s' % peso_   # o tipo, no caderno da escada, do "o Groq dá conta desta pergunta pesada?"


def decide(mensagem):
    """→ (o caminho, o peso): 'claude' · 'conversa'. Só a escada escolhe o motor (dono 11/12 13:45). A pergunta pesada vai direto ao
    Claude só enquanto o Groq não mostrou que dá conta dela (a chance dele no tipo do peso, que o soma anota); na vez de descer, ele tenta."""
    p = ficha(mensagem)['peso']
    if p in ('pesado', 'muito') and chance(GRATIS, p, tipo_peso(p)) < PISO and not desce_agora(mensagem): return 'claude', p
    return 'conversa', p


def soma(texto, aceita=None, prazo=None, compara=None, cima=('Haiku', 'Sonnet', 'Opus'), peso=None, imagens=(), direto=False):
    """A conversa: o Groq responde; com certeza = vale (uma amostra vai ao Claude conferir em segundo plano); sem certeza, fora, ou num
    tipo em que ele costuma errar com certeza = o Claude decide, começando no degrau que a rota escolhe (o peso + o tipo que o Groq disse)."""
    nome = PENSAR[0]; zero = {'usd': 0.0, 'pedacos': 0}
    if direto:   # a escada DECIDIU antes (decide → 'claude'): a pergunta difícil vai direto ao Claude, sem gastar o Groq
        comeca, C = rota(texto, cima, peso or 'normal')
        r = sobe(texto, [], aceita, prazo, cima, comeca, None, compara, imagens)
        r['caminho'] = ['a escada decidiu antes: pergunta difícil (peso %s) → o Claude direto, começando no %s' % (peso or 'normal', comeca)] + r['caminho']
        if r['resposta']: return r
        caminho = list(r['caminho']) + ['o Claude não pôde: o Groq tenta']   # (sem Claude, o robô não fica mudo)
    else: caminho = []
    # imagens = a foto que o dono mandou no chat (aprovado 13/12 01:42): o Groq que enxerga a vê primeiro; quem sobe a vê também
    r0 = pensa(texto, imagens, aceita=aceita, prazo=prazo, uso='conversa'); caminho += list(r0['caminho'])
    if direto and r0['resposta']: return dict(r0, caminho=caminho, gasto=zero)
    j = r0['resposta'] or (r0.get('ultima') or (None,))[0]; j = j if isinstance(j, dict) else None   # o que o Groq disse (None = fora)
    serviu = bool(r0['resposta']); tipo = j.get('tipo') if j else None
    if peso in ('pesado', 'muito'): _anota_subida(tipo_peso(peso), nome, not serviu)   # a descida (parte D): o Groq deu conta da pergunta pesada?
    if serviu and isinstance(j.get('consulta'), dict):   # peça 2: a consulta que o Groq pede é feita sem o Claude
        return {'resposta': j, 'degrau': nome, 'caminho': caminho + ['%s pediu uma consulta (o Claude não paga por isso)' % nome], 'gasto': zero}
    rasc = ['- %s: %s' % (nome, _resumo(j))] if j else []
    if serviu:
        if arriscado(tipo) and claude_pode():   # o Groq costuma errar com certeza neste tipo: o Claude confere (pelo plano ou pelos créditos)
            caminho.append('o tipo "%s" é arriscado — o Claude confere' % tipo)
        else:
            if not imagens and SORTE() < AUDITA and claude_pode():   # a amostra confere só texto (conferir sem ver a foto seria errado)   # a AMOSTRA: o Claude confere em segundo plano (o dono não espera)
                import threading; threading.Thread(target=_audita, args=(texto, j, rasc, aceita, prazo, compara, cima), daemon=True).start()
            return {'resposta': j, 'degrau': nome, 'caminho': caminho, 'gasto': zero}
    else: caminho.append(('sem certeza' if j else '%s fora' % nome) + ' — sobe para o Claude com os fatos' + (' e o rascunho' if j else ''))
    comeca, C = rota(texto + (RASCUNHOS % '\n'.join(rasc) if rasc else ''), cima, peso or 'normal', tipo)   # peça 1: a rota de menor gasto
    if comeca: caminho.append('rota: começa no %s (peso %s%s; esperado %s)' % (comeca, peso or 'normal', ', tipo ' + tipo if tipo else '', ' · '.join('%s US$ %.4f' % (k, C[k]) for k in cima if k in C)))
    r = sobe(texto, rasc, aceita, prazo, cima, comeca, tipo, compara, imagens)
    if r['resposta']: r['caminho'] = caminho + r['caminho']; return r
    # o Claude não pôde decidir (sem créditos, fora do ar): fala a resposta do Groq, mesmo sem certeza — o robô nunca fica mudo
    return {'resposta': None, 'degrau': None, 'caminho': caminho + r['caminho'], 'ultima': (j, nome) if j else r.get('ultima'), 'gasto': r['gasto']}
