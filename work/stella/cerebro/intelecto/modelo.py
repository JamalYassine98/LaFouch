"""UM MODELO SÓ, NA PLACA DO PC: o Intelecto é um programa do Windows (o llama-server) que lê uma página, olha as fotos dela, e preenche um formulário. Aqui ele é ligado, e aqui se fala com ele.

    usa() → anota(o livro, a página, o formulário, as fotos) → ABRE O LIVRO (abre) → LÊ A PÁGINA, na vaga em que ele está aberto → o formulário preenchido. A escrita é travada no formulário desde a primeira
    letra: não sobra lugar para ele pensar fora dele
    cada livro é lido uma vez só: o que o servidor já leu fica na RAM do PC, e qualquer vaga o traz de volta
    três leituras ao mesmo tempo, num contexto só; quem chega depois espera na fila do servidor
    quem o mantém de pé é o plantão (de_pe). Uma aula, uma prova: usam o mesmo, ou ligam o seu e o desligam no fim (ligado)
    A SEGUNDA CADEIRA é ele outra vez, na RAM e no processador, para a arrumação: fica pronta (a_segunda), e cede os núcleos enquanto a conversa busca na memória (a_conversa_busca)

É puro, sem nada treinado por cima (dono 17 e 30/12). É a caixa UM MODELO SÓ, NA PLACA DO PC da página "O INTELECTO · ele ouve" do circuito; os olhos dele são a caixa A LUPA da página "A VISÃO"."""
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
import collections, contextlib, json, math, os, re, subprocess, threading, time, urllib.error, urllib.request
import aviso, no_windows

GERADOR = ('gemma-4-e4b', 'gemma-4-E4B_q4_0-it.gguf')    # o modelo: a pasta dele (os candidatos da escola do PC), e o arquivo
VISAO = 'mmproj-gemma-4-E4B-it-Q8_0.gguf'                # os olhos do mesmo modelo, ao lado dele
PORTA = 8137
SEGUNDA = PORTA + 2             # a porta da segunda cadeira
CEDE = 2                        # em quantos dos oito núcleos ela trabalha enquanto a bibliotecária busca; acabou a busca, volta a todos
INTEIRO, FORA = 99, 0           # quantas camadas vão à placa: todas, ou nenhuma (fica no processador, muito mais devagar). É o mesmo modelo, e a resposta é a mesma
VAGAS, CABE = 4, 49152          # quantas leituras ao mesmo tempo · quantos pedaços cabem no contexto, que é um só: três das maiores de hoje (uns 13 mil cada), e as pequenas ao lado
LETRAS, FOTO = 3, 280           # quantas letras tem um pedaço (contado em 15/12: 21 mil letras, 7 mil pedaços) · quantos pedaços é uma foto, no máximo
DA_PASSAGEM = ['--prio', '-1', '--poll', '0']      # quem está no processador trabalha com o que estiver livre, e a conversa passa na frente: usa os oito núcleos se ninguém os quer, e os larga na hora (dono 02/01: vagas livres). Com a
                                # mesma vez da conversa, a bibliotecária esperava até 8 s por ela
PRAZO = 20                      # segundos que a conversa espera por uma leitura
CARREGA = 240                   # segundos: passou disso, ele está de pé e fora do alcance
MARCA = 'llama-server.exe*--port %d'      # como se acha, entre os programas do Windows, o que atende numa porta


def da_conversa(): return PRAZO


# ── LIGAR E DESLIGAR ────────────────────────────────────────────────────────────────────────────

def jeito(camadas=INTEIRO):
    """COMO ELE SE LIGA HOJE: as camadas na placa, as vagas e o contexto. O contexto é um só, e as vagas o dividem conforme precisam (--kv-unified): sem isso, pedir as vagas pelo número o repartia em partes
    iguais, e toda leitura grande voltava com erro (29/12). OS OLHOS vão com quem está na placa: no processador, uma foto para todas as leituras por 5 a 14 s (medido em 29/12)"""
    olhos = casa.pc_escola('candidatos', GERADOR[0], VISAO, materia='intelecto')
    return ['-ngl', str(camadas), '-np', str(VAGAS), '--kv-unified', '-c', str(CABE), '--no-webui', '--reasoning', 'off', *([] if camadas else DA_PASSAGEM), *(['--mmproj', no_windows.caminho(olhos)] if camadas and os.path.isfile(olhos) else [])]


def liga(porta=PORTA, camadas=INTEIRO, como=None):
    """→ (o programa, o registro dele), sem esperar carregar (quem liga espera: vivo). como = outro jeito de ligar: só quem mede"""
    exe = casa.pc_ferramenta('intelecto', 'llama-cpp', 'llama-server.exe'); pasta = casa.pc_escola('candidatos', GERADOR[0], materia='intelecto')
    _VAGAS.pop(porta, None)      # um servidor novo não tem livro nenhum aberto
    registro = open(os.path.join(pasta, 'llama-server.log' if porta == PORTA else 'llama-server-%d.log' % porta), 'w', encoding='utf-8')
    p = subprocess.Popen([exe, '-m', no_windows.caminho(os.path.join(pasta, GERADOR[1])), *(como or jeito(camadas)), '--host', '127.0.0.1', '--port', str(porta)], stdout=registro, stderr=subprocess.STDOUT)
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


def do_jeito_de_hoje(porta=PORTA):
    """◇ o que está de pé foi ligado como se liga hoje? Lido do comando dele; não deu para ler, conta como sim"""
    try: c = ' '.join(no_windows.comandos(MARCA % porta).replace('"', '').split())
    except Exception: c = ''
    return not c or ' '.join(jeito()) in c


def placa():
    """a memória da placa em uso agora (MiB)"""
    try: return subprocess.run(['nvidia-smi', '--query-gpu=memory.used', '--format=csv,noheader,nounits'], capture_output=True, text=True, timeout=10).stdout.strip()
    except Exception: return '?'


def espera(p, porta=PORTA):
    """até ele carregar → ligou? O programa não avisa que está pronto: pergunta-se, e só enquanto carrega"""
    fim = time.time() + CARREGA
    while not vivo(porta):
        if p.poll() is not None or time.time() > fim: return False
        time.sleep(1)
    return True


@contextlib.contextmanager
def ligado(log=print, porta=PORTA, camadas=INTEIRO, como=None):
    """O INTELECTO PARA UM TRABALHO → anota (usa). O que já está de pé nesta porta serve, e fica como estava; sem ele, liga um, espera carregar, e desliga no fim"""
    if vivo(porta): log('o Intelecto já estava ligado na porta %d: uso o mesmo · a placa: %s MiB' % (porta, placa())); yield usa(porta); return
    antes = placa(); p, registro = liga(porta, camadas, como)
    try:
        if not espera(p, porta): raise RuntimeError('o Intelecto não ligou (ver %s)' % registro.name)
        log('o Intelecto ligou · a placa: %s MiB antes → %s MiB com ele' % (antes, placa())); yield usa(porta)
    finally:
        p.terminate()
        try: p.wait(20)
        except Exception: p.kill()
        desliga(porta); registro.close()


# ── A SEGUNDA CADEIRA ────────────────────────────────────────────────────────────────────────

CADEIRA = {'proc': None, 'numeros': [], 'buscam': 0}      # o programa · os números dele no Windows · quantas falas estão buscando na memória agora
_TROCA = threading.Lock()


def a_segunda():
    """ELA FICA PRONTA NA RAM: ligada uma vez, serve todos os trabalhos da arrumação, com os livros já lidos → a porta. Levanta se não ligou"""
    p = CADEIRA['proc']
    if p and p.poll() is None and vivo(SEGUNDA): return SEGUNDA
    desliga(SEGUNDA); p, registro = liga(SEGUNDA, FORA)      # (a que um plantão de antes deixou de pé sai: pode ser de um jeito antigo)
    if not espera(p, SEGUNDA): desliga(SEGUNDA); raise RuntimeError('a segunda cadeira não ligou (ver %s)' % registro.name)
    with _TROCA: CADEIRA.update(proc=p, numeros=no_windows.processos(MARCA % SEGUNDA)); _os_nucleos_dela()
    return SEGUNDA


def larga_a_segunda():
    """um estudo precisa da placa, ou o senhor pausou: ela também sai, se não está no meio de uma leitura"""
    if CADEIRA['proc'] and not _VAGAS[SEGUNDA].usam: CADEIRA.update(proc=None, numeros=[]); desliga(SEGUNDA)


@contextlib.contextmanager
def a_conversa_busca():
    """ELE FALOU, e a bibliotecária procura no mesmo processador: a segunda cadeira se encolhe (CEDE) só por esse tempo, e não para. Duas falas juntas: ela volta quando a última acabar"""
    _busca(1)
    try: yield
    finally: _busca(-1)


def _busca(mais):
    with _TROCA:
        antes = CADEIRA['buscam']; CADEIRA['buscam'] += mais
        if not antes or not CADEIRA['buscam']: _os_nucleos_dela()


def _os_nucleos_dela():
    if CADEIRA['numeros']: no_windows.nucleos(CADEIRA['numeros'], CEDE if CADEIRA['buscam'] else None)


# ── PEDIR UMA LEITURA ───────────────────────────────────────────────────────────────────────────

class Vagas:
    """AS VAGAS DE UMA PORTA. Cada leitura fica com uma, do livro à página: ninguém entra no meio. ◇ há vaga, e cabe junto com as outras? não: espera uma acabar, e é avisada"""
    def __init__(self): self.avisa, self.livres, self.aberto, self.usam = threading.Condition(), list(range(VAGAS)), {}, 0      # as livres, a parada há mais tempo na frente · {a vaga: o livro aberto nela} · os pedaços das que estão lendo

    @contextlib.contextmanager
    def uma(self, livro, tamanho, prazo):
        """→ a livre em que este livro já está aberto; senão, a parada há mais tempo. tamanho = quantos pedaços a leitura inteira pode ter"""
        n = min(tamanho, CABE)
        with self.avisa:
            if not self.avisa.wait_for(lambda: self.livres and self.usam + n <= CABE, prazo): raise TimeoutError('o Intelecto está cheio de leituras')
            v = next((x for x in self.livres if self.aberto.get(x) == livro), self.livres[0]); self.livres.remove(v); self.usam += n
        try: yield v
        finally:
            with self.avisa: self.livres.append(v); self.usam -= n; self.avisa.notify_all()


_VAGAS = collections.defaultdict(Vagas)      # a porta → as vagas dela
ABERTOS = {}                    # o livro → a porta: os que este programa abriu, na ordem em que os usou por último


def usa(porta=PORTA, prazo=120):
    """→ anota(livro, página, formulário, teto de pedaços, …) → (o formulário preenchido, os segundos, os pedaços escritos, os tempos do servidor)

    forcas = {um campo: o molde do valor}: de que se quer a CERTEZA (forca): vem em '_forca' · ve = quem vê a resposta enquanto ela é escrita · solta = quanto ele varia: 0 = sempre a mais
    provável, para ler · fotos = o que ele olha antes de ler a página: [(o nome dela, a foto)], na ordem"""
    def anota(livro, pagina, forma, teto=120, forcas=None, ve=None, solta=0, fotos=()):
        t0 = time.time(); resta = lambda: max(1, t0 + prazo - time.time()); diz, F = _com_as_fotos(pagina, fotos) if fotos else (pagina, []); V = _VAGAS[porta]
        prompt = _prompt(porta, livro, diz, resta()); ABERTOS.pop(livro, None); ABERTOS[livro] = porta
        with V.uma(livro, _tamanho(livro, pagina, teto, fotos), resta()) as v:
            if V.aberto.get(v) != livro: _abre(porta, v, livro, prompt, resta())
            r = _pede(porta, '/completion', {'prompt': {'prompt_string': prompt, 'multimodal_data': F} if F else prompt, 'id_slot': v, 'json_schema': forma, 'n_predict': teto, 'temperature': solta, 'cache_prompt': True,
                                             **({'n_probs': 5} if forcas else {})}, resta(), ve)
            if (r.get('timings') or {}).get('cache_n') == 0: V.aberto.pop(v, None)      # leu o livro outra vez (o servidor o tinha perdido): na próxima, ele é aberto antes
        txt = r.get('content') or ''; C = {c: x for c, x in ((c, forca(r, c, v)) for c, v in (forcas or {}).items()) if x}
        try: f = json.loads(txt[txt.find('{'):txt.rfind('}') + 1])
        except ValueError: f = {'ilegivel': txt[:200]}
        return dict(f, **({'_forca': C} if C else {})), round(time.time() - t0, 3), r.get('tokens_predicted'), r.get('timings') or {}
    return anota


def abre(livro, porta=PORTA, prazo=120):
    """só lê o livro, sem página nenhuma: para ele já estar lido quando a conversa precisar (de_pe)"""
    with _VAGAS[porta].uma(livro, _tamanho(livro), prazo) as v: _abre(porta, v, livro, _prompt(porta, livro, '.', prazo), prazo)


def _tamanho(livro, pagina='', teto=0, fotos=()): return (len(livro) + len(pagina)) // LETRAS + teto + FOTO * len(fotos)      # por alto, e para mais
def _prompt(porta, livro, pagina, prazo): return _pede(porta, '/apply-template', {'messages': [{'role': 'system', 'content': livro}, {'role': 'user', 'content': pagina}]}, prazo)['prompt']      # no molde do próprio modelo


def _abre(porta, v, livro, prompt, prazo):
    """ABRE O LIVRO na vaga: ele vai sozinho, e nada se escreve. É assim que o servidor marca onde o livro acaba: as camadas de janela curta deste modelo só voltam a um ponto marcado, e a marca é posta no fim de
    cada pedido. Com o livro e a página sempre juntos, cada página nova fazia ler o livro inteiro outra vez"""
    l = livro.strip(); i = prompt.find(l)
    if i >= 0: _pede(porta, '/completion', {'prompt': prompt[:i + len(l)], 'id_slot': v, 'n_predict': 0, 'cache_prompt': True}, prazo); _VAGAS[porta].aberto[v] = livro


def _com_as_fotos(pagina, fotos):
    """as fotos vão na frente da página, cada uma com o nome escrito antes dela → (o que se diz a ele, as fotos em letras, na mesma ordem)"""
    from escada import foto; L = [(nome, foto.tipo(f), foto.em_letras(f)) for nome, f in fotos]
    return [x for nome, tipo, f in L for x in ({'type': 'text', 'text': '%s:\n' % nome}, {'type': 'image_url', 'image_url': {'url': 'data:%s;base64,%s' % (tipo, f)}})] + [{'type': 'text', 'text': '\n' + pagina}], [f for _, _, f in L]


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
    [] = não veio, ou o campo não foi escrito. r = a resposta do servidor, em qualquer dos formatos dele"""
    F, escrito, alvo = [], '', r'"%s"\s*:\s*"%s' % (campo, valor); quantas = lambda: len(re.findall(alvo, escrito))
    for x in r.get('completion_probabilities') or []:
        A = [(a.get('token', a.get('tok_str')), a['prob'] if 'prob' in a else math.exp(a['logprob'])) for a in x.get('top_probs') or x.get('top_logprobs') or x.get('probs') or [] if 'prob' in a or 'logprob' in a]
        t = x.get('token', x.get('content')); p = x['prob'] if 'prob' in x else math.exp(x['logprob']) if 'logprob' in x else dict(A).get(t); antes = quantas(); escrito += t or ''
        if quantas() > antes and p is not None: F.append((p, A))
    return F
