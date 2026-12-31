# ARGUS · O APARELHO DELE (Mesa parte 3, parte 2; ESBOCO-MAOS.md). O LaFouch Teste PUBLICADO (o mesmo pacote que o celular do dono
# recebe: /teste/version.json → www-<v>.zip + soma sha256) baixado, conferido, servido no próprio PC com o nome lafouch-teste e aberto
# num navegador do Argus, dentro da cerca (maos.cerca: só o teste) — o corpo de cada olho (abre/pede) e o do exercício.
# As mãos (maos.Maos) mexem só aqui — nunca no celular do dono nem no app oficial.
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
import glob, hashlib, io, json, os, re, urllib.request, zipfile
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI); sys.path.insert(0, casa.robo('argus', 'motor'))
sys.path.insert(0, casa.kit())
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


# AS LETRAS DO CELULAR DO DONO (06/12 23:24: "a letra dele não é a do app… por isso os títulos ficam mais largos e diferentes da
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

    def usa(self, fecha_, pg):
        """A TELA DO OLHO PASSA A SER ESTA ABA (a da conferência, no mundo fixo — a cópia do Teste servida aqui, sem a internet): as mãos
        tocam nela e a câmera a mostra. A aba de conferência anterior fecha."""
        if getattr(self, '_extra', None):
            try: self._extra.close()
            except Exception: pass
        self._extra, self.pg = fecha_, pg; self.maos = maos.Maos(pg, casas=(maos.CASA, 'localhost'))
        pg.evaluate("()=>window.__argusTempo&&__argusTempo.solta&&__argusTempo.solta()")   # deixa de ser foto: o tempo anda de verdade (js/tempo_mentira.js)

    def fecha(self):
        if getattr(self, '_extra', None):
            try: self._extra.close()
            except Exception: pass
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
    sys.path.insert(0, casa.cerebro()); from fonte import caminhos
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
    sys.path[:0] = [casa.escola(), casa.cerebro()]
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
    sys.path.insert(0, casa.cerebro()); from fonte import caminhos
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


GESTOS = {'olha': None, 'vai': 'tela', 'toca': 'texto', 'foto': None, 'vem': None, 'sai': None, 've_dono': None, 've_video': None, 'fecha': None}   # os gestos que o corpo sabe (no_comodo) e o alvo de cada um


def no_comodo(S, o):
    """um gesto do cérebro → ordens na sala, cumpridas no cômodo de quem as manda (S: o Argus, ou um olho com o crachá dele); volta o texto no mesmo jeito do faz/vai (vigia.deu lê).
    POR LÓGICA (dono 21/12 18:08: "as ordens disparadas POR LÓGICA não por TEMPO"): a ordem espera a resposta do celular acordando só quando a
    escuta ao vivo avisa que algo mudou na sala (S.espera, do vigia) — sem perguntar de tempo em tempo e sem prazo; a sala que acaba responde."""
    def ordem(x):
        S._n = max(getattr(S, '_n', 0), getattr(S, 'inicio', 0)) + 1; n = S._n; v = S.vez(); S.manda(n, x)   # a escuta vê a ordem e acorda o app (o sinal)
        while True:
            r = S.resposta(n)
            if r: return r
            fim = S.espera(v)
            if fim: return {'ok': False, 'erro': 'a sala acabou (%s)' % fim}
            v = S.vez()
    def olha_():
        r = ordem({'faz': 'coleta', 'modo': 'retrato'}); c = r.get('coleta') or {}; nomes = []
        for p in c.get('pecas') or []:
            t = str((p or {}).get('texto') or '').strip()
            if t and t not in nomes: nomes.append(t[:60])
        return {'tela': r.get('tela', ''), 'textos': ([c['titulo']] if c.get('titulo') else []) + nomes[:30]}
    def toca_(nome):
        """A CERCA VALE NO CELULAR TAMBÉM (31/12; até aqui a lista do que as mãos nunca tocam — apagar, vender, publicar, o botão da mesa — só valia no navegador do PC: maos.Maos.toca): a MESMA trava, num lugar só (maos.trava), antes de a ordem ir à sala"""
        m = maos.trava({'nome': nome})
        return {'ok': False, 'erro': 'as minhas mãos não tocam nisto: ' + m} if m else ordem({'faz': 'toca', 'nome': nome})
    faz_ = (o or {}).get('faz')
    if faz_ == 'olha': return olha_()
    # A TELA DO DONO (14/12, aprovado: "um olho por vez"): o Argus vai como as sessões vão — PEDE a vez ('puxa'; o dono vê "Posso ir até a
    # sua tela? · Pode ›") e, com o sim dele e a tela livre, as ordens seguintes (as mesmas) são cumpridas NA TELA DELE; 'sai' devolve
    if faz_ == 'vem':   # o "Pode" do dono é a resposta: o app responde a ordem puxa quando ele toca (ou recusa) — nada de repetir de tempo em tempo
        r = ordem({'faz': 'puxa'})
        return ('cheguei na sua tela (%s)' % r.get('tela', '')) if r.get('ok') else 'não fui à sua tela (%s)' % r.get('erro')
    if faz_ == 'sai': r = ordem({'faz': 'solta'}); return 'saí da sua tela' if r.get('ok') else 'não saí (%s)' % r.get('erro')
    if faz_ == 'fecha': r = ordem({'faz': 'fecha'}); return 'fechei o meu cômodo' if r.get('ok') else 'não fechei (%s)' % r.get('erro')   # o trabalho do olho acabou: a cópia do app que era dele sai do celular do dono (na_mesa)
    if faz_ == 'foto':   # A FOTO DO QUE O CORPO VÊ (o cômodo dele; com a vez, a tela do dono): a ordem 'foto' do app sobe a foto e a mão a baixa
        r = ordem({'faz': 'foto'})
        if not r.get('ok') or not r.get('foto'): return {'erro': r.get('erro') or 'o celular não tirou a foto'}
        b = S.baixa(r['foto']); return {'jpg': b, 'tela': r.get('tela', '')} if b else {'erro': 'a foto não chegou'}
    if faz_ == 've_dono':   # A SUA TELA AO VIVO (aprovada 13/12): o quadro de agora (o celular tira a cada mudança; sem mudança, o último vale).
        r = ordem({'faz': 'olhar'})   # o app responde DEPOIS de a 1ª foto da tela subir (TV_FAZ.olhar): a foto já está lá
        if not r.get('ok') or not r.get('foto'): return {'erro': r.get('erro') or 'o celular não respondeu'}
        b = S.baixa(r['foto']); return {'jpg': b} if b else {'erro': 'a tela não chegou'}
    if faz_ == 've_video':   # os últimos 20 s em vídeo → a Visão marca (piscou/travou/apagou, sem IA) → só as fotos desses momentos
        r = ordem({'faz': 'olhar'})
        if r.get('ok'): r = ordem({'faz': 'video'})
        if not r.get('ok') or not r.get('foto'): return {'erro': r.get('erro') or 'o celular não mandou o vídeo'}
        b = S.baixa(r['foto'])
        if not b: return {'erro': 'o vídeo não chegou'}
        import tempfile; sys.path.insert(0, casa.cerebro()); import visao   # a VISÃO (cerebro/visao.py): marca piscou/travou/apagou, sem IA
        d = tempfile.mkdtemp(prefix='lf-tela-'); arq = os.path.join(d, 'tela.mp4'); open(arq, 'wb').write(b)
        Q = visao.quadros(arq); M = visao.fotos(Q, visao.olha(Q), os.path.join(d, 'momentos'))
        return {'momentos': [{k: v for k, v in m.items() if k != 'i'} for m in M], 'segundos': round(Q[-1][0], 1) if Q else 0,
                'ultimo': visao.cv2.imencode('.jpg', Q[-1][2])[1].tobytes() if Q else None}
    if faz_ == 'vai':
        sys.path.insert(0, casa.cerebro()); from fonte import caminhos
        p = caminhos.plano(o.get('tela') or '')
        if not p: return 'não conheço o caminho para "%s" (sei: %s)' % (o.get('tela'), ', '.join(caminhos.telas()))
        feitos = []
        for tipo, alvo in p['passos']:
            r = ordem({'faz': 'aba', 'aba': caminhos.ABAS.index(alvo)}) if tipo == 'aba' else toca_(alvo)
            if not r.get('ok'): return 'parei antes de "%s": %s (fiz: %s)' % (alvo, r.get('erro'), ' → '.join(feitos) or 'nada')
            feitos.append(alvo.split(' ')[0] if tipo == 'toca' else alvo)
        return 'cheguei em %s: %s' % (p['tela'], ' → '.join(feitos))
    alvo = str((o or {}).get('texto') or '').strip()
    if faz_ != 'toca' or not alvo: return 'não entendi o gesto pedido'
    r = toca_(alvo)
    if str(r.get('erro') or '').startswith('as minhas mãos não tocam'): return 'não toquei em "%s": %s' % (alvo, r['erro'])
    if not r.get('ok') and _e_tela(alvo): return no_comodo(S, {'faz': 'vai', 'tela': alvo})   # o nome é de uma tela: anda até ela (_e_tela)
    return ('toquei em "%s": fiquei em %s' % (alvo, r.get('tela', ''))) if r.get('ok') else 'não achei "%s" (%s)' % (alvo, r.get('erro'))


# O NAVEGADOR DO OLHO — HOJE SÓ PARA A CONFERÊNCIA (dono 21/12 18:41: "um corpo só, o do celular": ir, tocar, olhar e a foto são do corpo,
# aparelho.fila). O que segue é de 15/12, quando cada olho tinha o seu — vale para o 'confere' (o comparador do selo roda aqui):
# O CORPO DE CADA OLHO (pacote "juntar o Argus + os olhos vivos", dono 15/12 01:37: "a correção do Argus separado e os olhos funcionando"):
# UM aparelho por olho — o ARGUS e cada um dos 8 —, o mesmo Aparelho (o LaFouch Teste publicado), filmado pelo Transmissor (o vídeo de
# verdade, apresentado pelo escritório) e com o OLHO do app (o cursor aprovado 08/12) andando e tocando. Tudo o que o olho FAZ acontece
# nele: ir, tocar, olhar e CONFERIR — por isso a câmera dele mostra o trabalho ao vivo e, na conferência, o olho aponta cada diferença e
# FICA parado no defeito (aprovado 01/12 21:50: "falha: o olho fica parado na tela do defeito"). Um caminho só para quem manda: a conversa
# (ponte_stella), a ferramenta confere_tela e a sessão do Argus no PC com os olhos dela (maos/olho.py, pelo canal da ponte — atende_pasta).
# Abre quando o olho precisa; fecha SOBRA s depois do último trabalho com ninguém olhando. (Substitui o aparelho que só abria DEPOIS de uma
# conferência, e só se o dono já estivesse olhando — a câmera ficava na foto parada —, e o do_argus, que era o mesmo corpo com outro nome.)
QUEM = ('ARGUS',) + casa.OLHOS_TODOS   # a cadeira fixa e os 8 olhos (a ordem da sala do app, SA_NOMES): a porta de cada um
_ESCRITORIO = {}   # quem → {'pedidos', 'para', 'tela', 'faz', 'filmando', 'visto'}
_LOG = [print]     # o registro dos aparelhos: o da ponte (atende_pasta o liga) — quem pede sem dizer o registro escreve nele (15/12 02:14:
                   # a conferência pela ferramenta escrevia no print, e o registro do PC não mostrava se o aparelho abriu nem se o vídeo ligou)
SOBRA = 300   # s sem trabalho e sem ninguém olhando = fecha (o dono lê o aviso e abre a câmera: o aparelho ainda está lá)


def _porta(quem, conferencia=False):
    i = QUEM.index(quem) if quem in QUEM else len(QUEM)
    return PORTA + (41 if conferencia else 31) + i   # cada olho na porta dele: dois olhos trabalhando ao mesmo tempo não se derrubam


def abre(quem, tela=None, log=None, prazo=60):
    """o aparelho do olho aberto (abre, se não está) → {'pedidos', 'tela', …} quando ele já vê a tela, ou None (o log diz por quê)."""
    import threading, queue, time
    log = log or _LOG[0]
    e = _ESCRITORIO.get(quem)
    if e is None:
        e = _ESCRITORIO[quem] = {'quem': quem, 'pedidos': queue.Queue(), 'para': threading.Event(), 'tela': None, 'faz': None, 'filmando': False, 'visto': time.time()}
        threading.Thread(target=_escritorio, args=(quem, tela, e, log), daemon=True).start()
    t0 = time.time()
    while time.time() - t0 < prazo:
        if _ESCRITORIO.get(quem) is not e: return None   # não abriu
        if e['tela']: return e
        time.sleep(0.3)
    return None


_SALA = {}   # quem → a fila das mãos dele NA SALA (o cômodo dele no app do dono; com a vez, a tela do dono): na_mesa a põe e a tira


import threading; _SENTANDO = threading.Lock()   # um olho entra na sala uma vez só, mesmo com dois gestos dele ao mesmo tempo
_ENTRADA = []   # com o corpo do Argus na sala: [como um olho entra nela (quem → a sala dele, já com o crachá), o 'para' do corpo] — na_mesa põe e tira


def _senta(quem, log=None):
    """o olho entra na sala em que o corpo do Argus está, com o crachá DELE: as ordens dele (<OLHO>-0001…) são cumpridas no CÔMODO dele, com o
    ponteiro dele → a fila das mãos dele, ou None (o corpo do Argus não está na sala, ou a porta recusou)."""
    import threading, queue
    log = log or _LOG[0]
    with _SENTANDO:   # dois gestos do mesmo olho ao mesmo tempo: uma entrada só
        if _SALA.get(quem) is not None: return _SALA[quem]
        if not _ENTRADA: return None
        entra, para = _ENTRADA
        try: S = entra(quem)
        except BaseException as e: log('mãos: o %s não entrou na sala (%s)' % (quem, str(e)[:120])); return None
        f = _SALA[quem] = queue.Queue()
        threading.Thread(target=na_mesa, args=(S, log, para, quem, f), daemon=True).start()
        return f


def levanta(quem):
    """o trabalho do olho acabou (trabalho.acompanha): as mãos dele saem da sala e o cômodo dele fecha no app (na_mesa). Sem ele na sala,
    nada. A cadeira do próprio Argus não se levanta: fica com ele enquanto a sala viver."""
    f = _SALA.get(quem)
    if f is not None and quem in casa.OLHOS_TODOS and quem != DO_ARGUS: f.put(None)


DO_ARGUS = casa.DO_ARGUS   # a cadeira em que o próprio Argus trabalha (a lista é a da casa)


def fila(quem, abre_=False, log=None, gesto=None):
    """AS MÃOS, SEMPRE NUM OLHO (dono 28/12 23:22–23:28: até oito olhos, cada um com o ponteiro dele, no celular do dono · 29/12 01:12: o olho
    é só a ferramenta — a câmera com o ponteiro —, e quem pensa pelo Argus, o motor dele ou o Claude, usa as mesmas): o gesto do ARGUS (a
    conversa, a ferramenta das mãos, a sessão pelo olho.py) vai ao cômodo da cadeira dele (DO_ARGUS), que entra na sala no 1º pedido e fica; o
    de outra cadeira (as partes que a sessão reparte), ao cômodo dela, que entra no 1º gesto (abre_=True: _senta) e sai quando o pedido é
    entregue (levanta). O crachá ARGUS na sala é só a presença: é por ele que os olhos entram (_ENTRADA) — ele não tem cômodo. O navegador do PC
    fica só para a CONFERÊNCIA das telas (gesto 'confere': o comparador do selo roda nele; abre_=True abre o do olho que confere).
    → a fila, ou None (sem corpo agora: o app ainda não entrou na sala)."""
    if (gesto or {}).get('faz') != 'confere':
        if quem == 'ARGUS': quem, abre_ = DO_ARGUS, True
        f = _SALA.get(quem)
        return _senta(quem, log) if f is None and abre_ and quem in casa.OLHOS_TODOS else f
    if quem == 'ARGUS': quem = DO_ARGUS
    e = abre(quem, None, log) if abre_ else _ESCRITORIO.get(quem)
    return e['pedidos'] if e and e.get('tela') else None


def pede(quem, gesto, log=None):
    """UM gesto com as mãos de `quem` → o que aconteceu (o texto do faz; o dict do olha; a foto: {'jpg'}). O caminho único de todas as mãos:
    aqui, se este processo é o dos aparelhos (a ponte, atende_pasta); de outro processo com a ponte viva, pelo canal (olho.manda) — cada um no cômodo dele (fila)."""
    import queue
    if not _SERVINDO and ponte_viva():
        import olho; return olho.manda(quem, gesto)
    f = fila(quem, True, log, gesto)
    if f is None: return 'sem o meu corpo agora: o app ainda não entrou na sala' if (gesto or {}).get('faz') != 'confere' else 'o aparelho de %s não abriu agora' % quem
    volta = queue.Queue(); f.put((gesto, volta))
    return volta.get()   # o corpo sempre responde (na_mesa: o feito, o erro, ou que ele saiu); o navegador, o gesto ou a falha


def estado():
    """OS OLHOS COM O APARELHO ABERTO, para as câmeras do app (stellaMaquinas/pc, o formato da regra: {OLHO: {'faz'}}): o que ele faz agora,
    ou a tela em que está. A câmera do app pede o vídeo de quem aparece aqui."""
    out = {}
    for q, e in list(_ESCRITORIO.items()):
        if q == 'ARGUS' or not e.get('tela'): continue
        t = (e['tela'] or {}).get('textos') or []
        out[q] = {'faz': (e.get('faz') or ('em ' + (t[0] if t else (e['tela'] or {}).get('tela') or 'o app')))[:80]}
    return out


def _diz(o):   # o que o olho está fazendo, em palavras (a câmera do app)
    f = (o or {}).get('faz')
    return {'confere': 'conferindo %s', 'vai': 'indo a %s', 'toca': 'tocando em %s'}.get(f, 'trabalhando%s') % (str((o or {}).get('tela') or (o or {}).get('texto') or '')[:60] if f in ('confere', 'vai', 'toca') else '')


def confere(A, busca, quem, T, log=print):
    """CONFERIR UMA TELA NO APARELHO DO OLHO (o comparador do selo, motor/compara.py: o mundo fixo, peça por peça): a aba da conferência
    abre no navegador dele, a câmera dele a segue (aovivo.olho_viu), o olho LÊ a tela e APONTA cada diferença, e a aba FICA como a tela
    dele, com o olho parado na 1ª diferença — as mãos tocam ali e a câmera mostra ali. Volta o texto de sempre da ferramenta."""
    sys.path.insert(0, casa.cerebro()); from fonte import ferramentas
    R = ferramentas.retratos(busca)
    if not R: return 'não há retrato aprovado de "%s"' % busca
    pl = R[0]; import esboco, compara, abrir, aparelhos, aovivo
    porta = esboco.serve(A.www, _porta(quem, True))
    nav = abrir.navegador_de(A.pw, 'android' if aparelhos.FAIXA[aparelhos.DONO][3] else None)
    fica = []
    with aovivo.camera(pl, quem, T, log=log) as fim:
        D = compara.confere(A.pw, pl, porta, temas=['escuro'], navegador=nav, olha=lambda pg, D: aovivo.olha(pg, D, quem),
                            fica=lambda b, pg: fica.append((b, pg))).get('escuro') or []
        fim(D)
    if fica: A.usa(*fica[0])
    feito = 'a tela "%s" do app de hoje (versão %s) × o retrato aprovado (%s)' % (pl['tela'], A.versao, (pl.get('aprovacao') or '?')[:16])
    if not D: return feito + ': IGUAL, nenhuma diferença.'
    return feito + ': %d diferença(s):\n' % len(D) + '\n'.join('- %s: %s' % (p, o) for p, o, *_ in D)   # TODAS (mesa 14/12 10:21)


def _escritorio(quem, tela, e, log):
    import time
    from playwright.sync_api import sync_playwright
    try:
        www, v = baixa()
        with sync_playwright() as pw:
            A = Aparelho(pw); A.abre(www, _porta(quem)); A.www, A.versao = www, v.get('v') or v.get('versao') or '?'
            log('aparelho de %s: %s' % (quem, vai(A, tela) if tela else 'no Início'))
            sys.path.insert(0, casa.central()); import video, aparelhos
            W, H = aparelhos.FAIXA[aparelhos.DONO][:2]
            T = video.Transmissor(A.ctx, A.pg, video.SinalEscritorio(quem), W, H, DPR, log)
            try:
                while not e['para'].is_set() and time.time() - e['visto'] < SOBRA:
                    T.volta(); e['filmando'] = T.filmando; e['tela'] = olha(A)
                    if T.filmando: e['visto'] = time.time()
                    while not e['pedidos'].empty():
                        o, volta = e['pedidos'].get(); e['faz'] = _diz(o)
                        try: volta.put(confere(A, o.get('tela'), quem, T, log) if (o or {}).get('faz') == 'confere' else faz(A, o))
                        except Exception as x: volta.put('o gesto falhou (%s: %s)' % (type(x).__name__, str(x)[:120]))
                        e['faz'] = None; e['visto'] = time.time()
                    T.tx.wait_for_timeout(1000)   # ESPERA ATENDENDO O NAVEGADOR (28/12: dormia 1 s aqui, e nesse segundo ninguém dizia "recebi" ao Chrome — o filme só anda quadro a quadro, com o aviso de cada um: chegava 1 por segundo e a câmera do dono vinha aos soluços)
            finally: T.fecha(); A.fecha()
    except Exception as x: log('aparelho de %s: %s: %s' % (quem, type(x).__name__, str(x)[:160]))
    finally: _ESCRITORIO.pop(quem, None); log('aparelho de %s: fechou (sem trabalho e ninguém olhando)' % quem)


# O CANAL DOS OLHOS (o mesmo pacote; sem relógio desde 21/12 — dono 18:59 "Precisa ser por lógica"): a sessão do Argus no PC e os olhos dela
# (outro processo: o `claude -p`) mandam o gesto por maos/olho.py, que se liga ao CANAL da ponte (o processo dos aparelhos: um socket na pasta
# dos olhos, só neste PC) e ESPERA a resposta na mesma ligação — nada de deixar arquivo e olhar a pasta de tempo em tempo. A foto vai como
# arquivo ao lado (guarda_foto) e a resposta diz onde.
OLHOS_PEDIDOS = os.path.join(os.path.expanduser('~'), '.stella', 'olhos')
_SERVINDO = []   # não vazio = este processo atende o canal (é o dos aparelhos)


def canal(pasta=None): return os.path.join(pasta or OLHOS_PEDIDOS, 'canal')


def ponte_viva(pasta=None):
    """a ponte está atendendo o canal agora? (a ligação entra = sim; ninguém do outro lado = não — sem olhar hora de arquivo)"""
    import socket
    try:
        with socket.socket(socket.AF_UNIX) as c: c.connect(canal(pasta)); c.sendall(b'{}\n'); return True
    except OSError: return False


def guarda_foto(r, arq):
    """a foto que o corpo tirou ({'jpg': bytes}) gravada em `arq` → o caminho, ou None (não era foto). Um lugar só: o canal dos olhos e a ferramenta das mãos."""
    if not (isinstance(r, dict) and isinstance(r.get('jpg'), bytes)): return None
    os.makedirs(os.path.dirname(arq), exist_ok=True); open(arq, 'wb').write(r['jpg']); return arq


def atende_pasta(log=print, pasta=None, para=None):
    """roda na ponte, numa linha de trabalho própria: o CANAL dos olhos — cada ligação traz um gesto, vira um pede() (cada uma na sua linha:
    os olhos ao mesmo tempo) e a resposta volta pela mesma ligação. Dorme no accept: sem relógio."""
    import threading, socket, time
    pasta = pasta or OLHOS_PEDIDOS; os.makedirs(pasta, exist_ok=True); _SERVINDO.append(1); _LOG[0] = log
    try: os.remove(canal(pasta))
    except OSError: pass
    srv = socket.socket(socket.AF_UNIX); srv.bind(canal(pasta)); srv.listen(16)
    def um(c):
        with c:
            try: p = json.loads(c.makefile('r', encoding='utf-8').readline() or '{}')
            except ValueError: return
            if not p: return   # a pergunta "está viva?" (ponte_viva)
            q = str(p.get('quem') or '').upper()
            r = pede(q, p.get('gesto') or {}, log) if q in QUEM else 'olho desconhecido: %s' % p.get('quem')
            f_ = guarda_foto(r, os.path.join(pasta, '%s-%d.jpg' % (q.lower() or 'olho', int(time.time() * 1000))))   # a foto: o arquivo ao lado (quem pediu o anexa ao balão)
            if f_: r = dict(r, jpg=f_)
            try: c.sendall((json.dumps({'r': r}, ensure_ascii=False, default=str) + '\n').encode('utf-8'))
            except OSError: pass
    if para: threading.Thread(target=lambda: (para.wait(), srv.close()), daemon=True).start()   # a prova fecha o canal
    while True:
        try: c, _ = srv.accept()
        except OSError: return
        threading.Thread(target=um, args=(c,), daemon=True).start()


_ATIVOS, _VIVOS = {}, {}   # quem → o 'para' das mãos mais novas · quem → o 'para' de quem ainda está de pé


def na_mesa(S, log, para, quem='ARGUS', pedidos=None, entra=None):
    """AS MÃOS DE `quem` NA SALA (o corpo, sempre — 21/12): os gestos que o cérebro pede (a fila 'pedidos') viram ordens da sala, cumpridas
    no CÔMODO dele dentro do app do dono — a tela DELE; com a vez (vem/sai), na tela do dono (no_comodo). POR LÓGICA (dono 21/12 18:08): a
    mão dorme na fila até chegar um gesto ou o aviso de sair (None: a sala acabou — vigia —, outra sala chegou ou, para um olho, o trabalho
    dele acabou — levanta); sem relógio. Quem ainda esperava na fila quando ela sai ouve que o corpo saiu: ninguém fica esperando.
    entra (só o Argus traz, do vigia) = como um olho entra NESTA sala: enquanto o corpo dele está nela, cada olho que trabalha ganha as mãos e
    o cômodo dele (_senta); quando o Argus sai, os olhos saem com ele."""
    velho = _SALA.get(quem)
    if velho is not None and velho is not pedidos: velho.put(None)   # UMA mão só por quem (06/12 22:21): a sala nova acorda a velha, que sai
    _ATIVOS[quem] = para; _VIVOS[quem] = para
    _SALA[quem] = pedidos   # as mãos dele agora são as da sala (fila)
    if entra: _ENTRADA[:] = [entra, para]
    log('mãos: o %s está na sala pelo cômodo dele (o app do dono)' % quem)
    try:
        while not para.is_set():
            x = pedidos.get()
            if x is None: break
            o, volta = x
            try: volta.put(no_comodo(S, o))
            except BaseException as e: volta.put('o toque falhou (%s)' % str(e)[:120])   # uma ordem recusada não derruba o corpo (21/12 18:02)
    finally:
        if _VIVOS.get(quem) is para: _VIVOS[quem] = None
        if _SALA.get(quem) is pedidos: _SALA.pop(quem, None)
        while not pedidos.empty():   # quem ainda esperava na fila: o corpo saiu (a resposta vem na hora, nada fica esperando)
            x = pedidos.get_nowait()
            if x: x[1].put('não toquei: o meu corpo saiu da sala')
        if entra and _ENTRADA[1:] == [para]:   # o corpo do Argus saiu: a entrada fecha e os olhos saem com ele
            del _ENTRADA[:]
            for q in casa.OLHOS_TODOS:   # todos, a cadeira do próprio Argus também
                if _SALA.get(q) is not None: _SALA[q].put(None)
        if quem in casa.OLHOS_TODOS and not para.is_set():   # o olho saiu com a sala viva (o trabalho dele acabou): o cômodo dele fecha no celular
            try: no_comodo(S, {'faz': 'fecha'})
            except BaseException: pass
    log('mãos: o %s saiu da sala' % quem)
