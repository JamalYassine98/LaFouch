# ARGUS · O APARELHO DELE (Mesa parte 3, parte 2; ESBOCO-MAOS.md). O LaFouch Teste PUBLICADO (o mesmo pacote que o celular do dono
# recebe: /teste/version.json → www-<v>.zip + soma sha256) baixado, conferido, servido no próprio PC com o nome lafouch-teste e aberto
# num navegador do Argus, dentro da cerca (maos.cerca: só o teste) — o aparelho do escritório (no_escritorio) e do exercício.
# As mãos (maos.Maos) mexem só aqui — nunca no celular do dono nem no app oficial.
import glob, hashlib, io, json, os, re, sys, urllib.request, zipfile
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI); sys.path.insert(0, os.path.join(AQUI, '..', 'motor'))
sys.path.insert(0, os.path.join(AQUI, '..', '..', '..', '..', 'kit'))
import maos

TESTE = os.environ.get('ARGUS_TESTE_URL', 'https://jamalyassine98.github.io/LaFouch/teste/')   # o canal do TESTE (src/nucleo/canal.js)
PASTA = os.environ.get('ARGUS_APARELHO', os.path.join(os.path.expanduser('~'), '.argus-aparelho'))   # pacotes baixados (fora do projeto)
PORTA = 8875


def _pega(url):
    with urllib.request.urlopen(url, timeout=60) as r: return r.read()


def baixa():
    """o pacote publicado do Teste, conferido pela soma; guarda um por versão e devolve a pasta www pronta para servir"""
    try: v = json.loads(_pega(TESTE + 'version.json'))
    except (OSError, ValueError) as e:   # A INTERNET FALHOU NA HORA (mesa 14/12 08:46–08:55: o version.json veio vazio no PC e a conferência quebrava):
        # o último pacote já baixado e conferido pela soma serve — e diz que é ele (a versão de antes, não a confirmada agora)
        P = sorted((w for d in glob.glob(os.path.join(PASTA, '*')) for w in (d, os.path.join(d, 'www')) if os.path.exists(os.path.join(w, 'index.html'))), key=os.path.getmtime)
        if not P: raise
        return P[-1], {'v': '(a última baixada — o Teste não respondeu agora: %s)' % type(e).__name__}
    z, soma = str(v.get('zip', '')), str(v.get('soma', ''))
    if not z.startswith(TESTE) or not re.fullmatch(r'[0-9a-f]{64}', soma):   # a mesma conferência do app (src/97-atualiza.js)
        raise SystemExit('pacote do Teste sem endereço ou soma')
    www = os.path.join(PASTA, soma[:16])
    if os.path.exists(os.path.join(www, 'index.html')): return www, v
    b = _pega(z)
    if hashlib.sha256(b).hexdigest() != soma: raise SystemExit('o pacote do Teste não bate com a soma: não abro')
    os.makedirs(www, exist_ok=True)
    with zipfile.ZipFile(io.BytesIO(b)) as zf:
        for n in zf.namelist():   # nada sai da pasta (nome com .. ou absoluto = recusa)
            if n.startswith('/') or '..' in n.split('/'): raise SystemExit('pacote com caminho estranho: ' + n)
        zf.extractall(www)
    if not os.path.exists(os.path.join(www, 'index.html')):   # o zip pode trazer a pasta www dentro
        dentro = os.path.join(www, 'www')
        if os.path.exists(os.path.join(dentro, 'index.html')): return dentro, v
        raise SystemExit('pacote do Teste sem index.html')
    return www, v


DPR = 2   # a foto nítida no celular do dono (20:40: em 1× ela chegava esticada e borrada)


# AS LETRAS DO CELULAR DO DONO (APP 06/12 23:24: "a letra dele não é a do app… por isso os títulos ficam mais largos e diferentes da
# sua tela"). O app pede 'Segoe UI', system-ui…: no Android do dono isso é a Roboto; no Windows do PC era a Segoe UI. O aparelho do
# Argus é o celular do dono, em qualquer computador: as letras do Android (as mesmas do simulador, motor/letras/arquivos) entram
# pela própria página antes de ela nascer (FontFace, servidas no endereço do app — nada da máquina, nada mexe no app).
# a serifa (os títulos, --display: Georgia, serif) é a NOTO SERIF, a do Android do dono (07/12 00:37: "a tela dele continua estranha" —
# a Liberation Serif, de jornal, não é a do celular dele). Arquivos da Noto Serif (OFL) em motor/letras/arquivos.
LETRAS_CELULAR = {'Segoe UI': 'Roboto[wdth,wght].ttf', 'Inter': 'Roboto[wdth,wght].ttf', 'Roboto': 'Roboto[wdth,wght].ttf',
                  'Georgia': 'NotoSerif-latin-400-normal.woff2', 'Times New Roman': 'NotoSerif-latin-400-normal.woff2', 'Noto Serif': 'NotoSerif-latin-400-normal.woff2'}
LETRAS_ITALICO = {'Roboto[wdth,wght].ttf': 'Roboto-Italic[wdth,wght].ttf', 'NotoSerif-latin-400-normal.woff2': 'NotoSerif-latin-400-italic.woff2'}
LETRAS_NEGRITO = {'NotoSerif-latin-400-normal.woff2': 'NotoSerif-latin-700-normal.woff2'}


def letras_do_celular(ctx):
    import sim, json as J
    pasta = os.path.join(sim.LETRAS_DIR, 'arquivos')
    ctx.route('**/__letras__/*', lambda r: r.fulfill(path=os.path.join(pasta, os.path.basename(r.request.url.split('?')[0]).replace('%5B', '[').replace('%5D', ']').replace('%2C', ',')),
                                                      headers={'content-type': 'font/woff2' if r.request.url.split('?')[0].endswith('.woff2') else 'font/ttf', 'cache-control': 'max-age=31536000'}))
    faces = []
    for fam, arq in LETRAS_CELULAR.items():
        variavel = '[' in arq
        faces.append([fam, arq, {'weight': '100 900' if variavel else '400', 'style': 'normal'}])
        if LETRAS_ITALICO.get(arq): faces.append([fam, LETRAS_ITALICO[arq], {'weight': '100 900' if variavel else '400', 'style': 'italic'}])
        if LETRAS_NEGRITO.get(arq): faces.append([fam, LETRAS_NEGRITO[arq], {'weight': '700', 'style': 'normal'}])
    ctx.add_init_script('(' + '''F => { if (!location.protocol.startsWith('http')) return;
      F.forEach(([fam, arq, d]) => { try { document.fonts.add(new FontFace(fam, 'url(/__letras__/' + encodeURIComponent(arq) + ')', d)); } catch (e) {} }); }''' + ')(' + J.dumps(faces) + ')')


class Aparelho:
    """abre(www) → o app rodando. self.maos = as mãos."""
    def __init__(self, pw, perfil=None):
        import sim, aparelhos
        self.pw, self.barrados = pw, []
        W, H, dpr, toque = aparelhos.FAIXA[aparelhos.DONO]   # o mesmo tamanho do celular do dono: a câmera mostra o que ele veria
        # --force-device-scale-factor (dono 06/12 23:06 "a resolução está estranha"): sem ele, o filme do Chrome (screencast) sai em
        # 1× — metade da nitidez do celular dele — e alguns quadros em 2×: o vídeo pulava de nítido para borrado. Com ele, todo quadro é 2×.
        k = dict(executable_path=sim.EXE, args=sim.ARGS + ['--host-resolver-rules=MAP lafouch-teste 127.0.0.1', '--force-device-scale-factor=%d' % DPR])
        if perfil:   # o aparelho do Argus guarda o que aprendeu entre uma mesa e outra (a aprovação do dono, a loja sincronizada)
            self.ctx = pw.chromium.launch_persistent_context(perfil, viewport={'width': W, 'height': H}, device_scale_factor=DPR,
                has_touch=bool(toque), is_mobile=bool(toque), locale='pt-BR', color_scheme='dark', timezone_id=aparelhos.FUSO, **k)
            self.b = None
        else:
            self.b = pw.chromium.launch(**k)
            self.ctx = sim.contexto(self.b, W, H, toque=toque, dpr=DPR, lingua='pt-BR', escuro=True, fuso=aparelhos.FUSO)
        maos.cerca(self.ctx, self.barrados)
        letras_do_celular(self.ctx)
        self.pg = self.ctx.pages[0] if self.ctx.pages else self.ctx.new_page()
        self.maos = maos.Maos(self.pg)

    def abre(self, www, porta=PORTA):
        import esboco
        esboco.serve(www, porta)
        # #test: o mesmo modo do conferidor — as mãos alcançam o app (__LF) e ele não se atualiza sozinho (a versão é a que baixa() trouxe)
        self.pg.goto('http://lafouch-teste:%d/index.html#test' % porta)
        self.pg.wait_for_function('window.__LF', timeout=60000)
        # o canal mora dentro do app (src/nucleo/canal.js): quem diz "sou o teste" é o endereço lafouch-teste, e a faixa TESTE no topo
        faixa = self.pg.evaluate("()=>{const f=document.getElementById('canalFaixa');return location.hostname+'|'+(f?f.textContent:'')}")
        if not faixa.startswith('lafouch-teste|TESTE'): raise SystemExit('o aparelho do Argus abriu um app que não é o Teste (%s)' % faixa)

    def fecha(self):
        (self.b or self.ctx).close()


# AS MÃOS DO ARGUS NO APARELHO DELE (dono 05/12 15:48: aparelho e mãos próprios — ele mexe no LaFouch Teste DELE, nunca no do dono;
# 06/12 18:28: "combinamos dar braços a ele"). Um gesto por pedido, só o que se vê: tocar o botão/linha com aquele texto. Volta o que
# aconteceu em palavras (a tela antes → depois), para o cérebro contar ao dono sem inventar.
def olha(A):
    """OS OLHOS DELE (dono 06/12 20:37: "o botão Ajustes não está visível" — ele lia a tela do DONO, que estava na visita mostrando
    ele mesmo): o que está na tela do aparelho DELE — a tela aberta, o título e tudo o que dá para tocar, a barra de baixo inclusive.
    É a mesma tela em que as mãos tocam e que a câmera mostra."""
    v = A.pg.evaluate("()=>[__LF.S.view, ((document.querySelector('.view:not([hidden]) h1')||{}).innerText||'').trim()]")
    nomes = []
    for t in A.pg.evaluate(maos.ALVOS, ''):
        if t['nome'] and t['nome'] not in nomes: nomes.append(t['nome'])
    return {'tela': v[0], 'textos': ([v[1]] if v[1] else []) + nomes[:30]}


def vai(A, destino):
    """B2 · O CICLO (pacote do dono 21:13): ir até uma tela = o CAMINHO dos retratos aprovados (cerebro/fonte/caminhos.py), passo a passo:
    olha → toca → CONFERE (a tela mudou?) → próximo. Um passo que não muda a tela para tudo e conta onde parou: ele nunca diz que
    chegou sem ter chegado. No fim confere o título da tela (o destino)."""
    sys.path.insert(0, os.path.join(AQUI, '..', '..', '..', 'cerebro')); from fonte import caminhos
    p = caminhos.plano(destino or '')
    if not p: return 'não conheço o caminho para "%s" (sei: %s)' % (destino, ', '.join(caminhos.telas()))
    feitos = []
    for tipo, alvo in p['passos']:
        antes = olha(A)
        try:
            if tipo == 'aba': A.maos.aba(alvo)
            else: A.maos.toca(alvo)
        except maos.Recusa as e: return 'parei antes de "%s": %s (fiz: %s)' % (alvo, e, ' → '.join(feitos) or 'nada')
        except Exception as e: return 'o toque em "%s" falhou (%s; fiz: %s)' % (alvo, type(e).__name__, ' → '.join(feitos) or 'nada')
        A.pg.wait_for_timeout(700); depois = olha(A)
        if depois == antes and not (tipo == 'aba' and antes['tela'] == depois['tela'] and feitos == []):
            return 'parei: tocar em "%s" não mudou a tela (fiquei em %s; fiz: %s)' % (alvo, depois['tela'], ' → '.join(feitos) or 'nada')
        feitos.append(alvo.split(' ')[0] if tipo == 'toca' else alvo)
    fim = olha(A); titulo = (fim['textos'] or [''])[0]
    ok = caminhos._n(p['tela']) in caminhos._n(titulo) or caminhos._n(titulo) in caminhos._n(p['tela'])
    return ('cheguei em %s: %s' if ok else 'fiz o caminho de %s (%s), mas a tela diz "' + titulo + '"') % (p['tela'], ' → '.join(feitos))


def exercicio(pasta, log=print):
    """B6 · o exercício do bug (escola/exercicio.py) com os olhos e as mãos DELE: dois aparelhos novos (o app de hoje e a cópia com o
    defeito), cada um andando pelas telas pelo mapa de caminhos — o aparelho da mesa segue onde está."""
    from playwright.sync_api import sync_playwright
    sys.path[:0] = [os.path.join(AQUI, '..', '..', '..', 'escola'), os.path.join(AQUI, '..', '..', '..', 'cerebro')]
    import exercicio as E
    from fonte import caminhos
    www = baixa()[0]; portas = iter((PORTA + 11, PORTA + 12))
    with sync_playwright() as pw:
        abertos = []
        def abre(w):
            A = Aparelho(pw); A.abre(w, next(portas)); abertos.append(A); return A
        def ir(A, t):   # do lugar em que está (o 1º passo é a aba); se não chegar (tela sem a barra), recomeça do Início
            r = vai(A, t)
            if not str(r).startswith('cheguei'):
                A.pg.goto(A.pg.url.split('#')[0] + '#test'); A.pg.wait_for_function('window.__LF', timeout=60000); r = vai(A, t)
            return r
        try: return E.roda(www, pasta, abre, caminhos.telas(), ir, lambda A: olha(A)['textos'], log)
        finally:
            for A in abertos:
                try: A.fecha()
                except Exception: pass


def _e_tela(alvo):
    """TOCAR NUM NOME DE TELA QUE NÃO ESTÁ À VISTA = IR ATÉ ELA (dono 14/12 15:15, o print: "Na sua tela toque em ajustes" → "não achei"):
    o botão não está nesta tela, mas o nome é de uma tela que o mapa conhece — as mãos andam o caminho, como uma pessoa faria. Um lugar só
    para as duas mãos (o aparelho no PC: faz · o cômodo na sala: no_comodo)."""
    sys.path.insert(0, os.path.join(AQUI, '..', '..', '..', 'cerebro')); from fonte import caminhos
    return bool(caminhos.plano(alvo or ''))


def faz(A, o):
    """um gesto pedido pelo cérebro (acao {"faz":"toca","texto":…}) — pelas MÃOS (maos.toca: só no aparelho dele, com as travas e o
    ponteiro que a câmera mostra), nunca por um clique solto na página."""
    if (o or {}).get('faz') == 'olha': return olha(A)
    if (o or {}).get('faz') in ('vem', 'sai'): return 'não fui à sua tela: para isso o laboratório precisa estar aberto (é por ele que eu chego ao seu celular)'
    if (o or {}).get('faz') == 'vai': return vai(A, o.get('tela'))
    alvo = str((o or {}).get('texto') or '').strip()
    if (o or {}).get('faz') != 'toca' or not alvo: return 'não entendi o gesto pedido'
    antes = A.pg.evaluate("()=>__LF.S.view")
    try: nome = A.maos.toca(alvo)
    except maos.Recusa as e: return vai(A, alvo) if str(e).startswith('não achei') and _e_tela(alvo) else '%s (%s)' % (e, antes)
    except Exception as e: return 'achei "%s", mas o toque falhou (%s)' % (alvo, type(e).__name__)
    A.pg.wait_for_timeout(700); depois = A.pg.evaluate("()=>__LF.S.view")
    return 'toquei em "%s": %s' % (nome, ('fui de %s para %s' % (antes, depois)) if depois != antes else 'fiquei em %s' % antes)


# O ARGUS NO CÔMODO DELE (dono 13/12 14:4x: "a câmera do aparelho do Argus não devia ser quadros e sim o ao vivo, um sistema só"): com a
# mesa aberta, as mãos dele mexem no CÔMODO dele dentro do app do dono — as MESMAS ordens das sessões (ARGUS-nnnn pela sala, cumpridas
# pelo tvCumpre no cômodo; o cursor é o olho dele) — e a câmera dele é esse cômodo, ao vivo, como a de todos. O navegador do PC (e o
# vídeo dele) fica só para quando o app do dono não está com a mesa (o exercício, as provas). O caminho do "vai" é o do mapa (caminhos.py).
VEM_ESPERA = 60   # s: quanto o Argus espera o "Pode" do dono para ir à tela dele


def no_comodo(S, o, espera=25):
    """um gesto do cérebro → ordens na sala, cumpridas no cômodo do Argus; volta o texto no mesmo jeito do faz/vai (vigia.deu lê)."""
    import time
    def ordem(x, prazo=espera):
        S._n = max(getattr(S, '_n', 0), getattr(S, 'inicio', 0)) + 1; n = S._n; S.manda(n, x); t0 = time.time()
        while time.time() - t0 < prazo:
            r = S.resposta(n)
            if r: return r
            time.sleep(0.7)
        return {'ok': False, 'erro': 'o app não respondeu a tempo'}
    def olha_():
        r = ordem({'faz': 'coleta', 'modo': 'retrato'}); c = r.get('coleta') or {}; nomes = []
        for p in c.get('pecas') or []:
            t = str((p or {}).get('texto') or '').strip()
            if t and t not in nomes: nomes.append(t[:60])
        return {'tela': r.get('tela', ''), 'textos': ([c['titulo']] if c.get('titulo') else []) + nomes[:30]}
    faz_ = (o or {}).get('faz')
    if faz_ == 'olha': return olha_()
    # A TELA DO DONO (14/12, aprovado: "um olho por vez"): o Argus vai como as sessões vão — PEDE a vez ('puxa'; o dono vê "Posso ir até a
    # sua tela? · Pode ›") e, com o sim dele e a tela livre, as ordens seguintes (as mesmas) são cumpridas NA TELA DELE; 'sai' devolve
    if faz_ == 'vem':
        t0 = time.time()
        while time.time() - t0 < VEM_ESPERA:
            r = ordem({'faz': 'puxa'})
            if r.get('ok'): return 'cheguei na sua tela (%s)' % r.get('tela', '')
            time.sleep(2)
        return 'não fui à sua tela: o senhor não tocou em "Pode" (ou outro olho está nela)'
    if faz_ == 'sai': r = ordem({'faz': 'solta'}); return 'saí da sua tela' if r.get('ok') else 'não saí (%s)' % r.get('erro')
    if faz_ == 've_dono':   # A SUA TELA AO VIVO (aprovada 13/12): o quadro de agora (o celular tira a cada mudança; sem mudança, o último vale).
        t0 = time.time(); r = ordem({'faz': 'olhar'}, 75)   # na 1ª vez o Android pergunta ao dono: o tempo de ele tocar em "Começar"
        if not r.get('ok') or not r.get('foto'): return {'erro': r.get('erro') or 'o celular não respondeu'}
        while time.time() - t0 < 5:
            b = S.baixa(r['foto'], desde=t0 - 1)
            if b: return {'jpg': b}
            time.sleep(0.5)
        b = S.baixa(r['foto']); return {'jpg': b} if b else {'erro': 'a tela ainda não chegou'}
    if faz_ == 've_video':   # os últimos 20 s em vídeo → a Visão marca (piscou/travou/apagou, sem IA) → só as fotos desses momentos
        r = ordem({'faz': 'olhar'}, 75)
        if r.get('ok'): r = ordem({'faz': 'video'}, 60)
        if not r.get('ok') or not r.get('foto'): return {'erro': r.get('erro') or 'o celular não mandou o vídeo'}
        b = S.baixa(r['foto'])
        if not b: return {'erro': 'o vídeo não chegou'}
        import tempfile; sys.path.insert(0, os.path.join(AQUI, '..', '..', '..', 'cerebro')); import visao   # a VISÃO (cerebro/visao.py): marca piscou/travou/apagou, sem IA
        d = tempfile.mkdtemp(prefix='lf-tela-'); arq = os.path.join(d, 'tela.mp4'); open(arq, 'wb').write(b)
        Q = visao.quadros(arq); M = visao.fotos(Q, visao.olha(Q), os.path.join(d, 'momentos'))
        return {'momentos': [{k: v for k, v in m.items() if k != 'i'} for m in M], 'segundos': round(Q[-1][0], 1) if Q else 0,
                'ultimo': visao.cv2.imencode('.jpg', Q[-1][2])[1].tobytes() if Q else None}
    if faz_ == 'vai':
        sys.path.insert(0, os.path.join(AQUI, '..', '..', '..', 'cerebro')); from fonte import caminhos
        p = caminhos.plano(o.get('tela') or '')
        if not p: return 'não conheço o caminho para "%s" (sei: %s)' % (o.get('tela'), ', '.join(caminhos.telas()))
        feitos = []
        for tipo, alvo in p['passos']:
            x = {'faz': 'aba', 'aba': caminhos.ABAS.index(alvo)} if tipo == 'aba' else {'faz': 'toca', 'nome': alvo}
            r = ordem(x)
            if not r.get('ok'): return 'parei antes de "%s": %s (fiz: %s)' % (alvo, r.get('erro'), ' → '.join(feitos) or 'nada')
            feitos.append(alvo.split(' ')[0] if tipo == 'toca' else alvo)
        return 'cheguei em %s: %s' % (p['tela'], ' → '.join(feitos))
    alvo = str((o or {}).get('texto') or '').strip()
    if faz_ != 'toca' or not alvo: return 'não entendi o gesto pedido'
    r = ordem({'faz': 'toca', 'nome': alvo})
    if not r.get('ok') and _e_tela(alvo): return no_comodo(S, {'faz': 'vai', 'tela': alvo}, espera)   # o nome é de uma tela: anda até ela (_e_tela)
    return ('toquei em "%s": fiquei em %s' % (alvo, r.get('tela', ''))) if r.get('ok') else 'não achei "%s" (%s)' % (alvo, r.get('erro'))


# O APARELHO DO OLHO NO ESCRITÓRIO (dono 14/12 10:47–10:50: "toque no botão impressora" olhando a câmera — "você não vai criar nada né?
# técnicamente ele tem ferramentas que fazem isso"): a conferência do chat terminou com o dono olhando a câmera → o aparelho do olho (o MESMO
# Aparelho, o vai pelo mapa, as MÃOS e o faz da mesa, o Transmissor apresentado pelo escritório) abre na tela conferida e fica enquanto alguém
# olha (SOBRA s sem ninguém = fecha). A conversa (ponte_stella) passa a tela e a fila de pedidos dele ao atendimento: o toque mandado vai às
# mãos dele, com o olho, e a resposta conta o que aconteceu (o "Feito: toquei em …" de sempre).
_ESCRITORIO = {}   # quem → {'pedidos', 'para', 'tela'}
SOBRA = 60


def no_escritorio(quem, tela, log=print):
    """abre o aparelho do olho numa linha de trabalho própria (o Playwright é dela); um por olho"""
    import threading, queue
    if quem in _ESCRITORIO: return
    e = _ESCRITORIO[quem] = {'pedidos': queue.Queue(), 'para': threading.Event(), 'tela': None}
    threading.Thread(target=_escritorio, args=(quem, tela, e, log), daemon=True).start()


def escritorio_aberto(quem=None):
    """o aparelho de OLHO aberto agora (o dono olhando a câmera dele) → {'pedidos', 'tela'} ou None; quem = o de um só. O do próprio
    Argus (do_argus) não conta aqui: as mãos dele seguem a ordem dele — a sala primeiro, o PC sem ela (ponte_stella)."""
    return _ESCRITORIO.get(quem) if quem else next((e for q, e in _ESCRITORIO.items() if q != 'ARGUS'), None)


def do_argus(log=print, prazo=40):
    """O CORPO DO ARGUS SEM O LABORATÓRIO (14/12; a regra do dono 13/12: "o navegador do PC fica para quando o app do dono não está com a
    mesa"): o aparelho DELE no escritório — o mesmo no_escritorio dos olhos, filmado pela câmera dele — aberto quando ele precisa das
    mãos e ainda não está (fecha sozinho SOBRA s sem ninguém). Volta {'pedidos', 'tela'} quando ele já está vendo a tela, ou None."""
    import time
    no_escritorio('ARGUS', None, log); t0 = time.time()
    while time.time() - t0 < prazo:
        e = _ESCRITORIO.get('ARGUS')
        if e is None: return None   # não abriu (o log diz por quê)
        if e['tela']: return e
        time.sleep(0.5)
    return None


def _escritorio(quem, tela, e, log):
    import time
    from playwright.sync_api import sync_playwright
    try:
        www = baixa()[0]
        with sync_playwright() as pw:
            A = Aparelho(pw); A.abre(www, PORTA + 31)
            log('aparelho de %s no escritório: %s' % (quem, vai(A, tela) if tela else 'no Início'))
            sys.path.insert(0, os.path.join(AQUI, '..', '..', '..', 'central')); import video, aparelhos
            W, H = aparelhos.FAIXA[aparelhos.DONO][:2]
            T = video.Transmissor(A.ctx, A.pg, video.SinalEscritorio(quem), W, H, DPR, log); visto = time.time()
            try:
                while not e['para'].is_set() and time.time() - visto < SOBRA:
                    T.volta(); e['tela'] = olha(A)
                    if T.filmando: visto = time.time()
                    while not e['pedidos'].empty():
                        o, volta = e['pedidos'].get(); volta.put(faz(A, o)); visto = time.time()
                    e['para'].wait(1)
            finally: T.fecha(); A.fecha()
    except Exception as x: log('aparelho de %s no escritório: %s: %s' % (quem, type(x).__name__, str(x)[:160]))
    finally: _ESCRITORIO.pop(quem, None); log('aparelho de %s no escritório: fechou (ninguém olhando)' % quem)


_ATIVOS, _VIVOS = {}, {}   # quem → o 'para' das mãos mais novas · quem → o 'para' de quem ainda está de pé


def na_mesa(S, log, para, quem='ARGUS', pedidos=None):
    """AS MÃOS DO ARGUS NA SALA (o laboratório aberto): os gestos que o cérebro pede (a fila 'pedidos') viram ordens da sala, cumpridas
    no CÔMODO dele dentro do app do dono — a tela DELE, que a câmera dele mostra ao vivo; com a vez (vem/sai), na tela do dono (no_comodo).
    Roda até a sala acabar ou para.is_set(). (14/12, a limpeza da mesa velha: o navegador de cada sessão no PC com a câmera da Reunião saiu —
    a Reunião não existe mais e o app não pede mais esse vídeo; o navegador do PC do Argus é o do escritório: no_escritorio.)"""
    import time
    velho = _ATIVOS.get(quem)   # UMA mão só por quem (06/12 22:21): a sala nova manda a velha parar
    if velho and velho is not para:
        velho.set(); t0 = time.time()
        while _VIVOS.get(quem) is velho and time.time() - t0 < 15: time.sleep(0.5)
    _ATIVOS[quem] = para; _VIVOS[quem] = para
    try:
        log('mãos: o %s está na sala pelo cômodo dele (o app do dono)' % quem)
        viva_em = 0
        while not para.is_set():
            if time.time() - viva_em > 20:   # quem diz que a sala acabou é ela (a cada 20 s)
                viva_em = time.time()
                try: viva = (S.sala() or {}).get('estado') in ('ligada', 'esperando')
                except SystemExit: viva = False
                if not viva: log('mãos: a sala acabou (ela disse)'); break
            while pedidos is not None and not pedidos.empty():
                o, volta = pedidos.get()
                try: volta.put(no_comodo(S, o))
                except Exception as e: volta.put('o toque falhou (%s)' % str(e)[:120])
            para.wait(1)
    finally:
        if _VIVOS.get(quem) is para: _VIVOS[quem] = None
    log('mãos: o %s saiu da sala' % quem)
