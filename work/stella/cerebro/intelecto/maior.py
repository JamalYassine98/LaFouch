import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
# O INTELECTO MAIOR, A FERRAMENTA (dono 16/12 19:15–19:20: "instalar o intelecto maior no lugar do intelecto menor… instala todo ele"; plano:
# work/esbocos/intelecto-maior-no-cerebro/PLANO.md, parte 1). O maior é um modelo que LÊ E INTERPRETA (o gerador pequeno) rodando na placa
# do PC pelo llama-server. O LIGAR E O USAR MORAM AQUI, UMA VEZ — o cérebro e a escola usam o MESMO servidor: quem chega e já acha um
# ligado na porta USA esse e não o desliga; quem não acha liga um e, ao sair, desliga o que ligou (a aula sozinha, como sempre foi).
# (Até 16/12 isto era o _gerador_ligado da escola, escola/treina.py: ligava e desligava um servidor a cada aula.)
import os, re, json, time, glob, base64, functools, contextlib, subprocess, threading, urllib.request, urllib.error
from .porta import lingua

VISAO = 'mmproj-gemma-4-E4B-it-Q8_0.gguf'   # A VISÃO DELE (dono 29/12 11:41: "olhos pro Argus; o que a Stella usa, visão é mais apropriado" · 08:05: "o próximo upgrade dela: olhos para ver o navegador" · 08:09: "pq não pode ser o mesmo intelecto mas com olhos?"): o arquivo de visão do MESMO modelo, na pasta dele (baixado com o "Aprovado" do dono; medido no PC: descreveu certo a página, +~1 GB de placa) — quem liga o da conversa o leva junto (liga), e quem olha é ele (olha)
GERADOR = ('gemma-4-e4b', 'gemma-4-E4B_q4_0-it.gguf')   # o modelo: a pasta dele na escola do PC (candidatos\) e o arquivo (o oficial da Google, Apache 2.0)
PORTA = 8137
# ONDE ELE RODA (dono 17/12 07:20–07:25: "é possível ter o intelecto maior fora da placa, quando ela estuda? Se parar de estudar o intelecto volta
# para a placa" — "Sim"; troca a decisão de 00:43, o compacto de 24 camadas, que com o treino da situação só cabia no limite da placa). INTEIRO =
# todo na placa (3.471 MiB, 1,4 s por leitura); FORA = todo no processador e na memória do PC (748 MiB na placa, 17 s por leitura; a medida
# escola/mede_placa_maior.py de 16/12). É o MESMO modelo: a resposta é a mesma, só demora mais — por isso o prazo de cada leitura acompanha
# (PRAZO). Quem decide e troca é quem o mantém de pé (central/plantao.maior_de_pe); aqui moram os números, o tamanho de pé e o "foi usado".
INTEIRO, FORA = 99, 0        # camadas do modelo na placa
PRAZO = {INTEIRO: 20, FORA: 30}   # segundos que a conversa espera UMA leitura, conforme onde ele roda (dono 17/12 07:21: "por que não aumenta o prazo para 30?")
SILENCIO = 600               # segundos sem a conversa o usar até ele poder sair da placa de novo (com o treino rodando)
DE_PE = {'camadas': None}    # o tamanho do que está de pé (quem liga ou confere anota aqui; None = ainda não lido)
USADO = {'em': 0.0}          # a última vez que ESTE processo (a conversa: a ponte mora no plantão) o usou


def _comando(porta):
    """o comando com que o maior desta porta foi ligado, lido do próprio servidor, ou None"""
    try: return subprocess.run(['powershell.exe', '-NoProfile', '-Command', "Get-CimInstance Win32_Process | Where-Object { $_.CommandLine -like '*llama-server.exe*--port %d*' } | ForEach-Object { $_.CommandLine }" % porta], capture_output=True, text=True, timeout=30).stdout or None
    except Exception: return None


def camadas(porta=PORTA):
    """o tamanho do maior que está de pé (-ngl N no comando), ou None"""
    m = re.search(r'-ngl (\d+)', _comando(porta) or ''); return int(m.group(1)) if m else None


def de_outro_jeito(porta=PORTA):
    """o que está de pé nesta porta foi ligado de um jeito que o da conversa não pode ter (com as vagas pedidas pelo nome, ou com a visão)? Quem o religa é o plantão (maior_de_pe)"""
    c = _comando(porta) or ''; return ' -np ' in c or '--mmproj' in c


def usado():
    """há quantos segundos a conversa usou o maior pela última vez"""
    return time.time() - USADO['em']


def placa():
    """a memória da placa em uso agora (MiB), ou '?'"""
    try: return subprocess.run(['nvidia-smi', '--query-gpu=memory.used', '--format=csv,noheader,nounits'], capture_output=True, text=True, timeout=10).stdout.strip()
    except Exception: return '?'


def _pede(porta, caminho, corpo=None, prazo=120, ve=None):
    """ve(o texto até aqui) = alguém quer ver a resposta ENQUANTO ela é escrita (21/12): o pedido vai aos pedaços e volta MONTADO, igual ao de
    uma vez só — o texto inteiro em 'content' e as forças de todos os pedaços em 'completion_probabilities'."""
    r = urllib.request.Request('http://127.0.0.1:%d%s' % (porta, caminho), data=json.dumps(dict(corpo, stream=True) if ve else corpo).encode() if corpo else None, headers={'content-type': 'application/json'})
    h = urllib.request.urlopen(r, timeout=prazo)
    if not ve: return json.loads(h.read())
    txt, forcas, fim = '', [], {}
    for l in h:   # um pedaço por linha "data: {…}"; o último traz o resumo (os tempos, quantos pedaços)
        l = l.decode('utf-8', 'replace').strip()
        if not l.startswith('data:') or l[5:].strip() == '[DONE]': continue
        fim = json.loads(l[5:]); txt += fim.get('content') or ''; forcas += fim.get('completion_probabilities') or []
        ve(txt)
    return dict(fim, content=txt, **({'completion_probabilities': forcas} if forcas else {}))


def vivo(porta=PORTA, prazo=5):
    """há um maior ligado e pronto nesta porta? OCUPADO NÃO É DESLIGADO (dono 28/12 05:34: "ele só fica mais lento"): quem demora a responder, ou diz que não tem vaga agora, está de pé e atende em seguida. Até 28/12 a demora
    contava como desligado: com outra leitura em curso, a fala do dono ficava sem leitura e subia a quem pensa. Desligado é ninguém na porta; carregando o modelo ainda não está pronto (quem liga espera: liga)."""
    try: return _pede(porta, '/health', prazo=prazo).get('status') == 'ok'
    except urllib.error.HTTPError as e: return 'loading' not in e.read().decode('utf-8', 'replace').lower()   # respondeu que não pode agora: sem vaga = ocupado, de pé · carregando = ainda não
    except Exception as e: return isinstance(e, TimeoutError) or isinstance(getattr(e, 'reason', None), TimeoutError)   # demorou = ocupado, de pé · recusou a ligação = desligado


def forca(r, campo, valor):
    """A FORÇA (0–1) com que o maior escreveu o VALOR de um campo do formulário — o pedaço em que o valor começa ("mais_proxima": "3…) — e as
    alternativas que ele pesou ali, de CADA vez que o campo foi escrito, na ordem (o formulário de uma conferência escreve uma vez; o de
    várias, uma por conferência): [(a força, [(a alternativa, a força)])] · [] = a resposta não trouxe as forças (o caminho pelo chat, um
    servidor antigo) ou o campo não foi escrito. r = a resposta do /completion pedida com n_probs, em qualquer dos formatos do servidor."""
    import math
    acc, F = '', []; alvo = r'"%s"\s*:\s*"%s' % (campo, valor)
    for it in r.get('completion_probabilities') or []:
        alt = it.get('top_probs') or it.get('top_logprobs') or it.get('probs') or []
        A = [(a.get('token', a.get('tok_str')), a['prob'] if 'prob' in a else math.exp(a['logprob'])) for a in alt if 'prob' in a or 'logprob' in a]
        t = it.get('token', it.get('content')); p = it['prob'] if 'prob' in it else math.exp(it['logprob']) if 'logprob' in it else dict(A).get(t)
        antes = len(re.findall(alvo, acc)); acc += t or ''
        if len(re.findall(alvo, acc)) > antes and p is not None: F.append((p, A))
    return F


VAGAS = 4   # as vagas que o servidor abre SOZINHO, onde ele guarda o que já leu. NÃO se pede "-np" no ligar (29/12 08:27–08:50, erro meu das 03:07: pedir as 4 vagas pelo nome faz o servidor REPARTIR o contexto — 6.144 pedaços por vaga em vez dos 24.576 de todas —; o que estava de pé desde antes seguiu bem até ser religado, e aí toda leitura de 6 a 12 mil pedaços voltou "400: exceeds the available context size" e toda fala subiu ao Claude)
_VAGA = {}   # o livro → a vaga dele (os primeiros livros grandes que chegam, nesta conversa do PC)
def _vaga(sistema):
    """CADA LIVRO NA SUA VAGA (dono 29/12, a espera pelo nome de quem responde): o servidor guarda numa vaga o que já leu, e só lê o que é novo — mas a conversa tem mais tipos de pedido do que
    vagas, e, sozinho, ele punha cada um na vaga mais antiga: a leitura (o livro maior, ~12 mil pedaços) era apagada antes da fala seguinte e relida inteira (1,6 s por fala; no registro dele, 38
    entradas "pela mais antiga" contra 17 "pela parecida"). Os livros GRANDES ganham vaga própria, na ordem em que chegam; as páginas pequenas (reler uma custa ~0,2 s) dividem a última."""
    if len(sistema) < 8000: return VAGAS - 1
    k = sistema[:400]
    if k not in _VAGA and len(_VAGA) < VAGAS - 1: _VAGA[k] = len(_VAGA)
    return _VAGA.get(k, VAGAS - 1)


def usa(porta=PORTA, prazo=120):
    """anota(sistema, frase, forma, teto, lora) → (o formulário preenchido, os segundos, os pedaços escritos, os tempos do servidor), no maior desta porta.
    forcas = {o campo: o molde do valor dele} de que se quer a CERTEZA (forca, acima): vêm no formulário em '_forca' = {o campo: [(a força, as
    alternativas) de cada vez que o campo foi escrito]} — pedidas no mesmo pedido, sem tempo a mais; o que não veio fica de fora.
    lora = a MATÉRIA cujo LoRA (loras, abaixo) vale SÓ NESTE PEDIDO; sem ele, o modelo puro.
    A ESCRITA É TRAVADA NO FORMULÁRIO DESDE O 1º PEDAÇO (o texto montado pelo molde do próprio modelo + /completion com o formulário): não sobra
    lugar para ele raciocinar por escrito antes de anotar — a medida de 15/12 pelo chat veio vazia em 22 de 50 (ele gastava o limite pensando).
    Se esse caminho não existir nesta versão do programa, vai pelo chat e o que ele pensou fica anotado ('pensou')."""
    def anota(sistema, frase, forma, teto=120, lora=None, dose=1.0, forcas=None, ve=None, solta=0):   # solta = o quanto ela varia (SOLTA): 0 = sempre a mais provável, para LER · dose = quanto do LoRA entra (1.0 = inteiro; a escola mede doses menores) · ve = quem vê a resposta enquanto ela é escrita (_pede)
        t0 = USADO['em'] = time.time(); M = [{'role': 'system', 'content': sistema}, {'role': 'user', 'content': frase}]; mais = {}
        C = carregados(porta); i = C.get(lora) if lora else None
        L = {'lora': [{'id': j, 'scale': dose if j == i else 0.0} for j in C.values()]} if C else {}   # TODO pedido diz a dose de TODOS os carregados: o pedido na dose dele, os outros em 0. Sem dizer, o servidor liga todos (medida de 17/12 19:05, escola/mede_lora_conversa.py instrumento: "sem o campo" = "todos em 1" em 10 de 12 e = modelo puro em 0 de 12, mesmo ligado com --lora-init-without-apply)
        if lora and i is None: mais['sem_lora'] = lora   # pediu o LoRA de uma matéria que este servidor não carrega: respondeu o modelo puro, e fica dito
        try:
            pedido = _pede(porta, '/apply-template', {'messages': M}, prazo)['prompt']
            for vez in range(4):   # A MESA DELE CHEIA (HTTP 500: as leituras feitas ao mesmo tempo passam do que ele segura de uma vez): esta espera uma acabar e tenta de novo, em vez de se perder (26/12)
                try: r = _pede(porta, '/completion', dict({'prompt': pedido, 'json_schema': forma, 'temperature': solta, 'n_predict': teto, 'cache_prompt': True, 'id_slot': _vaga(sistema)}, **dict(L, **({'n_probs': 5} if forcas else {}))), prazo, ve); break
                except urllib.error.HTTPError as e:
                    if e.code != 500 or vez == 3: raise
                    time.sleep(1.2)
            txt, n = r.get('content') or '', r.get('tokens_predicted')
            F = {c: x for c, x in ((c, forca(r, c, v)) for c, v in (forcas or {}).items()) if x}
            if F: mais['_forca'] = F
        except (urllib.error.URLError, KeyError, ValueError) as e:
            r = _pede(porta, '/v1/chat/completions', dict({'messages': M, 'temperature': solta, 'max_tokens': teto, 'cache_prompt': True, 'id_slot': _vaga(sistema), 'response_format': {'type': 'json_schema', 'schema': forma},
                                                           'chat_template_kwargs': {'enable_thinking': False}}, **L), prazo)
            m = r['choices'][0]['message']; txt, n = m.get('content') or '', (r.get('usage') or {}).get('completion_tokens'); mais['pelo_chat'] = '%s: %s' % (type(e).__name__, e)
            if m.get('reasoning_content'): mais['pensou'] = str(m['reasoning_content'])[:3000]
        try: f = json.loads(txt[txt.find('{'):txt.rfind('}') + 1])
        except ValueError: f = {'ilegivel': txt[:200]}
        return dict(f, **mais), round(time.time() - t0, 3), n, r.get('timings') or {}
    return anota


# O MAIOR DA CONVERSA É PURO: SEM LoRA (dono 17/12 21:47: "vamos com esse juiz, tira o lora" · 18/12: "pode tirar o lora"). O LoRA era um
# arquivo ao lado do modelo com o que ela aprendia de uma matéria; saiu porque ela esquecia mais do que ganhava. Desde 18/12 a conversa nunca
# liga o servidor com um (liga(), abaixo, não lê mais o que "valia" no cérebro) e quem o mantém de pé (central/plantao.maior_de_pe) desliga e
# religa PURO o que ainda estiver de pé carregando um — é o que carregados() conta. Na escola, a medida antiga da nota de um LoRA ainda sabe
# ligar um servidor À PARTE com o dela (liga(escola=…), anota(lora=…)): sai na parte 2 da arrumação (work/esbocos/tirar-o-lora/ESTUDO.md).
def carregados(porta=PORTA):
    """{a matéria: o número dele no servidor} dos LoRAs que o maior desta porta AINDA carrega; {} = nenhum, puro (ou ele não respondeu)"""
    try: return {os.path.basename(str(x['path']).replace('\\', '/'))[:-5]: x['id'] for x in _pede(porta, '/lora-adapters', prazo=5)}
    except Exception: return {}


def liga(porta=PORTA, camadas=INTEIRO, escola=None, visao=False):
    """LIGA o llama-server com o arquivo do modelo e devolve (o processo, o registro dele) sem esperar carregar (quem liga espera com vivo()).
    camadas = quantas camadas do modelo vão à PLACA (99 = todas; menos = o resto fica na memória e no processador, mais devagar; 0 = nada
    na placa). escola = {a matéria: o arquivo} de LoRAs da ESCOLA (a medida antiga da nota deles), só num servidor à parte — o da conversa
    nasce PURO.
    O programa é do Windows: chamado do Ubuntu do PC (o plantão), os caminhos vão no jeito do Windows."""
    exe = casa.pc_ferramenta('intelecto', 'llama-cpp', 'llama-server.exe'); pasta = casa.pc_escola('candidatos', GERADOR[0], materia='intelecto')
    win = lambda p: p if os.name == 'nt' else (subprocess.run(['wslpath', '-w', p], capture_output=True, text=True).stdout.strip() or p)
    L = [x for p in (escola or {}).values() for x in ('--lora', win(p))]   # só o servidor À PARTE da escola carrega um (o da conversa: puro)
    saida = open(os.path.join(pasta, 'llama-server.log' if porta == PORTA else 'llama-server-%d.log' % porta), 'w', encoding='utf-8')   # cada porta com o seu registro: a segunda cadeira não apaga o da conversa
    # a visão (o arquivo dela) só vai com quem a pede (`visao`); o da conversa ainda não os leva: falta medir se, com ela, o servidor continua a dar o contexto inteiro às vagas
    V = ['--mmproj', win(os.path.join(pasta, VISAO))] if visao and os.path.isfile(os.path.join(pasta, VISAO)) else []
    return casa.acorda_quando_sair(subprocess.Popen([exe, '-m', win(os.path.join(pasta, GERADOR[1]))] + V + ['-ngl', str(camadas), '-c', '24576', '--host', '127.0.0.1', '--port', str(porta), '--no-webui', '--reasoning', 'off']
                            + (['--lora-init-without-apply'] + L if L else []), stdout=saida, stderr=subprocess.STDOUT)), saida   # caiu: o plantão acorda e o põe de pé


@contextlib.contextmanager
def ligado(log=print, porta=PORTA, camadas=INTEIRO, escola=None):
    """O MAIOR PARA UM TRABALHO (a aula, a medida): entrega o anota de usa(). Usa o servidor que já está ligado nesta porta e deixa como achou;
    sem ele, liga um (liga), espera carregar e, ao sair, desliga o que ligou. `camadas` e `escola` (liga) só valem para quem liga: não mudam um já ligado."""
    if vivo(porta):
        log('o maior já estava ligado na porta %d: uso o mesmo · a placa: %s MiB' % (porta, placa())); yield usa(porta); return
    antes = placa(); srv, saida = liga(porta, camadas, escola)
    try:
        fim = time.time() + 240
        while not vivo(porta):   # o modelo carregando na placa
            if srv.poll() is not None or time.time() > fim: raise RuntimeError('o llama-server não ligou (ver %s)' % saida.name)
            time.sleep(2)
        log('o maior ligou · a placa: %s MiB antes → %s MiB com ele' % (antes, placa()))
        yield usa(porta)
    finally:
        srv.terminate()
        try: srv.wait(20)
        except Exception: srv.kill()
        saida.close()


# ── A DÚVIDA É DELE: O INTELECTO É UM SÓ (dono 19/12: "o juiz e o intelecto são um só… A certeza, dúvida e julgamento provêm do intelecto" ·
# "as capacidades do juiz têm que estar no intelecto mesmo, não trate ele como duas entidades, é apenas intelecto, junta sem medo, confia em
# mim" · a consciência: "a capacidade de duvidar do próprio fundamento, verificar os fatos primeiro antes do próprio achismo"). De 18/12 até
# 19/12 uma nota TREINADA À PARTE (o "juiz": uma camada que a escola ensinava em cima do estado de dentro dele) dava a palavra final sobre a
# ficha que ele escolhia — e ficou para trás no dia em que a ficha do robô chegou à mesa: barrou leituras certas, com ele seguro (1,00). SAIU
# (guardada em work/obsoletos/juiz-a-parte-ate-19-12). Quem julga agora é ELE, na própria leitura, com o que o formulário já pede:
#   · ele CONFERE os fatos contra o que acha — diz o assunto do pedido, o da ficha, o que os dois têm em comum, e só então "bate: sim / não";
#   · e a CERTEZA com que escreveu o número da ficha é dele: abaixo de DUVIDA ele mesmo pesou mais outra saída do que a que escreveu — é DÚVIDA.
# Ele melhora a dúvida do jeito que melhora tudo: pela escola (a folha → as aulas), não por uma peça com aula própria.
DUVIDA = 0.5   # a metade: com menos que isso, ele achou outra saída mais provável do que a que escreveu (não é régua afinada: é o meio)
LEITURAS = 'leituras.jsonl'   # no cérebro do PC: o que ele pensou em cada passo da conversa — ler e montar (lembra, abaixo) — o material das aulas do uso e de quem quer ver por que ele respondeu assim


def lembra(passo, frase, f, na_mesa, com_ficha, quem, fio):
    """CADA PASSO GUARDA O QUE ELE PENSOU (dono 19/12, o Intelecto um só: "se eles virarem um só: o juiz aprende junto com o intelecto" — hoje são um só —
    aprender com o USO, sem a escola a cada mudança; parte 1 · dono 20/12 23:51, vendo que não dava para saber por que ele respondeu em vez
    de subir: "E por que não guardamos o raciocínio dele?" · "Pois devíamos, do mesmo jeito que você faz aqui"): uma linha por passo da
    conversa, no cérebro do PC. O RACIOCÍNIO dele é o FORMULÁRIO que ele preenche, na ordem — vai INTEIRO, com as palavras dele (pensou):
    passo 'ler' (o que entendeu, o assunto do pedido, a ficha mais próxima, o assunto dela, o que têm em comum, o "bate") e passo 'montar'
    (o que entendeu, o assunto, a ferramenta que pediu, se as palavras SERVEM, as peças que usou, a fala, o tipo). Junto: a frase, quem
    falou, as falas de antes que ele viu, se a ficha do robô estava na mesa, e o que estava na mesa dele — no ler, os nomes das candidatas
    (com a que escolheu, a certeza e as alternativas que pesou, quando o servidor as dá); no montar, a situação, as
    peças e os saberes que a bibliotecária trouxe. SÓ GUARDA. A VERDADE não vai junto: ela chega depois e mora onde já mora (o caso da
    conversa: quem respondeu, a ficha, o veredito do dono; a aula que o motor dá na dúvida) — junta-se pela frase na hora de reajustar.
    Sem o cérebro do PC (a nuvem) não há onde guardar. Guardar nunca derruba o passo. O QUE É SÓ DO DONO NÃO FICA (25/12, a Elia: casa.SO_DO_DONO): nem a
    leitura que disse que a fala era com ela, nem o que ela montou — isto aqui é material de aula."""
    try:
        if any(str(x).lower() in casa.SO_DO_DONO for x in [str(com_ficha).split('\n')[0], *(f.get('para') or ())]): return
        d = os.path.dirname(os.environ.get('STELLA_CEREBRO_LEITURAS') or casa.pc_cerebro('maior', LEITURAS))
        if not os.path.isdir(d): return
        L = {'em': time.strftime('%Y-%m-%dT%H:%M:%S'), 'passo': passo, 'quem': quem, 'frase': frase, 'fio': [list(x) for x in fio], 'com_ficha': bool(com_ficha),
             'pensou': {c: v for c, v in f.items() if not c.startswith('_')}}
        if passo == 'ler':
            c = ((f.get('_forca') or {}).get('mais_proxima') or [None])[0]
            L.update(candidatas=[x[0] for x in na_mesa], escolheu=str(f.get('mais_proxima') or ''), bate=f.get('bate'))
            if c: L.update(certeza=round(float(c[0]), 4), pesou=[[str(x), round(float(p), 4)] for x, p in c[1]])
        else: L['mesa'] = na_mesa
        with open(os.path.join(d, LEITURAS), 'a', encoding='utf-8') as a: a.write(json.dumps(L, ensure_ascii=False) + '\n')
    except Exception: pass


# ── O MAIOR NA CONVERSA: o ENTENDER (dono 16/12 19:15 "instalar o intelecto maior no lugar do intelecto menor" · 20:14 "Sim" à parte 2) ──────────
# A porta que a memória chama (memoria/aprende._do_intelecto) é a mesma de antes — gaveta · ultima · hesitou —, agora respondida pelo maior,
# com os MESMOS livros e formulários das aulas da escola: o que ela estuda é o que ela usa. UMA LEITURA SÓ (gaveta, a aula 'situacao'): ele diz o que a
# frase quer, O QUE FAZER com ela (dono 26/12: uma ferramenta de quem responde · conversar · outra coisa, que sobe) e qual das situações que a memória
# trouxe é a dela — ou nenhuma. Depois faz-se o que ele disse, e só então se monta a fala (monta). O intelecto não guarda nada.
CANDIDATAS = 6   # o formulário da aula escolhe entre 6
DO_CATALOGO = 14 # quantas situações a BIBLIOTECÁRIA põe na mesa dele a cada frase (memoria/bibliotecaria.proximas; dono 17/12 14:06)
_AULA, _LIDAS = {}, {}   # _LIDAS = {a frase: o que ele leu nela}, as últimas GUARDA: duas falas quase juntas não se apagam (26/12 22:45: a segunda apagou o que ela tinha entendido da primeira, e quem respondeu foi o motor)
_QUAL, GUARDA = threading.local(), 12   # a frase de que esta linha de execução está tratando
_MONTOU = threading.local()   # o que se contou da MONTAGEM: a leitura da frase é uma só (_LIDAS), mas quem o dono chamou monta a sua ao mesmo tempo (25/12) — cada um conta a dele


def aula(materia):
    """(o livro com o pedido, o formulário) da aula mais nova de uma matéria da escola (escola/intelecto/base/<matéria>); relido se o arquivo mudou"""
    if materia in _DADA: a = _DADA[materia]; return a['livro'] + '\n\n' + a['pedido'], a['formulario']
    arq = sorted(glob.glob(casa.escola('intelecto', 'base', materia, '*.json')))[-1]; mk = (arq, os.path.getmtime(arq))
    if _AULA.get(materia, (None,))[0] != mk:
        a = json.load(open(arq, encoding='utf-8')); _AULA[materia] = (mk, a['livro'] + '\n\n' + a['pedido'], a['formulario'])
    return _AULA[materia][1:]


_DADA = {}   # a aula que a escola está PROVANDO, no lugar da de hoje (com_o_livro): só no programa da escola, que roda ao lado da conversa


@contextlib.contextmanager
def com_o_livro(materia, a):
    """A ESCOLA PROVA UM LIVRO PELA CONVERSA DE VERDADE (a prova da fala, 29/12): enquanto dura, quem abre esta matéria (aula) lê a aula dada —
    a que espera na folha, ou a de hoje — e não a mais nova da pasta. Vale só neste programa: a conversa, no plantão, segue com o livro dela"""
    _DADA[materia] = a
    try: yield
    finally: _DADA.pop(materia, None)


MESTRE = 'livro-mestre'   # O LIVRO MESTRE (dono 30/12 03:05–03:36: "ele está sempre na mesa, é o livro mais importante de todos"): proteger as pessoas. Vai NA FRENTE de todo livro com que alguém pensa, escolhe ou escreve a fala (quer), para a Stella e para todos os robôs
CONVERSA = 'fala-em-conversa'   # o livro curto de quando a forma é "conversa" (dono 30/12 00:17: o manual de etiqueta diz O QUE fazer, os manuais de IA dizem COMO escrever); sem ele na pasta, a conversa é a do livro grande
DA_FALA = ('fala-em-linhas', CONVERSA)   # OS LIVROS CURTOS DA FALA, um por TIPO (dono 29/12 12:49–12:51: "quanto mais específico, menor a chance de erro · quanto menor a quantidade, maior a chance de sucesso ·
# quanto menos ambíguo, melhor" · "pode ter mais de um livro, e esse livro pode abranger um certo tipo" · "exatamente o jeito da situação"): cada um é uma MATÉRIA da escola, com a sua prova. Só vale
# na conversa depois de PASSAR nela (a aula estar na pasta da matéria); até lá, a fala é a do livro grande (tempo-livre)


def _tipos_de_fala():
    """os livros curtos da fala que já passaram na escola — ou que ela está provando agora (com_o_livro) → {a matéria: a aula}. A aula diz QUANDO é ela ("quando")"""
    T = {}
    for m in DA_FALA:
        a = _DADA.get(m) or next((json.load(open(x, encoding='utf-8')) for x in sorted(glob.glob(casa.escola('intelecto', 'base', m, '*.json')))[-1:]), None)
        if a: T[m] = a
    return T


def _em_linhas(x):
    """o formulário de uma entrega em linhas → os pedaços, para a junção (cola): a frase que abre, o nome de cada grupo sozinho (uma vez, quando ele muda), cada linha com o seu traço ou o seu número, e a nota.
    O formulário é UMA lista só, de linhas iguais (o grupo, se é passo, o texto) — como nos manuais (dono 29/12 23:25: "pesquisa manuais de referência e pegue de lá o manual vs o resultado": a receita do
    manual do Gemini e a do llama.cpp são listas diretas, um nível só; lista dentro de lista é o que um modelo pequeno erra). Até aqui eram "partes" com "itens" dentro: em 18 de 21 respostas ela punha um
    item por parte, repetindo o nome, e a lista acabava na quarta. O traço e o número são do programa: o que ela escrever na frente do texto sai"""
    s = lambda t: ' '.join(str(t or '').split()); P = [s(x.get('abre'))]; antes, k = None, 0
    for l in x.get('linhas') or []:
        t, g = re.sub(r'^(?:[-•–]\s*|\d+[.)]\s+)', '', s(l.get('texto'))), s(l.get('grupo')).rstrip(':')   # o número de lista é "1. " ou "1) ", com espaço depois (30/12 04:57: a conta deu "10.080.000 Wh", e saiu "080.000 Wh")
        if not t: continue
        if g.lower() != antes: antes, k = g.lower(), 0; P += [g] * bool(g)
        if l.get('passo') == 'sim': k += 1; P.append('%d. %s' % (k, t))   # só os passos contam (30/12 03:55: quatro ingredientes e dois passos saíram "5." e "6.")
        else: P.append('- ' + t)
    return P + [s(x.get('nota'))] * (s(x.get('nota')).strip(' ."').lower() not in ('', 'nada'))


def _em_frases(x):
    """o formulário de uma fala de conversa → os pedaços, para a junção (cola): a resposta, cada frase de apoio, e o fecho — um parágrafo, na ordem do parágrafo (a ideia · o que a sustenta · o que fecha)"""
    s = lambda t: ' '.join(str(t or '').split()); nada = lambda t: t.strip(' ."').lower() in ('', 'nada')
    return [t for t in (s(x.get('resposta')), *map(s, x.get('apoio') or []), s(x.get('fecho'))) if not nada(t)]


def _capitulo(nome):
    """(o livro com o pedido, o formulário) de um capítulo do tempo livre que tem a sua página (o caderno, o desenho): na mesa vai só o dele, e não o livro
    inteiro (29/12: os três iam juntos em toda fala — quem respondia ao dono lia também as medidas do papel de desenho)"""
    aula('tempo-livre'); a = json.load(open(_AULA['tempo-livre'][0][0], encoding='utf-8'))
    return a['livro_' + nome] + '\n\n' + a['pedido'], a['formulario_' + nome]


def _nova(frase):
    """vai ler esta frase: o que se tinha lido nela antes sai → o lugar dela, vazio"""
    if getattr(_QUAL, 'frase', None) != frase: _MONTOU.diz = ''
    _LIDAS.pop(frase, None); u = _LIDAS[frase] = {'frase': frase}; _QUAL.frase = frase
    while len(_LIDAS) > GUARDA: _LIDAS.pop(next(iter(_LIDAS)), None)
    return u


def _desta(frase=None):
    """o que ele leu NESTA frase ({} = não a leu); sem dizer qual: a de que esta linha está tratando, ou a última lida"""
    if frase is None: return _LIDAS.get(getattr(_QUAL, 'frase', None)) or next(iter(list(_LIDAS.values())[-1:]), {})
    if frase in _LIDAS: _QUAL.frase = frase
    return _LIDAS.get(frase) or {}


def na_mesa(quem_responde):
    """A FICHA DO ROBÔ QUE VAI RESPONDER, na frente da mesa do Intelecto (dono 19/12: "a bibliotecária traz a ficha completinha" — o
    fluxograma: ela chega ANTES de ele ler): o mesmo começo para a leitura (_entende) e para a montagem (_monta). '' = sem ficha, nada."""
    return 'QUEM RESPONDE:\n%s\n\n' % quem_responde if quem_responde else ''


def a_conversa(frase, fio, quem):
    """A CONVERSA NA MESA (dono 19/12: "é só ele pegar a conversa, não tem mistério" · "quero que ele aprenda a pegar o fio da conversa
    primeiro"): as falas de antes que a bibliotecária trouxe (fio = ((quem, o texto), …): memoria/bibliotecaria.fio) e, por último, a fala
    a responder. O mesmo começo para a leitura (_entende) e para a montagem (_monta); sem fio, só a frase — como era até 19/12.
    quem = QUEM FALA a fala a responder ('dono' · 'cliente': o que a porta disse — dono 20/12: "eu sou O DONO, não sou CLIENTE"): cada fala de
    pessoa chega com quem a disse de verdade; ele só LÊ isso para entender — nunca decide quem é dono nem libera nada (o poder é do carimbo: vigia.atende)."""
    return 'CONVERSA:\n' + ''.join('%s: %s\n' % (q, t) for q, t in fio) + ('dono' if quem == 'dono' else 'cliente') + ': ' + frase


@functools.lru_cache(maxsize=32)   # uma leitura por ficha: enquanto a ficha não muda, a vontade é a mesma
def _vontade(ficha, porta):
    livro, forma = aula('vontade')
    return usa(porta, prazo=PRAZO.get(DE_PE['camadas'], PRAZO[INTEIRO]))(livro, 'FICHA:\n' + ficha, forma, 120)[0]


def vontade(ficha, porta=PORTA):
    """A VONTADE DE CONVERSAR de um robô, LIDA NA FICHA DE PERSONALIDADE dele (dono 20/12: "pense como se eles tivessem vontade de
    responder… geralmente responde quem quer" · "existe literalmente a personalidade de cada robô"): com o livro e o formulário da aula
    'vontade' da escola → 'alta' | 'media' | 'baixa', ou None (sem ficha, o maior desligado ou sem resposta a tempo: ninguém entra por
    vontade). Lida UMA vez por ficha (relida só se o dono mudar a ficha)."""
    if not ficha or not vivo(porta, prazo=2): return None
    try: v = str(_vontade(ficha, porta).get('vontade') or '')
    except Exception: return None
    return v if v in ('alta', 'media', 'baixa') else None


def cola(pedacos):
    """OS PEDAÇOS DA FALA, LIDOS EM SEGUIDA, COM AS LINHAS DELA (dono 29/12 08:11–09:09: pediu a receita "em formato de receita" quatro vezes; ela numerou os passos e saiu tudo numa linha — os pedaços eram colados com um espaço, e a
    linha pulada dentro deles virava espaço também. O molde não deixava). MEDIDO no PC (29/12 09:36, work/esbocos/o-que-fazer/mede_copia.py): numa lista ela escreve UM ITEM POR PEDAÇO — o nome da parte num, cada item noutro. Então:
    o pedaço que É um item ("- …", "1. …") vai na linha de baixo; o que É o nome de uma parte (curto, sem ponto no fim: "Ingredientes") vai numa linha sua, com uma em branco antes; o que vem depois do nome de uma parte vai embaixo dele;
    as frases de conversa seguem juntas, com um espaço. A linha que ela pulou dentro de um pedaço fica. Um lugar só: a fala pronta e a que aparece enquanto ela escreve."""
    P = [d for d in (str(d or '').strip(' \t') for d in pedacos) if d.strip()]
    item = lambda x: bool(re.match(r'\s*([-•–]|\d+[.)])\s', x))
    def tipo(k):   # o pedaço k: 'item' · 'nome' (o nome de uma parte: curto, numa linha, sem ponto no fim, e o pedaço seguinte é um item) · 'frase'
        d = P[k]; u = d.rsplit('\n', 1)[-1]
        if item(u): return 'item'
        return 'nome' if '\n' not in d and len(d) <= 48 and not re.search(r'[.!?…,;]$', d) and k + 1 < len(P) and item(P[k + 1].lstrip('\n')) else 'frase'
    t = ''
    for k, d in enumerate(P):
        L = d.split('\n'); a = tipo(k - 1) if k else ''   # (o que veio antes acaba em quê · este começa como quê: o de várias linhas, pela primeira)
        e = 'item' if item(L[0]) else tipo(k) if len(L) == 1 else 'nome' if item(L[1]) and len(L[0]) <= 48 else 'frase'
        t += ('' if not t or t.endswith('\n') or d.startswith('\n') else '\n' if (e == 'item' and a in ('item', 'nome')) or (a == 'nome' and e != 'nome') else '\n\n' if e in ('item', 'nome') or a == 'item' else ' ') + d
    return re.sub(r'\n{3,}', '\n\n', re.sub(r'[ \t]*\n[ \t]*', '\n', t)).strip()


def _ao_escrever(degrau, cala='(?!)', antes=''):
    """A FALA APARECE ENQUANTO ELE A ESCREVE (dono 24/12 12:42–12:44, "o que dá para fazer para ela escrever rapidão?"): quem a conversa pôs para ouvir (escada.escrevendo) recebe a fala letra a letra, na
    montagem e na vontade dela. Só a que serve (cala = o que diz que não vai sair); até a 1ª {lacuna} ou marca (VERSICULO{…}), que é preenchida depois. Se no fim ela não sai (promete, sobe), quem atende limpa o balão (vigia.atende).
    antes = o que ela já disse nesta mesma resposta, antes de fazer uma coisa: continua no balão, e o de agora vem embaixo."""
    e_ = sys.modules.get('escada'); ouve = e_.ouvinte() if e_ else None
    def ve(t):
        if not ouve or re.search(cala, t): return
        dito = cola(e_._parcial('"digo"' + x, 'digo') for x in t.split('"digo"')[1:]) or e_._parcial(t, 'fala')   # a da vontade vem aos pedaços, entre os pensamentos (quer: trama); a da montagem, inteira
        dito = re.sub(r'\s*\b[A-ZÍ]{2,}$', '', dito.split('{')[0])   # a marca inteira some, e não só o que está nas chaves: VERSICULO{…}
        if dito.strip(): ouve(degrau, antes + '\n\n' + dito if antes else dito)
    return ve


LEMBRADO = ('a conversa', 'quem eu sou', 'com quem eu falo', 'não é lembrança', 'não lembro')   # o que mais pode estar atrás do que ela diz, além de uma lembrança com número (a aula tempo-livre, cap. 1)


SOLTA = .7   # querer, falar, escrever e desenhar variam, como em qualquer pessoa (dono 27/12 04:06). Entender o que ele disse, escolher a ficha e a prova da escola seguem em 0: a mesma frase, a mesma leitura. Até ali era 0 em tudo: na mesma situação, a mesma frase e o mesmo traço


def olha(foto, pergunta, porta=PORTA, teto=140):
    """ELE OLHA UMA FOTO (a visão: VISAO) e responde à pergunta sobre ela → o texto, numa linha. foto = os bytes de um PNG (a página que a pesquisa abriu: fonte/pesquisa). Sem a visão ligada o servidor recusa, e quem chama segue só com o texto."""
    r = _pede(porta, '/v1/chat/completions', {'messages': [{'role': 'user', 'content': [{'type': 'image_url', 'image_url': {'url': 'data:image/png;base64,' + base64.b64encode(foto).decode()}}, {'type': 'text', 'text': pergunta}]}], 'max_tokens': teto, 'temperature': 0}, prazo=120)
    return ' '.join(re.sub(r'\*+', '', r['choices'][0]['message']['content']).split())


def vale(nome, linhas, porta):
    """O QUE AINDA VALE NUMA FICHA, depois da conversa (dono 28/12 15:47: "o intelecto ter uma parte específica para arrumar, depois da conversa, e ele morar na memória ram, faz lento mas faz" · 29/12 05:48: quem arruma a ficha errada
    é o Intelecto): lê as linhas numeradas, na ordem em que aconteceram → {'corrigiu': sim | não, 'o_que_vale': a coisa certa como ficou, 'nao_valem': [os números das linhas que ele corrigiu]}. Não reescreve nada. A aula: 'o-que-ainda-vale'."""
    livro, forma = aula('o-que-ainda-vale'); forma = dict(forma, properties=dict(forma['properties'], nao_valem={'type': 'array', 'maxItems': len(linhas), 'items': {'type': 'integer', 'enum': list(range(1, len(linhas) + 1))}}))
    return usa(porta, prazo=600)(livro, 'A FICHA "%s":\n%s' % (nome, '\n'.join('%d. %s' % x for x in enumerate(linhas, 1))), forma, 300)[0]


def de_quem(frase, conhecidas=(), porta=PORTA):
    """DE QUEM É O FATO que a fala conta, se DURA e PARA QUEM VALE (dono 30/12: a ficha da pessoa; o desenho: o circuito, LEMBRAR, COMO TEM DE FICAR · 1) → {'fato', 'de_quem', 'quem', 'dura', 'vale_para': todos | o robô chamado pelo nome,
    'cita': a pessoa conhecida de que a fala fala}. conhecidas = as outras pessoas e os conjuntos de que ele já contou (bibliotecaria.conhecidas). Uma leitura curta, só dela, ao lado da leitura da fala. A aula: 'de-quem-e'."""
    livro, forma = aula('de-quem-e'); R = (casa.STELLA, *casa.ROBOS); K = [str(k) for k in conhecidas]
    forma = dict(forma, properties=dict(forma['properties'], vale_para={'type': 'string', 'enum': [*forma['properties']['vale_para']['enum'], *R]}, cita={'type': 'string', 'enum': [*K, 'ninguém']}))
    return usa(porta, prazo=120)(livro, 'OS ROBÔS:\n%s\n%sO senhor disse: "%s"' % ('\n'.join('- ' + r for r in R), 'AS PESSOAS E OS CONJUNTOS DE QUE ELE JÁ FALOU:\n%s\n' % '\n'.join('- ' + k for k in K) if K else '', ' '.join(str(frase or '').split())[:600]), forma, 240)[0]


def com_quem(frase, mesa, falava='', fio=(), porta=PORTA):
    """COM QUEM ELE FALA (dono 30/12: "os robôs ainda não entenderam perfeitamente com quem eu estou falando" · 20/12: "o intelecto é mais que suficiente para entender com quem eu estou falando" · 29/12: "falar SOBRE um robô
    não é chamá-lo"): uma leitura curta, só disto → os nomes da mesa a quem a fala é dita, na ordem da mesa; () = ninguém em especial (a conversa segue com quem falava). mesa = os nomes de quem está na conversa · falava = quem
    respondeu por último · fio = as últimas falas, cada uma com o nome de quem disse (o que o robô pensou não vai: ele não disse). QUAIS NOMES ESTÃO ESCRITOS na fala é olhar letras, e quem olha é o programa (medido em 30/12: ela
    "achava" nomes que não estavam lá); ENTENDER se cada um é chamado ou só citado, e se ele fala a todos, é dela. Não olha o assunto. A aula: 'com-quem-fala'."""
    livro, forma = aula('com-quem-fala'); M = [str(m).capitalize() for m in mesa]; eu = str(falava).capitalize(); dita = casa.sem_acento(' '.join(str(frase or '').split())).lower()
    E = [m for m in M if re.search(r'(?<![^\W_])%s(?![^\W_])' % re.escape(casa.sem_acento(m).lower()), dita)]   # os nomes da mesa escritos na fala, inteiros, com qualquer letra
    F = [(n if n in M else 'dono', ' '.join(str(t).split())[:300]) for n, t in ((eu if q == 'robô' else str(q).capitalize(), t) for q, t in fio) if n in M or n == 'Dono'][-4:]   # as falas dele próprio vêm como "robô" (bibliotecaria.fio): levam o nome de quem falava
    forma = dict(forma, properties={**{m: {'type': 'string', 'enum': ['chamado', 'citado']} for m in E}, **forma['properties']}, required=[*E, *forma['required']])
    r = usa(porta, prazo=120)(livro, 'NA MESA: %s\nELE FALAVA COM: %s\nCONVERSA:\n%sdono: %s\nNOMES ESCRITOS NA FALA: %s' % (', '.join(M), eu or 'ninguém', ''.join('%s: %s\n' % x for x in F), ' '.join(str(frase or '').split())[:600], ', '.join(E) or 'nenhum'), forma, 80)[0]
    com_quem.leu = r   # a leitura inteira, para a medida ver cada campo (work/esbocos/o-que-fazer/mede_com_quem.py)
    return tuple(M) if r.get('a_todos') == 'sim' else tuple(m for m in E if r.get(m) == 'chamado')


def sabe(tem, pensou, porta=PORTA):
    """SABER OU IMAGINAR, LIDO E NÃO JULGADO POR ELA (dono 29/12 05:03–05:20: "o intelecto dela interpreta certo; é na hora de fazer que ela erra" · "prefiro uma leitura a mais, com uma resposta bem feita"): o fato daqui que ela deu
    como sabido ao pensar está escrito no que ela tem (quem ela é, o que ele disse, o que lembrou, aprendeu ou uma ferramenta trouxe)? → o fato que NÃO está, ou ''. 29/12: perguntada do Semp, pensou "eu sei que ele cuida da segurança",
    apontou "a conversa" como fonte, e era invenção: quem julga a si mesma acredita no que inventou. A aula: 'saber-ou-imaginar'."""
    livro, forma = aula('saber-ou-imaginar')
    r = usa(porta, prazo=PRAZO.get(DE_PE['camadas'], PRAZO[INTEIRO]))(livro, 'O QUE ELA TEM ESCRITO:\n%s\n\nO QUE ELA PENSOU:\n%s' % (tem, pensou), forma, 120)[0]
    f = ' '.join(str(r.get('fato') or '').split()); return f if r.get('escrito') == 'não' and f.strip(' ."').lower() != 'nada' else ''


def quer(ficha, aconteceu, ja_fiz, pode, aulas=(), ainda='', conversa='', entendi='', aprendi='', vivi='', busca=None, conta=None, quis=None, porta=PORTA, antes='', confere=None):
    """A VONTADE, UMA SÓ, no silêncio e na conversa (dono 22/12 00:11: "Ela é livre"; 26/12: "pq só no tempo livre?"), LIGADA À MEMÓRIA DE IDA E VOLTA (dono 27/12 03:50; o desenho: o circuito, COMO FICARIA). Em dois tempos, no mesmo
    pensamento: 1) com quem ela é (a ficha), o dia (vivi), o que aconteceu e, na conversa, o que entendeu (entendi), ela diz com o que se IMPORTA, o que QUER e por quê, e do que isso a faz LEMBRAR; busca(o que ela quis) vai à memória
    dela (livre._busca: as aulas; o que ela viveu chega pela ficha apontada ao ouvir); 2) já lembrando, diz o que quer agora (pode ter mudado) e ESCOLHE uma das coisas que pode (pode = {o nome: o que é}: só aqui ela vê a lista). Até 27/12 a memória chegava pronta, antes de ela querer, com as
    frases dela, e ela as repetia → {'penso': o que tinha em mente ao lado do que aconteceu, e o que acha disso (27/12: conversando ela pulava daqui para o querer), 'gostei': do que gostou, ou não, no que viveu (só no tempo livre), 'importa', 'quero', 'porque', 'lembrar', 'lembrou': [o que veio], 'escolha'} — e 'aula', qual das `aulas` ela abre. conversa = alguém falou com ela (a_conversa): ela 'desenvolve' o que quer (qual, e como começa), escreve a 'fala', e diz o que a
    fala 'promete', e aponta em 'lembro' as lembranças que estão atrás do que diz (conta() = quantas têm número; LEMBRADO: as outras) — lembrar, e não imaginar (dono 26/12 21:58–22:02). aprendi = o que já sabe fazer e serve aqui (aprendi).
    ja_fiz = o que já fez desde que aquilo aconteceu. ainda = o que pediu ao dono e ainda quer (dono 25/12). quis = o 1º tempo já pensado nesta mesma resposta (uma ferramenta trouxe alguma coisa e ela escolhe de novo). A aula: 'tempo-livre',
    capítulo 1. Levanta se o maior não está ligado."""
    livro, forma = aula('tempo-livre'); F = forma['properties']; pensa_ = usa(porta, prazo=PRAZO.get(DE_PE['camadas'], PRAZO[INTEIRO])); m_ = aula(MESTRE)[0].strip(); pensa = lambda l, *a, **k: pensa_(m_ + '\n\n' + l, *a, **k); pede = lambda P: dict(forma, properties=P, required=list(P))
    corpo = 'ESCOLHER\n\nQUEM EU SOU:\n%s%s%s\n\nO QUE ACONTECEU:\n%s%s\n\nO QUE JÁ FIZ DESDE ENTÃO:\n%s%s' % (ficha, '\n\nO QUE VIVI HOJE:\n' + vivi if vivi else '', '\n\nO QUE EU AINDA QUERO:\n' + ainda if ainda else '',
        aconteceu, '\n\n' + conversa if conversa else '', 'está no fim desta página, depois do que posso fazer' if quis and ja_fiz else ja_fiz or 'nada ainda', '\n\nO QUE EU ENTENDI DO QUE ELE DISSE AGORA:\n' + entendi if entendi else '')
    feito = '\n\nO QUE JÁ FIZ DESDE ENTÃO (depois de querer isso):\n' + ja_fiz if quis and ja_fiz else ''   # NA VOLTA DEPOIS DE UMA FERRAMENTA, o que ela trouxe é a última coisa da página (28/12: ficava no meio, e a página acabava em "o que eu quis: pesquisar" — ela continuava dali e repetia o aviso, com a resposta na mão)
    if not quis:
        quis = pensa(livro, corpo + '\n\n=== PRIMEIRO, QUERER ===', pede({k: F[k] for k in ('penso', 'gostei', 'importa', 'quero', 'porque', 'lembrar') if not (conversa and k == 'gostei')}), 560, solta=SOLTA)[0]
        quis['lembrou'] = list(busca(quis)) if busca else []
        if confere: quis['falta'] = confere(quis)   # ENTRE O PENSAR E O ESCOLHER, a leitura diz se o que ela pensou saber está escrito no que ela tem (sabe): antes de qualquer fala ser escrita
    buscar = bool(quis.get('falta')) and not ja_fiz and len(pode) > 1   # não está escrito, e ela ainda não foi buscar: falar não é escolha agora (a ferramenta que serve, ou subir); depois de buscar, conta o que veio
    if buscar: pode = {k: v for k, v in pode.items() if k != 'falar'}
    P = {'quero': F['quero']}
    if conversa: P['desenvolve'] = F['desenvolve']   # O QUERER SE DESENVOLVE ANTES DE FALAR (27/12): qual, e como começa. Queria a coisa, e na hora de falar vinha vazio: oferecia, ou copiava a fala de antes. O desenho já era assim: as partes pensadas antes da mão
    if conversa: P['lembro'] = {'type': 'array', 'minItems': 1, 'maxItems': 4, 'items': {'type': 'string', 'enum': [*map(str, range(1, (conta() if conta else 0) + 1)), *LEMBRADO]}}
    P['escolha'] = {'type': 'string', 'enum': list(pode)}   # só o que pode: a cerca é a lista
    if aulas: P['aula'] = {'type': 'string', 'enum': ['nenhuma', *aulas]}
    corpo += '\n\n=== AGORA, ESCOLHER ===\n\nO QUE EU PENSEI: %s\nO QUE EU QUIS: %s\nPOR QUÊ: %s\n\nFUI ME LEMBRAR DE: %s\n%s%s\n\nO QUE POSSO FAZER:\n%s' % (quis.get('penso') or 'nada', quis.get('quero'), quis.get('porque'), quis.get('lembrar') or 'nada', '\n'.join('- ' + x for x in quis['lembrou']) or '- não me lembrei de nada disso',
        '\n\nO QUE EU SEI FAZER E ME AJUDA AGORA:\n' + aprendi if aprendi else '', '\n'.join('%s — %s' % x for x in pode.items())) + ('\n\nISTO EU PENSEI, E NÃO ESTÁ ESCRITO NO QUE EU TENHO: "%s". Então eu não sei: vou buscar (QUANDO EU NÃO SEI).' % quis['falta'] if buscar else '') + feito
    r = pensa(livro, corpo, pede(P), 420 if conversa else 300, solta=SOLTA)[0]
    # UMA PERGUNTA, UMA RESPOSTA (dono 28/12 05:01: "esse o que você quer fazer está mal estruturado" · o desenho aprovado em 29/12 02:26): ESCOLHER é um pedido, e o que se escreve depois depende da escolha — a FALA inteira só quando
    # ela escolheu falar; com uma ferramenta, só o AVISO, curto; subindo ao motor, nada. Até aqui a fala inteira era pedida no mesmo formulário da escolha, qualquer que ela fosse: com uma ferramenta marcada, a resposta saía toda
    # "antes da ferramenta" e de novo depois (29/12 04:07 com desenhar, 06:09 e 06:10 com tela: dois parágrafos iguais)
    if conversa and r.get('escolha') != 'pedir ajuda':
        fala_ = r.get('escolha') == 'falar'; B = {'trama': F['trama'], 'promete': {'type': 'string', 'maxLength': 80}} if fala_ else {'com': {'type': 'string', 'maxLength': 160}, 'fala': {'type': 'string', 'maxLength': 140}}
        ja = corpo + '\n\n=== JÁ ESCOLHI ===\n\nO QUE EU QUERO AGORA: %s\nDESENVOLVI: %s\nESCOLHI: %s — %s\n\n' % (r.get('quero') or quis.get('quero'), r.get('desenvolve') or 'nada', r['escolha'], pode.get(r['escolha'], ''))
        # O TIPO DA FALA ESCOLHE O LIVRO (29/12): primeiro ela diz a FORMA do que vai escrever, numa leitura só e firme, entre a conversa e os livros curtos que já passaram na escola; depois escreve com o livro DESSE tipo
        # na frente, curto e de um assunto só, no formulário dele — a resposta é consequência do passo anterior, como na leitura (a aula da situação). Sem livro curto nenhum, é o livro grande, como sempre
        T = _tipos_de_fala() if fala_ else {}
        # A FORMA SE ENSINA COM EXEMPLOS (dono 29/12 22:40: "talvez o que você acrescentou ela já sabe" — o livro curto ensinava a montar as linhas, que o formulário já fazia; o passo onde ela errava, este,
        # era uma linha sem exemplo nenhum): a ordem ao pé da letra, e os pares pedido → forma que cada livro curto traz ("formas"), provados junto com ele
        tipo = 'conversa' if not [m for m in T if m != CONVERSA] else pensa('## O que fazer\n\nVocê já escolheu falar. Leia a última fala dele na CONVERSA. Marque em "forma" o nome de UMA linha desta lista:\n- conversa — a resposta é uma coisa só, um comentário, um agradecimento ou uma pergunta\n'
                           + '\n'.join('- %s — %s' % (m, a['quando']) for m, a in T.items() if m != CONVERSA) + '\n\n## Exemplos\n\n' + '\n'.join('Ele disse: "%s"\nforma: %s\n' % (x['pedido'], x['forma']) for a in T.values() for x in a.get('formas') or []),
                           ja + 'AGORA, A FORMA: marque "forma".', {'type': 'object', 'required': ['forma'], 'additionalProperties': False, 'properties': {'forma': {'type': 'string', 'enum': ['conversa', *(m for m in T if m != CONVERSA)]}}}, 30)[0].get('forma')   # (sem livro curto nenhum não há o que perguntar: é conversa)
        if tipo == 'conversa' and CONVERSA in T: tipo = CONVERSA   # a conversa tem o seu livro curto
        if isinstance(tipo, str) and tipo in T: r.update(forma=tipo, promete='nada', fala=cola((_em_frases if tipo == CONVERSA else _em_linhas)(pensa(T[tipo]['livro'] + '\n\n' + T[tipo]['pedido'], ja + 'AGORA, ENTREGAR: preencha o formulário, até o último item.', T[tipo]['formulario'], 1700, solta=T[tipo].get('solta', SOLTA))[0])))   # a soltura é da AULA do tipo (provada junto com o texto): uma lista tem forma certa, e pede menos sorteio que uma conversa
        else: r.update(pensa(livro, ja + (
            'AGORA, FALAR: escreva a "trama". Ele não leu o que você desenvolveu: o que é para ele ler vai INTEIRO nos "digo", até o fim.' if fala_ else 'AGORA, DUAS COISAS. Em "com": o que você ENTREGA à ferramenta "%s", inteiro e sozinho — ela não ouviu a conversa. Em "fala": O AVISO, UMA frase curta dizendo a ele o que você VAI FAZER. Você ainda não olhou: não adiante a resposta.' % r['escolha']), pede(B), 1700 if fala_ else 130, ve=_ao_escrever('Vontade', antes=antes), solta=SOLTA)[0])
    if str(r.get('quero') or '').strip(' ."').lower() in {*pode, 'falar', ''}: r.pop('quero', None)   # escreveu o nome da escolha no lugar do que quer (27/12, no PC: "quer: esperar"): vale o que quis no 1º tempo
    if conversa and 'forma' not in r: r['fala'] = cola(x['digo'] for x in r.get('trama') or []) if 'trama' in r else ' '.join(str(r.get('fala') or '').split())   # PENSAR E FALAR AO MESMO TEMPO (dono 27/12): cada pedaço de fala nasce do pensamento logo antes dele; ele só ouve o 'digo'
    return dict(quis, **r)


def aprendi(frase, pode, lembra=(), receita=''):
    """O QUE ELA APRENDEU, para a hora de querer (quer): o que a leitura desta fala lhe trouxe do que ela sabe fazer (a aula 'situacao', capítulo 4: _entende já a leu com ela) e as lembranças (bibliotecaria.lembrancas).
    receita = a ferramenta com que ela já aprendeu a resolver esta situação (a aula aprovada: resolve.passos). pode = o que ela pode agora: a ferramenta que já usou não volta. Conversa não traz ferramenta nenhuma: só as lembranças. Não ter ferramenta não é não poder (26/12: queria escrever a mensagem de Natal, e lhe chegava que quem escreve é outro)."""
    f = _desta(frase).get('leu') or {}; n = str(f.get('o_que_fazer') or ''); D = []
    if receita in pode: D.append('já aprendi a fazer isto: com "%s".' % receita)
    elif n in pode: D.append('ele %s: %s. Ao ouvir, a ferramenta que me pareceu servir foi "%s" (é uma primeira impressão: quem escolhe sou eu, olhando a lista).' % (f.get('ele'), f.get('acao'), n))   # A LEITURA É UMA DICA, E NÃO UMA CERTEZA (28/12: em 6 leituras, 2 apontaram errado; dita como certeza, ela a seguiu contra o que queria)
    elif n == _fonte().OUTRA and f.get('ele') != 'comentou': D.append('ele %s: %s. Ao ouvir, nenhuma ferramenta me pareceu servir (é uma primeira impressão: a lista do que eu posso está logo abaixo, e se uma delas serve, é ela). O que se faz com as minhas próprias palavras, ou já está em mim, eu mesma faço, inteiro, na minha fala; o que não está ao meu alcance, eu peço ajuda.' % (f.get('ele'), f.get('acao')))
    return '\n'.join('- ' + x for x in D + ['eu lembro: ' + x for x in lembra])


def caderno(ficha, fez, material, recado=False, porta=PORTA):
    """ELA ESCREVE NO CADERNO o que ficou do que fez → {'lapis': o que viu, 'tinta': o que ficou para ela} e, com recado (o pedido e a pergunta, que vão ao
    chat: 25/12), 'recado': como ela o diz ao dono. A aula: 'tempo-livre', o livro do caderno."""
    livro, forma = _capitulo('caderno')
    if recado: forma = dict(forma, required=forma['required'] + ['recado'], properties=dict(forma['properties'], recado={'type': 'string', 'maxLength': 300}))
    return usa(porta, prazo=PRAZO.get(DE_PE['camadas'], PRAZO[INTEIRO]))(livro, 'ESCREVER NO CADERNO\n\nQUEM EU SOU:\n%s\n\nO QUE FIZ: %s\n\nO QUE EU VI:\n%s' % (ficha, fez, material), forma, 700, solta=SOLTA)[0]


def respondeu(pedi, fio, fala, pedido=True, porta=PORTA):
    """O DONO RESPONDEU AO QUE ELA PEDIU, ou perguntou? (aprovado 25/12 04:22: ela anota no caderno) — lê o que ela pediu e a conversa até a última fala dele → 'sim' |
    'ainda não' | 'não' (o pedido) · 'respondeu' (a pergunta) · 'outra coisa' (ele falou de outro assunto, ou ainda não decidiu). A aula: 'resposta-do-dono'."""
    livro, forma = aula('resposta-do-dono')
    forma = dict(forma, properties=dict(forma['properties'], resposta={'type': 'string', 'enum': (['sim', 'ainda não', 'não'] if pedido else ['respondeu']) + ['outra coisa']}))   # só o que cabe: a um pedido, sim ou não; a uma pergunta, a resposta
    return usa(porta, prazo=PRAZO.get(DE_PE['camadas'], PRAZO[INTEIRO]))(livro, 'O ROBÔ %s: %s\n\n%s' % ('PEDIU' if pedido else 'PERGUNTOU', pedi, a_conversa(fala, fio, 'dono')), forma, 80)[0].get('resposta')


PASSA = ('Você passa um texto para o %s, simples e natural, como se fala no Paraguai. Diga exatamente o que está escrito: não acrescente, não tire, não explique, não resuma. "Senhor", quando é a quem se fala, '
         'vira "%s". Os nomes da Bíblia vão como se escrevem nessa língua (João = Juan, Zaqueu = Zaqueo). As marcas [1], [2]… ficam iguais, no mesmo lugar.')


@functools.lru_cache(maxsize=256)
def passa(texto, lingua='es', porta=PORTA):
    """O MESMO TEXTO NOUTRA LÍNGUA, sem mudar o que diz (a explicação da Elia está escrita em português, e ele fala com ela em espanhol: montada de novo, a resposta mudava) → o texto. As marcas vão como [1], [2]…"""
    nome, trato = {'es': ('espanhol', 'señor'), 'pt': ('português', 'senhor')}[lingua]
    return str(usa(porta, prazo=PRAZO.get(DE_PE['camadas'], PRAZO[INTEIRO]))(PASSA % (nome, trato), texto, {'type': 'object', 'required': ['texto'], 'additionalProperties': False, 'properties': {'texto': {'type': 'string'}}}, 900)[0].get('texto') or '').strip()


def desenha(ficha, quero, porque, ja, aconteceu='', aprendi='', lembrou='', porta=PORTA):
    """ELA DESENHA (dono 22/12 01:12 "desenhar e colorir" · 01:22 "Deixa ela fazer quando tem vontade"): o que quis → {'nome', 'partes': [{parte, forma,
    pontos, cor}]}, na ordem da mão. aprendi = o que as aulas de Artes ensinam · lembrou = o que ela foi lembrar disto, em palavras (com os pontos do desenho de antes ela o copiava: 9 borboletas iguais, 27/12). A aula: 'tempo-livre', o livro do desenho. É uma página grande: o prazo é maior que o da conversa."""
    livro, forma = _capitulo('desenho')
    return usa(porta, prazo=240)(livro, 'DESENHAR\n\nQUEM EU SOU:\n%s\n\nO QUE ACONTECEU: %s\n\nO QUE JÁ DESENHEI ANTES:\n%s\n\nO QUE EU APRENDI DE DESENHO:\n%s\n\nDO QUE EU ME LEMBREI:\n%s\n\nO QUE EU QUIS: %s\nPOR QUÊ: %s' % (ficha, aconteceu or '-', ja or 'nada ainda', aprendi or 'nada ainda', lembrou or 'nada: é a primeira vez', quero, porque), forma, 3000, solta=SOLTA)[0]


def _fonte():
    """a Fonte (as ferramentas de cada um e o que elas são), pelo endereço da casa"""
    sys.path.insert(0, casa.cerebro()); from fonte import ferramentas; return ferramentas


def _falou(mesa, nomes):
    """dos nomes que ele escreveu no "para", os que estão na mesa, na ordem da mesa"""
    return tuple(p for p in mesa if p in (nomes or []))


DO_FAZER = ('ele', 'acao', 'que_acao', 'a_linha', 'o_que_fazer')   # as linhas do formulário em que ele diz o que fazer com a fala (a aula 06 da situação): só com as ferramentas de quem responde na mesa
DA_FICHA = ('mais_proxima', 'assunto_da_candidata', 'mesmo_assunto', 'bate')   # e as em que diz qual das candidatas é a da fala: só quando a memória trouxe alguma


def _onde(anota, faz):
    """O QUE MAIS ELE ANOTA, e DEPOIS DE QUAL LINHA do formulário: a que o pedido diz (o 4º), ou a do que fazer. O que ele acabou de dizer é o que ele compara: a resposta do dono à pergunta da aula vai
    logo depois da interpretação, antes de ele escolher a situação e a ferramenta (26/12: work/esbocos/o-que-fazer/LEIA.md)"""
    return [(n, E, t, (mais or ('o_que_fazer' if faz else 'assunto_do_pedido',))[0]) for n, E, t, *mais in anota]


def forma_da_leitura(forma, candidatas, faz=(), mesa=(), anota=()):
    """O FORMULÁRIO DA LEITURA com o que ESTA fala permite, e nada mais — um lugar só, para a conversa e para a escola (treina.aula): os números das candidatas que existem · O QUE FAZER, com as
    saídas de quem responde (faz: fonte/ferramentas.saidas; sem elas, como sem candidata, as linhas não são pedidas) · com a mesa posta, PARA QUEM é a fala (dono 20/12), logo depois de interpretar, só com os nomes que
    estão nela · O QUE MAIS ELE ANOTA (anota: _onde) quando quem responde precisa saber (dono 25/12 20:43: "o intelecto da Stella já ENTENDE"), só com as saídas de cada linha (um número = as palavras dele, até essas letras; None = até 24)."""
    P = {}; anota = _onde(anota, faz)
    for c, x in forma['properties'].items():
        if c in DO_FAZER and not faz or c in DA_FICHA and not candidatas: continue
        P[c] = {'type': 'string', 'enum': [str(i + 1) for i in range(candidatas)]} if c == 'mais_proxima' else {'type': 'string', 'enum': list(faz)} if c == 'o_que_fazer' else x
        if c == 'interpretacao' and mesa: P['para'] = {'type': 'array', 'maxItems': len(mesa), 'items': {'type': 'string', 'enum': list(mesa)}}
        P.update((n, {'type': 'string', **({'enum': list(E)} if isinstance(E, tuple) else {'maxLength': E or 24})}) for n, E, _, onde in anota if onde == c)
    return dict(forma, properties=P, required=[k for k in P if k in forma['required'] or k == 'para' or k in [x[0] for x in anota]])


@functools.lru_cache(maxsize=256)
def _entende(frase, cands, quem_responde, fio, porta, mesa, quem, faz=(), anota=(), pensada=''):   # a mesma frase com as mesmas candidatas não é lida duas vezes (a memória pergunta mais de uma vez por mensagem)
    livro, forma = aula('situacao'); forma = forma_da_leitura(forma, len(cands), faz, mesa, anota)
    # NUMA MESA, TODA FALA LEVA O NOME DE QUEM DISSE, como num grupo (dono 29/12 06:23: "a estrutura de como se faz uma conversação… um grupo de WhatsApp" · "cada um conhece os outros mas sabe de si mesmo"): as de quem responde vinham como "robô" e as dos
    # outros com o nome. Medido no PC (29/12, work/esbocos/o-que-fazer/mede_para.py): com o Argus tendo falado uma vez, "Bom, muito bom" e "Gostei" iam para o Argus — o único NOME da conversa —, e "o que você acha do Argus?" também; com o nome dela nas falas dela, voltam para ela
    eu = next((m for m in mesa if m.lower() == str(quem_responde).split('\n')[0].strip().lower()), '')
    if eu: fio = tuple((eu if q == 'robô' else q, t) for q, t in fio)
    corpo = ('NA MESA: %s\n\n' % ', '.join(mesa) if mesa else '') + na_mesa(quem_responde) + a_conversa(frase, fio, quem) + '\n\nSITUAÇÕES CANDIDATAS:\n' + ('\n'.join('[%d] %s — %s' % (i + 1, n, a) for i, (n, a) in enumerate(cands)) or '(nenhuma)')
    corpo += ''.join('\n\nANOTE TAMBÉM "%s" (logo depois d%s %s): %s' % (n, 'a' if onde.endswith('cao') else 'o', onde, t) for n, _, t, onde in sorted(_onde(anota, faz), key=lambda x: [*forma['properties']].index(x[0])))
    # QUEM RESPONDE, CEDO (dono 21/12 01:39: "ele demora para mostrar quem está pensando"): o "para" é a 2ª linha da ficha — quem a conversa pôs
    # para ouvir (escada.escrevendo: a ponte) fica sabendo quando essa linha FECHA, não quando a ficha inteira volta. Uma vez por leitura.
    e_ = sys.modules.get('escada'); ouve = e_.ouvinte() if mesa and e_ else None; disse = []; t0_ = time.time()
    def ve(t):
        m = not disse and re.search(r'"para"\s*:\s*\[([^\]]*)\]', t)
        if m: disse.append(time.time() - t0_); ouve('para', _falou(mesa, re.findall(r'"([^"]*)"', m.group(1))))
    f, seg, _n, _t = usa(porta, prazo=PRAZO.get(DE_PE['camadas'], PRAZO[INTEIRO]))(livro, corpo, forma, 360 + sum(E // 2 for _, E, *_ in anota if isinstance(E, int)), forcas={'mais_proxima': r'\d'}, ve=ve if ouve else None)
    # ONDE FICA O TEMPO DA LEITURA (dono 29/12: o nome de quem responde tem de aparecer na hora): quando o nome saiu, e quanto o servidor levou
    # para LER o pedido e para ESCREVER a ficha (os tempos são dele) — vai na linha de sempre do registro (ultima)
    med = ' · '.join(x for x in ('o nome saiu aos %.1f s' % disse[0] if disse else '', 'ler o pedido %.1f s (%s pedaços)' % (_t['prompt_ms'] / 1000, _t.get('prompt_n', '?')) if _t.get('prompt_ms') is not None else '', 'escrever a ficha %.1f s (%s pedaços)' % (_t['predicted_ms'] / 1000, _t.get('predicted_n', '?')) if _t.get('predicted_ms') is not None else '') if x)
    f = _fonte().conclui(f, pensada); lembra('ler', frase, f, cands, quem_responde, quem, fio)   # cada leitura guarda o que ele pensou (uma vez: a mesma frase com a mesma mesa não é lida de novo)
    return f, seg, med


def gaveta(frase, candidatas, quem_responde='', porta=PORTA, teto=CANDIDATAS, fio=(), mesa=(), faz=(), anota=(), pensada='', *, quem):
    """A LEITURA DA FRASE: O QUE FAZER com ela (→ decidiu(): uma das saídas de `faz`, as de quem responde — fonte/ferramentas.saidas) e QUAL DAS CANDIDATAS é a situação dela
    → a posição da candidata (0…) · False · None. candidatas = [(o nome da situação, o assunto dela)]: as
    que a bibliotecária pôs na mesa (memoria/aprende._do_intelecto; até teto). quem_responde = a ficha do robô que vai responder, que ela traz
    completa (memoria/bibliotecaria.quem_responde): ele lê a frase já sabendo quem é (19/12). fio = as falas de antes desta conversa (bibliotecaria.fio):
    ele lê a conversa, não a frase solta. False = ele LEU e disse que nenhuma bate, ou ficou em
    DÚVIDA — a dúvida é DELE (19/12, um só): escreveu o número com certeza abaixo de DUVIDA; a escolhida e a outra que ele pesou saem em
    hesitou() — a frase SOBE (o mesmo False do monta). None = ele NÃO LEU (sem candidata, desligado, não respondeu a tempo): vale a reserva de
    quem chama (as palavras). O que aconteceu fica em ultima().
    mesa = os nomes de quem está na conversa (a conversa de mesa, 20/12; dono: "o intelecto é mais que suficiente para entender com quem eu
    estou falando" — nada de comando por palavra, "hey siri"): na MESMA leitura ele diz PARA QUEM é a fala → para_quem().
    anota = o que ele anota a mais nesta leitura, porque quem responde precisa saber: ((o campo, as saídas, o que é), …) → anotou(). pensada = a última fala do robô, se foi de quem pensa (_do_intelecto).
    quem = quem fala ('dono' · 'cliente', dito pela porta): vai escrito na conversa que ele lê (a_conversa)."""
    cands = tuple(tuple(c) for c in candidatas)[:teto]; mesa = tuple(mesa)
    u = _nova(frase)   # o que ele disse é desta leitura: o de antes não fica
    if not cands and not faz: u['ultima'] = 'o maior não leu: a memória não tem candidata'; return None
    if not vivo(porta, prazo=2): u['ultima'] = 'o maior não está ligado'; return None
    try: f, seg, u['medida'] = _entende(frase or '', cands, str(quem_responde or ''), tuple(tuple(x) for x in fio), porta, mesa, quem, tuple(faz), tuple(anota), pensada)
    except Exception as e: u['ultima'] = 'o maior não leu (%s: %s)' % (type(e).__name__, str(e)[:80]); return None
    u['leu'] = f
    if mesa: u['para'] = _falou(mesa, f.get('para'))   # a quem a pessoa fala, na ordem da mesa; () = ninguém em especial
    u['entendido'] = str(f.get('interpretacao') or '').strip()   # O QUE ELE ENTENDEU SEGUE PARA A MONTAGEM (dono 21/12 08:39: "é como se não interpretasse a própria frase que escreveu"). O que foi CONTADO não vem aqui: é da ficha (bibliotecaria.junta); na frente dela como "o que entendi", ela o devolvia ao dono em toda resposta (28/12)
    u['decidiu'] = f.get('o_que_fazer') if faz else None   # O QUE FAZER (dono 26/12 00:37): quem o faz é a conversa (vigia.atende), antes de qualquer fala
    pediu, acao = f.get('ele') in ('mandou', 'respondeu'), f.get('que_acao')
    u['mandou'] = None if not faz or pediu and acao == 'olhar' else pediu and acao in _fonte().ACAO
    u['anotou'] = {**{x[0]: f.get(x[0]) for x in anota}, **({'volta': 'a quem perguntou'} if f.get('volta') else {})}
    if f.get('assunto_do_pedido'): u['assunto'] = (' '.join(str(f['assunto_do_pedido']).split()), f.get('continua') != 'novo')   # O ASSUNTO DA CONVERSA e se a fala o continua (a aula 05: o fio é o assunto — dono 21/12 16:11–16:24)
    if not cands: u['ultima'] = 'o Intelecto leu, sem candidata da memória, em %.1f s ("%s")' % (seg, str(f.get('interpretacao'))[:80]); return None   # (o que fazer ele disse; qual ficha, as palavras)
    n = str(f.get('mais_proxima') or '')
    perto = cands[int(n) - 1][0] if n.isdigit() and 1 <= int(n) <= len(cands) else None
    if perto and f.get('bate') == 'sim':
        c = ((f.get('_forca') or {}).get('mais_proxima') or [None])[0]   # (a certeza do número, as alternativas que ele pesou) — None: não veio (o caminho pelo chat): a escolha vale como veio
        if c and c[0] < DUVIDA:   # ele mesmo pesou mais outra saída do que a que escreveu: é DÚVIDA dele — a memória não responde com esta ficha
            outra = max(((a, p) for a, p in c[1] if str(a) != n and (str(a) == '0' or (str(a).isdigit() and 1 <= int(a) <= len(cands)))), key=lambda x: x[1], default=(None, 0))[0]
            segunda = cands[int(outra) - 1][0] if outra not in (None, '0') else None
            u['hesitou'] = (int(n) - 1, int(outra) - 1) if segunda else (int(n) - 1,)   # a outra era "nenhuma": a dúvida é "esta ou nenhuma?"
            u['ultima'] = 'o Intelecto ficou em DÚVIDA: escolheu %s com certeza %.2f (abaixo de %.2f: ele pesou mais outra saída) — a outra: %s · em %.1f s ("%s")' % (perto, c[0], DUVIDA, segunda or 'nenhuma', seg, str(f.get('interpretacao'))[:80])
            return False
        u['ultima'] = 'o Intelecto leu %s%s em %.1f s (%s) ("%s")' % (perto, ', com a ficha de quem responde,' if quem_responde else '', seg, 'a certeza dele: %.2f' % c[0] if c else 'sem a certeza', str(f.get('interpretacao'))[:80]); return int(n) - 1
    u['ultima'] = 'o Intelecto: nenhuma das %d candidatas bate (a mais perto: %s) · em %.1f s ("%s")' % (len(cands), perto, seg, str(f.get('interpretacao', f))[:80])
    return False


# O MONTAR (parte 3 do plano; dono 15/12 11:56 "montar a fala como um quebra-cabeça com as peças da memória" · 16:50 "só monta quando achou as
# palavras; se não achou, subir"): com o MESMO livro e formulário da aula 'montar-frase'. A memória entrega a situação que ele leu e as
# respostas dela (as peças); ele devolve a fala montada — ou SUBIR (a memória não tem as palavras: a escada gera).
PECAS = 3   # quantas respostas da situação vão como peças (o que a aula e o lado a lado usam)


@functools.lru_cache(maxsize=256)
def _monta(frase, situacao, pecas, mais, quem_responde, fio, porta, quem, entendido=''):
    livro, forma = aula('montar-frase')
    # O QUE ELE ENTENDEU NA LEITURA VEM JUNTO (dono 21/12 08:39–08:43, a fala que cumpre o que entendeu): até aqui a montagem começava do zero,
    # só com a conversa e as peças, e ele escolhia a peça que soava como resposta — uma promessa — mesmo tendo entendido certo o pedido
    corpo = na_mesa(quem_responde) + a_conversa(frase, fio, quem) + ('\n\nO QUE VOCÊ ENTENDEU DA ÚLTIMA FALA (na leitura): %s' % entendido if entendido else '') + '\n\nMEMÓRIA:\n[1] situação: %s\n    respostas: %s' % (situacao, ' | '.join(pecas))
    corpo += ''.join('\n[%d] situação: saber-da-memoria-sobre-%s\n    respostas: %s' % (i + 2, n, ' | '.join(P)) for i, (n, P) in enumerate(mais))   # o saber que a bibliotecária trouxe (19/12)
    # A LÍNGUA DA PESSOA VAI ESCRITA (24/12): a ficha e o saber chegam em português, e a regra 3 da aula 11 (uma língua só) ficava sem o fato — quem reconhece a língua é porta.lingua
    lg = {'es': 'espanhol', 'pt': 'português'}.get(lingua(frase, fio))
    if lg: corpo += '\n\nLÍNGUA DA PESSOA: %s — a fala inteira sai em %s.' % (lg, lg)
    g, seg, _n, _t = usa(porta, prazo=PRAZO.get(DE_PE['camadas'], PRAZO[INTEIRO]))(livro, corpo, forma, 1100, ve=_ao_escrever('Memória', r'"serve"\s*:\s*"não"'))   # a fala tem o tamanho que o pedido precisa, até o balão (casa.BALAO; dono 21/12 22:25); vendo a escrita (ve), o prazo é de SILÊNCIO e não da resposta inteira: a lista comprida não é cortada por estar sendo escrita
    lembra('montar', frase, g, {'situacao': situacao, 'pecas': list(pecas), 'saber': [[n, list(P)] for n, P in mais]}, quem_responde, quem, fio)   # a montagem também guarda o que ele pensou: é nela que ele decide responder ou subir
    return g, seg


def monta(frase, situacao, respostas, mais=(), quem_responde='', porta=PORTA, fio=(), *, quem):
    """A FALA MONTADA com as respostas da situação (até PECAS) e com o que a ferramenta trouxe, quando ele disse na leitura que era ela (mais = [(o nome dela,
    [as peças])] — memoria/bibliotecaria.para_montar), sabendo QUEM FALA (quem = 'dono' · 'cliente', dito pela porta) e QUEM RESPONDE (quem_responde = a ficha do robô que vai responder,
    as regras dele, completa: memoria/bibliotecaria.quem_responde; '' = sem ficha, monta como "o robô") → (a fala, 'resposta' | 'pergunta') · False = SUBIR (nada na mesa
    responde: a escada gera) · None = o maior não está ligado ou não respondeu a tempo (vale o sorteio de sempre da memória). O QUE FAZER já foi dito antes dela (gaveta): aqui só se fala."""
    pecas = tuple(str(r).strip() for r in respostas if str(r).strip())[:PECAS]
    if not pecas or not vivo(porta, prazo=2): return None
    try: g, seg = _monta(frase or '', situacao, pecas, tuple((str(n), tuple(str(p) for p in P)) for n, P in mais), str(quem_responde or ''), tuple(tuple(x) for x in fio), porta, quem, entendeu(frase))
    except Exception as e: _MONTOU.diz = ' · não montou (%s: %s)' % (type(e).__name__, str(e)[:80]); return None
    fala = str(g.get('fala') or '').strip()
    if g.get('serve') == 'não' or g.get('tipo') == 'subir' or not fala:   # sem peça vale (aula 08, dono 21/12 20:33): a resposta que está na conversa sai com as palavras dele
        _MONTOU.diz = ' · montar: SUBIR em %.1f s ("%s")' % (seg, str(g.get('interpretacao', g))[:80]); return False
    promete = str(g.get('promete') or '').strip()
    if promete and promete.lower() != 'nada':   # A FALA QUE PROMETE O QUE NÃO RODOU NÃO SAI (dono 21/12 08:17: "NUNCA DIGA que vai verificar com palavras se
        # suas ações não irão fazer isso"): aqui nada é feito — só se monta a fala com o que já está na mesa. Quem diz o que a fala promete é ELE
        # (o campo "promete" da aula 07), não uma lista de palavras. Sobe: quem pensa faz, ou a cabeça
        _MONTOU.diz = ' · montar: a fala prometia "%s" sem nada rodar — SUBIR em %.1f s' % (promete[:60], seg); return False
    tipo = 'pergunta' if '?' in fala else 'resposta'   # a regra B do livro: o tipo acompanha a fala
    _MONTOU.diz = ' · montou (%s%s%s) em %.1f s' % (tipo, ', com a ficha de quem responde' if quem_responde else '', ', com o que veio de %s' % ', '.join(n for n, _ in mais) if mais else '', seg)
    return fala, tipo


def ultima():
    """o que o intelecto fez com a última frase (o registro da conversa: a prova na mesa mostra se foi ele ou as palavras)"""
    sys.path.insert(0, casa.memoria()); import bibliotecaria; u = _desta()   # o que ela trouxe vai na frente do que ele leu
    return bibliotecaria.ultima() + (u.get('ultima') or 'não leu') + (' [%s]' % u['medida'] if u.get('medida') else '') + (' · o que fazer: %s' % u['decidiu'] if u.get('decidiu') else '') + (' · a fala é para: %s' % (', '.join(u['para']) or 'ninguém em especial') if 'para' in u else '') + (' · o assunto: %s (%s)' % (u['assunto'][0], 'continua' if u['assunto'][1] else 'novo') if 'assunto' in u else '') + ''.join(' · %s: %s' % x for x in (u.get('anotou') or {}).items()) + getattr(_MONTOU, 'diz', '')


def para_quem():
    """A QUEM A PESSOA FALA na última frase lida com a mesa posta (gaveta(mesa=…)) → os nomes, na ordem da mesa; () = ninguém em especial;
    None = ele não leu com a mesa. Quem decide quem responde com isso é a memória (memoria/aprende.pela_mesa)."""
    return _desta().get('para')


def assunto(frase=None):
    """O ASSUNTO DA CONVERSA na última frase lida (a aula 05 da situação: o fio é o assunto, dono 21/12 16:11–16:24) → (o assunto, continua?)
    — continua = True: a fala segue o assunto de antes; False: abre um novo — ou None: ele não leu (frase = só se a última lida foi ESTA). Quem guarda o assunto junto da fala é o
    caderno da conversa (memoria/conversa.lembra, pelo caso); quem faz o fio com ele é a bibliotecária (memoria/bibliotecaria.fio)."""
    return _desta(frase).get('assunto')


def entendeu(frase):
    """O QUE ELE ENTENDEU desta frase na leitura, em uma frase, sabendo a conversa ("Quero" → "o dono quer ver o versículo que vem depois"), ou '' (ele não leu esta)."""
    return _desta(frase or '').get('entendido') or ''


def decidiu(frase):
    """O QUE ELE DISSE QUE SE FAZ com esta frase (dono 26/12 00:37): o nome de uma ferramenta de quem responde, 'conversar' ou 'outra coisa' (fonte/ferramentas.saidas) — ou None: ele não leu esta.
    Quem o junta com a marca da ficha é a memória (aprende.resolve_de); quem o faz é a conversa (pede_stella._segue_a_memoria e a montagem)."""
    return _desta(frase or '').get('decidiu')


def mandou(frase):
    """A PESSOA MANDOU FAZER alguma coisa com esta frase (também no "sim" ao que o robô ofereceu)? True · False = só conversa ou pergunta · None = pediu para olhar, ou ele não leu esta. Com isso a
    cabeça sabe se é trabalho ou conversa (central/trabalho._reparte)."""
    return _desta(frase or '').get('mandou')


def anotou(frase):
    """o que ele anotou a mais na leitura desta frase (gaveta: anota) → {o campo: a saída}, ou {} (ele não leu esta, ou nada mais foi pedido) · 'volta' = a fala volta a quem perguntou (ferramentas.conclui)."""
    return _desta(frase or '').get('anotou') or {}


def hesitou():
    """as candidatas da DÚVIDA dele na última frase — as posições delas na mesa da gaveta(): (a escolhida, a outra mais forte), ou só
    (a escolhida,) quando a outra opção era "nenhuma" ("é esta ou nenhuma?") — ou None: não houve dúvida. Quem sabe que fichas são é a
    memória, que pôs a mesa (memoria/aprende._do_intelecto → aprende.hesitou → quem pensa responde "qual" na mesma chamada, ou o Estuda)."""
    return _desta().get('hesitou')
