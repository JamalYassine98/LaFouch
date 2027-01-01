"""O PEDIDO "ESTUDA": o treino, a prova e a aula rodam no PC, na placa, um de cada vez.

    <caixa>/pedidos/<id>.json: {"id", "acao": "estuda", "dados": {"commit": do main, "materia": "intelecto" | "voz", "script": "work/…/x.py", "args", "dados_de"?, "nome"?, "faz"?, "quem", "porque"}}
    → ◇ vale? (valida) → ◇ pode começar? (ocupado: a voz e o gesto vêm primeiro; a placa pode ser do dono) → roda ao lado, com prioridade baixa, numa cópia só dos estudos, no commit
      pedido, com o python da matéria (comeca) → o plantão o fecha quando sai (rodando), ou o dono manda parar (para)
    a resposta: resultados/<id>.log, ao vivo, e <id>.json (esperando · rodando · pronto · erro · parado); o registro do que ela estudou: estudos/registro.jsonl

Só [python, programa do projeto, argumentos]: nunca um comando solto. A linha de comando é a da prova pedida (prova_pedida). É a página "estuda_pedido" do circuito."""
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
import glob, json, os, re, shutil, subprocess, time
import aviso, commit_a_parte, conta_o_estudo, no_windows, saude

ESTADOS_FIM = ('pronto', 'erro', 'parado')
COPIAS = os.path.join(os.path.expanduser('~'), '.stella', 'estudos')
PLACA_OCUPADA = 60               # % de uso da placa por outro programa (um jogo, um vídeo): acima disto, o estudo espera
_RODANDO = {}                    # o id → {'proc', 'log', 'info', …} do estudo que ESTE plantão ligou


def _agora(): return time.strftime('%Y-%m-%d %H:%M:%S')
def resultado(CX, pid, ext): return os.path.join(CX, 'resultados', pid + ext)
def _grava(CX, pid, info): saude.grava(resultado(CX, pid, '.json'), {k: v for k, v in info.items() if not k.startswith('_')})
def _feito(CX, arq): return os.path.join(CX, 'feitos', os.path.basename(arq))


# ── PEDE ────────────────────────────────────────────────────────────────────────────────

def _na_caixa(CX, pid, **p):
    os.makedirs(os.path.join(CX, 'pedidos'), exist_ok=True)
    json.dump({'id': pid, **p}, open(os.path.join(CX, 'pedidos', pid + '.json'), 'w', encoding='utf-8'), ensure_ascii=False); aviso.acorda(); return pid


def pede(CX, dados, pid=None):
    """um estudo na caixa, e o plantão acorda → o id"""
    return _na_caixa(CX, pid or 'estudo-%d' % int(time.time() * 1000), acao='estuda', dados=dados)


def pede_parar(CX, por='dono'):
    """o pedido de parar: o plantão acorda e atende já → o id"""
    return _na_caixa(CX, 'para-estudos-%d' % int(time.time() * 1000), acao='para_estudos', por=por)


def main_de_agora():
    g = lambda *a: subprocess.run(['git', '-C', casa.raiz(), *a], capture_output=True, text=True); g('fetch', '-q', 'origin'); return g('rev-parse', 'origin/main').stdout.strip()


def pede_um(CX, comeco, script, args, materia, porque):
    """um estudo que ela mesma pede, no main de agora. Com outro do mesmo começo na caixa, ou rodando: None. script = a partir de work/stella/"""
    if glob.glob(os.path.join(CX, 'pedidos', comeco + '*.json')): return None
    for a in glob.glob(os.path.join(CX, 'resultados', comeco + '*.json')):
        try:
            if json.load(open(a, encoding='utf-8')).get('estado') not in ESTADOS_FIM: return None
        except (OSError, ValueError): pass
    commit = main_de_agora()
    if not commit: raise RuntimeError('sem o main de agora')
    return pede(CX, {'commit': commit, 'materia': materia, 'script': 'work/stella/' + script, 'args': args, 'quem': 'STELLA', 'porque': porque}, comeco + str(int(time.time())))


# ── ◇ VALE? ◇ PODE COMEÇAR? ─────────────────────────────────────────────────────────────────────

def valida(p):
    """◇ O PEDIDO VALE? → (commit, programa, argumentos, a pasta dos dados); não: ValueError, com o motivo"""
    d = p.get('dados') or {}
    commit = str(d.get('commit') or '').strip(); script = str(d.get('script') or '').strip().replace('\\', '/')
    args = d.get('args') or []
    if not re.fullmatch(r'[0-9a-f]{7,40}', commit): raise ValueError('commit inválido (precisa do hash do main)')
    partes = script.split('/')
    if not (script.startswith('work/') and script.endswith('.py')) or '..' in partes or '' in partes:
        raise ValueError('o script precisa ser um .py do projeto debaixo de work/')
    if not (isinstance(args, list) and all(isinstance(a, (str, int, float)) for a in args)): raise ValueError('args precisa ser uma lista de textos')
    mt = str(d.get('materia') or '').strip()
    if mt not in casa.MATERIAS: raise ValueError('falta a matéria do estudo (%s)' % ' · '.join(casa.MATERIAS))
    dados_de = str(d.get('dados_de') or casa.pc_escola(materia=mt))
    if re.match(r'^[A-Za-z]:[\\/]', dados_de) and os.path.exists('/usr/bin/wslpath'): dados_de = no_windows.do_ubuntu(dados_de)      # D:\… visto do Ubuntu
    return commit, script, [str(a) for a in args], dados_de


def placa():
    """→ (nome, uso %, memória usada MiB, total MiB), ou None: sem placa aqui"""
    try:
        o = subprocess.run(['nvidia-smi', '--query-gpu=name,utilization.gpu,memory.used,memory.total', '--format=csv,noheader,nounits'],
                           capture_output=True, text=True, timeout=10).stdout.strip().splitlines()[0]
        n, u, m, t = [x.strip() for x in o.split(',')]; return n, int(u), int(m), int(t)
    except Exception: return None


def ocupado(CX):
    """◇ PODE COMEÇAR? → None = sim, ou por que esperar"""
    for a, p in _pedidos(CX):
        if p.get('setor') in ('voz', 'gesto'): return 'a voz vem primeiro (pedido %s esperando)' % os.path.basename(a)
    pl = placa()
    if pl and pl[1] >= PLACA_OCUPADA and not _e_ela(CX): return 'a placa está em uso (%d%%): o dono pode estar jogando ou vendo vídeo' % pl[1]
    return None


def _pedidos(CX):
    """os pedidos que dá para ler na caixa → (o arquivo, o pedido)"""
    for a in glob.glob(os.path.join(CX, 'pedidos', '*.json')):
        try: p = json.load(open(a, encoding='utf-8-sig'))
        except Exception: continue
        yield a, p


def _e_ela(CX):
    """◇ quem usa a placa é ela, fazendo uma prova (aula_ao_vivo.a_vez)? Então o pedido começa, e a prova dele espera a vez dela"""
    try: return time.time() - os.path.getmtime(os.path.join(CX, 'a-vez-da-prova')) < 60
    except OSError: return False


# ── RODA ────────────────────────────────────────────────────────────────────────────────

def comeca(CX, arq, python, raiz=None, pasta=COPIAS):
    """tenta começar o pedido <arq> → 'esperando' (fica na caixa, com o motivo), 'rodando' ou 'erro' (os dois vão para feitos/). python = o das vozes: o de quem não tem o da matéria"""
    p = json.load(open(arq, encoding='utf-8-sig')); pid = p.get('id') or os.path.basename(arq)[:-5]
    d = p.get('dados') or {}
    info = {'id': pid, 'quem': d.get('quem'), 'porque': d.get('porque'), 'script': d.get('script'), 'pedido_em': _agora()}
    os.makedirs(os.path.join(CX, 'resultados'), exist_ok=True); os.makedirs(os.path.join(CX, 'feitos'), exist_ok=True)
    try:
        commit, script, args, dados_de = valida(p)
        espera = rodando() and 'outro estudo está rodando (%s)' % rodando() or ocupado(CX)
        if espera: _grava(CX, pid, dict(info, estado='esperando', motivo=espera)); return 'esperando'
        copia, c = commit_a_parte.monta(commit, pasta, raiz or casa.raiz(), so_do_main=True)
        alvo = os.path.join(copia, script)
        if not os.path.isfile(alvo): raise ValueError('o script %s não existe no commit %s' % (script, c[:12]))
    except Exception as e:
        _grava(CX, pid, dict(info, estado='erro', motivo=str(e)[:400], fim=_agora())); shutil.move(arq, _feito(CX, arq)); return 'erro'
    da_materia = casa.pc_ferramenta(str(d.get('materia')), 'venv', 'Scripts', 'python.exe')
    if os.path.exists(da_materia): python = da_materia
    win = no_windows.e_de_la(python); cam = no_windows.caminho if win else (lambda x: x)
    log = open(resultado(CX, pid, '.log'), 'w', encoding='utf-8')
    log.write('# estudo %s · %s · commit %s · %s\n' % (pid, script, c[:12], _agora())); log.flush()
    proc = aviso.acorda_quando_sair(subprocess.Popen([python, cam(alvo)] + args, cwd=os.path.dirname(alvo), env=_ambiente(pid, dados_de, win), stdout=log, stderr=subprocess.STDOUT))      # acabou: o plantão o fecha já
    pl = placa()
    info.update({'estado': 'rodando', 'commit': c, 'comeco': _agora(), '_t': time.time(), 'python': python, 'args': args, 'dados_de': dados_de,
                 'placa': pl and {'nome': pl[0], 'memoria_usada_mib': pl[2], 'memoria_total_mib': pl[3]}})
    _RODANDO[pid] = {'arq': arq, 'proc': proc, 'log': log, 'info': info, 'CX': CX, 'marca': cam(copia)}
    conta_o_estudo.comeco(str(d.get('materia')), str(d.get('nome') or d.get('porque') or '%s %s' % (os.path.basename(script), ' '.join(args))), d.get('faz'))
    _grava(CX, pid, info); shutil.move(arq, _feito(CX, arq))
    if win:                      # prioridade baixa: o dono, usando o PC, não sente o estudo
        time.sleep(1)
        for w in no_windows.processos(cam(copia)): no_windows.sem_pressa(w)
    return 'rodando'


def _ambiente(pid, dados_de, win):
    """o que o programa do estudo recebe: quem ele é, onde estão os dados, e o eSpeak do PC, que o python das vozes não acha sozinho"""
    env = dict(os.environ, ESTUDO_ID=pid, ESTUDO_DADOS=dados_de, PYTHONUNBUFFERED='1', PYTHONIOENCODING='utf-8')
    espeak = casa.pc_espeak() if (win or os.name == 'nt') else {}; env.update(espeak)
    if win: env['WSLENV'] = ':'.join(x for x in (os.environ.get('WSLENV', ''), 'ESTUDO_ID', 'ESTUDO_DADOS/p', 'PYTHONUNBUFFERED', 'PYTHONIOENCODING') + tuple(espeak) if x)
    return env


def rodando():
    """o id do estudo que roda agora, ou None; e fecha o que terminou"""
    for pid, e in list(_RODANDO.items()):
        if e['proc'].poll() is None: return pid
        fecha(pid, e)
    return None


def fecha(pid, e, estado=None):
    """FECHA E ANOTA: o resultado, uma linha no registro, e a tela"""
    saiu = e['proc'].poll(); info = e['info']; e['log'].close(); _RODANDO.pop(pid, None)
    info.update({'estado': estado or ('pronto' if saiu == 0 else 'erro'), 'saiu': saiu, 'fim': _agora(),
                 'minutos': round((time.time() - info['_t']) / 60, 1)})
    _grava(e['CX'], pid, info)
    registro = os.path.join(e['CX'], 'estudos', 'registro.jsonl'); os.makedirs(os.path.dirname(registro), exist_ok=True)
    with open(registro, 'a', encoding='utf-8') as f:
        f.write(json.dumps({k: info.get(k) for k in ('id', 'quem', 'porque', 'script', 'commit', 'comeco', 'fim', 'minutos', 'estado')}, ensure_ascii=False) + '\n')
    conta_o_estudo.fim()


# ── PARA ────────────────────────────────────────────────────────────────────────────────

def para(CX, motivo='o dono mandou parar', volta=False):
    """PARA NA HORA o que roda (no Windows, também os filhos dele) → quantos parou. volta = é uma pausa: ele volta à caixa, com os que esperam, e recomeça depois. Sem volta: os que esperavam
    vão para feitos/ (nada se apaga)"""
    n = 0
    for pid, e in list(_RODANDO.items()):
        if e['proc'].poll() is None:
            if no_windows.e_de_la(e['info'].get('python', '')):
                for w in no_windows.processos(e['marca']): no_windows.desliga(w)
            e['proc'].kill()
            try: e['proc'].wait(10)
            except subprocess.TimeoutExpired: pass
        e['log'].write('\n# parado: %s (%s)\n' % (motivo, _agora())); e['info']['motivo'] = motivo; fecha(pid, e, 'parado'); n += 1
        if volta and os.path.exists(_feito(CX, e['arq'])): shutil.move(_feito(CX, e['arq']), e['arq'])
    if volta: return n
    for a, p in _pedidos(CX):
        if p.get('acao') != 'estuda': continue
        pid = p.get('id') or os.path.basename(a)[:-5]
        _grava(CX, pid, {'id': pid, 'estado': 'parado', 'motivo': motivo, 'fim': _agora(), 'script': (p.get('dados') or {}).get('script')})
        shutil.move(a, _feito(CX, a)); n += 1
    return n


def arruma(CX, pasta=COPIAS):
    """o plantão ligou de novo: o estudo que ficou 'rodando' de antes não tem mais quem o acompanhe → para o que sobrou (a placa fica livre), e diz o motivo"""
    if os.path.isdir(pasta) and os.path.exists('/usr/bin/wslpath'):
        for w in no_windows.processos(no_windows.caminho(pasta)): no_windows.desliga(w)
    for j in glob.glob(os.path.join(CX, 'resultados', '*.json')):
        try: v = json.load(open(j, encoding='utf-8'))
        except Exception: continue
        if v.get('estado') == 'rodando' and v.get('id') not in _RODANDO:
            v.update({'estado': 'erro', 'motivo': 'o plantão religou no meio do estudo', 'fim': _agora()}); _grava(CX, v['id'], v); conta_o_estudo.fim()


if __name__ == '__main__':       # a prova pedida na conversa
    import prova_pedida; a = sys.argv[1:]; diz = lambda r: print(json.dumps(r, ensure_ascii=False))
    try:
        if a == ['notas']: diz(prova_pedida.notas())
        elif a[:1] == ['prova'] and len(a) == 3: print(prova_pedida.prova(a[1], a[2]))
        elif a[:1] == ['nota'] and len(a) == 2: diz(prova_pedida.nota(a[1]))
        else: sys.exit('uso: estuda.py notas | prova <matéria> <NN> | nota <id>')
    except ValueError as e: sys.exit(str(e))
