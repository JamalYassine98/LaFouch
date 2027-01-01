"""O NAVEGADOR DO PC: o app do Teste, igual ao do celular do dono (o mesmo pacote, o mesmo tamanho, as mesmas letras), aberto nesta máquina dentro da cerca.

    o pacote publicado, conferido pela soma (baixa) → servido aqui → aberto (Aparelho) → quem usa olha a tela, ou vai a uma, pelo caminho que o mapa conhece

Quem usa: a conferência de uma tela (confere_tela), o exercício do bug (escola/exercicio) e o passeio que faz o mapa vivo (robos/argus/motor/explorador)."""
import glob, hashlib, io, json, os, re, urllib.request, zipfile
from urllib.parse import urlparse
import casa, cerca

TESTE = os.environ.get('ARGUS_TESTE_URL', 'https://jamalyassine98.github.io/LaFouch/teste/')      # de onde o celular também o recebe
PASTA = os.environ.get('ARGUS_APARELHO', os.path.join(os.path.expanduser('~'), '.argus-aparelho'))      # os pacotes já baixados, um por versão
PORTA = 8875
DPR = 2                          # pontos por pixel: a foto e o filme nítidos no celular
NA_TELA = "const v=e=>{const r=e.getBoundingClientRect();return e.offsetParent!==null&&r.width>0&&r.height>0&&r.bottom>0&&r.top<innerHeight};const q=[...document.querySelectorAll('button,a,[role=button],[data-act],[data-vai]')].filter(v);"      # o que se vê e se toca
BOTOES = "p=>{" + NA_TELA + """const n=s=>(s||'').normalize('NFD').replace(/[\\u0300-\\u036f]/g,'').toLowerCase();
  return q.map((e,i)=>({i,nome:(e.innerText||e.getAttribute('aria-label')||'').trim().replace(/\\s+/g,' ').slice(0,80),act:e.dataset.act||e.dataset.vai||''})).filter(t=>n(t.nome).includes(n(p)))}"""
ANDA_E_TOCA = "async e=>{e.scrollIntoView({block:'center'});if(window.__tvOlho)await window.__tvOlho.toca(e,'ARGUS');else e.click()}"      # o ponteiro do próprio app anda até o botão, e só então toca
TOCA = "async i=>{" + NA_TELA + "return (" + ANDA_E_TOCA + ")(q[i])}"
ASSENTOU = "()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(()=>r(1))))"


# ── O PACOTE DO TESTE ───────────────────────────────────────────────────────────────────────────

def baixa():
    """o pacote que o celular do dono recebe, conferido pela soma → (a pasta do app, o que o Teste diz da versão). Sem internet agora, serve o último já baixado, e a versão diz isso"""
    try: v = json.loads(_pega(TESTE + 'version.json'))
    except (OSError, ValueError) as e:
        P = sorted((w for d in glob.glob(os.path.join(PASTA, '*')) for w in (d, os.path.join(d, 'www')) if _tem_app(w)), key=os.path.getmtime)
        if not P: raise
        return P[-1], {'v': '(a última baixada — o Teste não respondeu agora: %s)' % type(e).__name__}
    onde, soma = str(v.get('zip', '')), str(v.get('soma', ''))
    if not onde.startswith(TESTE) or not re.fullmatch(r'[0-9a-f]{64}', soma): raise SystemExit('pacote do Teste sem endereço ou soma')
    www = os.path.join(PASTA, soma[:16])
    if _tem_app(www): return www, v
    pacote = _pega(onde)
    if hashlib.sha256(pacote).hexdigest() != soma: raise SystemExit('o pacote do Teste não bate com a soma: não abro')
    os.makedirs(www, exist_ok=True)
    with zipfile.ZipFile(io.BytesIO(pacote)) as z:
        fora = next((n for n in z.namelist() if n.startswith('/') or '..' in n.split('/')), None)
        if fora: raise SystemExit('pacote com caminho estranho: ' + fora)
        z.extractall(www)
    for w in (www, os.path.join(www, 'www')):      # (o pacote pode trazer a pasta www dentro)
        if _tem_app(w): return w, v
    raise SystemExit('pacote do Teste sem index.html')


def _pega(url):
    with urllib.request.urlopen(url, timeout=60) as r: return r.read()


def _tem_app(pasta): return os.path.exists(os.path.join(pasta, 'index.html'))


# ── AS LETRAS DO CELULAR DELE ───────────────────────────────────────────────────────────────────────

_LETRA, _SERIFA = 'Roboto[wdth,wght].ttf', 'NotoSerif-latin-400-normal.woff2'
LETRAS = {'Segoe UI': _LETRA, 'Inter': _LETRA, 'Roboto': _LETRA, 'Georgia': _SERIFA, 'Times New Roman': _SERIFA, 'Noto Serif': _SERIFA}      # a que o app pede → a que o Android dele põe no lugar
INCLINADA = {_LETRA: 'Roboto-Italic[wdth,wght].ttf', _SERIFA: 'NotoSerif-latin-400-italic.woff2'}
GROSSA = {_SERIFA: 'NotoSerif-latin-700-normal.woff2'}


def letras_do_celular(navegador):
    """em qualquer computador, as letras do Android do dono: entram pela própria página, antes de ela nascer, e nada do app muda"""
    import sim
    nome = lambda url: os.path.basename(url.split('?')[0]).replace('%5B', '[').replace('%5D', ']').replace('%2C', ',')
    navegador.route('**/__letras__/*', lambda r: r.fulfill(path=os.path.join(sim.LETRAS_DIR, 'arquivos', nome(r.request.url)),
                    headers={'content-type': 'font/woff2' if nome(r.request.url).endswith('.woff2') else 'font/ttf', 'cache-control': 'max-age=31536000'}))
    L = []
    for pedida, arq in LETRAS.items():
        peso = '100 900' if '[' in arq else '400'; L.append([pedida, arq, {'weight': peso, 'style': 'normal'}])
        if INCLINADA.get(arq): L.append([pedida, INCLINADA[arq], {'weight': peso, 'style': 'italic'}])
        if GROSSA.get(arq): L.append([pedida, GROSSA[arq], {'weight': '700', 'style': 'normal'}])
    navegador.add_init_script("""(L => { if (!location.protocol.startsWith('http')) return;
      L.forEach(([pedida, arq, d]) => { try { document.fonts.add(new FontFace(pedida, 'url(/__letras__/' + encodeURIComponent(arq) + ')', d)); } catch (e) {} }); })(%s)""" % json.dumps(L))


# ── O APP ABERTO ──────────────────────────────────────────────────────────────────────────────

class Aparelho:
    """Aparelho(pw).abre(pasta do app, porta) → o app andando; fecha() no fim"""
    def __init__(self, pw):
        import aparelhos, sim
        W, H, _, toque = aparelhos.FAIXA[aparelhos.DONO]; self.pw, self.conferida = pw, None
        self.b = pw.chromium.launch(executable_path=sim.EXE, args=sim.ARGS + ['--host-resolver-rules=MAP %s 127.0.0.1' % cerca.CASA, '--force-device-scale-factor=%d' % DPR])      # (o filme do Chrome também sai nítido)
        self.ctx = sim.contexto(self.b, W, H, toque=toque, dpr=DPR, lingua='pt-BR', escuro=True, fuso=aparelhos.FUSO); cerca.so_o_teste(self.ctx); letras_do_celular(self.ctx); self.pg = self.ctx.new_page()

    def abre(self, www, porta):
        import esboco
        esboco.serve(www, porta); self.recomeca('http://%s:%d/index.html' % (cerca.CASA, porta))
        faixa = self.pg.evaluate("()=>{const f=document.getElementById('canalFaixa');return location.hostname+'|'+(f?f.textContent:'')}")
        if not faixa.startswith(cerca.CASA + '|TESTE'): raise SystemExit('o aparelho do Argus abriu um app que não é o Teste (%s)' % faixa)
        return self

    def recomeca(self, endereco=None):
        """do Início. #test = o app deixa ver por dentro, e não se atualiza sozinho: a versão é a que baixa() trouxe"""
        self.pg.goto((endereco or self.pg.url.split('#')[0]) + '#test'); self.pg.wait_for_function('window.__LF', timeout=60000)

    def olha(self):
        """o que está na tela: qual é, o título, e tudo o que dá para tocar"""
        tela, titulo = self.pg.evaluate("()=>[__LF.S.view,((document.querySelector('.view:not([hidden]) h1')||{}).innerText||'').trim()]")
        return {'tela': tela, 'textos': ([titulo] if titulo else []) + [n for n in dict.fromkeys(t['nome'] for t in self.pg.evaluate(BOTOES, '')) if n][:30]}

    def vai(self, tela):
        """ATÉ UMA TELA, passo a passo, e cada um conferido: um toque que não muda nada para tudo, e ele diz onde. No fim, o título tem de ser o dela: nunca diz que chegou sem ter chegado"""
        from fonte import caminhos
        p = caminhos.plano(tela or ''); fiz = []; ate_aqui = lambda: ' → '.join(fiz) or 'nada'
        if not p: return 'não conheço o caminho para "%s" (sei: %s)' % (tela, ', '.join(caminhos.telas()))
        for tipo, alvo in p['passos']:
            antes = self.olha()
            try: (self._aba if tipo == 'aba' else self._toca)(alvo)
            except cerca.Recusa as e: return 'parei antes de "%s": %s (fiz: %s)' % (alvo, e, ate_aqui())
            except Exception as e: return 'o toque em "%s" falhou (%s; fiz: %s)' % (alvo, type(e).__name__, ate_aqui())
            self.pg.wait_for_timeout(700)
            if self.olha() == antes and not (tipo == 'aba' and not fiz): return 'parei: tocar em "%s" não mudou a tela (fiquei em %s; fiz: %s)' % (alvo, antes['tela'], ate_aqui())      # (a aba em que ele já estava não conta)
            fiz.append(alvo.split(' ')[0] if tipo == 'toca' else alvo)
        titulo = (self.olha()['textos'] or [''])[0]; a, b = caminhos._n(p['tela']), caminhos._n(titulo)
        return 'cheguei em %s: %s' % (p['tela'], ate_aqui()) if a in b or b in a else 'fiz o caminho de %s (%s), mas a tela diz "%s"' % (p['tela'], ate_aqui(), titulo)

    def _aba(self, nome):
        """a barra de baixo"""
        self._so_aqui(); b = self.pg.locator('#mainnav button, #mainnav a').filter(has_text=nome)
        if not b.count(): raise cerca.Recusa('não há a aba "%s"' % nome)
        b.first.evaluate(ANDA_E_TOCA); self.pg.evaluate(ASSENTOU)

    def _toca(self, parte):
        """o primeiro botão à vista que tem isto no nome"""
        self._so_aqui(); achou = self.pg.evaluate(BOTOES, parte)
        if not achou: raise cerca.Recusa('não achei "%s" na tela' % parte)
        nao = cerca.trava(achou[0])
        if nao: raise cerca.Recusa('"%s": %s' % (achou[0]['nome'], nao))
        self.pg.evaluate(TOCA, achou[0]['i']); self.pg.evaluate(ASSENTOU)

    def _so_aqui(self):
        onde = urlparse(self.pg.url).hostname or ''
        if onde != cerca.CASA: raise cerca.Recusa('fora do aparelho do Argus (%s)' % onde)

    def mostra(self, fecha, pg):
        """a tela passa a ser esta aba, a da conferência: a câmera fica nela, com o olho parado no defeito, e o tempo dela volta a andar. A da conferência de antes fecha"""
        self._fecha_a_conferida(); self.conferida, self.pg = fecha, pg; pg.evaluate("()=>window.__argusTempo&&__argusTempo.solta&&__argusTempo.solta()")

    def _fecha_a_conferida(self):
        try: self.conferida and self.conferida.close()
        except Exception: pass

    def fecha(self): self._fecha_a_conferida(); self.b.close()
