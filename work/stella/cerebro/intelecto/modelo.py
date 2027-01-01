"""UM MODELO SÓ, NA PLACA DO PC: o Intelecto é um programa do Windows (o llama-server) que lê uma página e preenche um formulário. Aqui ele é ligado, e aqui se fala com ele.

    usa() → anota(o livro, a página, o formulário) → o formulário preenchido. A escrita é travada no formulário desde a primeira letra: não sobra lugar para ele pensar fora dele
    quatro vagas guardam o que ele já leu, e cada livro grande tem a sua: assim ele só lê o que é novo
    quem o mantém de pé é o plantão (de_pe). Uma aula, uma prova, a segunda cadeira: usam o mesmo, ou ligam o seu e o desligam no fim (ligado)

É puro, sem nada treinado por cima (dono 17 e 30/12). É a primeira caixa da página "O INTELECTO · um modelo, um livro para cada trabalho" do circuito."""
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
import contextlib, json, math, os, re, subprocess, time, urllib.error, urllib.request
import aviso, no_windows

GERADOR = ('gemma-4-e4b', 'gemma-4-E4B_q4_0-it.gguf')    # o modelo: a pasta dele (os candidatos da escola do PC), e o arquivo
VISAO = 'mmproj-gemma-4-E4B-it-Q8_0.gguf'                # os olhos do mesmo modelo, ao lado dele (curtos.olha)
PORTA = 8137
INTEIRO, FORA = 99, 0           # quantas camadas vão à placa: todas (~1,4 s por leitura), ou nenhuma: fica no processador (~17 s). É o mesmo modelo, e a resposta é a mesma
PRAZO = {INTEIRO: 20, FORA: 30}      # segundos que a conversa espera por uma leitura
DE_PE = {'camadas': None}       # como o da conversa foi ligado (anota quem o liga, ou o confere)
MARCA = 'llama-server.exe*--port %d'      # como se acha, entre os programas do Windows, o que atende numa porta


def da_conversa(): return PRAZO.get(DE_PE['camadas'], PRAZO[INTEIRO])      # o prazo de uma leitura, do jeito que ele está de pé agora


# ── LIGAR E DESLIGAR ────────────────────────────────────────────────────────────────────────────

def liga(porta=PORTA, camadas=INTEIRO, visao=False):
    """→ (o programa, o registro dele), sem esperar carregar (quem liga espera: vivo). As vagas ele abre sozinho: pedi-las pelo nome ("-np") faz ele repartir o contexto entre elas, e toda
    leitura grande voltava com erro (29/12). Os olhos só vão com quem os pede"""
    exe = casa.pc_ferramenta('intelecto', 'llama-cpp', 'llama-server.exe'); pasta = casa.pc_escola('candidatos', GERADOR[0], materia='intelecto'); win = no_windows.caminho
    registro = open(os.path.join(pasta, 'llama-server.log' if porta == PORTA else 'llama-server-%d.log' % porta), 'w', encoding='utf-8')
    olhos = ['--mmproj', win(os.path.join(pasta, VISAO))] if visao and os.path.isfile(os.path.join(pasta, VISAO)) else []
    p = subprocess.Popen([exe, '-m', win(os.path.join(pasta, GERADOR[1])), *olhos, '-ngl', str(camadas), '-c', '24576', '--host', '127.0.0.1', '--port', str(porta), '--no-webui', '--reasoning', 'off'], stdout=registro, stderr=subprocess.STDOUT)
    return aviso.acorda_quando_sair(p), registro      # caiu: o plantão acorda, e liga de novo


def desliga(porta=PORTA):
    """o que atende nesta porta sai de verdade: o programa é do Windows, e fechar só o que o Ubuntu abriu o deixa de pé"""
    try:
        for p in no_windows.processos(MARCA % porta): no_windows.desliga(p)
    except Exception: pass


def vivo(porta=PORTA, prazo=5):
    """◇ há um de pé nesta porta? OCUPADO NÃO É DESLIGADO (dono 28/12): quem demora, ou diz que não tem vaga, atende em seguida. Carregando ainda não é de pé"""
    try: return _pede(porta, '/health', prazo=prazo).get('status') == 'ok'
    except urllib.error.HTTPError as e: return 'loading' not in e.read().decode('utf-8', 'replace').lower()
    except Exception as e: return isinstance(e, TimeoutError) or isinstance(getattr(e, 'reason', None), TimeoutError)


def _comando(porta):
    try: return no_windows.comandos(MARCA % porta) or ''
    except Exception: return ''


def camadas(porta=PORTA):
    """quantas camadas o que está de pé tem na placa, lido do comando com que foi ligado; ou None"""
    m = re.search(r'-ngl (\d+)', _comando(porta)); return int(m.group(1)) if m else None


def de_outro_jeito(porta=PORTA):
    """◇ foi ligado de um jeito que o da conversa não pode ter? (com as vagas pedidas pelo nome, ou com os olhos)"""
    c = _comando(porta); return ' -np ' in c or '--mmproj' in c


def placa():
    """a memória da placa em uso agora (MiB)"""
    try: return subprocess.run(['nvidia-smi', '--query-gpu=memory.used', '--format=csv,noheader,nounits'], capture_output=True, text=True, timeout=10).stdout.strip()
    except Exception: return '?'


@contextlib.contextmanager
def ligado(log=print, porta=PORTA, camadas=INTEIRO):
    """O INTELECTO PARA UM TRABALHO → anota (usa). O que já está de pé nesta porta serve, e fica como estava; sem ele, liga um, espera carregar, e desliga no fim"""
    if vivo(porta): log('o Intelecto já estava ligado na porta %d: uso o mesmo · a placa: %s MiB' % (porta, placa())); yield usa(porta); return
    antes = placa(); p, registro = liga(porta, camadas); fim = time.time() + 240
    try:
        while not vivo(porta):
            if p.poll() is not None or time.time() > fim: raise RuntimeError('o Intelecto não ligou (ver %s)' % registro.name)
            time.sleep(2)
        log('o Intelecto ligou · a placa: %s MiB antes → %s MiB com ele' % (antes, placa())); yield usa(porta)
    finally:
        p.terminate()
        try: p.wait(20)
        except Exception: p.kill()
        desliga(porta); registro.close()


# ── PEDIR UMA LEITURA ───────────────────────────────────────────────────────────────────────────

VAGAS = 4
_VAGA = {}                      # o livro → a vaga dele


def _vaga(livro):
    """CADA LIVRO GRANDE NA SUA VAGA, na ordem em que chegam (sozinho, ele punha cada pedido na mais antiga, e o livro maior era relido a cada fala). Os pequenos dividem a última"""
    if len(livro) < 8000: return VAGAS - 1
    k = livro[:400]
    if k not in _VAGA and len(_VAGA) < VAGAS - 1: _VAGA[k] = len(_VAGA)
    return _VAGA.get(k, VAGAS - 1)


def usa(porta=PORTA, prazo=120):
    """→ anota(livro, página, formulário, teto de pedaços, …) → (o formulário preenchido, os segundos, os pedaços escritos, os tempos do servidor)

    forcas = {um campo: o molde do valor}: de que se quer a CERTEZA (forca): vem em '_forca' · ve = quem vê a resposta enquanto ela é escrita · solta = quanto ele varia: 0 = sempre a mais
    provável, para ler"""
    def anota(livro, pagina, forma, teto=120, forcas=None, ve=None, solta=0):
        t0 = time.time(); M = [{'role': 'system', 'content': livro}, {'role': 'user', 'content': pagina}]; C = {'temperature': solta, 'cache_prompt': True, 'id_slot': _vaga(livro)}; mais = {}
        try:
            r = _completa(porta, dict(C, prompt=_pede(porta, '/apply-template', {'messages': M}, prazo)['prompt'], json_schema=forma, n_predict=teto, **({'n_probs': 5} if forcas else {})), prazo, ve); txt, n = r.get('content') or '', r.get('tokens_predicted')
            F = {c: x for c, x in ((c, forca(r, c, v)) for c, v in (forcas or {}).items()) if x}
            if F: mais['_forca'] = F
        except (urllib.error.URLError, KeyError, ValueError) as e:       # este caminho não existe nesta versão do programa: pelo chat, e fica anotado
            r = _pede(porta, '/v1/chat/completions', dict(C, messages=M, max_tokens=teto, response_format={'type': 'json_schema', 'schema': forma}, chat_template_kwargs={'enable_thinking': False}), prazo); m = r['choices'][0]['message']
            txt, n = m.get('content') or '', (r.get('usage') or {}).get('completion_tokens'); mais['pelo_chat'] = '%s: %s' % (type(e).__name__, e)
            if m.get('reasoning_content'): mais['pensou'] = str(m['reasoning_content'])[:3000]
        try: f = json.loads(txt[txt.find('{'):txt.rfind('}') + 1])
        except ValueError: f = {'ilegivel': txt[:200]}
        return dict(f, **mais), round(time.time() - t0, 3), n, r.get('timings') or {}
    return anota


def _completa(porta, corpo, prazo, ve):
    """A MESA DELE CHEIA (erro 500: as leituras feitas ao mesmo tempo passam do que ele segura de uma vez): espera uma acabar e tenta de novo, em vez de se perder"""
    for vez in range(4):
        try: return _pede(porta, '/completion', corpo, prazo, ve)
        except urllib.error.HTTPError as e:
            if e.code != 500 or vez == 3: raise
            time.sleep(1.2)


def _pede(porta, caminho, corpo=None, prazo=120, ve=None):
    """ve(o texto até aqui): o pedido volta aos pedaços, e no fim montado, igual ao de uma vez só"""
    r = urllib.request.Request('http://127.0.0.1:%d%s' % (porta, caminho), data=json.dumps(dict(corpo, stream=True) if ve else corpo).encode() if corpo else None, headers={'content-type': 'application/json'})
    h = urllib.request.urlopen(r, timeout=prazo)
    if not ve: return json.loads(h.read())
    txt, forcas, fim = '', [], {}
    for l in h:      # um pedaço por linha "data: {…}"; o último traz os tempos
        l = l.decode('utf-8', 'replace').strip()
        if not l.startswith('data:') or l[5:].strip() == '[DONE]': continue
        fim = json.loads(l[5:]); txt += fim.get('content') or ''; forcas += fim.get('completion_probabilities') or []; ve(txt)
    return dict(fim, content=txt, **({'completion_probabilities': forcas} if forcas else {}))


def forca(r, campo, valor):
    """A CERTEZA (0 a 1) com que ele escreveu o valor de um campo, e as alternativas que pesou ali, de cada vez que o campo foi escrito → [(a certeza, [(a alternativa, a certeza dela)])];
    [] = não veio (pelo chat), ou o campo não foi escrito. r = a resposta do servidor, em qualquer dos formatos dele"""
    F, escrito, alvo = [], '', r'"%s"\s*:\s*"%s' % (campo, valor); quantas = lambda: len(re.findall(alvo, escrito))
    for x in r.get('completion_probabilities') or []:
        A = [(a.get('token', a.get('tok_str')), a['prob'] if 'prob' in a else math.exp(a['logprob'])) for a in x.get('top_probs') or x.get('top_logprobs') or x.get('probs') or [] if 'prob' in a or 'logprob' in a]
        t = x.get('token', x.get('content')); p = x['prob'] if 'prob' in x else math.exp(x['logprob']) if 'logprob' in x else dict(A).get(t); antes = quantas(); escrito += t or ''
        if quantas() > antes and p is not None: F.append((p, A))
    return F
