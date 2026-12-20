import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
# O PEDIDO "ESTUDA" (work/esbocos/pedido-estudar/ESBOCO.md, dono 08/12: "como vocês vão ser parte da Stella, é natural que possam usar
# a placa de vídeo de forma LIVRE"): qualquer sessão põe na caixa do PC (D:\LaFouch\Stella\central\pedidos\<id>.json, pela ponte do app, ou
# stellaPedidos acao 'estuda' pela nuvem)
#   {"id": "...", "acao": "estuda", "dados": {"commit": "<do main>", "materia": "intelecto|voz", "script": "work/.../x.py", "args": [...],
#                                             "dados_de": "<opcional; sem ele, a pasta da matéria: casa.pc_escola(materia=…)>", "quem": "TRACO", "porque": "..."}}
# A ESCOLA COM UM MÉTODO SÓ (G2, dono 14/12): todo estudo é de uma MATÉRIA (casa.MATERIAS) — ela escolhe o python (o venv dela) e a pasta.
# e o plantão roda o script Python do projeto (só debaixo de work/, nunca src/ www/ functions/), no commit pedido do main, numa cópia
# só dos estudos (~/.stella/estudos/<commit>), com o python das vozes do PC (o que já usa a placa: torch com CUDA). Sem shell solto:
# só [python, script, *args].
# A RESPOSTA: resultados/<id>.log (a saída inteira, ao vivo) + resultados/<id>.json (estado esperando|rodando|pronto|erro|parado,
# começo, fim, a placa). O REGISTRO: estudos/registro.jsonl (quem, o script, o commit, quanto durou — "o que a Stella estudou").
# A VEZ DA PLACA (regra de 05/12: voz e cérebro revezam os 8 GB): um estudo por vez; ele só COMEÇA sem voz/gesto esperando na caixa e
# com a placa livre (o dono jogando/vendo vídeo = placa ocupada → espera); enquanto roda, o plantão nunca espera por ele (a voz e a
# conversa seguem) e ele roda com prioridade baixa no Windows. "Stella, para os estudos" (conversa) / acao 'para_estudos' = para na hora.
import os, json, time, glob, shutil, subprocess, re, threading

ESTADOS_FIM = ('pronto', 'erro', 'parado')
COPIAS = os.path.join(os.path.expanduser('~'), '.stella', 'estudos')
PARA_ORDEM = re.compile(r'^\s*(?:stella[\s,:]+)?(?:para|pare|parar)\s+(?:os\s+|o\s+)?estudos?\s*[.!]*\s*$', re.I)
PLACA_OCUPADA = 60   # % de uso da placa por outro programa (jogo, vídeo) acima do qual o estudo não começa
_RODANDO = globals().get('_RODANDO') or {}   # id -> {'proc', 'log', 'info'} do estudo que ESTE plantão ligou (a ponte recarrega o código: o dicionário fica)


def _agora(): return time.strftime('%Y-%m-%d %H:%M:%S')
def _arq(CX, pid, ext): return os.path.join(CX, 'resultados', pid + ext)


def _grava(CX, pid, info):
    sys.path.append(casa.central()); import saude
    saude.grava(_arq(CX, pid, '.json'), info)


def valida(p):
    """o pedido → (commit, script, args, dados_de); levanta ValueError com o motivo se ele pede algo fora do combinado."""
    d = p.get('dados') or {}
    commit = str(d.get('commit') or '').strip(); script = str(d.get('script') or '').strip().replace('\\', '/')
    args = d.get('args') or []
    if not re.fullmatch(r'[0-9a-f]{7,40}', commit): raise ValueError('commit inválido (precisa do hash do main)')
    partes = script.split('/')
    if not (script.startswith('work/') and script.endswith('.py')) or '..' in partes or '' in partes:
        raise ValueError('o script precisa ser um .py do projeto debaixo de work/')
    if not (isinstance(args, list) and all(isinstance(a, (str, int, float)) for a in args)): raise ValueError('args precisa ser uma lista de textos')
    mt = str(d.get('materia') or '').strip()   # G2 (a escola com um método só, dono 14/12): TODO estudo é de uma MATÉRIA — ela diz o python e a pasta
    if mt not in casa.MATERIAS: raise ValueError('falta a matéria do estudo (%s)' % ' · '.join(casa.MATERIAS))
    dados_de = str(d.get('dados_de') or casa.pc_escola(materia=mt))   # a pasta dos dados: a da matéria na escola da casa, se o pedido não disser outra
    if re.match(r'^[A-Za-z]:[\\/]', dados_de) and os.path.exists('/usr/bin/wslpath'):   # D:\... vindo da ponte, visto do Ubuntu
        dados_de = subprocess.run(['wslpath', '-u', dados_de], capture_output=True, text=True).stdout.strip() or dados_de
    return commit, script, [str(a) for a in args], dados_de


def copia(commit, raiz=None, pasta=COPIAS):
    """a cópia só dos estudos no commit pedido (git worktree, como as conferências). O commit precisa estar no main."""
    raiz = raiz or casa.raiz()
    g = lambda *a: subprocess.run(['git', '-C', raiz] + list(a), capture_output=True, text=True)
    g('fetch', '-q', 'origin')
    c = g('rev-parse', '--verify', commit + '^{commit}').stdout.strip()
    if not c: raise ValueError('o commit %s não existe' % commit)
    if g('merge-base', '--is-ancestor', c, 'origin/main').returncode: raise ValueError('o commit %s não está no main' % commit[:12])
    d = os.path.join(pasta, c[:12])
    velhas = sorted((x for x in glob.glob(os.path.join(pasta, '*')) if x != d), key=os.path.getmtime)[:-2]   # ficam as 3 mais novas
    for v in velhas: g('worktree', 'remove', '--force', v); shutil.rmtree(v, ignore_errors=True)
    g('worktree', 'prune')
    if not os.path.isdir(d):
        os.makedirs(pasta, exist_ok=True); r = g('worktree', 'add', '-f', '--detach', d, c)
        if r.returncode: raise ValueError('não montei o commit: ' + r.stderr[-300:])
    return d, c


def placa():
    """(nome, uso %, memória usada MiB, total MiB) da placa, ou None sem nvidia-smi."""
    try:
        o = subprocess.run(['nvidia-smi', '--query-gpu=name,utilization.gpu,memory.used,memory.total', '--format=csv,noheader,nounits'],
                           capture_output=True, text=True, timeout=10).stdout.strip().splitlines()[0]
        n, u, m, t = [x.strip() for x in o.split(',')]; return n, int(u), int(m), int(t)
    except Exception: return None


def _ps(cmd):
    return subprocess.run(['powershell.exe', '-NoProfile', '-Command', cmd], capture_output=True, text=True, timeout=30).stdout


def _pids_windows(marca):
    """os processos do Windows cujo comando tem a marca (a pasta da cópia dos estudos)."""
    m = marca.replace("'", "''")
    o = _ps("Get-CimInstance Win32_Process | Where-Object { $_.CommandLine -like '*%s*' } | ForEach-Object { $_.ProcessId }" % m)
    return [int(x) for x in o.split() if x.strip().isdigit()]


def _no_windows(python): return python.endswith('.exe') and os.path.exists('/usr/bin/wslpath')   # o python do Windows chamado do Ubuntu


def _win(x): return subprocess.run(['wslpath', '-w', x], capture_output=True, text=True).stdout.strip()


def ocupado(CX):
    """o estudo deve esperar? Devolve o motivo, ou None. Voz/gesto na caixa vem primeiro; a placa ocupada por outro programa espera."""
    for a in glob.glob(os.path.join(CX, 'pedidos', '*.json')):
        try: p = json.load(open(a, encoding='utf-8-sig'))
        except Exception: continue
        if p.get('setor') in ('voz', 'gesto'): return 'a voz vem primeiro (pedido %s esperando)' % os.path.basename(a)
    pl = placa()
    if pl and pl[1] >= PLACA_OCUPADA: return 'a placa está em uso (%d%%): o dono pode estar jogando ou vendo vídeo' % pl[1]
    return None


def rodando():
    """o id do estudo que roda agora (ou None) — e fecha o que terminou."""
    for pid, e in list(_RODANDO.items()):
        if e['proc'].poll() is None: return pid
        _fecha(pid, e)
    return None


def o_que_roda():
    """(o script, os argumentos) do estudo que roda agora, ou (None, []) — quem divide a placa com ele (o Intelecto maior) precisa saber QUAL é"""
    i = (_RODANDO.get(rodando()) or {}).get('info') or {}
    return i.get('script'), list(i.get('args') or [])


def _fecha(pid, e, estado=None):
    rc = e['proc'].poll(); info = e['info']; e['log'].close(); _RODANDO.pop(pid, None)
    info.update({'estado': estado or ('pronto' if rc == 0 else 'erro'), 'saiu': rc, 'fim': _agora(),
                 'minutos': round((time.time() - info['_t']) / 60, 1)})
    _grava(e['CX'], pid, {k: v for k, v in info.items() if not k.startswith('_')})
    reg = os.path.join(e['CX'], 'estudos', 'registro.jsonl'); os.makedirs(os.path.dirname(reg), exist_ok=True)
    with open(reg, 'a', encoding='utf-8') as f:
        f.write(json.dumps({k: info.get(k) for k in ('id', 'quem', 'porque', 'script', 'commit', 'comeco', 'fim', 'minutos', 'estado')}, ensure_ascii=False) + '\n')
    conta_o_fim()


def conta_o_comeco(materia, nome, faz=None, total=0):
    """TODO ESTUDO QUE COMEÇA diz à tela o que é (dono 18/12, com um treino rodando e a Central em "tempo livre": "pq não vejo ela estudando?" ·
    "pq não é automático?"): QUEM LIGA conta — no mesmo lugar do fim (conta_o_fim) e pela mesma peça da escola (aula_ao_vivo.Aula: o passo 0).
    O programa do estudo não precisa lembrar de nada; se tiver perguntas, acrescenta o detalhe depois. faz = uma linha da tabela da tela
    (aula_ao_vivo.FAZ); sem ela, 'treino'. Numa linha ao lado: quem liga não espera a nuvem."""
    def vai():
        try:
            sys.path.insert(0, casa.escola()); import aula_ao_vivo
            a = aula_ao_vivo.Aula(materia, nome, total, faz=faz if faz in aula_ao_vivo.FAZ else 'treino'); a.passo(0); a.fila.put(None)
        except Exception: pass
    threading.Thread(target=vai, daemon=True).start()


def conta_o_fim():
    """TODO ESTUDO QUE TERMINA — pronto, parado ou caído — diz à tela que acabou (dono 17/12 00:48: "quando a aula é parada ela devia
    justamente fazer outra coisa"; a aula parada no meio não chegava ao próprio fim e a Central Stella ficava presa). Numa linha ao lado:
    o plantão não espera a nuvem."""
    def vai():
        try: sys.path.insert(0, casa.escola()); import aula_ao_vivo; aula_ao_vivo.fecha(); aula_ao_vivo.conta_boletim()   # e o boletim: a última nota de cada matéria (dono 17/12 17:44)
        except Exception: pass
    threading.Thread(target=vai, daemon=True).start()


def comeca(CX, arq, python, raiz=None, pasta=COPIAS):
    """tenta começar o estudo do pedido <arq>. Devolve 'esperando' (fica na caixa), 'rodando' ou 'erro' (vai para feitos/)."""
    p = json.load(open(arq, encoding='utf-8-sig')); pid = p.get('id') or os.path.basename(arq)[:-5]
    d = p.get('dados') or {}
    info = {'id': pid, 'quem': d.get('quem'), 'porque': d.get('porque'), 'script': d.get('script'), 'pedido_em': _agora()}
    os.makedirs(os.path.join(CX, 'resultados'), exist_ok=True); os.makedirs(os.path.join(CX, 'feitos'), exist_ok=True)
    try:
        commit, script, args, dados_de = valida(p)
        espera = rodando() and 'outro estudo está rodando (%s)' % rodando() or ocupado(CX)
        if espera:
            info.update({'estado': 'esperando', 'motivo': espera}); _grava(CX, pid, info); return 'esperando'
        cop, c = copia(commit, raiz, pasta)
        alvo = os.path.join(cop, script)
        if not os.path.isfile(alvo): raise ValueError('o script %s não existe no commit %s' % (script, c[:12]))
    except Exception as e:
        info.update({'estado': 'erro', 'motivo': str(e)[:400], 'fim': _agora()}); _grava(CX, pid, info)
        shutil.move(arq, os.path.join(CX, 'feitos', os.path.basename(arq))); return 'erro'
    px = casa.pc_ferramenta(str(d.get('materia')), 'venv', 'Scripts', 'python.exe')   # G2: o estudo roda no python da MATÉRIA (D:\LaFouch\Stella\ferramentas\<matéria>\venv:
    if os.path.exists(px): python = px                                                 # o intelecto tem o sentence-transformers; a voz, o Whisper); sem venv próprio, o das vozes
    win = _no_windows(python); cam = _win if win else (lambda x: x)
    env = dict(os.environ, ESTUDO_ID=pid, ESTUDO_DADOS=dados_de, PYTHONUNBUFFERED='1', PYTHONIOENCODING='utf-8')
    esp = casa.pc_espeak() if (win or os.name == 'nt') else {}   # o eSpeak NG do PC para o python das vozes (o phonemizer não o acha sozinho)
    env.update(esp)
    if win: env['WSLENV'] = ':'.join(x for x in (os.environ.get('WSLENV', ''), 'ESTUDO_ID', 'ESTUDO_DADOS/p', 'PYTHONUNBUFFERED', 'PYTHONIOENCODING') + tuple(esp) if x)
    log = open(_arq(CX, pid, '.log'), 'w', encoding='utf-8')
    log.write('# estudo %s · %s · commit %s · %s\n' % (pid, script, c[:12], _agora())); log.flush()
    pr = subprocess.Popen([python, cam(alvo)] + args, cwd=os.path.dirname(alvo), env=env, stdout=log, stderr=subprocess.STDOUT)
    pl = placa()
    info.update({'estado': 'rodando', 'commit': c, 'comeco': _agora(), '_t': time.time(), 'python': python, 'args': args, 'dados_de': dados_de,
                 'placa': pl and {'nome': pl[0], 'memoria_usada_mib': pl[2], 'memoria_total_mib': pl[3]}})
    info.pop('motivo', None)
    _RODANDO[pid] = {'proc': pr, 'log': log, 'info': info, 'CX': CX, 'marca': cam(cop)}
    conta_o_comeco(str(d.get('materia')), str(d.get('nome') or d.get('porque') or '%s %s' % (os.path.basename(script), ' '.join(args))), d.get('faz'))   # a Central mostra TODO estudo que começa: o nome e o que ela faz vêm do pedido
    _grava(CX, pid, {k: v for k, v in info.items() if not k.startswith('_')})
    shutil.move(arq, os.path.join(CX, 'feitos', os.path.basename(arq)))
    if win:   # prioridade baixa no Windows: o dono usando o PC não sente o estudo
        time.sleep(1)
        for w in _pids_windows(cam(cop)):
            _ps('$p = Get-Process -Id %d -ErrorAction SilentlyContinue; if ($p) { $p.PriorityClass = "BelowNormal" }' % w)
    return 'rodando'


def para(CX, motivo='o dono mandou parar'):
    """'Stella, para os estudos': para o estudo que roda na hora (o processo e os filhos dele, no Windows também) e devolve os
    pedidos de estudo que esperavam para feitos/ (nada se apaga). Devolve quantos parou."""
    n = 0
    for pid, e in list(_RODANDO.items()):
        if e['proc'].poll() is None:
            if _no_windows(e['info'].get('python', '')):
                for w in _pids_windows(e['marca']): subprocess.run(['taskkill.exe', '/T', '/F', '/PID', str(w)], capture_output=True)
            e['proc'].kill()
            try: e['proc'].wait(10)
            except subprocess.TimeoutExpired: pass
        e['log'].write('\n# parado: %s (%s)\n' % (motivo, _agora())); e['info']['motivo'] = motivo; _fecha(pid, e, 'parado'); n += 1
    for a in glob.glob(os.path.join(CX, 'pedidos', '*.json')):
        try: p = json.load(open(a, encoding='utf-8-sig'))
        except Exception: continue
        if p.get('acao') == 'estuda':
            pid = p.get('id') or os.path.basename(a)[:-5]
            _grava(CX, pid, {'id': pid, 'estado': 'parado', 'motivo': motivo, 'fim': _agora(), 'script': (p.get('dados') or {}).get('script')})
            shutil.move(a, os.path.join(CX, 'feitos', os.path.basename(a))); n += 1
    return n


def pede_parar(CX, por='dono'):
    """o pedido de parar na caixa (a conversa e a ponte usam isto; o plantão atende na próxima volta, em até 3 s)."""
    pid = 'para-estudos-%d' % int(time.time() * 1000); os.makedirs(os.path.join(CX, 'pedidos'), exist_ok=True)
    json.dump({'id': pid, 'acao': 'para_estudos', 'por': por}, open(os.path.join(CX, 'pedidos', pid + '.json'), 'w', encoding='utf-8'))
    return pid


def pede(CX, dados, pid=None):
    """o pedido de estudo na caixa (a ponte usa isto para os pedidos da nuvem). Devolve o id."""
    pid = pid or 'estudo-%d' % int(time.time() * 1000); os.makedirs(os.path.join(CX, 'pedidos'), exist_ok=True)
    json.dump({'id': pid, 'acao': 'estuda', 'dados': dados}, open(os.path.join(CX, 'pedidos', pid + '.json'), 'w', encoding='utf-8'), ensure_ascii=False)
    return pid


CONTROLE = {'inicia': 'estudando', 'continua': 'estudando', 'pausa': 'pausado', 'cancela': 'parado'}   # o que o dono toca nos Controles da Stella → o estado do estudo da folha


def folha(CX, estado=None, por=None, **mais):
    """O ESTUDO DA FOLHA, LIGADO OU NÃO (<caixa>/estudo-da-folha.json): {'estado': 'estudando' | 'pausado' | 'parado', 'por': 'dono' | 'a folha
    encheu' | 'a escola' (terminou), 'em', 'pid' (o professor rodando), 'resumo'}. Sem estado = só lê. Um lugar só: o botão da Central (ponte_stella.atende 'controle'), a folha
    cheia (cerebro/ciclo._liga_folha) e quem estuda (plantao.estudo_da_folha)."""
    arq = os.path.join(CX, 'estudo-da-folha.json')
    if estado is None:
        try: return json.load(open(arq, encoding='utf-8'))
        except (OSError, ValueError): return {'estado': 'parado'}
    sys.path.append(casa.central()); import saude
    c = dict(mais, estado=estado, por=por, em=_agora()); saude.grava(arq, c); return c


def arruma(CX, pasta=COPIAS):
    """o plantão ligou de novo: um estudo que ficou 'rodando' de antes não tem mais quem o acompanhe — para o processo que sobrou
    (a placa fica livre) e marca o estado com o motivo. Nada se apaga."""
    if os.path.isdir(pasta) and os.path.exists('/usr/bin/wslpath'):
        for w in _pids_windows(_win(pasta)): subprocess.run(['taskkill.exe', '/T', '/F', '/PID', str(w)], capture_output=True)
    for j in glob.glob(os.path.join(CX, 'resultados', '*.json')):
        try: v = json.load(open(j, encoding='utf-8'))
        except Exception: continue
        if v.get('estado') == 'rodando' and v.get('id') not in _RODANDO:
            v.update({'estado': 'erro', 'motivo': 'o plantão religou no meio do estudo', 'fim': _agora()}); _grava(CX, v['id'], v); conta_o_fim()
