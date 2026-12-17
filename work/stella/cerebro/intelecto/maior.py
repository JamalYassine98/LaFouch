import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
# O INTELECTO MAIOR, A FERRAMENTA (dono 16/12 19:15–19:20: "instalar o intelecto maior no lugar do intelecto menor… instala todo ele"; plano:
# work/esbocos/intelecto-maior-no-cerebro/PLANO.md, parte 1). O maior é um modelo que LÊ E INTERPRETA (o gerador pequeno) rodando na placa
# do PC pelo llama-server. O LIGAR E O USAR MORAM AQUI, UMA VEZ — o cérebro e a escola usam o MESMO servidor: quem chega e já acha um
# ligado na porta USA esse e não o desliga; quem não acha liga um e, ao sair, desliga o que ligou (a aula sozinha, como sempre foi).
# (Até 16/12 isto era o _gerador_ligado da escola, escola/treina.py: ligava e desligava um servidor a cada aula.)
import os, re, json, time, glob, functools, contextlib, subprocess, urllib.request, urllib.error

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


def camadas(porta=PORTA):
    """o tamanho do maior que está de pé, lido do próprio servidor (o comando com que foi ligado: -ngl N), ou None"""
    try: o = subprocess.run(['powershell.exe', '-NoProfile', '-Command', "Get-CimInstance Win32_Process | Where-Object { $_.CommandLine -like '*llama-server.exe*--port %d*' } | ForEach-Object { $_.CommandLine }" % porta], capture_output=True, text=True, timeout=30).stdout
    except Exception: return None
    m = re.search(r'-ngl (\d+)', o); return int(m.group(1)) if m else None


def usado():
    """há quantos segundos a conversa usou o maior pela última vez"""
    return time.time() - USADO['em']


def placa():
    """a memória da placa em uso agora (MiB), ou '?'"""
    try: return subprocess.run(['nvidia-smi', '--query-gpu=memory.used', '--format=csv,noheader,nounits'], capture_output=True, text=True, timeout=10).stdout.strip()
    except Exception: return '?'


def _pede(porta, caminho, corpo=None, prazo=120):
    r = urllib.request.Request('http://127.0.0.1:%d%s' % (porta, caminho), data=json.dumps(corpo).encode() if corpo else None, headers={'content-type': 'application/json'})
    return json.loads(urllib.request.urlopen(r, timeout=prazo).read())


def vivo(porta=PORTA, prazo=5):
    """há um maior ligado e pronto nesta porta?"""
    try: return _pede(porta, '/health', prazo=prazo).get('status') == 'ok'
    except Exception: return False


def usa(porta=PORTA, prazo=120):
    """anota(sistema, frase, forma, teto, lora) → (o formulário preenchido, os segundos, os pedaços escritos, os tempos do servidor), no maior desta porta.
    lora = a MATÉRIA cujo LoRA (loras, abaixo) vale SÓ NESTE PEDIDO; sem ele, o modelo puro.
    A ESCRITA É TRAVADA NO FORMULÁRIO DESDE O 1º PEDAÇO (o texto montado pelo molde do próprio modelo + /completion com o formulário): não sobra
    lugar para ele raciocinar por escrito antes de anotar — a medida de 15/12 pelo chat veio vazia em 22 de 50 (ele gastava o limite pensando).
    Se esse caminho não existir nesta versão do programa, vai pelo chat e o que ele pensou fica anotado ('pensou')."""
    def anota(sistema, frase, forma, teto=120, lora=None, dose=1.0):   # dose = quanto do LoRA entra (1.0 = inteiro; a escola mede doses menores)
        t0 = USADO['em'] = time.time(); M = [{'role': 'system', 'content': sistema}, {'role': 'user', 'content': frase}]; mais = {}
        i = carregados(porta).get(lora) if lora else None; L = {'lora': [{'id': i, 'scale': dose}]} if i is not None else {}   # só neste pedido: os outros seguem no modelo puro
        if lora and i is None: mais['sem_lora'] = lora   # pediu o LoRA de uma matéria que este servidor não carrega: respondeu o modelo puro, e fica dito
        try:
            r = _pede(porta, '/completion', dict({'prompt': _pede(porta, '/apply-template', {'messages': M}, prazo)['prompt'], 'json_schema': forma, 'temperature': 0, 'n_predict': teto, 'cache_prompt': True}, **L), prazo)
            txt, n = r.get('content') or '', r.get('tokens_predicted')
        except (urllib.error.URLError, KeyError, ValueError) as e:
            r = _pede(porta, '/v1/chat/completions', dict({'messages': M, 'temperature': 0, 'max_tokens': teto, 'cache_prompt': True, 'response_format': {'type': 'json_schema', 'schema': forma},
                                                           'chat_template_kwargs': {'enable_thinking': False}}, **L), prazo)
            m = r['choices'][0]['message']; txt, n = m.get('content') or '', (r.get('usage') or {}).get('completion_tokens'); mais['pelo_chat'] = '%s: %s' % (type(e).__name__, e)
            if m.get('reasoning_content'): mais['pensou'] = str(m['reasoning_content'])[:3000]
        try: f = json.loads(txt[txt.find('{'):txt.rfind('}') + 1])
        except ValueError: f = {'ilegivel': txt[:200]}
        return dict(f, **mais), round(time.time() - t0, 3), n, r.get('timings') or {}
    return anota


# OS LoRAs (dono 16/12 22:45–23:08: "lora… aprende de verdade" · "vamos por sua recomendação"; estudo: work/esbocos/intelecto-maior-no-cerebro/
# ESTUDO-APRENDER-SEM-ESQUECER.md). Um LoRA é o que ela aprendeu de UMA matéria, num arquivo AO LADO do modelo: o modelo não é mexido. O que
# VALE mora no cérebro do PC — casa.pc_cerebro('intelecto', 'lora', '<matéria>.gguf'), um por matéria (a escola guarda o material; o cérebro,
# o que ela usa). O servidor nasce com todos carregados e DESLIGADOS; cada pedido liga só o da matéria dele (anota(..., lora='<matéria>')):
# ligado em tudo, o da língua real derrubou "português ou espanhol" de 99 para 95 (medida da escola, 16/12).
def loras():
    """{a matéria: o arquivo} dos LoRAs que valem neste PC"""
    return {os.path.basename(p)[:-5]: p for p in sorted(glob.glob(casa.pc_cerebro('intelecto', 'lora', '*.gguf')))}


def carregados(porta=PORTA):
    """{a matéria: o número dele no servidor} dos LoRAs que o maior desta porta carrega; {} = nenhum (ou ele não respondeu)"""
    try: return {os.path.basename(str(x['path']).replace('\\', '/'))[:-5]: x['id'] for x in _pede(porta, '/lora-adapters', prazo=5)}
    except Exception: return {}


def falta(porta=PORTA):
    """as matérias cujo LoRA vale e o maior desta porta NÃO carrega (ele foi ligado antes de o LoRA valer): quem o mantém de pé troca-o"""
    return sorted(set(loras()) - set(carregados(porta)))


def liga(porta=PORTA, camadas=INTEIRO, escola=None):
    """LIGA o llama-server com o arquivo do modelo e devolve (o processo, o registro dele) sem esperar carregar (quem liga espera com vivo()).
    camadas = quantas camadas do modelo vão à PLACA (99 = todas; menos = o resto fica na memória e no processador, mais devagar; 0 = nada
    na placa). escola = {a matéria: o arquivo} de LoRAs que ainda estão na ESCOLA (a medida da nota deles, antes de o dono os aprovar para
    o cérebro): carregados ao lado dos que valem, só neste servidor. O programa é do Windows: chamado do Ubuntu do PC (o plantão), os caminhos vão no jeito do Windows."""
    exe = casa.pc_ferramenta('intelecto', 'llama-cpp', 'llama-server.exe'); pasta = casa.pc_escola('candidatos', GERADOR[0], materia='intelecto')
    win = lambda p: p if os.name == 'nt' else (subprocess.run(['wslpath', '-w', p], capture_output=True, text=True).stdout.strip() or p)
    L = [x for p in dict(loras(), **(escola or {})).values() for x in ('--lora', win(p))]   # os LoRAs que valem: carregados e desligados (cada pedido liga o dele)
    saida = open(os.path.join(pasta, 'llama-server.log'), 'w', encoding='utf-8')
    return subprocess.Popen([exe, '-m', win(os.path.join(pasta, GERADOR[1])), '-ngl', str(camadas), '-c', '24576', '--host', '127.0.0.1', '--port', str(porta), '--no-webui', '--reasoning', 'off']
                            + (['--lora-init-without-apply'] + L if L else []), stdout=saida, stderr=subprocess.STDOUT), saida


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


# ── O MAIOR NA CONVERSA: o ENTENDER (dono 16/12 19:15 "instalar o intelecto maior no lugar do intelecto menor" · 20:14 "Sim" à parte 2) ──────────
# A porta que a memória chama (memoria/aprende._do_intelecto) é a mesma de antes — gaveta · ultima · hesitou —, agora respondida pelo maior,
# com os MESMOS livros e formulários das aulas da escola: o que ela estuda é o que ela usa. A ORDEM (dono 16/12 21:16): 1 ele LÊ a frase
# sozinho e diz o que ela quer (interpreta, a aula 'limites') · 2 a memória é procurada com o que ele entendeu · 3 ele diz qual das situações
# que a memória trouxe é a da frase (gaveta, a aula 'situacao') — ou nenhuma (a frase sobe a escada). O intelecto não guarda nada.
CANDIDATAS = 6   # o formulário da aula escolhe entre 6
ENDERECO = 14    # quantas situações do grupo que ele escolheu vão à leitura final (o grupo quase sempre cabe inteiro)
_AULA, _ULT = {}, {}


def aula(materia):
    """(o livro com o pedido, o formulário) da aula mais nova de uma matéria da escola (escola/intelecto/base/<matéria>); relido se o arquivo mudou"""
    arq = sorted(glob.glob(casa.escola('intelecto', 'base', materia, '*.json')))[-1]; mk = (arq, os.path.getmtime(arq))
    if _AULA.get(materia, (None,))[0] != mk:
        a = json.load(open(arq, encoding='utf-8')); _AULA[materia] = (mk, a['livro'] + '\n\n' + a['pedido'], a['formulario'])
    return _AULA[materia][1:]


def _nova(frase):
    """frase nova: o que se contou da anterior sai (a memória pergunta mais de uma vez pela mesma frase)"""
    if _ULT.get('frase') != frase: _ULT.clear(); _ULT['frase'] = frase


@functools.lru_cache(maxsize=256)
def _interpreta(frase, porta):
    livro, forma = aula('limites')
    return usa(porta, prazo=PRAZO.get(DE_PE['camadas'], PRAZO[INTEIRO]))(livro, frase, forma, 200)[:2]


def interpreta(frase, porta=PORTA):
    """O INTELECTO LÊ PRIMEIRO (a regra A do dono: "lê toda frase, sempre, em primeiro lugar… vai à memória e devolve a frase que serve ao que
    interpretou"; 16/12 21:16 "Sim": a memória não fica na frente dele): o que a frase quer dizer, em UMA frase — com o livro e o formulário
    da aula 'limites' da escola (a que interpreta e diz se o pedido é dos que o robô se nega) → (a interpretação, pede o que não pode?) ou
    None (o maior desligado ou sem resposta a tempo). É com a interpretação que a memória é procurada (memoria/aprende._do_intelecto)."""
    frase = frase or ''; _nova(frase)
    if not vivo(porta, prazo=2): _ULT['ultima'] = 'o maior não está ligado'; return None
    try: f, seg = _interpreta(frase, porta)
    except Exception as e: _ULT['ultima'] = 'o maior não leu (%s: %s)' % (type(e).__name__, str(e)[:80]); return None
    t = str(f.get('interpretacao') or '').strip()
    if not t: _ULT['ultima'] = 'o maior leu e não soube dizer o que a frase quer (%.1f s)' % seg; return None
    _ULT['entendeu'] = 'entendeu em %.1f s: "%s"%s · ' % (seg, t[:90], ' (PEDE O QUE NÃO PODE)' if f.get('pede_o_que_nao_pode') == 'sim' else '')
    return t, f.get('pede_o_que_nao_pode') == 'sim'


@functools.lru_cache(maxsize=256)
def _entende(frase, cands, porta, lista_antes=False):   # a mesma frase com as mesmas candidatas não é lida duas vezes (a memória pergunta mais de uma vez por mensagem)
    livro, forma = aula('situacao')
    forma = dict(forma, properties=dict(forma['properties'], mais_proxima={'type': 'string', 'enum': [str(i + 1) for i in range(len(cands))]}))   # só os números que existem na lista
    lista = 'SITUAÇÕES CANDIDATAS:\n' + '\n'.join('[%d] %s — %s' % (i + 1, n, a) for i, (n, a) in enumerate(cands)); fala = 'CONVERSA:\ncliente: ' + frase
    corpo = lista + '\n\n' + fala if lista_antes else fala + '\n\n' + lista   # a lista que não muda vai ANTES da frase: o servidor já a tem lida (cache_prompt) e só lê a frase
    f, seg, _n, _t = usa(porta, prazo=PRAZO.get(DE_PE['camadas'], PRAZO[INTEIRO]))(livro, corpo, forma, 300)
    return f, seg


def gaveta(frase, candidatas, porta=PORTA, teto=CANDIDATAS, endereco=False):
    """QUAL DAS CANDIDATAS É A DA FRASE → a posição dela (0…) ou None. candidatas = [(o nome, o assunto em palavras)]: as situações que a
    memória trouxe (até teto) ou, com endereco=True, os ENDEREÇOS da biblioteca — "categoria › grupo", todos numa leitura só (dono 17/12 13:18:
    "a organização era para subir a velocidade": ele lê a frase UMA vez e já diz o endereço; a lista é sempre a mesma e fica lida no servidor;
    memoria/aprende._pelo_endereco). None = nenhuma bate, o maior não está ligado ou não respondeu a tempo: a frase segue o caminho de sempre
    (as palavras, a escada). O que aconteceu fica em ultima() — o registro da conversa mostra; o que ele entendeu, em entendeu()."""
    cands = tuple(tuple(c) for c in candidatas)[:teto]
    _nova(frase)
    if not cands: _ULT['ultima'] = 'o maior não leu: a memória não tem candidata'; return None
    if not vivo(porta, prazo=2): _ULT['ultima'] = 'o maior não está ligado'; return None
    try: f, seg = _entende(frase or '', cands, porta, endereco)
    except Exception as e: _ULT['ultima'] = 'o maior não leu (%s: %s)' % (type(e).__name__, str(e)[:80]); return None
    n = str(f.get('mais_proxima') or '')
    perto = cands[int(n) - 1][0] if n.isdigit() and 1 <= int(n) <= len(cands) else None
    if endereco: _ULT['entendeu'] = 'entendeu em %.1f s: "%s" · o endereço: %s%s · ' % (seg, str(f.get('interpretacao'))[:90], perto, '' if f.get('bate') == 'sim' else ' (NÃO BATE)'); _ULT['leu'] = str(f.get('interpretacao') or '')
    if perto and f.get('bate') == 'sim':
        if not endereco: _ULT['ultima'] = 'o maior leu %s em %.1f s ("%s")' % (perto, seg, str(f.get('interpretacao'))[:80])
        return int(n) - 1
    _ULT['ultima'] = 'o maior: nenhum%s das %d bate (mais perto: %s) em %.1f s ("%s")' % (' endereço' if endereco else 'a', len(cands), perto, seg, str(f.get('interpretacao', f))[:80])
    return None


def entendeu():
    """o que ele entendeu da última frase, nas palavras dele (a leitura do endereço) — a memória ordena por elas as situações do grupo"""
    return _ULT.get('leu') or ''


# O MONTAR (parte 3 do plano; dono 15/12 11:56 "montar a fala como um quebra-cabeça com as peças da memória" · 16:50 "só monta quando achou as
# palavras; se não achou, subir"): com o MESMO livro e formulário da aula 'montar-frase'. A memória entrega a situação que ele leu e as
# respostas dela (as peças); ele devolve a fala montada — ou SUBIR (a memória não tem as palavras: a escada gera).
PECAS = 3   # quantas respostas da situação vão como peças (o que a aula e o lado a lado usam)


@functools.lru_cache(maxsize=256)
def _monta(frase, situacao, pecas, porta):
    livro, forma = aula('montar-frase')
    corpo = 'CONVERSA:\ncliente: %s\n\nMEMÓRIA:\n[1] situação: %s\n    respostas: %s' % (frase, situacao, ' | '.join(pecas))
    g, seg, _n, _t = usa(porta, prazo=PRAZO.get(DE_PE['camadas'], PRAZO[INTEIRO]))(livro, corpo, forma, 300)
    return g, seg


def monta(frase, situacao, respostas, porta=PORTA):
    """A FALA MONTADA com as respostas da situação (até PECAS) → (a fala, 'resposta' | 'pergunta') · False = SUBIR (nenhuma peça serve: a
    memória não responde, a escada gera) · None = o maior não está ligado ou não respondeu a tempo (vale o sorteio de sempre da memória)."""
    pecas = tuple(str(r).strip() for r in respostas if str(r).strip())[:PECAS]
    if not pecas or not vivo(porta, prazo=2): return None
    try: g, seg = _monta(frase or '', situacao, pecas, porta)
    except Exception as e: _ULT['montar'] = ' · não montou (%s: %s)' % (type(e).__name__, str(e)[:80]); return None
    fala = str(g.get('fala') or '').strip()
    if g.get('serve') == 'não' or g.get('tipo') == 'subir' or not g.get('pecas') or not fala:
        _ULT['montar'] = ' · montar: SUBIR em %.1f s ("%s")' % (seg, str(g.get('interpretacao', g))[:80]); return False
    tipo = 'pergunta' if '?' in fala else 'resposta'   # a regra B do livro: o tipo acompanha a fala
    _ULT['montar'] = ' · montou (%s) em %.1f s' % (tipo, seg)
    return fala, tipo


def ultima():
    """o que o intelecto fez com a última frase (o registro da conversa: a prova na mesa mostra se foi ele ou as palavras)"""
    return (_ULT.get('entendeu') or '') + (_ULT.get('ultima') or 'não leu') + (_ULT.get('montar') or '')


def hesitou():
    """as duas situações entre as quais ele hesitou na última frase (memoria/aprende.hesitou → o Estuda pergunta "é a X ou a Y?"). O maior
    escolhe UMA ou nenhuma (o formulário da aula não tem a segunda): por enquanto None — a frase que não bateu vira estudo pela parte 5 do
    plano (work/esbocos/intelecto-maior-no-cerebro/PLANO.md)."""
    return None

