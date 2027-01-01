import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
# O PEDIDO "ESTUDA" (work/esbocos/pedido-estudar/ESBOCO.md, dono 08/12: "como vocês vão ser parte da Stella, é natural que possam usar
# a placa de vídeo de forma LIVRE"): qualquer sessão põe na caixa do PC (D:\LaFouch\Stella\central\pedidos\<id>.json: estuda.pede; pela nuvem
# ele não vem: a regra não o aceita)
#   {"id": "...", "acao": "estuda", "dados": {"commit": "<do main>", "materia": "intelecto|voz", "script": "work/.../x.py", "args": [...],
#                                             "dados_de": "<opcional; sem ele, a pasta da matéria: casa.pc_escola(materia=…)>", "quem": "CLAUDINHO", "porque": "..."}}
# A ESCOLA COM UM MÉTODO SÓ (G2, dono 14/12): todo estudo é de uma MATÉRIA (casa.MATERIAS) — ela escolhe o python (o venv dela) e a pasta.
# e o plantão roda o script Python do projeto (só debaixo de work/, nunca src/ www/ functions/), no commit pedido do main, numa cópia
# só dos estudos (~/.stella/estudos/<commit>: commit_a_parte), com o python das vozes do PC (o que já usa a placa: torch com CUDA). Sem shell solto:
# só [python, script, *args].
# A RESPOSTA: resultados/<id>.log (a saída inteira, ao vivo) + resultados/<id>.json (estado esperando|rodando|pronto|erro|parado,
# começo, fim, a placa). O REGISTRO: estudos/registro.jsonl (quem, o script, o commit, quanto durou — "o que a Stella estudou").
# A VEZ DA PLACA (regra de 05/12: voz e cérebro revezam os 8 GB): um estudo por vez; ele só COMEÇA sem voz/gesto esperando na caixa e
# com a placa livre (o dono jogando/vendo vídeo = placa ocupada → espera); enquanto roda, o plantão nunca espera por ele (a voz e a
# conversa seguem) e ele roda com prioridade baixa no Windows. a conversa (a ferramenta parar_estudos, que o Intelecto determina) / acao 'para_estudos' = para na hora.
import os, json, time, glob, shutil, subprocess, re, threading
import commit_a_parte, no_windows, saude

ESTADOS_FIM = ('pronto', 'erro', 'parado')
COPIAS = os.path.join(os.path.expanduser('~'), '.stella', 'estudos')
PLACA_OCUPADA = 60   # % de uso da placa por outro programa (jogo, vídeo) acima do qual o estudo não começa
_RODANDO = {}   # id -> {'proc', 'log', 'info'} do estudo que ESTE plantão ligou


def _agora(): return time.strftime('%Y-%m-%d %H:%M:%S')
def _arq(CX, pid, ext): return os.path.join(CX, 'resultados', pid + ext)


def _grava(CX, pid, info): saude.grava(_arq(CX, pid, '.json'), info)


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
    if re.match(r'^[A-Za-z]:[\\/]', dados_de) and os.path.exists('/usr/bin/wslpath'): dados_de = no_windows.do_ubuntu(dados_de)   # D:\… visto do Ubuntu
    return commit, script, [str(a) for a in args], dados_de


def placa():
    """(nome, uso %, memória usada MiB, total MiB) da placa, ou None sem nvidia-smi."""
    try:
        o = subprocess.run(['nvidia-smi', '--query-gpu=name,utilization.gpu,memory.used,memory.total', '--format=csv,noheader,nounits'],
                           capture_output=True, text=True, timeout=10).stdout.strip().splitlines()[0]
        n, u, m, t = [x.strip() for x in o.split(',')]; return n, int(u), int(m), int(t)
    except Exception: return None


def ocupado(CX):
    """o estudo deve esperar? Devolve o motivo, ou None. Voz/gesto na caixa vem primeiro; a placa ocupada por outro programa espera."""
    for a in glob.glob(os.path.join(CX, 'pedidos', '*.json')):
        try: p = json.load(open(a, encoding='utf-8-sig'))
        except Exception: continue
        if p.get('setor') in ('voz', 'gesto'): return 'a voz vem primeiro (pedido %s esperando)' % os.path.basename(a)
    pl = placa()
    if pl and pl[1] >= PLACA_OCUPADA and not _e_ela(CX): return 'a placa está em uso (%d%%): o dono pode estar jogando ou vendo vídeo' % pl[1]
    return None


def _e_ela(CX):
    """a placa em uso é ELA fazendo uma prova (escola/aula_ao_vivo.a_vez)? Então não é o dono jogando: o pedido começa, e a prova dele espera a vez dela
    (24/12 20:43: o material novo ficava na caixa até o estudo acabar, horas depois)"""
    try: return time.time() - os.path.getmtime(os.path.join(CX, 'a-vez-da-prova')) < 60
    except OSError: return False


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
            import aula_ao_vivo
            a = aula_ao_vivo.Aula(materia, nome, total, faz=faz if faz in aula_ao_vivo.FAZ else 'treino'); a.passo(0); a.fila.put(None)
        except Exception: pass
    threading.Thread(target=vai, daemon=True).start()


def conta_o_fim():
    """TODO ESTUDO QUE TERMINA — pronto, parado ou caído — diz à tela que acabou (dono 17/12 00:48: "quando a aula é parada ela devia
    justamente fazer outra coisa"; a aula parada no meio não chegava ao próprio fim e a Central Stella ficava presa). Numa linha ao lado:
    o plantão não espera a nuvem."""
    def vai():
        try: import aula_ao_vivo; aula_ao_vivo.fecha(); aula_ao_vivo.conta_tela()   # e o boletim: a última nota de cada matéria (dono 17/12 17:44)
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
        cop, c = commit_a_parte.monta(commit, pasta, raiz or casa.raiz(), so_do_main=True)
        alvo = os.path.join(cop, script)
        if not os.path.isfile(alvo): raise ValueError('o script %s não existe no commit %s' % (script, c[:12]))
    except Exception as e:
        info.update({'estado': 'erro', 'motivo': str(e)[:400], 'fim': _agora()}); _grava(CX, pid, info)
        shutil.move(arq, os.path.join(CX, 'feitos', os.path.basename(arq))); return 'erro'
    px = casa.pc_ferramenta(str(d.get('materia')), 'venv', 'Scripts', 'python.exe')   # G2: o estudo roda no python da MATÉRIA (D:\LaFouch\Stella\ferramentas\<matéria>\venv:
    if os.path.exists(px): python = px                                                 # o intelecto tem o sentence-transformers; a voz, o Whisper); sem venv próprio, o das vozes
    win = no_windows.e_de_la(python); cam = no_windows.caminho if win else (lambda x: x)
    env = dict(os.environ, ESTUDO_ID=pid, ESTUDO_DADOS=dados_de, PYTHONUNBUFFERED='1', PYTHONIOENCODING='utf-8')
    esp = casa.pc_espeak() if (win or os.name == 'nt') else {}   # o eSpeak NG do PC para o python das vozes (o phonemizer não o acha sozinho)
    env.update(esp)
    if win: env['WSLENV'] = ':'.join(x for x in (os.environ.get('WSLENV', ''), 'ESTUDO_ID', 'ESTUDO_DADOS/p', 'PYTHONUNBUFFERED', 'PYTHONIOENCODING') + tuple(esp) if x)
    log = open(_arq(CX, pid, '.log'), 'w', encoding='utf-8')
    log.write('# estudo %s · %s · commit %s · %s\n' % (pid, script, c[:12], _agora())); log.flush()
    pr = casa.acorda_quando_sair(subprocess.Popen([python, cam(alvo)] + args, cwd=os.path.dirname(alvo), env=env, stdout=log, stderr=subprocess.STDOUT))   # acabou: o plantão fecha o estudo já
    pl = placa()
    info.update({'estado': 'rodando', 'commit': c, 'comeco': _agora(), '_t': time.time(), 'python': python, 'args': args, 'dados_de': dados_de,
                 'placa': pl and {'nome': pl[0], 'memoria_usada_mib': pl[2], 'memoria_total_mib': pl[3]}})
    info.pop('motivo', None)
    _RODANDO[pid] = {'arq': arq, 'proc': pr, 'log': log, 'info': info, 'CX': CX, 'marca': cam(cop)}
    conta_o_comeco(str(d.get('materia')), str(d.get('nome') or d.get('porque') or '%s %s' % (os.path.basename(script), ' '.join(args))), d.get('faz'))   # a Central mostra TODO estudo que começa: o nome e o que ela faz vêm do pedido
    _grava(CX, pid, {k: v for k, v in info.items() if not k.startswith('_')})
    shutil.move(arq, os.path.join(CX, 'feitos', os.path.basename(arq)))
    if win:   # prioridade baixa no Windows: o dono usando o PC não sente o estudo
        time.sleep(1)
        for w in no_windows.processos(cam(cop)): no_windows.sem_pressa(w)
    return 'rodando'


def pausado(CX):
    """o DONO pausou (ou cancelou) o estudo nos Controles da Stella? Vale para TODO estudo, também os pedidos das sessões (dono 24/12 17:52: "Pausei o
    estudo mas ela meio que continuou estudando" — a pausa só alcançava a folha)."""
    c = folha(CX); return c.get('por') == 'dono' and c.get('estado') in ('pausado', 'parado')


def para(CX, motivo='o dono mandou parar', volta=False):
    """'Stella, para os estudos': para o estudo que roda na hora (o processo e os filhos dele, no Windows também) e devolve os
    pedidos de estudo que esperavam para feitos/ (nada se apaga). Devolve quantos parou. volta = é uma PAUSA: o que rodava volta à caixa e
    os que esperam ficam nela; quando o dono continuar, o plantão os faz (o que parou no meio recomeça)."""
    n = 0
    for pid, e in list(_RODANDO.items()):
        if e['proc'].poll() is None:
            if no_windows.e_de_la(e['info'].get('python', '')):
                for w in no_windows.processos(e['marca']): no_windows.desliga(w)
            e['proc'].kill()
            try: e['proc'].wait(10)
            except subprocess.TimeoutExpired: pass
        e['log'].write('\n# parado: %s (%s)\n' % (motivo, _agora())); e['info']['motivo'] = motivo; _fecha(pid, e, 'parado'); n += 1
        feito = os.path.join(CX, 'feitos', os.path.basename(e['arq']))
        if volta and os.path.exists(feito): shutil.move(feito, e['arq'])
    if volta: return n
    for a in glob.glob(os.path.join(CX, 'pedidos', '*.json')):
        try: p = json.load(open(a, encoding='utf-8-sig'))
        except Exception: continue
        if p.get('acao') == 'estuda':
            pid = p.get('id') or os.path.basename(a)[:-5]
            _grava(CX, pid, {'id': pid, 'estado': 'parado', 'motivo': motivo, 'fim': _agora(), 'script': (p.get('dados') or {}).get('script')})
            shutil.move(a, os.path.join(CX, 'feitos', os.path.basename(a))); n += 1
    return n


def pede_parar(CX, por='dono'):
    """o pedido de parar na caixa (a conversa e a ponte usam isto; o plantão acorda e atende já)."""
    pid = 'para-estudos-%d' % int(time.time() * 1000); os.makedirs(os.path.join(CX, 'pedidos'), exist_ok=True)
    json.dump({'id': pid, 'acao': 'para_estudos', 'por': por}, open(os.path.join(CX, 'pedidos', pid + '.json'), 'w', encoding='utf-8')); casa.acorda()
    return pid


def pede(CX, dados, pid=None):
    """o pedido de estudo na caixa (a ponte usa isto para os pedidos da nuvem). Devolve o id."""
    pid = pid or 'estudo-%d' % int(time.time() * 1000); os.makedirs(os.path.join(CX, 'pedidos'), exist_ok=True)
    json.dump({'id': pid, 'acao': 'estuda', 'dados': dados}, open(os.path.join(CX, 'pedidos', pid + '.json'), 'w', encoding='utf-8'), ensure_ascii=False); casa.acorda()
    return pid


def _main_de_agora():
    g = lambda *a: subprocess.run(['git', '-C', casa.raiz(), *a], capture_output=True, text=True); g('fetch', '-q', 'origin'); return g('rev-parse', 'origin/main').stdout.strip()


def pede_um(CX, comeco, script, args, materia, porque):
    """um estudo que ela mesma pede (ciclo), no main de agora, um de cada vez: com outro do mesmo começo já na caixa, ou rodando, espera (None). script = o
    programa, a partir de work/stella/"""
    if glob.glob(os.path.join(CX, 'pedidos', comeco + '*.json')): return None
    for a in glob.glob(os.path.join(CX, 'resultados', comeco + '*.json')):
        try:
            if json.load(open(a, encoding='utf-8')).get('estado') not in ESTADOS_FIM: return None
        except (OSError, ValueError): pass
    commit = _main_de_agora()
    if not commit: raise RuntimeError('sem o main de agora')
    return pede(CX, {'commit': commit, 'materia': materia, 'script': 'work/stella/' + script, 'args': args, 'quem': 'STELLA', 'porque': porque}, comeco + str(int(time.time())))


# A PROVA DA ESCOLA PELA CONVERSA (dono 20/12: "eu posso pedir isso a ela agora?" — o boletim era de 15–17/12 e ele não sabia se ainda valia;
# work/esbocos/stella-fala/ESBOCO.md §H): a cabeça (a Stella, o Argus, quem nascer) PEDE a prova de uma aula à escola e lê a nota — pelo que já
# existe: o pedido "estuda" (acima: a placa, um por vez, ao vivo na Central, o boletim no fim) e a prova da aula (escola/treina.py aula … super N:
# perguntas novas, gabarito certo por construção). Na linha de comando: estuda.py notas · prova <matéria> <NN> · nota <id>.
def _aula_de(materia, nn):
    A = sorted(glob.glob(casa.escola('intelecto', 'base', str(materia), '%s-*.json' % str(nn).zfill(2))))
    if not A: raise ValueError('não há a aula %s de "%s". As matérias e as aulas: %s' % (nn, materia, ' · '.join('%s (%s)' % (os.path.basename(d), ', '.join(sorted(os.path.basename(x)[:2] for x in glob.glob(os.path.join(d, '*.json'))))) for d in sorted(glob.glob(casa.escola('intelecto', 'base', '*'))) if os.path.isdir(d))))
    return A[0]


def notas():
    """a última nota de cada AULA (o boletim mostra a última da matéria) → [{materia, aula, nota, em}]; a aula sem prova feita vem com nota None."""
    import aula_ao_vivo
    N = {}
    for m, arq, v, cam in aula_ao_vivo.provas(): N.setdefault((m, aula_ao_vivo.nome_da_aula(arq)), (v, time.strftime('%d/%m %H:%M', time.localtime(os.path.getmtime(cam)))))
    return [{'materia': os.path.basename(os.path.dirname(x)), 'aula': os.path.basename(x)[:2], 'nome': os.path.basename(x)[3:-5], 'nota': N.get((os.path.basename(os.path.dirname(x)), aula_ao_vivo.nome_da_aula(x)), (None, None))[0],
             'em': N.get((os.path.basename(os.path.dirname(x)), aula_ao_vivo.nome_da_aula(x)), (None, None))[1]} for x in sorted(glob.glob(casa.escola('intelecto', 'base', '*', '*.json')))]


def prova(materia, nn, n=100, quem='a cabeça (conversa)', CX=None):
    """pede à escola a prova da aula NN da matéria (n perguntas novas). Devolve o id do pedido — a nota: nota(id)."""
    arq = _aula_de(materia, nn)
    return pede(CX or casa.pc_central(), {'commit': _main_de_agora(), 'materia': 'intelecto', 'script': 'work/stella/escola/treina.py', 'args': ['aula', str(materia), os.path.basename(arq)[:2], 'super', str(int(n))],
                                         'nome': 'a prova de %s, aula %s' % (materia, os.path.basename(arq)[:2]), 'faz': 'prova', 'quem': quem, 'porque': 'o dono pediu refazer a prova (a nota do boletim ainda vale?)'},
                'prova-%s-%s-%s' % (materia, os.path.basename(arq)[:2], time.strftime('%m%d-%H%M%S')))


def nota(pid, CX=None, espera=100):
    """a prova pedida: espera até `espera` s por ela e devolve {estado, motivo?} — e, pronta: a nota, as perguntas, a nota de ANTES (a prova
    anterior da mesma aula) e onde ela mais errou (os 3 piores moldes) e as dúvidas que declarou (até 3)."""
    CX = CX or casa.pc_central(); m = re.fullmatch(r'prova-(.+)-(\d\d)-\d{4}-\d{6}', str(pid))
    if not m: raise ValueError('"%s" não é o id de uma prova pedida (estuda.py prova …)' % pid)
    fim = time.time() + espera; info = {}
    while True:
        try: info = json.load(open(_arq(CX, pid, '.json'), encoding='utf-8'))
        except (OSError, ValueError): info = {'estado': 'na caixa', 'motivo': 'o plantão ainda não pegou o pedido'}
        if info.get('estado') in ESTADOS_FIM or time.time() >= fim: break
        time.sleep(5)
    r = {k: info.get(k) for k in ('estado', 'motivo') if info.get(k)}
    if info.get('estado') != 'pronto': return r
    import aula_ao_vivo
    arq = os.path.basename(_aula_de(m.group(1), m.group(2)))
    P = [(v, cam) for mt, a, v, cam in aula_ao_vivo.provas() if (mt, aula_ao_vivo.nome_da_aula(a)) == (m.group(1), aula_ao_vivo.nome_da_aula(arq))]
    try: desde = time.mktime(time.strptime(str(info.get('comeco')), '%Y-%m-%d %H:%M:%S'))
    except ValueError: desde = 0
    if not P or os.path.getmtime(P[0][1]) < desde: return dict(r, motivo='a prova terminou mas não achei o resultado dela (veja %s)' % _arq(CX, pid, '.log'))   # o resultado mais novo é de ANTES desta prova: ela não gravou a nota
    res = json.load(open(P[0][1], encoding='utf-8'))
    pior = sorted(((int(x.split('/')[0]) / max(1, int(x.split('/')[1])), k, x) for k, x in (res.get('por_molde_%') or {}).items()))[:3]
    return dict(r, materia=m.group(1), aula=m.group(2), nota=res.get('tudo_certo_%'), perguntas=res.get('perguntas'), antes=P[1][0] if len(P) > 1 else None,
                onde_mais_errou=['%s: %s certas' % (k, x) for f, k, x in pior if f < 1], duvidas=[d for d in (res.get('duvidas') or [])[:3]])


CONTROLE = {'inicia': 'estudando', 'continua': 'estudando', 'pausa': 'pausado', 'cancela': 'parado'}   # o que o dono toca nos Controles da Stella → o estado do estudo da folha


def folha(CX, estado=None, por=None, **mais):
    """O ESTUDO DA FOLHA, LIGADO OU NÃO (<caixa>/estudo-da-folha.json): {'estado': 'estudando' | 'pausado' | 'parado', 'por': 'dono' | 'a folha
    encheu' | 'a escola' (terminou), 'em', 'pid' (o professor rodando), 'resumo'}. Sem estado = só lê. Um lugar só: o botão da Central (central_stella.faz 'controle'), a folha
    cheia (ciclo.a_folha_encheu) e quem estuda (estuda_a_folha)."""
    arq = os.path.join(CX, 'estudo-da-folha.json')
    if estado is None:
        try: return json.load(open(arq, encoding='utf-8'))
        except (OSError, ValueError): return {'estado': 'parado'}
    c = dict(mais, estado=estado, por=por, em=_agora()); saude.grava(arq, c)
    casa.acorda(); return c   # quem estuda é o plantão, que dorme até um aviso: sem este, o estudo ligado pela conversa esperava outra coisa acordá-lo (21/12 23:26: "ela ta estudando?")


# ── ESTUDA A FOLHA ─────────────────────────────────────────────────────────────────────────

_PROFESSOR = {'proc': None}      # o professor que ESTE plantão ligou


def _liga_o_professor(CX):
    """o professor é um programa AO LADO (escola/professor.py): a prova da escola troca a memória pela de ensaio enquanto dura, e dentro do plantão a
    conversa leria o ensaio"""
    return casa.acorda_quando_sair(subprocess.Popen([sys.executable, casa.escola('professor.py')], stdout=open(os.path.join(CX, 'estudo-da-folha.log'), 'a', encoding='utf-8'), stderr=subprocess.STDOUT))


def _ainda_vive(pid):
    """o professor ligado antes de o plantão recomeçar com código novo ainda trabalha? (é o mesmo processo: ele continua filho, e morto só some depois de
    recolhido)"""
    try:
        if os.waitpid(int(pid), os.WNOHANG)[0]: return False
    except ChildProcessError: pass
    except (OSError, ValueError, TypeError): return False
    try: os.kill(int(pid), 0); return True
    except OSError: return False


def estuda_a_folha(CX, log=print, liga=_liga_o_professor):
    """ESTUDA A FOLHA (dono 19/12; parado por ordem dele): ligado nos Controles, ou porque ela encheu (folha) → o professor lê e a escola prova. Pausado
    ou cancelado, o próprio professor para entre um passo e o outro, e o que já leu está marcado. Acabou: o estado diz como"""
    p, c = _PROFESSOR['proc'], folha(CX)
    if p is not None:
        if p.poll() is None: return
        _PROFESSOR['proc'] = None; conta_o_fim()
        try: fim = open(os.path.join(CX, 'estudo-da-folha.log'), encoding='utf-8').read().strip().split('\n')[-1]   # a última linha é o resultado: a conversa o lê
        except OSError: fim = ''
        log('o estudo da folha acabou (saiu %s): %s' % (p.returncode, fim[:600]))
        if c.get('estado') == 'estudando': folha(CX, 'parado', 'a escola', resumo=fim)    # (pausado ou cancelado: fica o que o dono pôs)
    elif c.get('estado') == 'estudando' and not _ainda_vive(c.get('pid')):
        conta_o_comeco('estuda', 'A folha: o professor lê e a escola prova', 'aula'); _PROFESSOR['proc'] = liga(CX); folha(CX, 'estudando', c.get('por'), pid=_PROFESSOR['proc'].pid)
        log('o estudo da folha começou (%s)' % (c.get('por') or '?'))


def arruma(CX, pasta=COPIAS):
    """o plantão ligou de novo: um estudo que ficou 'rodando' de antes não tem mais quem o acompanhe — para o processo que sobrou
    (a placa fica livre) e marca o estado com o motivo. Nada se apaga."""
    if os.path.isdir(pasta) and os.path.exists('/usr/bin/wslpath'):
        for w in no_windows.processos(no_windows.caminho(pasta)): no_windows.desliga(w)
    for j in glob.glob(os.path.join(CX, 'resultados', '*.json')):
        try: v = json.load(open(j, encoding='utf-8'))
        except Exception: continue
        if v.get('estado') == 'rodando' and v.get('id') not in _RODANDO:
            v.update({'estado': 'erro', 'motivo': 'o plantão religou no meio do estudo', 'fim': _agora()}); _grava(CX, v['id'], v); conta_o_fim()


if __name__ == '__main__':   # a prova da escola pela conversa (acima): estuda.py notas · prova <matéria> <NN> · nota <id>
    a = sys.argv[1:]
    try:
        if a == ['notas']: print(json.dumps(notas(), ensure_ascii=False))
        elif a[:1] == ['prova'] and len(a) == 3: print(prova(a[1], a[2]))
        elif a[:1] == ['nota'] and len(a) == 2: print(json.dumps(nota(a[1]), ensure_ascii=False))
        else: sys.exit('uso: estuda.py notas | prova <matéria> <NN> | nota <id>')
    except ValueError as e: sys.exit(str(e))
