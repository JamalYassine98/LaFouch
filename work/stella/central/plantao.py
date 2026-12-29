import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
# ARGUS NOVO · Fase A5 (aprovada pelo dono 02/12 00:59): o ARGUS DE PLANTÃO no PC do dono. Liga junto com o Windows (o instalador
# põe o ícone na inicialização) e fica esperando PEDIDOS na caixa de entrada: "confere o app no commit X" (rápida ou completa).
# Pega o pedido, confere com a força do PC (os olhos em paralelo da fila) e devolve o RESULTADO na mesma caixa. PC desligado ou
# pausado = o pedido espera. Pausar/continuar: o escudinho ao lado do relógio (central/stella.pyw) escreve/apaga a pausa na caixa.
#
# A CAIXA é a Central do PC (casa.pc_central(): D:\LaFouch\Stella\central): as sessões que chegam ao PC (a ponte do app do Claude) deixam o
# pedido ali, e o dono também (ícone: "Conferir o app agora"). A caixa na NUVEM DE TESTES (aprovada 00:59, para a Sala e o celular)
# precisa das regras do Firestore, que são da sessão do Argus (regra 1b) — quando ela existir, esta pasta vira só a cópia local.
#
# Conferir o commit X: o plantão monta X numa pasta própria (git worktree) e põe nela o Argus de HOJE (o do main) — assim o app
# conferido é o do pedido e o Argus é sempre o novo, nunca o Argus velho que o commit X carregava.
#   python3 work/stella/central/plantao.py            (o laço: o ícone liga isto no Ubuntu do WSL)
#   python3 work/stella/central/plantao.py uma        (faz os pedidos que estão na caixa e sai)
import os, sys, re, json, time, glob, shutil, subprocess, socket, threading
A = casa.robo('argus'); R = casa.raiz()
CFG = os.path.join(os.path.expanduser('~'), '.argus', 'plantao.json')
def cfg():
    c = {'trabalho': os.path.join(os.path.expanduser('~'), '.argus', 'conferir')}
    try: c.update(json.load(open(CFG)))
    except Exception: pass
    c['caixa'] = os.environ.get('ARGUS_CAIXA') or casa.pc_central()   # a caixa mora na casa (um lugar só); a prova dá outra
    return c
C = cfg(); CX = C['caixa']
os.environ['ARGUS_PAUSA'] = os.path.join(CX, 'pausa.json')   # o ícone escreve aqui (motor/plantao.py lê)
os.environ.setdefault('ARGUS_ESTADO', os.path.join(CX, 'rodadas'))   # a fila (itens feitos, olho a olho, progresso) mora na caixa: as sessões e a Sala
                                                                    # veem a rodada AO VIVO, e retomar continua de onde parou mesmo com o Ubuntu novo
sys.path.insert(0, os.path.join(A, 'motor')); import plantao as P, montagem as M
sys.path.append(casa.central()); import saude as S   # o sinal de vida honesto: etapa com prazo, busca que nunca fica presa
import trabalho as T   # o pedido "trabalho": o Argus no PC das sessões potenciadas (Fila 140, aprovado 08/12)
import estuda as E   # o pedido "estuda" (as sessões usam a placa do PC: pedido-estudar, dono 08/12)
for d in ('pedidos', 'resultados', 'feitos'): os.makedirs(os.path.join(CX, d), exist_ok=True)


def git(*a, cwd=R): return subprocess.run(['git', '-C', cwd] + list(a), capture_output=True, text=True)


AGORA, _BATE = {'fazendo': None}, threading.Lock()
ETAPA, REDE = S.etapa('esperando pedidos'), {}   # em que etapa está (e o prazo dela) e como foi a última busca do código


def entra(nome):
    """o plantão entra numa etapa: grava o nome, desde quando e o prazo, e bate na hora. Passou do prazo = a saúde diz travado."""
    with _BATE: ETAPA.clear(); ETAPA.update(S.etapa(nome))
    bate()


def batida(fazendo=None, extra=None):
    """O estado do plantão na caixa (o escudinho e as sessões leem): vivo, o que faz, pausado. Muda o que ele faz e bate na hora."""
    with _BATE: AGORA.clear(); AGORA.update({'fazendo': fazendo} | (extra or {}))
    bate()


_BATE_DISSE = ['']   # o último estado contado ao escudinho (só o que mudou sai na saída)


def bate():
    with _BATE:
        e = {'vivo': time.time(), 'pc': socket.gethostname(), 'pausado': P.pausado(), 'maior': MAIOR['estado']} | ETAPA | REDE | AGORA
        S.grava(os.path.join(CX, 'estado.json'), e)   # o escudinho pode estar lendo no mesmo instante (saude.grava espera ele soltar)
        k = json.dumps({x: y for x, y in e.items() if x != 'vivo'}, ensure_ascii=False, sort_keys=True)
        if k == _BATE_DISSE[0]: return
        _BATE_DISSE[0] = k
    print('ESTADO ' + json.dumps(e, ensure_ascii=False), flush=True)   # o escudinho lê a saída do plantão: o ícone muda quando o estado MUDA (sem olhar de 5 em 5 s)


def prepara(commit):
    """A pasta do commit pedido, com o Argus de hoje dentro. Volta o caminho (ou levanta SystemExit com o motivo)."""
    git('fetch', '-q', '--all')
    c = git('rev-parse', '--verify', commit + '^{commit}').stdout.strip()
    if not c: raise SystemExit('o commit %s não existe (nem depois de buscar)' % commit)
    d = os.path.join(C['trabalho'], c[:12])
    # cada commit montado ocupa ~2 GB: ficam só os 2 mais novos além deste (o disco C do dono é apertado)
    velhos = sorted((x for x in glob.glob(os.path.join(C['trabalho'], '*')) if x != d), key=os.path.getmtime)[:-2]
    for v in velhos: git('worktree', 'remove', '--force', v); shutil.rmtree(v, ignore_errors=True)
    git('worktree', 'prune')
    if not os.path.isdir(d):
        os.makedirs(C['trabalho'], exist_ok=True); r = git('worktree', 'add', '-f', '--detach', d, c)
        if r.returncode: raise SystemExit('não montei o commit: ' + r.stderr[-300:])
    M.argus_de_hoje(d)   # o Argus de HOJE no lugar do que o commit carregava (motor/montagem.py)
    return d, c


LEITURA = ('docs/status', 'docs/APP-MAPA.md', 'docs/MEMORIA-PROJETO.md', 'docs/FALTA-APROVAR-15-11.md', 'CLAUDE.md')


def recomeco(mudou, rodando):
    """o código do plantão mudou no main: 'agora' (recomeça), 'espera' (há trabalho do Argus no PC rodando — nunca no meio) ou None."""
    return None if not mudou else ('espera' if rodando else 'agora')


def carregados():
    """os arquivos da Stella (work/stella) que este processo já carregou como módulo — o que ele só volta a ler se recomeçar."""
    raiz = os.path.abspath(casa.stella()) + os.sep; eu = os.path.abspath(__file__); out = set()
    for m in list(sys.modules.values()):
        f = getattr(m, '__file__', None)
        if f and os.path.abspath(f).startswith(raiz) and os.path.abspath(f) != eu and os.path.isfile(f): out.add(os.path.abspath(f))
    return sorted(out)


def _conteudo(f):   # o arquivo que o main TIROU ou MUDOU DE LUGAR (13/12: a base comum) some do PC: sumir também é "mudou", nunca um erro
    try: return open(f, 'rb').read()
    except OSError: return None


def atualiza_argus():
    """O plantão se atualiza sozinho (dono 03/12 06:10: "para já ser parte do Argus"): antes de cada pedido, a pasta
    work/stella/robos/argus desta cópia passa a ser a do main. Assim o Argus de HOJE chega ao PC sem reinstalar. Sem internet = desiste no prazo (saude.py), conta no estado e segue com o que tem."""
    # o plantão recomeça quando ELE ou um módulo que ele carrega uma vez só muda no main (08/12 noite: a lista nova do Argus no PC — o que
    # ele pode publicar no Teste — chegou ao disco, mas o trabalho.py já carregado seguia com a velha)
    # (10/12: valia só para o trabalho.py; o ciclo do cérebro — ciclo, estudo, aprende, cotas — também é carregado uma vez e o código
    # novo dele só valia no próximo religar. Agora: TODO módulo da Stella que este processo carregou.)
    eu = os.path.abspath(__file__); meus = [eu] + carregados(); antes = [_conteudo(f) for f in meus]
    entra('buscando o código')
    r = S.busca_codigo(R)   # com prazo: rede caída = desiste e conta por quê (05/12: um fetch sem prazo prendeu o plantão por horas)
    REDE.clear(); REDE.update({'online': r['online'], 'atualizado': r['atualizado'], 'commit': r['commit'], 'motivo_rede': r['motivo']})
    if r['atualizado']:
        git('checkout', '-q', 'origin/main', '--', *[p for p, _ in M.PECAS])   # todas as peças do Argus (o kit/sim.py com as letras também)
        # o que o Argus LÊ do projeto também chega fresco (mesa 08/12 20:13: ele respondeu com o andamento e a bateria de dias atrás,
        # porque o docs/ do PC nunca era atualizado): o andamento das sessões, o mapa e a memória — só leitura, ninguém escreve aqui
        git('checkout', '-q', 'origin/main', '--', *LEITURA)
        # O PC ESPELHA O MAIN TAMBÉM NO QUE SAIU (12/12, a casa arrumada muda arquivos de lugar): o checkout só traz e troca — o arquivo que
        # saiu do main ficava no PC e podia ser importado no lugar do novo (duas versões rodando). Sai do PC só o que o git conhece (o que
        # está no índice e não existe no main); o que o PC gerou e o git não conhece (dados, saídas) nunca é tocado.
        pecas = [p for p, _ in M.PECAS] + list(LEITURA)
        for f in git('diff', '--cached', '--name-only', '--diff-filter=A', 'origin/main', '--', *pecas).stdout.split():
            git('rm', '-q', '-f', '--', f)
    ferramentas()
    # NUNCA no meio de um trabalho do Argus no PC (09/12: o main mudou o plantao.py às 02:37 e o recomeço matou app-1209-023728 — "o plantão
    # do PC religou no meio do trabalho"): com trabalho rodando, o código novo espera; o recomeço vem na 1ª volta sem ninguém trabalhando
    mudou = [_conteudo(f) for f in meus] != antes or getattr(atualiza_argus, 'pendente', False)
    conversando = conversa_em_curso()   # NEM no meio de uma CONVERSA (mesa 14/12 12:06: o recomeço matou a dos óculos redondos)
    estudando = E.rodando()   # NEM no meio de um ESTUDO (17/12: o plantão que recomeça fecha o estudo em curso — estuda.arruma —, e um treino leva horas)
    atualiza_argus.pendente = recomeco(mudou, T._RODANDO or conversando or estudando) == 'espera'
    if atualiza_argus.pendente: print('plantão novo no main: espera o trabalho%s%s em curso terminar' % (' e a conversa' if conversando else '', ' e o estudo %s' % estudando if estudando else ''), flush=True); return
    if mudou and __name__ == '__main__' and sys.argv[1:] != ['uma']:
        print('plantão novo no main: recomeçando com ele', flush=True)
        os.execv(sys.executable, [sys.executable, eu] + sys.argv[1:])


def conversa_em_curso():
    """há uma conversa sendo atendida AGORA (a ponte da Stella conta as dela)"""
    ps_ = sys.modules.get('ponte_stella'); return bool(ps_ and (getattr(ps_, 'EM_CURSO', None) or {}).get('n'))


def ferramentas():
    """O que o mundo fixo precisa nesta máquina e não vem no git: o ffmpeg (pacote imageio-ffmpeg, sem mexer no sistema). Uma vez só."""
    try:
        import imageio_ffmpeg  # noqa: F401
    except ImportError:
        # no venv do plantão (o PC) o pacote vai para o próprio venv; '--user' ali é recusado pelo pip e o ffmpeg nunca chegava (03/12)
        fora = [] if sys.prefix != sys.base_prefix else ['--user', '--break-system-packages']
        subprocess.run([sys.executable, '-m', 'pip', 'install', *fora, '--disable-pip-version-check', '-q', 'imageio-ffmpeg'])


def voz_python():
    """Quem ouve a voz: o python das vozes do PC do dono (Whisper e fonemas na placa de vídeo), chamado do Ubuntu pelo
    próprio Windows. Na nuvem: o python desta máquina. Config: ~/.argus/plantao.json {"voz_python": "..."}."""
    for x in (C.get('voz_python'), '/mnt/d/Backup LaFouch Voices/LaFouch-voz/venv-voz/Scripts/python.exe'):
        if x and os.path.exists(x): return x
    return sys.executable


MOTORES = {}   # nome -> processo do motor quente (cerebro/voz/motor.py) que ESTE plantão ligou


def _motor_codigo():   # a identidade do código do motor: um lugar só (cerebro/voz/motor_codigo.py), o mesmo que o motor usa
    import importlib.util as U
    s = U.spec_from_file_location('motor_codigo', os.path.join(casa.cerebro('voz'), 'motor_codigo.py')); m = U.module_from_spec(s); s.loader.exec_module(m)
    return m.codigo(casa.cerebro('voz'))


def mata(pid, win):   # o plantão desliga o motor que não sai sozinho (um motor velho, de antes do conserto de 05/12)
    if win: subprocess.run(['taskkill.exe', '/PID', str(pid), '/T', '/F'], capture_output=True)
    else:
        try: os.kill(pid, 9)
        except OSError: pass


def _no_windows(v):   # o motor diz onde roda ('so'); o de antes do conserto não diz: se o processo existe aqui (Linux), é daqui
    if v.get('so'): return v['so'] == 'nt'
    try: os.kill(v['pid'], 0); return False
    except OSError: return bool(shutil.which('taskkill.exe'))


def _batida(pasta):   # a batida de um motor vivo (até 15 s), ou None
    try:
        v = json.load(open(os.path.join(pasta, 'vivo')))
        return v if time.time() - v['em'] < 15 else None
    except (OSError, ValueError, KeyError): return None


def aposenta(pasta, hoje, log, estudo=False):
    """um motor vivo de OUTRO código (velho, ou deixado por um plantão anterior) recebe o pedido de sair — ele termina o pedido em
    curso antes; se não sai em 15 s, o plantão o desliga. True = havia um motor velho. estudo=True: sai também o motor de HOJE —
    um estudo começou e a placa é dele (dono 14/12 22:34: "tire a voz da placa"); a próxima fala liga o motor de novo (a voz vem primeiro)."""
    v = _batida(pasta)
    if not v or (v.get('codigo') == hoje and not estudo): return False
    nome = os.path.basename(pasta); para = os.path.join(pasta, 'para')
    open(para, 'w').write(json.dumps({'por': 'plantão', 'codigo_de_hoje': hoje, 'em': time.time()}))
    t = time.time()
    while _batida(pasta) and time.time() - t < 15 + (900 if os.path.exists(os.path.join(pasta, 'fazendo')) else 0): time.sleep(1)
    v = _batida(pasta)
    if v:
        if v.get('pid'): mata(v['pid'], _no_windows(v))
        log.write('motor %s %s (código %s) não saiu: desligado pelo plantão\n' % (nome, 'deu a placa ao estudo' if estudo else 'velho', v.get('codigo', 'sem código')))
        try: os.remove(os.path.join(pasta, 'vivo'))
        except OSError: pass
    else: log.write('motor %s %s\n' % (nome, 'saiu para o estudo usar a placa inteira' if estudo else 'velho saiu a pedido'))
    try: os.remove(para)
    except OSError: pass
    log.flush(); return True


def confere_motores(log, estudo=False):   # a cada volta do plantão: nenhum motor de outro código fica vivo segurando a RAM e as pastas
    raiz = os.path.join(CX, 'motores')     # estudo=True: um estudo começou — sai também o motor de hoje (a placa inteira para o estudo)
    if not os.path.isdir(raiz): return
    hoje = _motor_codigo()
    for n in sorted(os.listdir(raiz)):
        if os.path.isdir(os.path.join(raiz, n)) and aposenta(os.path.join(raiz, n), hoje, log, estudo) and estudo: MOTORES.pop(n, None)


def motor(nome, py, cam, log):
    """o MOTOR QUENTE da voz (esboço voz-motor-quente, dono 04/12 02:26): um processo por venv, ligado uma vez e mantido vivo;
    os modelos ficam na RAM dele. Só vale o motor do código de HOJE (conserto 05/12 13:08): um de outro código é aposentado antes.
    Devolve a pasta do motor, ou None se ele não ligou (o pedido segue pelo caminho de uma vez só)."""
    pasta = os.path.join(CX, 'motores', nome); hoje = _motor_codigo()
    v = _batida(pasta)
    if v and v.get('codigo') == hoje: return pasta
    os.makedirs(pasta, exist_ok=True); aposenta(pasta, hoje, log)
    pr = MOTORES.get(nome)
    if pr is not None and pr.poll() is None:   # o processo velho deste plantão está saindo: espera terminar
        try: pr.wait(15)
        except subprocess.TimeoutExpired: pr.kill(); pr.wait(5)
    if pr is None or pr.poll() is not None:
        MOTORES[nome] = subprocess.Popen([py, cam(os.path.join(casa.cerebro('voz'), 'motor.py')), cam(pasta), hoje],
                                         stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)   # o registro é do motor (motor.registro): ele não depende de o plantão continuar vivo
        log.write('motor %s ligado (código %s)\n' % (nome, hoje)); log.flush()
    t = time.time()
    while time.time() - t < 90:
        v = _batida(pasta)
        if v and v.get('codigo') == hoje: return pasta
        if MOTORES[nome].poll() is not None: break
        time.sleep(1)
    log.write('motor %s não ligou: caminho de uma vez só\n' % nome); return None


def faz_voz(p, pid, saida):
    """Pedido de VOZ: os áudios ficam em caixa/voz/<id>/ (junto com o pedido); o setor voz devolve o resultado.
    Roda no motor quente do venv certo; se ele não ligar, roda a porta.py uma vez só (o pedido nunca se perde)."""
    base = os.path.join(CX, 'voz', pid); os.makedirs(base, exist_ok=True)
    ped = os.path.join(base, 'pedido.json'); json.dump(p, open(ped, 'w', encoding='utf-8'), ensure_ascii=False)
    porta = os.path.join(casa.cerebro('voz'), 'porta.py'); t = time.time()
    with open(os.path.join(saida, 'rodada.log'), 'w') as log:
        qual = next((k for k in VENVS if p.get(k)), None)   # a ferramenta que tem venv próprio (tabela VENVS); senão, o das vozes
        if qual:
            nome, pasta, req = VENVS[qual]
            try: py = venv_python(pasta, req, log)
            except subprocess.CalledProcessError as e: return {'estado': 'não rodou', 'motivo': 'preparar o venv %s falhou (ver rodada.log): %s' % (nome, e)}
        else: nome, py = 'voz', voz_python()
        win = py.endswith('.exe')   # o python do Windows só entende caminho do Windows
        cam = (lambda x: subprocess.run(['wslpath', '-w', x], capture_output=True, text=True).stdout.strip()) if win else (lambda x: x)
        m = motor(nome, py, cam, log); rc = None
        if m:
            sai = os.path.join(m, 'sai', pid + '.json')
            json.dump({'pedido': cam(ped), 'saida': cam(saida)}, open(os.path.join(m, 'entra', pid + '.json'), 'w', encoding='utf-8'))
            import ponte_stella
            t2 = time.time(); limite = ponte_stella.fala_teto(p['fala']) if p.get('fala') else 1500   # o teto de uma fala é a conta pela frase (um lugar só: a ponte)
            while not os.path.exists(sai):
                if time.time() - t2 > limite: break
                time.sleep(1)
            if os.path.exists(sai):
                time.sleep(0.2); o = json.load(open(sai, encoding='utf-8')); os.remove(sai)
                rc = 0 if o.get('ok') else 1; log.write('motor: %s\n' % o)
            elif p.get('fala'):
                # A FALA TRAVADA NÃO SEGURA A FILA (10/12 16:19, no PC do dono: o motor parou no meio de "Preséntemela cuando quiera." e
                # o plantão ficou mais de 10 min esperando, com as outras falas e um estudo atrás): cada frase tem o teto dela
                # (ponte_stella.fala_teto); passou do teto, o motor está travado — desliga-o (o próximo pedido liga um novo, limpo) e esta frase fica
                # sem voz. Não se tenta de novo pelo caminho de uma vez só: a conversa já seguiu.
                v = _batida(m)
                if v and v.get('pid'): mata(v['pid'], _no_windows(v))
                for x in (os.path.join(m, 'entra', pid + '.json'), os.path.join(m, 'vivo'), os.path.join(m, 'fazendo')):
                    try: os.remove(x)
                    except OSError: pass
                log.write('motor %s travado nesta fala (mais de %d s): desligado pelo plantão\n' % (nome, limite))
                return {'minutos': round((time.time() - t) / 60, 1), 'saiu': 1, 'estado': 'não rodou', 'motivo': 'o motor de voz travou nesta fala (mais de %d s) e foi desligado' % limite}
        if rc is None:
            rc = subprocess.run([py, cam(porta), cam(ped), cam(saida)], stdout=log, stderr=subprocess.STDOUT).returncode
    r = {'minutos': round((time.time() - t) / 60, 1), 'saiu': rc}
    j = os.path.join(saida, 'resultado.json')
    if os.path.exists(j):
        v = json.load(open(j, encoding='utf-8')); r['estado'] = v['estado']; r['voz'] = v
    else: r['estado'] = 'não rodou'; r['motivo'] = 'o setor voz não devolveu resultado (ver rodada.log)'
    return r


LP_WIN = casa.pc_ferramenta('gesto', 'LivePortrait')
QWEN_WIN = casa.pc_ferramenta('voz', 'qwen-tts')
PY310 = '/mnt/c/Users/jamal/AppData/Local/Programs/Python/Python310/python.exe'
TORCH = ['torch==2.6.0', 'torchvision==0.21.0', 'torchaudio==2.6.0', '--extra-index-url', 'https://download.pytorch.org/whl/cu124']
GESTO_EXTRA = ['onnxruntime-gpu==1.18.0', 'requests']   # o que o LivePortrait usa e não está no requirements_base
QWEN_REQ = ['qwen-tts', 'soundfile']                    # Qwen3-TTS (Apache 2.0): voz nova desenhada por descrição
# Uma tabela só: a chave do pedido de voz → (nome do motor quente, pasta do venv no PC, o que instalar além do torch)
VENVS = {'desenho': ('qwen', QWEN_WIN, QWEN_REQ)}   # (o venv do Chatterbox saiu em 13/12: nunca se instalou; o estúdio, fala.py, gera no venv das vozes)


def venv_python(pasta, req, log):
    """O python de uma ferramenta da casa no Windows (placa de vídeo), num venv próprio na pasta dela, preparado sempre do
    mesmo jeito (passos fixos): python 3.10 → pip → torch com CUDA (índice do PyTorch) → a lista da ferramenta. A lista pode vir
    em PASSOS (lista de listas), instalados em ordem — p.ex. o numpy antes de um pacote que o usa para se montar. O pronto.txt
    guarda a lista instalada: mudou a lista, instala de novo (o que já está instalado passa rápido)."""
    passos = req if req and isinstance(req[0], list) else [req]
    py = os.path.join(pasta, 'venv', 'Scripts', 'python.exe'); marca = os.path.join(pasta, 'venv', 'pronto.txt')
    lista = ' '.join(TORCH + [x for passo in passos for x in passo])
    if os.path.exists(py) and os.path.exists(marca) and open(marca).read().split('\n', 1)[-1] == lista: return py
    w = lambda x: subprocess.run(['wslpath', '-w', x], capture_output=True, text=True).stdout.strip()
    os.makedirs(pasta, exist_ok=True)
    if not os.path.exists(py):
        subprocess.run([PY310, '-m', 'venv', w(os.path.join(pasta, 'venv'))], stdout=log, stderr=subprocess.STDOUT, check=True)
    pip = [py, '-m', 'pip', 'install', '--disable-pip-version-check']
    subprocess.run(pip + ['--upgrade', 'pip'], stdout=log, stderr=subprocess.STDOUT, check=True)
    subprocess.run(pip + TORCH, stdout=log, stderr=subprocess.STDOUT, check=True)
    for passo in passos: subprocess.run(pip + passo, stdout=log, stderr=subprocess.STDOUT, check=True)
    open(marca, 'w').write(time.strftime('%Y-%m-%d %H:%M:%S') + '\n' + lista)
    return py


def gesto_python(log):
    """O python do LivePortrait (a lista é o requirements_base dele, sem o gradio, + o que falta)."""
    req = [l.strip() for l in open(os.path.join(LP_WIN, 'requirements_base.txt')) if l.strip() and not l.startswith('gradio')] + GESTO_EXTRA
    return venv_python(LP_WIN, req, log)


def faz_gesto(p, pid, saida):
    """Pedido de GESTO: o retrato e a referência ficam em caixa/gesto/<id>/; o setor gesto devolve o robô fazendo o gesto."""
    base = os.path.join(CX, 'gesto', pid); os.makedirs(base, exist_ok=True)
    ped = os.path.join(base, 'pedido.json'); json.dump(p, open(ped, 'w', encoding='utf-8'), ensure_ascii=False)
    w = lambda x: subprocess.run(['wslpath', '-w', x], capture_output=True, text=True).stdout.strip()
    t = time.time()
    with open(os.path.join(saida, 'rodada.log'), 'w') as log:
        try: py = gesto_python(log)
        except subprocess.CalledProcessError as e: return {'estado': 'não rodou', 'motivo': 'preparar o LivePortrait falhou (ver rodada.log): %s' % e}
        rc = subprocess.run([py, w(os.path.join(casa.ferramenta('gesto'), 'porta.py')), w(ped), w(saida)], stdout=log, stderr=subprocess.STDOUT).returncode
    r = {'minutos': round((time.time() - t) / 60, 1), 'saiu': rc}
    j = os.path.join(saida, 'resultado.json')
    if os.path.exists(j): v = json.load(open(j, encoding='utf-8')); r['estado'] = v['estado']; r['gesto'] = v
    else: r['estado'] = 'não rodou'; r['motivo'] = 'o setor gesto não devolveu resultado (ver rodada.log)'
    return r


def faz_stella(saida):
    """Pedido da STELLA (dono 05/12 07:39–07:49): roda as provas dela (work/stella/provas/prova_*.py) aqui no PC, pelo código que o
    plantão acabou de trazer. A Stella é o sistema e aponta para o Argus; o pedido é do plantão, não de um setor do Argus."""
    t = time.time(); provas = []
    with open(os.path.join(saida, 'rodada.log'), 'w') as log:
        for pr in sorted(glob.glob(os.path.join(casa.provas(), 'prova_*.py'))):
            r = subprocess.run([sys.executable, pr], capture_output=True, text=True, timeout=600, cwd=R)
            log.write(r.stdout + r.stderr); provas.append({'nome': os.path.basename(pr), 'saiu': r.returncode, 'saida': (r.stdout + r.stderr)[-1500:]})
    ok = bool(provas) and all(x['saiu'] == 0 for x in provas)
    return {'estado': 'PROVAS OK' if ok else ('FALHOU' if provas else 'não rodou'), 'provas': provas, 'pc': socket.gethostname(),
            'minutos': round((time.time() - t) / 60, 1)}


def faz(arq):
    p = json.load(open(arq, encoding='utf-8-sig'))   # utf-8-sig: aceita arquivo com BOM (o ícone antigo, de PowerShell, escrevia assim)
    pid = p.get('id') or os.path.basename(arq)[:-5]; setor = p.get('setor', 'app'); modo = p.get('modo', 'rapida')
    saida = os.path.join(CX, 'resultados', pid); os.makedirs(saida, exist_ok=True)
    batida({'pedido': pid, 'setor': setor, 'modo': modo, 'desde': time.time()})
    res = {'id': pid, 'pedido': p, 'inicio': time.strftime('%Y-%m-%d %H:%M:%S')}
    try:
        atualiza_argus()
        entra({'app': 'conferindo o app', 'site': 'conferindo o site'}.get(setor, setor))
        if setor == 'voz' and p.get('tira'):   # tirar falas erradas do banco (dono 11/12): {"setor": "voz", "tira": {"robo": …, "etiquetas": […]}}
            import ponte_stella; res.update(ponte_stella.banco_tira(CX, p['tira']['robo'], p['tira']['etiquetas'], lambda t: print(t, flush=True))); raise StopIteration
        if setor == 'voz':
            res.update(faz_voz(p, pid, saida)); raise StopIteration
        if setor == 'gesto':
            res.update(faz_gesto(p, pid, saida)); raise StopIteration
        if setor == 'stella':
            res.update(faz_stella(saida)); raise StopIteration
        d, c = prepara(p.get('commit') or 'origin/main'); res['commit'] = c
        res.update(M.roda_porta(d, setor, modo, saida, env={'ARGUS_PAUSA': os.environ['ARGUS_PAUSA']}))
        if P.pausado(): res['estado'] = 'pausado'
    except StopIteration: pass
    except SystemExit as e: res['estado'] = 'não rodou'; res['motivo'] = str(e)
    except Exception as e: res['estado'] = 'não rodou'; res['motivo'] = '%s: %s' % (type(e).__name__, e)
    res['fim'] = time.strftime('%Y-%m-%d %H:%M:%S')
    json.dump(res, open(os.path.join(saida, 'resultado.json'), 'w'), ensure_ascii=False, indent=1)
    if res['estado'] != 'pausado': shutil.move(arq, os.path.join(CX, 'feitos', os.path.basename(arq)))   # pausado: o pedido fica (continuar retoma)
    batida(None, {'ultimo': {'id': pid, 'estado': res['estado'], 'fim': res['fim']}})
    return res


def chave(p):
    """o que faz dois pedidos serem o MESMO pedido: mesmo setor, mesmo modo, mesmo commit."""
    if p.get('setor') in ('voz', 'gesto'): return (p.get('setor'), p.get('id'))   # cada pedido de voz ou de gesto traz os seus arquivos
    return (p.get('setor', 'app'), p.get('modo', 'rapida'), p.get('commit') or 'origin/main')


def uma():
    """faz os pedidos da caixa, do mais velho para o mais novo. Um pedido igual a outro que já espera na fila (dois cliques,
    a Sala e o ícone ao mesmo tempo) não roda de novo: vai para repetidos/, sem apagar nada (dono 02/12)."""
    vistos = set(); E.rodando()   # fecha o estudo que terminou (resultados/<id>.json pronto|erro e o registro)
    if E.pausado(CX) and E.rodando(): print('o dono pausou o estudo: parei', E.para(CX, 'o dono pausou o estudo', volta=True), flush=True)
    for arq in sorted(glob.glob(os.path.join(CX, 'pedidos', '*.json')), key=os.path.getmtime):
        try: pj = json.load(open(arq, encoding='utf-8-sig')); k = chave(pj)
        except Exception: pj, k = {}, None
        if pj.get('acao') == 'para_estudos':   # "Stella, para os estudos": na hora
            print('para os estudos:', E.para(CX), flush=True); shutil.move(arq, os.path.join(CX, 'feitos', os.path.basename(arq))); continue
        if pj.get('acao') == 'estuda':   # o ESTUDO (central/estuda.py): roda ao lado, o plantão nunca espera por ele
            if not P.pausado('estudo') and not E.pausado(CX):
                r_ = E.comeca(CX, arq, voz_python()); print('estudo', os.path.basename(arq), '→', r_, flush=True)
                if r_ == 'rodando': confere_motores(sys.stdout, estudo=True)   # a voz sai da placa enquanto o estudo roda (dono 14/12 22:34)
            continue
        if P.pausado(pj.get('setor', 'app')): continue   # pausado para este setor: o pedido espera na caixa
        if k is not None and k in vistos:
            os.makedirs(os.path.join(CX, 'repetidos'), exist_ok=True)
            shutil.move(arq, os.path.join(CX, 'repetidos', os.path.basename(arq))); print('pedido', os.path.basename(arq), '→ repetido', flush=True)
            continue
        vistos.add(k)
        print('pedido', os.path.basename(arq), '→', faz(arq)['estado'], flush=True)
        with casa.FEITO: casa.FEITO.notify_all()   # quem espera o resultado deste pedido (ponte_stella.caixa_local) acorda


# O ESTUDO SOZINHO DA STELLA (work/esbocos/cerebro-final/ESBOCO.md §5 'Ligar tudo', dono 08/12 "vamos começar"): o plantão chama o
# CICLO do cérebro (cerebro/ciclo.py — a lista do que ela não sabe, o Titan, o estudo) com as funções DE VERDADE; o ciclo mesmo só age
# de 30 em 30 min. Roda numa linha AO LADO (o estudo leva minutos: os pedidos do dono e a voz nunca esperam), uma de cada vez; o
# escudinho pausando o 'estudo' pausa também este. A volta que agiu vai ao log do plantão e a <caixa>/ciclo.json.
CICLO = {'linha': None, 'olhou': 0.0}


def placa_ocupada():
    """a placa está ocupada: um pedido 'estuda' rodando, a voz/o gesto trabalhando agora ou esperando na caixa, ou outro programa
    usando a placa (central/estuda.py: a mesma vez da placa dos estudos)."""
    return bool(E.rodando() or (AGORA.get('fazendo') or {}).get('setor') in ('voz', 'gesto') or E.ocupado(CX))


MOTIVO = {'linha': None}
PAUSA_ESTUDA = os.path.join(CX, 'pausa-estuda.json')   # a pausa SÓ do Estuda sozinho (dono 19/12 "Pausa ele": cada lição rodava a prova do Argus inteira
                                                        # 2 vezes pelo plano — 3.531 Haiku em 15 h): os pedidos, a conversa e os estudos das sessões seguem


def estuda_pausada():
    """o Estuda sozinho não estuda agora: a pausa do escudinho (a do 'estudo') ou a pausa só dele (PAUSA_ESTUDA; tirar o arquivo = volta)."""
    return P.pausado('estudo') or P.pausado(arq=PAUSA_ESTUDA)


def estudo_sozinho(log=print, passo=None, cada=60):
    """a cada minuto, se não há uma volta rodando: uma volta do ciclo, numa linha ao lado. passo = a prova troca o ciclo."""
    if time.time() - CICLO['olhou'] < cada or estuda_pausada() or (CICLO['linha'] and CICLO['linha'].is_alive()): return None
    CICLO['olhou'] = time.time()
    sys.path.insert(0, casa.cerebro()); import dono
    if passo is None: import ciclo; passo = ciclo.passo
    def volta():
        try: r = passo(dono_ocupado=lambda: dono.ocupado(CX) or estuda_pausada(), placa_ocupada=placa_ocupada,   # pausada no meio: para entre um item e o outro   # e quem liga conta à Central: o Estuda começou · parou (o mesmo lugar dos estudos pedidos)
                       conta=lambda fase: E.conta_o_comeco('estuda', 'O que ela não soube responder', 'aula') if fase == 'comeco' else E.conta_o_fim())
        except Exception as e: r = {'agiu': True, 'erro': '%s: %s' % (type(e).__name__, str(e)[:200])}
        if not r.get('agiu'): return
        r = {k: (len(v) if isinstance(v, list) else v) for k, v in r.items()} | {'em': time.strftime('%Y-%m-%d %H:%M:%S')}
        try: S.grava(os.path.join(CX, 'ciclo.json'), r)
        except Exception: pass
        log('ciclo do cérebro: ' + json.dumps(r, ensure_ascii=False, default=str)[:600])
    CICLO['linha'] = threading.Thread(target=volta, daemon=True); CICLO['linha'].start()
    return CICLO['linha']


FOLHA = globals().get('FOLHA') or {'proc': None}   # o estudo da folha que ESTE plantão ligou (o código recarregado não o perde)


def _vivo(pid):
    """o processo ainda trabalha? O professor ligado por este plantão ANTES de ele recomeçar com código novo (o mesmo processo: os.execv) continua filho
    dele: quando morre, só some depois de recolhido — até 24/12 o morto contava como vivo e a folha ficava "estudando" sem ninguém estudar."""
    try:
        if os.waitpid(int(pid), os.WNOHANG)[0]: return False
    except ChildProcessError: pass   # não é filho: basta existir
    except (OSError, ValueError, TypeError): return False
    try: os.kill(int(pid), 0); return True
    except OSError: return False


def _liga_professor():
    """o professor num programa AO LADO (escola/professor.py): a prova da escola troca a memória pela de ENSAIO enquanto dura
    (escola/entrada.na) — dentro do plantão, a conversa leria o ensaio."""
    return casa.acorda_quando_sair(subprocess.Popen([sys.executable, casa.escola('professor.py')], stdout=open(os.path.join(CX, 'estudo-da-folha.log'), 'a', encoding='utf-8'), stderr=subprocess.STDOUT))   # acabou: o plantão fecha o estudo da folha já


def estudo_da_folha(log=print, liga=_liga_professor):
    """O ESTUDO DA FOLHA (dono 19/12): ligado — pelo dono nos Controles da Stella ou porque a folha encheu (E.folha) —, o PROFESSOR lê a
    folha e a ESCOLA prova (escola/professor.py), um de cada vez. Pausado ou cancelado, o próprio professor para entre um passo e o outro
    (ele lê o mesmo estado; o que já leu está marcado na folha: continuar segue dali). Terminou: o estado volta a 'parado', com como acabou.
    liga = a prova troca."""
    p = FOLHA['proc']; c = E.folha(CX)
    if p is not None:
        if p.poll() is None: return None
        FOLHA['proc'] = None; E.conta_o_fim()
        try: fim = open(os.path.join(CX, 'estudo-da-folha.log'), encoding='utf-8').read().strip().split('\n')[-1]   # a última linha é o resultado (professor.py), inteira: a conversa o lê
        except OSError: fim = ''
        log('o estudo da folha acabou (saiu %s): %s' % (p.returncode, fim[:600]))
        if c.get('estado') == 'estudando': E.folha(CX, 'parado', 'a escola', resumo=fim)   # acabou sozinho (pausado ou cancelado, o estado é o que o dono pôs)
        return None
    if c.get('estado') != 'estudando' or _vivo(c.get('pid')): return None   # desligado — ou um professor de antes de o plantão religar ainda trabalha
    E.conta_o_comeco('estuda', 'A folha: o professor lê e a escola prova', 'aula')
    FOLHA['proc'] = liga(); E.folha(CX, 'estudando', c.get('por'), pid=FOLHA['proc'].pid)
    log('o estudo da folha começou (%s)' % (c.get('por') or '?')); return FOLHA['proc']


def por_motivo(log=print, motivos=None):
    """a cada batida: o que do cérebro roda por MOTIVO (cerebro/ciclo.motivos — um livro mudou, há caso novo), numa linha ao lado; uma de
    cada vez. motivos = a prova troca."""
    if MOTIVO['linha'] and MOTIVO['linha'].is_alive(): return None
    if motivos is None: sys.path.insert(0, casa.cerebro()); import ciclo; motivos = ciclo.motivos
    def volta():
        try: r = motivos()
        except Exception as e: r = {'erro': '%s: %s' % (type(e).__name__, str(e)[:200])}
        if r: log('o cérebro reagiu (por motivo): ' + json.dumps(r, ensure_ascii=False, default=str)[:600])
    MOTIVO['linha'] = threading.Thread(target=volta, daemon=True); MOTIVO['linha'].start()
    return MOTIVO['linha']


# O INTELECTO MAIOR FICA LIGADO enquanto o plantão vive (dono 16/12 19:15–20:02: "instalar o intelecto maior no lugar do intelecto menor… instala
# todo ele"; plano work/esbocos/intelecto-maior-no-cerebro, parte 1b): o ligar e o usar são do cérebro (cerebro/intelecto/maior.py) — aqui só
# se mantém UM de pé, na placa de vídeo (a voz gera no processador desde 16/12: a placa é dele). A conversa e a aula usam esse mesmo. Não liga
# com o plantão pausado nem com um estudo rodando que não seja dos que pedem a placa toda (PLACA_TODA) (a aula que achar a porta vazia liga o dela e desliga ao sair). O plantão que recomeça com
# código novo acha o mesmo de pé e segue com ele. O maior da conversa nasce PURO, sem LoRA (18/12); o que está de pé ainda carregando um é religado sem ele
# uma vez, com o plantão livre (sem estudo e sem trabalho do Argus) — se voltar sem ele, fica dito e segue.
# ONDE ELE RODA (dono 17/12 07:20–07:25; os números: maior.INTEIRO/FORA/SILENCIO/PRAZO): com o TREINO de um LoRA rodando e a conversa
# calada, ele fica FORA DA PLACA (roda no processador, mais devagar, e o treino usa a placa toda); a conversa o usou → volta a INTEIRO (o treino percebe pela placa e se encolhe
# sozinho: escola/lora.py, Teto); o treino acabou → inteiro. A troca é desligar e ligar no outro tamanho (~7 s), nunca com uma conversa sendo
# atendida nem com outro estudo rodando (a aula da escola usa este mesmo servidor). Ele nunca sai da placa.
MAIOR = {'proc': None, 'desde': 0.0, 'disse': '', 'estado': None}   # estado: a última novidade dele, que o bate() leva à caixa (o tamanho do que está de pé mora em maior.DE_PE)


# OS ESTUDOS QUE PEDEM A PLACA TODA: os que carregam o modelo CHEIO dela na escola (não cabem dois dela na placa: 3.471 + ~3.400 de 8.188 MiB,
# medido 18/12 — o estudo transborda para a memória comum e leva minutos por leitura). O treino de um LoRA e a nota dele (a nota liga um
# segundo servidor com o LoRA da escola; dono 18/12 08:02: "Tira o intelecto então e coloca no processador, memória"). (A escola do juiz, que lia no
# Intelecto de pé, saiu em 19/12 com a nota à parte: work/obsoletos/juiz-a-parte-ate-19-12.) O script e o primeiro argumento.
PLACA_TODA = {'escola/lora.py': ('treina', 'vigia', 'nota')}


def estudo_pede_a_placa():
    """o estudo que roda agora é dos que pedem a placa toda (PLACA_TODA)? Só com eles o maior sai da placa."""
    script, args = E.o_que_roda()
    return any(script.endswith(s) and args[:1] and args[0] in A for s, A in PLACA_TODA.items()) if script else False


def camadas_do_maior(maior, treinando, usado_ha):
    """quantas camadas o maior deve ter na placa AGORA: fora da placa só com o treino rodando e a conversa calada há mais que o SILENCIO"""
    return maior.FORA if treinando and usado_ha >= maior.SILENCIO else maior.INTEIRO


def _desliga_maior(maior):
    for w in E._pids_windows('llama-server.exe*--port %d' % maior.PORTA): mata(w, True)
    MAIOR['proc'] = None; maior.DE_PE['camadas'] = None; MAIOR['outro_jeito'] = None


def _de_outro_jeito(maior):
    """o que está de pé foi ligado de um jeito que a conversa não pode ter (maior.de_outro_jeito)? Perguntado ao Windows uma vez por servidor"""
    if MAIOR.get('outro_jeito') is None: MAIOR['outro_jeito'] = maior.de_outro_jeito()
    return MAIOR['outro_jeito']


def maior_de_pe(log=print):   # a cada volta do plantão (ele acorda também quando o Intelecto cai: maior.liga — casa.acorda_quando_sair)
    sys.path.insert(0, casa.cerebro()); from intelecto import maior
    def diz(k, texto):   # cada novidade uma vez
        if MAIOR['disse'] != k: MAIOR['disse'] = k; log(texto); MAIOR['estado'] = time.strftime('%d/%m %H:%M:%S ') + texto; bate()   # também na caixa (estado.json): vê-se sem procurar
    if maior.vivo(prazo=2):
        if maior.DE_PE['camadas'] is None: maior.DE_PE.update(camadas=maior.camadas())   # como o que está de pé foi ligado (lido uma vez)
        c = sorted(maior.carregados()); antigo = (['ainda carrega o LoRA de %s' % ', '.join(c)] if c else []) + ['de um jeito que reparte o contexto da conversa'] * _de_outro_jeito(maior)
        # O QUE ESTÁ DE PÉ LIGADO DE UM JEITO DE ANTES é religado como a conversa precisa (maior.liga: puro — dono 17–18/12, "tira o lora"),
        # com ninguém a usá-lo, nunca no meio de uma conversa
        if antigo and MAIOR.get('trocou') != antigo and not (P.pausado() or E.rodando() or T._RODANDO or conversa_em_curso()):
            MAIOR['trocou'] = antigo; diz('troca', 'o Intelecto maior ligado %s: desligo e ligo de novo' % ' e '.join(antigo))
            _desliga_maior(maior); return False
        treinando = estudo_pede_a_placa(); quer = camadas_do_maior(maior, treinando, maior.usado())
        if maior.DE_PE['camadas'] not in (None, quer) and not (P.pausado() or conversa_em_curso() or (E.rodando() and not treinando)):
            diz('tamanho %d' % quer, 'o Intelecto maior passa a %s: desligo e ligo nesse tamanho' % ('FORA DA PLACA (um estudo que pede a placa toda está rodando e a conversa está calada)' if quer == maior.FORA
                                                                                              else 'INTEIRO (%s)' % ('a conversa o usou' if treinando else 'o treino acabou')))
            _desliga_maior(maior); return False
        diz('vivo %s %s' % (maior.DE_PE['camadas'], antigo), 'o Intelecto maior está ligado (porta %d)%s%s · a placa: %s MiB' % (maior.PORTA, ' FORA DA PLACA (roda no processador)' if maior.DE_PE['camadas'] == maior.FORA else '', antigo and ' · AINDA %s (religo quando ninguém o estiver usando)' % ' e '.join(antigo) or ' · puro, sem LoRA', maior.placa())); return True
    p = MAIOR['proc']
    if p and p.poll() is None:   # o modelo carregando — ou de pé e fora do alcance do plantão
        if time.time() - MAIOR['desde'] > 240: diz('longe', 'o Intelecto maior: o servidor está de pé há mais de 4 min e o plantão não o alcança na porta %d' % maior.PORTA)
        return False
    if p: diz('caiu', 'o Intelecto maior saiu (código %s): ligo de novo' % p.poll())
    treinando = estudo_pede_a_placa()
    if P.pausado() or (E.rodando() and not treinando): return False   # com outro estudo rodando não liga (a aula que achar a porta vazia liga o dela); com o treino do LoRA, liga fora da placa
    quer = camadas_do_maior(maior, treinando, maior.usado())
    MAIOR['proc'], _ = maior.liga(camadas=quer); maior.DE_PE.update(camadas=quer); MAIOR['desde'] = time.time()
    diz('ligando %d' % quer, 'ligando o Intelecto maior%s · a placa antes: %s MiB' % (' FORA DA PLACA (roda no processador)' if quer == maior.FORA else '', maior.placa()))
    return False


def avisa_trabalho(t):
    """o que o Argus no PC conta dos pedidos vai também à CAIXA (trabalho.log, ao lado do ponte.log): o registro do plantão mora no
    Ubuntu, onde o dono e a sessão não veem — 13/12: dois pedidos parados 15 min sem ninguém saber por quê."""
    print(t, flush=True)
    try:
        with open(os.path.join(CX, 'trabalho.log'), 'a', encoding='utf-8') as f: f.write(time.strftime('%d/%m %H:%M:%S ') + str(t) + '\n')
    except OSError: pass


if __name__ == '__main__':
    if sys.argv[1:] == ['uma']: uma(); sys.exit(0)
    # um plantão só: a trava fica com este processo enquanto ele vive (o ícone só manda ligar; se já há um, este sai)
    import fcntl
    os.makedirs(os.path.dirname(CFG), exist_ok=True)
    trava = open(os.path.join(os.path.dirname(CFG), 'plantao.trava'), 'w')
    try: fcntl.flock(trava, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except OSError: sys.exit(0)
    print('Argus de plantão · caixa:', CX, flush=True)
    try: E.arruma(CX)   # um estudo que ficou "rodando" de antes de religar: a placa fica livre e o estado conta por quê
    except Exception as e: print('estudos (arrumar, segue):', e, flush=True)
    PONTE = []; visto_main = [object()]   # o aviso do main já tratado (um valor que nenhum aviso tem: a 1ª volta sempre olha)
    while True:
        casa.PLANTAO.clear()   # o que acender daqui em diante acorda a próxima volta (nada se perde no meio dela)
        # O AVISO DO MAIN (dono 21/12 18:59: "Tire tudo. Precisa ser por lógica"): o código novo e os pedidos do Claudinho (pelo main) são
        # buscados quando o GitHub avisa (aviso-main.yml → presenca.mjs → ponte_stella.AVISO) — e na 1ª volta; no lugar dos 30 s, 5 min e 1 min
        av_ = getattr(sys.modules.get('ponte_stella'), 'AVISO', None); main_ = av_['main'] if av_ else None
        do_main = main_ != visto_main[0] or getattr(atualiza_argus, 'pendente', False) and not (E.rodando() or T._RODANDO)   # o código novo que esperava um trabalho acabar entra assim que ele acaba, antes do pedido seguinte (24/12: com pedidos um atrás do outro, esperava o próximo envio)
        if do_main:
            visto_main[0] = main_
            try: atualiza_argus()
            except Exception as e: print('não atualizei (segue):', e, flush=True)
            try: confere_motores(sys.stdout)   # motor de outro código (velho ou deixado por outro plantão) não fica vivo
            except Exception as e: print('não conferi os motores (segue):', e, flush=True)
            if not PONTE:   # a ponte liga DEPOIS da primeira atualização: assim ela nasce sempre com o código novo
                PONTE.append(1)
                # a PONTE DA STELLA (Fila 124): os pedidos de voz do celular (stellaPedidos) entram na caixa local e voltam com o áudio
                try:
                    import ponte_stella
                    try: import vigia; vigia._memoria(CX).fuso()   # nasce falando na HORA DO DONO: o último fuso do celular dele (12/12, casa.fuso)
                    except Exception as e: print('fuso: não li o último (%s) — sigo no relógio da máquina' % e, flush=True)
                    sys.path.insert(0, os.path.join(A, 'motor')); import mundo
                    # o CADERNO ÚNICO das cotas (aprovado 06/12 00:12), na nuvem de testes, com o crachá do Argus (ele cuida das máquinas)
                    sys.path.insert(0, casa.cerebro()); import cotas; cotas.usar(cotas.CadernoNuvem(lambda projeto: ponte_stella.cracha('argus', projeto)))
                    threading.Thread(target=ponte_stella.laco, args=(CX, mundo.ffmpeg(), lambda t: print(t, flush=True)), daemon=True).start()
                except Exception as e: print('ponte da Stella não ligou (segue):', e, flush=True)
        try: batida(); entra('esperando pedidos'); uma()
        except Exception as e: print('erro no laço (segue):', e, flush=True)
        # A CABEÇA POR MOTIVO (dono 21/12 00:31: "sim" · "sim" · "concordo"): o pedido que RODA é olhado quando a cabeça DIZ algo (a fala dela, o
        # resultado — trabalho.comeca acorda o plantão) ou acaba, e a resposta que ficou pronta ACORDA a ponte para entregá-la já.
        if not P.pausado('trabalho') and T.anda(avisa_trabalho):
            ps_ = sys.modules.get('ponte_stella')
            if ps_: ps_.ACORDA.set()
        if do_main:   # os pedidos das sessões (no main) viram o Argus no PC — quando o main avisa
            if not P.pausado('trabalho'):
                try: T.olha(R, avisa=avisa_trabalho)
                except Exception as e: avisa_trabalho('trabalho (segue): %r' % e)
        try: maior_de_pe(lambda t: print(t, flush=True))   # o Intelecto maior de pé, na placa (cerebro/intelecto/maior.py)
        except Exception as e: print('o Intelecto maior (segue):', e, flush=True)
        try: por_motivo(lambda t: print(t, flush=True))   # os livros e a lista do que ela não sabe: quando o motivo acontece, não de 30 em 30 min
        except Exception as e: print('o cérebro por motivo (segue):', e, flush=True)
        try: estudo_sozinho(lambda t: print(t, flush=True))   # o ciclo do cérebro (ele mesmo só age de 30 em 30 min)
        except Exception as e: print('ciclo do cérebro (segue):', e, flush=True)
        try: estudo_da_folha(lambda t: print(t, flush=True))   # a folha: ligada pelo dono (Controles da Stella) ou porque encheu
        except Exception as e: print('o estudo da folha (segue):', e, flush=True)
        ps_ = sys.modules.get('ponte_stella')
        if ps_: ps_.ACORDA.set()   # o que acordou o plantão pode ser da ponte também (o estado mudou, a cabeça falou, um controle): ela faz a volta dela
        casa.PLANTAO.wait()   # DORME ATÉ UM AVISO (dono 21/12 18:59 "Precisa ser por lógica"): um pedido na caixa, o aviso do main, um controle do
        # dono, o trabalho da cabeça que disse algo ou acabou, um estudo, o professor ou o Intelecto que acabou (casa.acorda) — no lugar dos 3 s
