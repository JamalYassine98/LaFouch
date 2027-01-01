# ARGUS NOVO · Fase A2 + A3 (aprovadas pelo dono 02/12 00:59): os OLHOS EM PARALELO e o RETOMAR APÓS QUEDA, num lugar só.
# O trabalho de uma rodada vira ITENS (uma tela num modo: "Início · escuro · comparador"). Até 8 olhos trabalham ao mesmo tempo, cada
# um com o seu navegador (um processo por olho: o navegador de um nunca atrapalha o do outro). Cada item pronto fica GRAVADO na hora,
# com o commit: se a rodada cair (o PC desligou, faltou luz, alguém pausou), rodar de novo no MESMO commit pula o que já foi feito;
# commit diferente = tudo de novo. O selo só sai com TODOS os itens do mesmo commit (setor_app/porta.py).
# A fila também é o que a Sala vai mostrar (Fase C): o progresso fica em <estado>/progresso.json (quem trabalha em quê, quanto falta).
#   fila.roda(setor, commit, itens, olhos=8)   itens = [(chave, 'modulo:funcao', args)] — a função recebe (pw, navegador, *args)
#   e devolve algo que vira JSON. O resultado de cada item volta num dicionário chave → resultado.
import os, sys, json, time, hashlib, importlib, multiprocessing as mp, traceback, tempfile
A = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ESTADO = os.environ.get('ARGUS_ESTADO') or os.path.join(os.path.expanduser('~'), '.argus', 'rodadas')   # fora do projeto: não vai para o git
OLHOS = int(os.environ.get('ARGUS_OLHOS') or min(8, max(1, (os.cpu_count() or 2) - 1)))   # até 8 (os 8 olhos do aro); deixa 1 núcleo livre


def versao_argus():
    """A impressão digital do Argus que está conferindo (motor, setores e retratos): um item feito por outro Argus (ou com outros
    retratos) NÃO vale para retomar — o certo pode ter mudado. Vai junto com o commit no nome da rodada."""
    h = hashlib.sha1()
    for raiz in ('motor', 'setor_app', 'setor_site', 'setor_nuvem', 'retratos'):
        for d, ds, fs in sorted(os.walk(os.path.join(A, raiz))):
            ds[:] = sorted(x for x in ds if x != '__pycache__')
            for f in sorted(fs):
                if f.endswith(('.py', '.js', '.json', '.mjs')):
                    st = os.stat(os.path.join(d, f)); h.update(('%s|%d|%d\n' % (os.path.relpath(os.path.join(d, f), A), st.st_size, int(st.st_mtime))).encode())
    return h.hexdigest()[:10]


def pasta(setor, commit):
    d = os.path.join(ESTADO, setor, commit[:24]); os.makedirs(os.path.join(d, 'itens'), exist_ok=True); return d


def _nome(chave): return hashlib.sha1(json.dumps(chave, ensure_ascii=False, sort_keys=True).encode()).hexdigest()[:16]


def _grava(arq, dado):   # grava inteiro ou nada (arquivo temporário + troca): uma queda no meio nunca deixa meio item
    fd, tmp = tempfile.mkstemp(dir=os.path.dirname(arq)); os.write(fd, json.dumps(dado, ensure_ascii=False).encode()); os.close(fd); os.replace(tmp, arq)


def feito(setor, commit, chave):
    f = os.path.join(pasta(setor, commit), 'itens', _nome(chave) + '.json')
    return json.load(open(f)) if os.path.exists(f) else None


# ── o olho (um processo): abre o próprio navegador uma vez e faz os itens que recebe ───────────────────────────────────────────────
_OLHO = {}
ORDEM = (6, 5, 4, 3, 2, 1, 7, 0)   # a 1ª câmera é a que o próprio Argus usa no app, e a última a da pesquisa: ficam para o fim


def _abre_olho(env):
    os.environ.update(env)   # ARGUS_PORTA etc.: o olho usa a cópia que a rodada já serve (nunca sobe outra)
    sys.path[:0] = [os.path.join(A, 'motor'), os.path.join(A, 'setor_app'), os.path.join(A, 'setor_site'), os.path.join(os.path.dirname(A), 'kit')]
    import casa, olhos; _OLHO['n'] = casa.OLHOS_TODOS.index(olhos.senta([casa.OLHOS_TODOS[i] for i in ORDEM]) or casa.OLHOS_TODOS[6]) + 1   # a cadeira dele, no grupo dos oito (motor/olhos.py)
    try:   # se o olho não consegue abrir o navegador, ele NÃO some (a fila travaria esperando): cada item dele vira "não conferido"
        from playwright.sync_api import sync_playwright
        import sim
        _OLHO['ctx'] = sync_playwright(); _OLHO['pw'] = _OLHO['ctx'].__enter__(); _OLHO['nav'] = sim.navegador(_OLHO['pw'])
    except BaseException as e: _OLHO['erro'] = 'o olho não abriu o navegador: %s' % e


def _faz(arg):
    setor, commit, chave, alvo, args, olho_dir = arg
    m, fn = alvo.split(':'); t0 = time.time()
    _marca(olho_dir, chave); os.environ['ARGUS_OLHO_DIR'] = olho_dir   # o ao vivo: a tela que este olho abre vira a foto dele
    try:
        if 'erro' in _OLHO: raise SystemExit(_OLHO['erro'])
        nav = _OLHO['nav']
        if not nav.is_connected():   # o navegador do olho caiu: abre outro e segue (o item não se perde)
            import sim; nav = _OLHO['nav'] = sim.navegador(_OLHO['pw'])
        r = {'ok': True, 'resultado': getattr(importlib.import_module(m), fn)(_OLHO['pw'], nav, *args)}
    except SystemExit as e: r = {'ok': False, 'erro': 'não conferido: %s' % e}
    except Exception as e: r = {'ok': False, 'erro': 'não conferido: %s' % ''.join(traceback.format_exception_only(type(e), e)).strip()[:400]}
    r.update(chave=chave, segundos=round(time.time() - t0, 1), commit=commit, olho=os.getpid())
    _grava(os.path.join(pasta(setor, commit), 'itens', _nome(chave) + '.json'), r)
    _marca(olho_dir, None)
    return chave, r


def _marca(olho_dir, chave):   # o que este olho está fazendo agora (a Sala lê)
    try: _grava(os.path.join(olho_dir, '%d.json' % os.getpid()), {'item': chave, 'desde': time.time(), 'n': _OLHO['n']})
    except Exception: pass


# ── a rodada ──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────
def roda(setor, commit, itens, olhos=None, env=None, pausa=None, aviso=print):
    """Faz os itens que faltam neste commit, em paralelo; volta {chave: resultado} de TODOS (os de antes e os de agora).
    pausa = função que diz se é para pausar (o ícone do PC / a Sala): o olho termina o item que está fazendo e para; a rodada volta
    com o que tem e retomar continua de onde parou."""
    d = pasta(setor, commit); olho_dir = os.path.join(d, 'olhos'); os.makedirs(olho_dir, exist_ok=True)
    for f in os.listdir(olho_dir): os.remove(os.path.join(olho_dir, f))
    todos = {json.dumps(k, ensure_ascii=False): (k, a, x) for k, a, x in itens}   # a mesma chave 2× = 1 item
    res, falta = {}, []
    for kj, (k, a, x) in todos.items():
        r = feito(setor, commit, k)
        (res.__setitem__(kj, r) if r is not None else falta.append((setor, commit, k, a, list(x), olho_dir)))
    _progresso(d, len(todos), len(res), 'rodando' if falta else 'pronta')
    if falta:
        import olhos as cadeiras; olhos = max(1, min(olhos or OLHOS, cadeiras.livres()))   # os que a cabeça já pôs para trabalhar são destes mesmos oito
        aviso('fila %s · %s: %d itens (%d já feitos neste commit, %d a fazer) · %d olhos' % (setor, commit[:9], len(todos), len(res), len(falta), olhos))
        n = min(olhos, len(falta))
        ctx = mp.get_context('spawn')   # processo novo de verdade (o navegador do pai não passa para o filho)
        import aovivo   # a Sala do Teste vê esta fila (só nas rodadas de verdade; uma queda da nuvem não mexe na conferência)
        vivo = aovivo.Sinal(setor, commit, d, set(todos)).comeca() if aovivo.ligado() else None
        try:
            with ctx.Pool(n, initializer=_abre_olho, initargs=(dict(env or {}),)) as pool:
                for chave, r in pool.imap_unordered(_faz, falta):
                    res[json.dumps(chave, ensure_ascii=False)] = r
                    _progresso(d, len(todos), len(res), 'rodando')
                    if pausa and pausa(): aviso('pausado: %d de %d feitos — continuar retoma daqui' % (len(res), len(todos))); pool.terminate(); break
        finally:
            if vivo: vivo.fim()
    _progresso(d, len(todos), len(res), 'pronta' if len(res) == len(todos) else 'pausada')
    return {kj: res[kj] for kj in todos if kj in res}


def _progresso(d, total, feitos, estado):
    try: _grava(os.path.join(d, 'progresso.json'), {'total': total, 'feitos': feitos, 'estado': estado, 'hora': time.time()})
    except Exception: pass


def completa(setor, commit, itens):
    """Todos os itens deste commit estão feitos? (o selo só sai assim)"""
    return all(feito(setor, commit, k) is not None for k, _, _ in itens)
