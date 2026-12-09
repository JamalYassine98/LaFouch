# O CÉREBRO DA STELLA · a ESCADA DE IA (Fase A6 aprovada 02/12 00:59; mudou para a casa da Stella 05/12 14:33 — dono: "um cérebro
# só": a Stella é a IA e os seis robôs pedem a ela, cada um do seu jeito; uma escada, uma fila, um caderno, um gasto).
# Quem pede manda a pergunta (com a identidade e o ofício dele) e diz o que conta como resposta certa; a escada sobe só quando o
# degrau de baixo não resolve ("não sei", pouca certeza, sem chave, sem crédito, fora do ar):
#   PC (Ollama no PC do dono, qwen3-vl:8b, grátis) → Groq (grátis) → Haiku → Sonnet → Opus (pagos, conta da LOJA, crédito pré-pago).
# Os degraus pagos só com o dono autorizando (regra 23): quem pede diz até onde pode subir (ate='Groq' = só os grátis). Pagos = primeiro os
# CRÉDITOS DO MÊS do plano; a RESERVA só com emergencia=True (o plano do mês, cotas.py — 08/12).
# A IA NUNCA dá nem tira o selo de nada: ela explica; quem decide é a regra e o dono.
# As chaves moram SÓ no PC do dono (variáveis GROQ_API_KEY, ANTHROPIC_API_KEY e ANTHROPIC_RESERVA_API_KEY; regra 22) — nunca no projeto.
# DUAS CONTAS ANTHROPIC (dono 08/12): a do PLANO (a conta pessoal, os créditos do mês do Max/Ultra) = ANTHROPIC_API_KEY; a da RESERVA (a
# conta da loja, US$ 10 de emergência) = ANTHROPIC_RESERVA_API_KEY. A chave segue o BOLSO (chave_do_bolso): o dia a dia nunca alcança a reserva.
# Os nomes dos modelos e as datas em que as chaves vencem ficam em ~/.argus/escada.json (sem segredo nenhum), para trocar sem mexer no código.
# Prova: work/stella/provas/prova_cerebro.py
import os, re, sys, json, time, base64, datetime, urllib.request, urllib.error
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import cotas   # o caderno único das cotas (06/12 00:12)
CFG_ARQ = os.path.join(os.path.expanduser('~'), '.argus', 'escada.json')
PADRAO = {
    'degraus': [
        {'nome': 'PC', 'tipo': 'ollama', 'modelo': 'qwen3-vl:8b', 'url': 'http://localhost:11434'},
        {'nome': 'Groq', 'tipo': 'openai', 'modelo': 'qwen/qwen3.8-27b',   # o único do Groq que enxerga (lista do Groq no PC, 05/12 14:35; plano Free = sem cobrança)
         'modelo_texto': 'openai/gpt-oss-120b',   # pergunta sem imagem (a conversa): o de visão recusou no plano grátis (429 'request too large', 05/12 15:23)
         'url': 'https://api.groq.com/openai/v1', 'chave': 'GROQ_API_KEY'},
        {'nome': 'Haiku', 'tipo': 'anthropic', 'modelo': 'claude-haiku-5-5', 'url': 'https://api.anthropic.com', 'chave': 'ANTHROPIC_API_KEY', 'usd_mtok': [0.10, 0.50]},
        {'nome': 'Sonnet', 'tipo': 'anthropic', 'modelo': 'claude-sonnet-5-5', 'url': 'https://api.anthropic.com', 'chave': 'ANTHROPIC_API_KEY', 'usd_mtok': [2.0, 10.0]},
        {'nome': 'Opus', 'tipo': 'anthropic', 'modelo': 'claude-opus-5-5', 'url': 'https://api.anthropic.com', 'chave': 'ANTHROPIC_API_KEY', 'usd_mtok': [4.0, 20.0]},
    ],
    # preços por milhão de palavras-pedaço (entrada, saída), da tabela da Anthropic em 02/12/2026 (Haiku 5.5 até 100 mil pedaços)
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
MANTEM_PC = '30m'   # quanto o modelo fica na placa depois de responder (a 1ª carga leva segundos; a conversa não espera de novo)
CONTEXTO_PC = 8192   # o Ollama usa só 4096 se ninguém pedir mais: a foto marcada passa disso (4246 — PC, 05/12 15:09); 8 mil cabe com folga e
#   deixa mais camadas na placa de 8 GB (com 16 mil só 25 de 37 couberam e ele escrevia a 11,5 palavras-pedaço/s — PC, 15:34)
TETO_PC = 500   # o máximo que o modelo do PC escreve por resposta (sem teto ele escrevia 1.000+ pedaços e passava dos 3 min)


def _post(url, corpo, cab, tempo=90, resp=None):
    # o nome de quem pede: o Cloudflare do Groq barra o nome padrão do Python (403 "error code: 1010" — caso real no PC, 05/12 15:10)
    req = urllib.request.Request(url, data=json.dumps(corpo).encode(), headers={'content-type': 'application/json', 'user-agent': AGENTE, **cab})
    with urllib.request.urlopen(req, timeout=tempo) as r:
        if resp is not None: resp.update({k.lower(): v for k, v in r.headers.items()})
        return json.loads(r.read())


def _bytes(img): return open(img, 'rb').read() if isinstance(img, str) else img
def _b64(img): return base64.b64encode(_bytes(img)).decode()
def _tipo(img): return 'image/jpeg' if _bytes(img)[:3] == b'\xff\xd8\xff' else 'image/png'   # a foto marcada do relatório é JPG


def conversa_qwen(texto):
    """A conversa no formato do Qwen, com o PENSAMENTO JÁ FECHADO. O qwen3-vl:8b do PC é o de pensar, importado com o molde cru
    ({{ .Prompt }}): o Ollama não monta a conversa e o 'think': False não vale — ele pensava alto até o teto (500 pedaços), a
    resposta vinha VAZIA ('resposta que não deu para ler') e levava ~26 s (teste da v655, 06/12; achado do PC 19:05). Com o
    <think> vazio já escrito, ele responde direto: JSON legível em ~5 s (com foto, ~20 s)."""
    return '<|im_start|>user\n' + texto + '<|im_end|>\n<|im_start|>assistant\n<think>\n\n</think>\n\n'


RESERVA_CHAVE = 'ANTHROPIC_RESERVA_API_KEY'
def chave_do_bolso(d, b):
    """o NOME da chave de um degrau: o pago que sai da reserva usa a chave da conta da reserva; o resto, a do degrau."""
    return RESERVA_CHAVE if b == 'reserva' and d.get('usd_mtok') else d.get('chave')


def _pergunta_degrau(d, texto, imagens, prazo=None, _de_novo=False, b=None):
    """Uma pergunta a UM degrau (b = o bolso de onde sai, para o pago). Volta (resposta em JSON, (tokens de entrada, de saída)) ou levanta Pula(motivo)."""
    nome_chave = chave_do_bolso(d, b)
    # no olho–PC (central/trabalho.py) a chave vem como STELLA_<nome>: o Claude Code do plano não a vê, o cérebro da Stella sim (PC 08/12)
    chave = (os.environ.get(nome_chave) or os.environ.get('STELLA_' + nome_chave)) if nome_chave else None
    if nome_chave and not chave: raise Pula('sem a chave %s neste computador' % nome_chave)
    try:
        if d['tipo'] == 'ollama':   # o modelo fica na placa entre as perguntas (keep_alive)
            r = _post(d['url'] + '/api/generate', {'model': d['modelo'], 'stream': False, 'format': 'json', 'options': {'num_ctx': CONTEXTO_PC, 'num_predict': TETO_PC},
                      'keep_alive': MANTEM_PC, 'prompt': conversa_qwen(texto), 'images': [_b64(i) for i in imagens],
                      'raw': not imagens},   # sem foto, a conversa vai CRUA (o Ollama não põe nada por cima): JSON em ~3 s, parando no fim;
                     {}, tempo=prazo or 180)   # com foto o modo cru não aceita a imagem ('Failed to tokenize prompt'): vai pelo normal (~20 s)
            return r['response'], None
        if d['tipo'] == 'openai':
            cont = [{'type': 'text', 'text': texto}] + [{'type': 'image_url', 'image_url': {'url': 'data:%s;base64,%s' % (_tipo(i), _b64(i))}} for i in imagens]
            h = {}
            r = _post(d['url'] + '/chat/completions', {'model': d['modelo'] if imagens else d.get('modelo_texto', d['modelo']), 'messages': [{'role': 'user', 'content': cont if imagens else texto}],
                      'response_format': {'type': 'json_object'}}, {'authorization': 'Bearer ' + chave}, tempo=prazo or 90, resp=h)
            try: cotas.regua('groq', int(h['x-ratelimit-remaining-requests']), int(h['x-ratelimit-limit-requests']))   # a régua DELE
            except (KeyError, ValueError): pass
            return r['choices'][0]['message']['content'], None
        if d['tipo'] == 'anthropic':
            cont = [{'type': 'image', 'source': {'type': 'base64', 'media_type': _tipo(i), 'data': _b64(i)}} for i in imagens] + [{'type': 'text', 'text': texto}]
            r = _post(d['url'] + '/v1/messages', {'model': d['modelo'], 'max_tokens': MAX_SAIDA_CLAUDE, 'messages': [{'role': 'user', 'content': cont}]},
                      {'x-api-key': chave, 'anthropic-version': '2023-06-01'}, tempo=prazo or 90)
            u = r['usage']
            return ''.join(b.get('text', '') for b in r['content']), (u['input_tokens'], u['output_tokens'], u.get('cache_creation_input_tokens') or 0, u.get('cache_read_input_tokens') or 0)
    except urllib.error.HTTPError as e:
        corpo = e.read().decode(errors='ignore')[:300]
        if 'credit balance' in corpo.lower(): cotas.sem_credito(b or 'mes'); raise Pula('sem crédito na conta d%s' % ('a reserva' if b == 'reserva' else 'o plano'))
        if e.code == 429 and d['tipo'] == 'openai':
            # O DIA × O MINUTO (PC 06/12 23:10: uma recusa por excesso no MINUTO fechava o Groq o DIA inteiro — o Argus ficou só com o PC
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


def aquece_pc():
    """carrega o modelo do PC na placa ANTES da primeira pergunta (o vigia chama ao entrar na sala: a 1ª resposta não espera a carga).
    Não pensa nada; se o PC não responde, não faz mal. Volta True se o PC aceitou."""
    d = next((x for x in cfg()['degraus'] if x['tipo'] == 'ollama'), None)
    if not d: return False
    try: _post(d['url'] + '/api/generate', {'model': d['modelo'], 'keep_alive': MANTEM_PC}, {}, tempo=120); return True
    except Exception: return False


GRATIS = 'Groq'   # o degrau mais alto sem gasto: o padrão de quem pede (regra 23)


# DEGRAU DOENTE (teste da v655, 06/12 18:41: o PC devolvia resposta ilegível em TODA mensagem do Argus e cada uma perdia ~20 s antes
# do Groq): o degrau que falha 3 vezes seguidas fica pulado por 10 minutos e volta sozinho; um acerto zera a conta. Na memória do
# processo (cada máquina sabe do seu); a causa continua sendo consertada no degrau — isto só não deixa o dono esperando por ela.
FALHAS_SEGUIDAS, PAUSA_DOENTE = 3, 600
_SAUDE = {}   # nome do degrau -> {'falhas': n, 'ate': instante em que volta}
# (b) A SAÚDE DOS DEGRAUS NA NUVEM (07/12, aprovada): o degrau doente numa máquina fica doente para TODAS (o PC e o Argus da nuvem não
# perdem 20 s cada um descobrindo a mesma coisa) — stellaAprendizado/saude, pela guarda (sem nuvem, vale a memória desta máquina).
_SAUDE_NUVEM = [0.0, {}]   # (quando li, {degrau: até quando está doente})
def _saude_arq():
    import casa as _c
    p = _c.pc_central('aprendizado'); os.makedirs(p, exist_ok=True); return os.path.join(p, 'saude.jsonl')
def _saude_le():
    if time.time() - _SAUDE_NUVEM[0] > 60:
        try:
            import guarda; L = guarda.le('stellaAprendizado', 'saude', _saude_arq())
            _SAUDE_NUVEM[1] = {x['degrau']: x['ate'] for x in L if isinstance(x, dict) and x.get('degrau')}
        except Exception: pass
        _SAUDE_NUVEM[0] = time.time()
    return _SAUDE_NUVEM[1]
def _saude_grava(nome, ate):
    try:
        import guarda; L = [x for x in guarda.le('stellaAprendizado', 'saude', _saude_arq()) if isinstance(x, dict) and x.get('degrau') != nome]
        guarda.grava('stellaAprendizado', 'saude', _saude_arq(), L + ([{'degrau': nome, 'ate': ate}] if ate else []))
        _SAUDE_NUVEM[1][nome] = ate; _SAUDE_NUVEM[1] = {k: v for k, v in _SAUDE_NUVEM[1].items() if v}
    except Exception: pass
def _doente(nome):
    s = _SAUDE.get(nome) or {}
    return s.get('ate', 0) > time.time() or _saude_le().get(nome, 0) > time.time()
def _falhou(nome):
    s = _SAUDE.setdefault(nome, {'falhas': 0, 'ate': 0}); s['falhas'] += 1
    if s['falhas'] >= FALHAS_SEGUIDAS: s['ate'] = time.time() + PAUSA_DOENTE; s['falhas'] = 0; _saude_grava(nome, s['ate'])
def _acertou(nome):
    if _SAUDE.pop(nome, None) is not None or _saude_le().get(nome): _saude_grava(nome, 0)


# B1 · O CÉREBRO (dono 06/12 20:52: "o meu PC potenciar junto com o Groq"): quem PENSA a conversa é o Groq (o modelo grande, grátis);
# o PC (com visão, em casa) é a reserva quando a cota acaba ou a internet cai — e continua o primeiro para OLHAR fotos.
PENSAR = ('Groq', 'PC')
# OS DEGRAUS POR PERGUNTA (dono 08/12: "o Opus faz a programação e a lógica pesada; se pergunto algo simples — 'falta muito?' — o
# Haiku ou até o Groq responde"): a CONVERSA começa no grátis (o Groq E o PC juntos — a escada que soma, soma()) e SÓ SOBE quando não tem
# certeza — Haiku → Sonnet → Opus, pagos pelos CRÉDITOS DO MÊS do plano (cotas.bolso; sem plano ou sem créditos, são pulados sozinhos;
# a reserva nunca na conversa). Quem fala com o dono continua sendo o robô; o degrau fica por baixo.
CONVERSA = PENSAR + ('Haiku', 'Sonnet', 'Opus')
def pensa(texto, imagens=(), aceita=None, ate=GRATIS, de=None, prazo=None, ordem=None, emergencia=False):
    """A Stella pensa UMA pergunta. Volta {'resposta': o JSON do degrau que resolveu (ou None), 'degrau', 'caminho', 'ultima'} — 'caminho' conta
    por onde a escada passou. aceita(resposta) = True quando a resposta serve (senão sobe); ate = o degrau mais alto permitido
    (None = até o Opus: só com o dono autorizando o gasto); de = o degrau onde começa (para testar um degrau só); prazo = segundos que
    cada degrau pode demorar (a conversa ao vivo não espera 3 min: passou do prazo, sobe). Os degraus pagos gastam os créditos do mês
    do plano; acabaram, só com emergencia=True (a reserva, com teto); sem nenhum dos dois, são pulados."""
    c = cfg(); caminho = []; ultima = None; g = {'usd': 0.0, 'pedacos': 0}   # g = a CONTA desta pergunta (escada inteligente, peça 4)
    nomes = [d['nome'] for d in c['degraus']]
    fila_ = [d for n in ordem for d in c['degraus'] if d['nome'] == n] if ordem else c['degraus'][nomes.index(de) if de in nomes else 0:]
    for d in fila_:   # ordem = os degraus nesta ordem e só eles (ex.: PENSAR); sem ordem, a escada de sempre
        b = cotas.bolso(0, emergencia) if d.get('usd_mtok') else None
        if d.get('usd_mtok') and not b:
            caminho.append('%s: pulado (sem os créditos do mês%s, ou sem o caderno das cotas)' % (d['nome'], ' e sem reserva' if emergencia else ''))
        elif d['tipo'] == 'openai' and not cotas.pode('groq'):
            caminho.append('%s: pulado (a cota de hoje acabou)' % d['nome'])
        elif _doente(d['nome']):
            caminho.append('%s: pulado (falhou %d vezes seguidas; volta às %s)' % (d['nome'], FALHAS_SEGUIDAS, time.strftime('%H:%M', time.localtime(max((_SAUDE.get(d['nome']) or {}).get('ate', 0), _saude_le().get(d['nome'], 0))))))
        else:
            try:
                txt, uso = _pergunta_degrau(d, texto, list(imagens), prazo, b=b); _anota_gasto(d, uso, b)
                if uso and d.get('usd_mtok'): g['usd'] += custo(d, uso); g['pedacos'] += sum(uso[:2])
                r = json.loads(txt[txt.find('{'):txt.rfind('}') + 1]); ultima = (r, d['nome']); _acertou(d['nome'])
                if aceita is None or aceita(r):
                    return {'resposta': r, 'degrau': d['nome'], 'caminho': caminho + [d['nome'] + ': resolveu'], 'gasto': g}
                caminho.append('%s: não resolveu (%s) — sobe' % (d['nome'], str(r)[:80]))
            except Pula as e: caminho.append('%s: pulado (%s)' % (d['nome'], e)); _falhou(d['nome']) if 'sem a chave' not in str(e) else None
            except (ValueError, KeyError): caminho.append('%s: resposta que não deu para ler — sobe' % d['nome']); _falhou(d['nome'])
        if ate and d['nome'] == ate and not ordem: break
    return {'resposta': None, 'degrau': None, 'caminho': caminho, 'ultima': ultima, 'gasto': g}   # ultima = (a última resposta que deu para ler, o degrau): sem certeza


# A ESCADA QUE SOMA (dono 07/12 noite: "dois pensam melhor que um… três cérebros potenciados"; feita 08/12 — work/esbocos/stella-raciocinio
# §A ESCADA QUE SOMA): (1) os de baixo TRABALHAM JUNTOS — o Groq e o PC respondem ao mesmo tempo, cada um SOZINHO; (2) a CONCORDÂNCIA vira
# certeza — os dois concordam (compara) e com certeza = vale, sem gastar nada; (3) discordam, ou ninguém tem certeza = o de CIMA (o Claude,
# pelos créditos do mês) recebe os FATOS (a pergunta inteira) + os rascunhos MARCADOS como rascunhos (podem estar errados: conferir com os
# fatos, nunca copiar) e DECIDE; (4) sem o Claude, fala a melhor resposta (a de mais certeza) — o robô nunca fica mudo.
RASCUNHOS = ('\n\nRASCUNHOS DOS COLEGAS (podem estar ERRADOS — confira cada coisa com os fatos acima; não copie a opinião deles):\n%s\n'
             'Decida a resposta certa e responda no MESMO formato JSON pedido acima.')


# (d) O ROTEADOR QUE APRENDE + A AUDITORIA POR AMOSTRA (dono 08/12: "e se o PC e o Groq concordam mas estão errados?"; "o degrau agora é
# usar Groq + PC + Claude juntos, atualizando de acordo com a disponibilidade"): cada resposta diz o seu TIPO (pessoas, conta, tela, toque,
# regra, andamento, outro). Uma AMOSTRA das que o par concordou vai ao Claude conferir (em segundo plano, só com os créditos do mês); o
# placar por tipo mora no cérebro (stellaAprendizado/roteador). O tipo em que o par erra JUNTO (< 80% em 10+ conferências) passa a subir
# SEMPRE para o Claude conferir — quando há créditos; sem eles, vale o par e a resposta diz a dúvida.
AUDITA, MINIMO_AUDITADAS, ACERTO_MINIMO = 0.10, 10, 0.80
SORTE = __import__('random').random
_ARQ_ROT = None


def _rot_arq():
    import casa as _c
    p = _ARQ_ROT or _c.pc_central('aprendizado'); os.makedirs(p, exist_ok=True); return os.path.join(p, 'roteador.jsonl')


def placar(tipo=None):
    """{tipo: (conferidas, acerto do par)} — da auditoria guardada no cérebro."""
    import guarda
    P = {}
    for x in guarda.le('stellaAprendizado', 'roteador', _rot_arq()):
        if isinstance(x, dict) and x.get('tipo') and 'subiu' not in x: n, ok = P.get(x['tipo'], (0, 0)); P[x['tipo']] = (n + 1, ok + bool(x.get('ok')))
    P = {k: (n, ok / n) for k, (n, ok) in P.items()}
    return P.get(tipo) if tipo else P


def arriscado(tipo):
    p = placar(tipo) if tipo else None
    return bool(p and p[0] >= MINIMO_AUDITADAS and p[1] < ACERTO_MINIMO)


def _audita(texto, j, rasc, aceita, prazo, compara, cima):
    """o Claude confere uma resposta em que o par concordou; anota no placar do tipo se o par estava certo."""
    import guarda
    r = pensa(texto + RASCUNHOS % '\n'.join(rasc), (), aceita=aceita, prazo=prazo, ordem=cima)
    if not r['resposta']: return
    ok = compara(j, r['resposta']) if compara else True
    guarda.acrescenta('stellaAprendizado', 'roteador', _rot_arq(), {'tipo': j.get('tipo') or 'outro', 'ok': bool(ok), 'em': time.strftime('%Y-%m-%dT%H:%M:%S')})


# A ESCADA INTELIGENTE (dono 08/12: "ele decide exatamente o que precisa"; "quanto mais sobe, aproveita os níveis anteriores como suporte,
# economizando tokens"; "o Claude alterna Haiku, Sonnet e Opus de forma inteligente, usando o Groq e o PC como suporte"; "os tokens já são
# calculados antes: rotas de maior eficiência — o menor gasto para os mesmos resultados"; work/esbocos/escada-inteligente). Quatro peças:
# (1) a ROTA: antes de pagar, conta os pedaços da pergunta e escolhe o degrau do Claude onde COMEÇAR pelo menor gasto esperado
#     (o preço de cada degrau × a chance de ele resolver, que vem do peso da pergunta e é corrigida pelo que já aconteceu neste tipo);
# (2) os de baixo como SUPORTE: a consulta que eles pedem é feita sem o Claude, e o que sobe são os rascunhos RESUMIDOS;
# (3) SUBIR SEM RECOMEÇAR: quem sobe recebe o que o degrau pago de baixo disse e confere;
# (4) a CONTA de cada pergunta (US$ e pedaços) volta na resposta.
_MUITO = re.compile(r'(c[oó]digo|programa[rç]|programaci|\bfun[cç][aã]o\b|\bfunci[oó]n\b|algoritmo|l[oó]gica|refator|\bscript\b|python|javascript|\bdebug)', re.I)
_PESADO = re.compile(r'(\bpor ?qu[eé]\b|\bcausa\b|\bmotivo\b|\bcompar|\bdiferen[cç]a|\bexplica|\banalis|\bpasso a passo\b|\bplaneja)', re.I)
_SIMPLES = re.compile(r'^\W*(\w+[,!]?\s+)?(oi|ol[aá]|bom dia|boa (tarde|noite)|buen[oa]s|hola|obrigad|gracias|valeu|ok\b|sil[eê]ncio|falta muito|tudo bem|muito prazer)', re.I)
def peso(mensagem):
    """o peso da pergunta, pelo código (grátis, ~0 s): simples · normal · pesado · muito (programação e lógica pesada)."""
    m = mensagem or ''
    if _MUITO.search(m): return 'muito'
    if _PESADO.search(m): return 'pesado'
    if _SIMPLES.search(m) and len(m.split()) <= 8: return 'simples'
    return 'normal'


# a chance de cada degrau RESOLVER (sem precisar subir), por peso, antes de haver experiência; a experiência do tipo corrige (CONFIA = quantas
# vezes valem o mesmo que o palpite). PISO: abaixo disso o degrau nem é tentado como começo (os mesmos resultados vêm antes do menor gasto).
CHANCE = {'simples': {'Haiku': 0.95, 'Sonnet': 0.98, 'Opus': 1.0}, 'normal': {'Haiku': 0.85, 'Sonnet': 0.95, 'Opus': 1.0},
          'pesado': {'Haiku': 0.55, 'Sonnet': 0.9, 'Opus': 1.0}, 'muito': {'Haiku': 0.2, 'Sonnet': 0.45, 'Opus': 1.0}}
CONFIA, PISO, SAIDA_PREVISTA = 5, 0.5, 300
CERTO_PALPITE = 1.0   # antes da primeira conferência, o que o degrau aceita conta como certo (a amostra corrige)


def pedacos(texto):
    """os pedaços (tokens) de uma pergunta, contados ANTES de mandar (~3,5 letras por pedaço no português; a conta real volta no uso)."""
    return int(len(texto or '') / 3.5) + 1


def chance(nome, peso_, tipo=None):
    """a chance de o degrau resolver: o palpite do peso, corrigido pelas subidas já vividas neste tipo (stellaAprendizado/roteador)."""
    # = a chance de ACEITAR (não precisou subir) × a chance de estar CERTO quando aceitou (a amostra conferida pelo de cima):
    # responder com certeza e errado derruba a segunda parte — é o "o Haiku também erra" do dono.
    p0 = CHANCE.get(peso_, CHANCE['normal']).get(nome, 1.0)
    n, ok, na, certo = 0, 0, 0, 0
    if tipo:
        import guarda
        for x in guarda.le('stellaAprendizado', 'roteador', _rot_arq()):
            if isinstance(x, dict) and 'subiu' in x and x.get('tipo') == tipo and x.get('degrau') == nome:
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
    return min(pode, key=lambda n: C[n]), C


def _resumo(j):   # o rascunho que sobe: só o que decide (o JSON inteiro dobrava a pergunta)
    return json.dumps({k: j[k] for k in ('resposta', 'certeza', 'tipo', 'acao', 'consulta') if k in j}, ensure_ascii=False)[:400]


def _anota_subida(tipo, nome, subiu):
    import guarda
    guarda.acrescenta('stellaAprendizado', 'roteador', _rot_arq(), {'tipo': tipo or 'outro', 'degrau': nome, 'subiu': bool(subiu), 'em': time.strftime('%Y-%m-%dT%H:%M:%S')})


# O HAIKU TAMBÉM ERRA (dono 08/12: "se até o Haiku errar fica difícil"): não basta contar quando ele sobe — o perigo é ele responder com
# certeza e ERRADO. Então uma AMOSTRA do que um degrau pago resolveu vai ao degrau de cima conferir, em segundo plano (o dono não espera):
# 30% enquanto o tipo tem menos de MINIMO_AUDITADAS conferências daquele degrau, depois 10%. Errou = conta como falha na chance dele
# (o mesmo placar das subidas) — o tipo em que o Haiku erra com certeza cai abaixo do PISO e passa a começar no Sonnet sozinho.
AUDITA_NOVO = 0.30


def _conferidas(tipo, nome):
    import guarda
    return sum(1 for x in guarda.le('stellaAprendizado', 'roteador', _rot_arq()) if isinstance(x, dict) and x.get('auditado') and x.get('tipo') == tipo and x.get('degrau') == nome)


def _confere_degrau(texto, rasc, j, nome, de_cima, aceita, prazo, compara, tipo):
    r = pensa(texto + RASCUNHOS % '\n'.join(list(rasc) + ['- %s (resolveu com certeza — confira): %s' % (nome, _resumo(j))]), (), aceita=aceita, prazo=prazo, ordem=(de_cima,))
    if not r['resposta']: return
    certo = compara(j, r['resposta']) if compara else True
    import guarda
    guarda.acrescenta('stellaAprendizado', 'roteador', _rot_arq(), {'tipo': tipo or 'outro', 'degrau': nome, 'subiu': not certo, 'auditado': True, 'por': de_cima, 'em': time.strftime('%Y-%m-%dT%H:%M:%S')})


def sobe(texto, rasc, aceita=None, prazo=None, cima=('Haiku', 'Sonnet', 'Opus'), comeca=None, tipo=None, compara=None):
    """o Claude decide, do degrau `comeca` para cima; cada um recebe os rascunhos + o que o degrau pago de baixo disse (confere, não recomeça)."""
    cima = list(cima); i = cima.index(comeca) if comeca in cima else 0
    caminho, g, ultima, primeiro = [], {'usd': 0.0, 'pedacos': 0}, None, None
    for nome in cima[i:]:
        r = pensa(texto + (RASCUNHOS % '\n'.join(rasc) if rasc else ''), (), aceita=aceita, prazo=prazo, ordem=(nome,))
        caminho += r['caminho']; g['usd'] += r['gasto']['usd']; g['pedacos'] += r['gasto']['pedacos']
        u = r['resposta'] or (r.get('ultima') or (None,))[0]
        if isinstance(u, dict) and primeiro is None: primeiro = nome
        if r['resposta']:
            if primeiro: _anota_subida(tipo, primeiro, primeiro != nome)
            k = cima.index(nome)
            if k + 1 < len(cima) and SORTE() < (AUDITA_NOVO if _conferidas(tipo, nome) < MINIMO_AUDITADAS else AUDITA):   # a amostra do degrau pago
                import threading; threading.Thread(target=_confere_degrau, args=(texto, rasc, r['resposta'], nome, cima[k + 1], aceita, prazo, compara, tipo), daemon=True).start()
                caminho.append('o %s confere esta resposta do %s em segundo plano (amostra)' % (cima[k + 1], nome))
            return dict(r, caminho=caminho, gasto=g)
        if isinstance(u, dict): ultima = (u, nome); rasc = list(rasc) + ['- %s (sem certeza — o de cima confere): %s' % (nome, _resumo(u))]
    if primeiro: _anota_subida(tipo, primeiro, True)
    return {'resposta': None, 'degrau': None, 'caminho': caminho, 'ultima': ultima, 'gasto': g}


# AS SESSÕES TAMBÉM ESCOLHEM O MODELO (dono 08/12: "o Claude mesmo precisa alternar entre Haiku, Sonnet e Opus de forma inteligente";
# work/esbocos/sessoes-potenciadas: o olho–PC roda `claude -p`). A sessão gasta o LIMITE DA SEMANA do plano, que pesa como o preço do
# modelo: o trabalho do olho vem com o modelo do peso — o Opus para programar e para a lógica pesada, o Sonnet para investigar e
# comparar, o Haiku para o simples (ler, contar, resumir, conferir uma lista). Na dúvida, sobe (os mesmos resultados vêm antes do gasto).
MODELO_SESSAO = {'simples': 'haiku', 'normal': 'sonnet', 'pesado': 'sonnet', 'muito': 'opus'}
_LEVE = re.compile(r'^\W*(conta|conte|lista|liste|resume|resuma|l[eê]|leia|busca|busque|procura|procure|confere a lista|copia|copie|mostra|mostre)\b', re.I)   # o imperativo e o presente (PC 08/12: "Leia…" ia ao sonnet)
_MEXE = re.compile(r'(implement|consert|corri[gj]|mud[ae]|escrev|cri[ae]\b|refa[zç]|edit|commit|publi[cq])', re.I)   # a raiz do verbo: "Implemente…" também (PC 08/12)
# a PROIBIÇÃO não é o pedido (PC 09/12: "NUNCA a escreva na conversa" e "NÃO mude nada" mandavam a mesa e a pergunta do Argus ao Opus)
_NAO = re.compile(r'\b(n[ãa]o|nunca|nem|sem)\b(\s+[\w/.-]+){1,3}', re.I)


def modelo_sessao(pedido):
    """o modelo do `claude -p` de um olho para este pedido → (haiku|sonnet|opus, o peso). Mexer em código = programar = opus."""
    p = 'muito' if _MEXE.search(_NAO.sub(' ', pedido or '')) else peso(pedido)
    if p == 'normal' and _LEVE.search(pedido or ''): p = 'simples'
    return MODELO_SESSAO[p], p


# O ARGUS DECIDE O MODELO DE CADA SESSÃO (dono na mesa 09/12 08:58: "uma ESCADA INTELIGENTE, que o ARGUS decide como vocês devem usar
# automaticamente"): não é a lista de palavras — o próprio cérebro avalia o pedido (Groq + PC de graça; discordam ou sem certeza, o Haiku
# desempata) e escolhe o modelo mais barato que dá conta. Sem cérebro (fora do ar), vale a lista de palavras (modelo_sessao) de reserva.
ESCOLHE_MODELO = ('Você é o Argus, o robô da Stella. Escolha o modelo do Claude que uma sessão vai usar para fazer o PEDIDO abaixo, gastando o '
                  'MÍNIMO que ainda faz bem feito: "haiku" = conversa, consulta, contar, listar, resumir, conferir; "sonnet" = investigar, '
                  'comparar, achar a causa, propor ideias, esboçar; "opus" = programar (mudar código de verdade) ou lógica muito pesada. '
                  'Proibições do pedido ("não mude", "nunca escreva") NÃO são o trabalho. Responda SÓ o JSON {"modelo": "haiku|sonnet|opus", '
                  '"certeza": 0 a 1}.\n\nPEDIDO:\n')


def modelo_argus(pedido, soma_=None):
    """o modelo do `claude -p` decidido pelo Argus (a escada) → (haiku|sonnet|opus, de onde veio)."""
    ok = lambda j: str(j.get('modelo', '')).lower() in ('haiku', 'sonnet', 'opus') and float(j.get('certeza', 1)) >= 0.6
    try:
        r = (soma_ or soma)(ESCOLHE_MODELO + str(pedido or '')[:6000], aceita=ok, prazo=40, compara=lambda a, b: str(a.get('modelo')).lower() == str(b.get('modelo')).lower(),
                            cima=('Haiku',), peso='simples')
        j = r.get('resposta') or {}
        if ok(j): return j['modelo'].lower(), 'argus:' + str(r.get('degrau'))
    except Exception: pass
    return modelo_sessao(pedido)[0], 'regra'


def soma(texto, aceita=None, prazo=None, compara=None, baixo=PENSAR, cima=('Haiku', 'Sonnet', 'Opus'), peso=None, claude_decide=False):
    """claude_decide (dono na mesa 09/12 08:32: "quero que o Argus pense no degrau Haiku"; 08:26: "o Groq + PC para REFORÇAR"): com
    créditos, o Claude sempre decide — a partir do Haiku, pela rota — e os de baixo viram o rascunho dele; sem créditos, como antes."""
    import threading
    c = cfg(); D = {d['nome']: d for d in c['degraus']}; R, caminho = {}, []
    def um(nome):
        d = D.get(nome)
        if not d: return
        if d['tipo'] == 'openai' and not cotas.pode('groq'): caminho.append('%s: pulado (a cota de hoje acabou)' % nome); return
        if _doente(nome): caminho.append('%s: pulado (doente)' % nome); return
        try:
            txt, uso = _pergunta_degrau(d, texto, [], prazo); j = json.loads(txt[txt.find('{'):txt.rfind('}') + 1]); _acertou(nome)
            if isinstance(j, dict): R[nome] = j
        except Pula as e: caminho.append('%s: pulado (%s)' % (nome, e)); _falhou(nome) if 'sem a chave' not in str(e) else None
        except (ValueError, KeyError): caminho.append('%s: resposta que não deu para ler' % nome); _falhou(nome)
    T = [threading.Thread(target=um, args=(n,)) for n in baixo]
    for x in T: x.start()
    for x in T: x.join()
    serve = [n for n in baixo if n in R and (aceita is None or aceita(R[n]))]
    zero = {'usd': 0.0, 'pedacos': 0}
    pede = [n for n in serve if isinstance(R[n].get('consulta'), dict)]   # peça 2: a consulta pedida pelos de baixo é feita sem o Claude
    if pede: return {'resposta': R[pede[0]], 'degrau': pede[0], 'caminho': caminho + ['%s pediu uma consulta — os de baixo consultam (o Claude não paga por isso)' % pede[0]], 'gasto': zero}
    rasc = ['- %s: %s' % (n, _resumo(R[n])) for n in baixo if n in R]
    if claude_decide and cotas.bolso(0) == 'mes':
        caminho.append('o Claude decide (a conversa do dono), com %s de rascunho' % (' e '.join(R) or 'nada'))
    elif len(R) >= 2 and len(serve) == len(R) and (compara is None or compara(*[R[n] for n in baixo if n in R])):
        n = serve[0]; tipo = R[n].get('tipo')
        if arriscado(tipo) and cotas.bolso(0) == 'mes':   # o par costuma errar JUNTO neste tipo: o Claude confere (se há créditos)
            caminho.append('%s: concordaram, mas o tipo "%s" é arriscado — o Claude confere' % (' e '.join(serve), tipo))
        else:
            if SORTE() < AUDITA and cotas.bolso(0) == 'mes':   # a AMOSTRA: o Claude confere em segundo plano (o dono não espera)
                import threading; threading.Thread(target=_audita, args=(texto, R[n], rasc, aceita, prazo, compara, cima), daemon=True).start()
            return {'resposta': R[n], 'degrau': '+'.join(serve), 'caminho': caminho + ['%s: concordaram' % ' e '.join(serve)], 'gasto': zero}
    elif len(R) == 1 and serve:   # só um pôde responder (o outro fora)
        n = serve[0]
        # A REGRA DO DONO (08/12: "usa PC + Groq + Claude; se o Groq cair, continua normalmente usando PC + Claude, e vice-versa"): os
        # três trabalham juntos; caiu um dos dois de baixo (pausa do minuto, a cota do dia, doente, sem chave — qualquer motivo), o que
        # sobrou + o Claude seguem: o Claude confere o rascunho dele. Só sem o Claude (sem créditos) o que sobrou vale sozinho.
        if cotas.bolso(0) != 'mes':
            return {'resposta': R[n], 'degrau': n, 'caminho': caminho + ['%s: resolveu (o outro fora)' % n], 'gasto': zero}
        caminho.append('só o %s respondeu (o outro fora) — o Claude confere com o rascunho' % n)
    if not caminho or not any(x in caminho[-1] for x in ('arriscado', 'o Claude confere com o rascunho', 'o Claude decide')):
        caminho.append(('discordaram' if len(R) >= 2 else 'sem certeza') + ' — sobe para o Claude com os fatos e os rascunhos')
    tipo = next((R[n].get('tipo') for n in baixo if n in R and R[n].get('tipo')), None)
    comeca, C = rota(texto + (RASCUNHOS % '\n'.join(rasc) if rasc else ''), cima, peso or 'normal', tipo)   # peça 1: a rota de menor gasto
    if comeca: caminho.append('rota: começa no %s (peso %s%s; esperado %s)' % (comeca, peso or 'normal', ', tipo ' + tipo if tipo else '', ' · '.join('%s US$ %.4f' % (k, C[k]) for k in cima if k in C)))
    r = sobe(texto, rasc, aceita, prazo, cima, comeca, tipo, compara)
    if r['resposta']: r['caminho'] = caminho + r['caminho']; return r
    # o Claude não pôde decidir (sem créditos, fora do ar): vale o MAIS FORTE dos de baixo, na ordem da escada (o Groq antes do PC) —
    # nunca a "certeza" que cada um diz de si: o modelo pequeno se dá certeza alta e respondia por cima do Groq (a prova de raciocínio
    # caiu de 12/12 para 7–10 de 14 no PC, 08/12, sem o plano gravado: era sempre este caminho). O que serve vem antes do que não serve.
    ordem = [n for n in baixo if n in serve] + [n for n in baixo if n in R and n not in serve]
    melhor = ordem[0] if ordem else None
    return {'resposta': None, 'degrau': None, 'caminho': caminho + r['caminho'], 'ultima': (R[melhor], melhor) if melhor else r.get('ultima'), 'gasto': r['gasto']}
