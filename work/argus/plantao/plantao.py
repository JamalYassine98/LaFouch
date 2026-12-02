# ARGUS NOVO · Fase A5 (aprovada pelo dono 02/12 00:59): o ARGUS DE PLANTÃO no PC do dono. Liga junto com o Windows (o instalador
# põe o ícone na inicialização) e fica esperando PEDIDOS na caixa de entrada: "confere o app no commit X" (rápida ou completa).
# Pega o pedido, confere com a força do PC (os olhos em paralelo da fila) e devolve o RESULTADO na mesma caixa. PC desligado ou
# pausado = o pedido espera. Pausar/continuar: o ícone ao lado do relógio (plantao/icone.pyw) escreve/apaga a pausa na caixa.
#
# A CAIXA, por enquanto, é uma pasta do PC (D:\Argus\caixa): as sessões que chegam ao PC (a ponte do app do Claude) deixam o
# pedido ali, e o dono também (ícone: "Conferir o app agora"). A caixa na NUVEM DE TESTES (aprovada 00:59, para a Sala e o celular)
# precisa das regras do Firestore, que são da sessão NUVEM (regra 1b) — quando ela existir, esta pasta vira só a cópia local.
#
# Conferir o commit X: o plantão monta X numa pasta própria (git worktree) e põe nela o Argus de HOJE (o do main) — assim o app
# conferido é o do pedido e o Argus é sempre o novo, nunca o Argus velho que o commit X carregava.
#   python3 work/argus/plantao/plantao.py            (o laço: o ícone liga isto no Ubuntu do WSL)
#   python3 work/argus/plantao/plantao.py uma        (faz os pedidos que estão na caixa e sai)
import os, sys, json, time, glob, shutil, subprocess, socket
A = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); R = os.path.dirname(os.path.dirname(A))
CFG = os.path.join(os.path.expanduser('~'), '.argus', 'plantao.json')
def cfg():
    c = {'caixa': os.path.join(os.path.expanduser('~'), 'argus-caixa'), 'trabalho': os.path.join(os.path.expanduser('~'), '.argus', 'conferir')}
    try: c.update(json.load(open(CFG)))
    except Exception: pass
    return c
C = cfg(); CX = C['caixa']
os.environ['ARGUS_PAUSA'] = os.path.join(CX, 'pausa.json')   # o ícone escreve aqui (motor/plantao.py lê)
sys.path.insert(0, os.path.join(A, 'motor')); import plantao as P
for d in ('pedidos', 'resultados', 'feitos'): os.makedirs(os.path.join(CX, d), exist_ok=True)


def git(*a, cwd=R): return subprocess.run(['git', '-C', cwd] + list(a), capture_output=True, text=True)


def batida(fazendo=None, extra=None):
    """O estado do plantão na caixa (o ícone e as sessões leem): vivo, o que faz, pausado."""
    e = {'vivo': time.time(), 'pc': socket.gethostname(), 'fazendo': fazendo, 'pausado': P.pausado()} | (extra or {})
    tmp = os.path.join(CX, '.estado.tmp'); json.dump(e, open(tmp, 'w'), ensure_ascii=False); os.replace(tmp, os.path.join(CX, 'estado.json'))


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
    # o Argus de HOJE no lugar do que o commit carregava (retratos, selos e provas também: o certo de hoje)
    shutil.rmtree(os.path.join(d, 'work', 'argus'), ignore_errors=True)
    shutil.copytree(A, os.path.join(d, 'work', 'argus'), ignore=shutil.ignore_patterns('__pycache__', 'esbocos', 'saida'))
    return d, c


def faz(arq):
    p = json.load(open(arq, encoding='utf-8-sig'))   # utf-8-sig: aceita arquivo com BOM (o ícone antigo, de PowerShell, escrevia assim)
    pid = p.get('id') or os.path.basename(arq)[:-5]; setor = p.get('setor', 'app'); modo = p.get('modo', 'rapida')
    saida = os.path.join(CX, 'resultados', pid); os.makedirs(saida, exist_ok=True)
    batida({'pedido': pid, 'setor': setor, 'modo': modo, 'desde': time.time()})
    res = {'id': pid, 'pedido': p, 'inicio': time.strftime('%Y-%m-%d %H:%M:%S')}
    try:
        d, c = prepara(p.get('commit') or 'origin/main'); res['commit'] = c
        env = dict(os.environ, ARGUS_PLANTAO='1', ARGUS_PAUSA=os.environ['ARGUS_PAUSA'], PATH=os.path.dirname(sys.executable) + os.pathsep + os.environ.get('PATH', ''))   # o python do Argus (com o navegador) primeiro
        with open(os.path.join(saida, 'rodada.log'), 'w') as log:
            t = time.time(); rc = subprocess.run([sys.executable, os.path.join(d, 'work', 'argus', 'setor_%s' % setor, 'porta.py'), modo], cwd=d, env=env, stdout=log, stderr=subprocess.STDOUT).returncode
        res['minutos'] = round((time.time() - t) / 60, 1); res['saiu'] = rc
        j = '/tmp/argus/porta_%s.json' % setor
        if os.path.exists(j): res['porta'] = json.load(open(j))
        rel = '/tmp/argus/relatorio/%s' % setor
        if os.path.isdir(rel): shutil.copytree(rel, os.path.join(saida, 'relatorio'), dirs_exist_ok=True)
        s = os.path.join(d, 'work', 'argus', 'selos', setor + '.json')
        res['selo'] = json.load(open(s)) if os.path.exists(s) and json.load(open(s)).get('commit') == c else None
        res['estado'] = 'pausado' if P.pausado() else ('SELO DADO' if res['selo'] else 'SEM SELO')
    except SystemExit as e: res['estado'] = 'não rodou'; res['motivo'] = str(e)
    except Exception as e: res['estado'] = 'não rodou'; res['motivo'] = '%s: %s' % (type(e).__name__, e)
    res['fim'] = time.strftime('%Y-%m-%d %H:%M:%S')
    json.dump(res, open(os.path.join(saida, 'resultado.json'), 'w'), ensure_ascii=False, indent=1)
    if res['estado'] != 'pausado': shutil.move(arq, os.path.join(CX, 'feitos', os.path.basename(arq)))   # pausado: o pedido fica (continuar retoma)
    batida(None, {'ultimo': {'id': pid, 'estado': res['estado'], 'fim': res['fim']}})
    return res


def chave(p):
    """o que faz dois pedidos serem o MESMO pedido: mesmo setor, mesmo modo, mesmo commit."""
    return (p.get('setor', 'app'), p.get('modo', 'rapida'), p.get('commit') or 'origin/main')


def uma():
    """faz os pedidos da caixa, do mais velho para o mais novo. Um pedido igual a outro que já espera na fila (dois cliques,
    a Sala e o ícone ao mesmo tempo) não roda de novo: vai para repetidos/, sem apagar nada (dono 02/12)."""
    vistos = set()
    for arq in sorted(glob.glob(os.path.join(CX, 'pedidos', '*.json')), key=os.path.getmtime):
        if P.pausado(): return
        try: k = chave(json.load(open(arq, encoding='utf-8-sig')))
        except Exception: k = None
        if k is not None and k in vistos:
            os.makedirs(os.path.join(CX, 'repetidos'), exist_ok=True)
            shutil.move(arq, os.path.join(CX, 'repetidos', os.path.basename(arq))); print('pedido', os.path.basename(arq), '→ repetido', flush=True)
            continue
        vistos.add(k)
        print('pedido', os.path.basename(arq), '→', faz(arq)['estado'], flush=True)


if __name__ == '__main__':
    if sys.argv[1:] == ['uma']: uma(); sys.exit(0)
    # um plantão só: a trava fica com este processo enquanto ele vive (o ícone só manda ligar; se já há um, este sai)
    import fcntl
    os.makedirs(os.path.dirname(CFG), exist_ok=True)
    trava = open(os.path.join(os.path.dirname(CFG), 'plantao.trava'), 'w')
    try: fcntl.flock(trava, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except OSError: sys.exit(0)
    print('Argus de plantão · caixa:', CX, flush=True)
    while True:
        try: batida(); uma()
        except Exception as e: print('erro no laço (segue):', e, flush=True)
        time.sleep(3)   # olha a caixa a cada 3 s: o pedido do dono começa quase na hora (dono 02/12)
