"""A PESQUISA NA INTERNET, pelo navegador do PC: como uma pessoa, ela entra no site de busca, clica na caixa, escreve, lê o que apareceu, e abre as primeiras páginas, uma a uma (dono 28/12:
"deixa ela clicar então"). Ele vê tudo ao vivo, pela câmera que abre no balão da conversa.

    responde(o que procurar) → o que ela LEU e VIU, com o endereço, ou por que não leu. Nunca completa de cabeça

SEM DISFARCE: o navegador se apresenta como é. O site pediu a prova de que não é um robô? Ela não a toca nem contorna: se ele está olhando, pede o toque dele; senão, vai ao próximo site, e
conta. Nos cookies, recusa o que der; onde só dá para aceitar, quem decide é ele. O que é da casa não vai para a internet."""
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
import os, re, time, urllib.parse
import quem_ouve

SITES = (('DuckDuckGo', 'https://duckduckgo.com/'), ('Bing', 'https://www.bing.com/'), ('Google', 'https://www.google.com/'))      # na ordem em que ela tenta
CAIXA = 'textarea[name=q], input[name=q]'      # a de busca dos três
ESPERA = 12000                   # ms por uma página
ACHADOS, LER = 6, 3              # quantos resultados ela olha · quantas páginas abre e lê
TRECHO, PAGINA, VISTO = 60, 520, 260      # quantas letras conta de cada título · do texto de cada página · do que viu nela: cabe no que uma consulta traz (ferramentas.LONGAS)
VER, TOQUE = 15, 90              # s que espera ele abrir a câmera antes de começar · o toque dele na prova
CAMERA = casa.OLHOS_TODOS[-1]    # a última do Argus: as dos olhos dele começam pela primeira
W, H, DPR = 420, 560, 2          # a janela, em pé: cabe no balão, e dá para tocar
DA_CASA = re.compile(r'\b(clientes?|pedidos?|vendas?|senha|chave|(nossa|minha) loja)\b', re.I)
PROVA = re.compile(r'captcha|not a robot|n[aã]o sou um rob[oô]|unusual traffic|tr[aá]fego incomum|verify (that )?you( are|.re) (a )?human|confirme que (voc[eê] )?[eé] humano|/sorry/|challenge|bots tamb[eé]m usam|feita por um ser humano|made by a human', re.I)
RECUSA = re.compile(r'^\s*(recusar|rejeitar|negar|n[aã]o aceit\w+|apenas (os )?(necess|essenc)\w+|somente (os )?(necess|essenc)\w+|s[oó] (os )?(necess|essenc)\w+|continuar sem aceitar|reject|decline|deny|necessary only|only necessary|rechazar)( tod[oa]s| all)?( (os )?cookies)?\s*$', re.I)
ACEITA = re.compile(r'^\s*(aceit\w+|concordo|estou de acordo|entendi|ok|prosseguir|accept|agree|got it|i agree|acepto|aceptar)( tod[oa]s| all)?( (os )?cookies)?\s*$', re.I)
# o que apareceu: cada título que é, ou tem, um link para fora do site de busca, com o texto do bloco dele
LE = r"""(mx)=>{const fora=h=>{try{const u=new URL(h);return /^https?:$/.test(u.protocol)&&!/(duckduckgo|bing|google|microsoft|msn)\./.test(u.hostname)}catch(e){return false}};
  const vis=e=>{const r=e.getBoundingClientRect();return r.width>0&&r.height>0}; const out=[],vi=new Set();
  for(const h of document.querySelectorAll('h2,h3')){ if(!vis(h)) continue; const a=h.closest('a')||h.querySelector('a')||(h.parentElement&&h.parentElement.closest('a')); if(!a||!fora(a.href)||vi.has(a.href)) continue;
    const t=h.innerText.trim(); if(t.length<4) continue; let b=h,x=''; for(let i=0;i<4&&b.parentElement;i++){b=b.parentElement; x=b.innerText.replace(/\s+/g,' ').trim(); if(x.length>t.length+60) break}
    vi.add(a.href); out.push({t, u:a.href, x:x.replace(t,'').trim()}); if(out.length>=mx) break}
  return out}"""
# o texto de uma página: os parágrafos de verdade, sem menu nem rodapé
TEXTO = r"""()=>{const r=document.querySelector('article')||document.querySelector('main')||document.body; return [...r.querySelectorAll('p')].map(p=>p.innerText.replace(/\s+/g,' ').trim()).filter(t=>t.length>80).slice(0,6).join(' ')}"""
# o ponteiro dela: uma bolinha de luz que anda até onde ela vai clicar. É só um desenho por cima da página
PONTEIRO = """(()=>{const mk=()=>{if(document.getElementById('__stellaP'))return;const d=document.createElement('div');d.id='__stellaP';
  d.style.cssText='position:fixed;left:50%;top:70%;width:22px;height:22px;margin:-11px 0 0 -11px;border-radius:50%;border:2px solid #8fdcff;background:#8fdcff55;box-shadow:0 0 12px #6fd0ff;z-index:2147483647;pointer-events:none;transition:left .45s ease,top .45s ease';
  document.documentElement.appendChild(d)};document.addEventListener('DOMContentLoaded',mk);if(document.readyState!=='loading')mk()})()"""
BOTOES = "()=>[...document.querySelectorAll('button,a,[role=button],input[type=button],input[type=submit]')].map((e,i)=>{const r=e.getBoundingClientRect();return r.width>0&&r.height>0?[i,(e.innerText||e.value||'').trim().slice(0,40)]:null}).filter(Boolean)"


def responde(busca, robo=None, abre=None):
    q = ' '.join(str(busca or '').split()).strip(' ?!.,:')[:200]
    if len(q) < 3: return 'NÃO PESQUISEI: faltou dizer o que procurar.'
    if DA_CASA.search(q): return 'NÃO PESQUISEI: isso é assunto da casa, e não vai para a internet.'
    from playwright.sync_api import sync_playwright
    nao = []; camera = ''
    with sync_playwright() as pw:
        b, pg = (abre or _abre)(pw); cam = Camera(pg)
        try:
            cam.passo('abrindo o navegador do PC…'); cam.espera_ele()
            for nome, site in SITES:
                cam.passo('pesquisando no %s…' % nome)
                try: A, porque = procura(pg, nome, site, q, cam)
                except Exception as e: A, porque = [], 'não abriu (%s)' % type(e).__name__
                if not A: nao.append('%s %s' % (nome, porque)); continue
                cam.passo('olhando o que apareceu no %s…' % nome); cam.desce(2, volta=True)
                lidas = _abre_e_le(pg, A, q, cam) or ['Abri as páginas e nenhuma tinha o que ler nem ver (páginas fechadas): só os títulos acima.']
                return '\n'.join(['PESQUISEI "%s" no %s, pelo navegador do PC. APARECERAM: %s.' % (q, nome, ' · '.join('%s [%s]' % (a['t'][:TRECHO], _site(a['u'])) for a in A))] + lidas)
        finally: camera = cam.estado(); cam.fecha(); b.close(); _anota(camera)
    return 'NÃO CONSEGUI LER NADA sobre "%s": %s. A câmera: %s.%s' % (q, '; '.join(nao), camera, ' Não toquei na prova: preciso do toque do senhor, pela câmera.' if any('robô' in n for n in nao) else '')


def _abre(pw):
    """o navegador do PC, o mesmo dos olhos do Argus, numa janela em pé"""
    import sim
    b = pw.chromium.launch(executable_path=sim.EXE, args=sim.ARGS); pg = b.new_context(viewport={'width': W, 'height': H}, device_scale_factor=DPR, locale='pt-BR').new_page(); pg.add_init_script(PONTEIRO); return b, pg


def _site(u): return urllib.parse.urlparse(u).hostname or u


def _anota(camera):
    """o estado inteiro da câmera, a cada pesquisa: no registro da conversa ele sai cortado"""
    try: open(os.path.join(casa.pc_central(), 'camera.log'), 'a', encoding='utf-8').write('%s %s\n' % (time.strftime('%d/%m %H:%M:%S'), camera))
    except OSError: pass


# ── como uma pessoa ─────────────────────────────────────────────────────────────────────────────

def procura(pg, nome, site, q, cam):
    """UM site de busca: entra, clica na caixa, escreve, Enter, lê → ([{t: o título, u: o endereço, x: o texto}], por que não)"""
    pg.goto(site, wait_until='domcontentloaded', timeout=ESPERA); cam.espera(700)
    if pg.locator(CAIXA).count() and not PROVA.search(pg.url):
        c = pg.locator(CAIXA).first; cam.aponta(c); c.click(timeout=ESPERA)
        for letra in q: c.type(letra); cam.espera(35)
        c.press('Enter')
        for _ in range(int(ESPERA / 500)):
            cam.espera(500)
            if pg.evaluate("()=>document.querySelectorAll('h2 a, a h2, h3 a, a h3').length>2") or _pede_a_prova(pg): break
    A = pg.evaluate(LE, ACHADOS)
    if A or not _pede_a_prova(pg): return A, '' if A else 'não trouxe resultado' if pg.locator(CAIXA).count() else 'não mostrou a caixa de busca'
    if not cam.olhando(): return [], 'pediu a prova de que não sou um robô'
    cam.passo('Preciso do seu toque, senhor: o %s pede a prova de que não sou um robô. Toque na câmera.' % nome)
    for _ in range(TOQUE * 2):
        cam.espera(500, toca=True); A = pg.evaluate(LE, ACHADOS)
        if A: cam.passo('obrigada, senhor: lendo o que apareceu…'); return A, ''
    return [], 'pediu a prova de que não sou um robô, e o toque do senhor não veio'


def _pede_a_prova(pg):
    try: return bool(PROVA.search(pg.url + ' ' + pg.inner_text('body')[:3000]))
    except Exception: return False


def _abre_e_le(pg, A, q, cam):
    """abre os resultados, um a um, desce lendo, e volta, até ter lido três (a que não tem o que ler nem ver não conta) → o que leu e viu em cada um"""
    diz, pediu = [], set()
    for a in A:
        if len(diz) >= LER: break
        onde = _site(a['u'])
        try:
            cam.passo('abrindo %s…' % onde); _vai_ate(pg, a['u'], cam)
            pg.goto(a['u'], wait_until='domcontentloaded', timeout=ESPERA); cam.espera(1200); cookies(pg, cam, pediu); leu = '' if _pede_a_prova(pg) else pg.evaluate(TEXTO)
            cam.passo('olhando %s…' % onde); viu = '' if _pede_a_prova(pg) else ve(pg, q)
            if leu or viu: cam.passo('lendo %s…' % onde); cam.desce(3); diz.append('EM %s%s%s' % (onde, ' VI: ' + viu if viu else '', ' · LI: ' + leu[:PAGINA] if leu else ''))
            pg.go_back(wait_until='domcontentloaded', timeout=ESPERA); cam.espera(600)
        except Exception: pass
    return diz


def _vai_ate(pg, endereco, cam):
    """o ponteiro vai até o resultado que ela escolheu"""
    L = pg.locator('a[href="%s"]' % endereco.replace('"', '\\"')).first
    try:
        if L.count() and L.is_visible(): L.scroll_into_view_if_needed(timeout=3000); cam.aponta(L)
    except Exception: pass


def ve(pg, q):
    """ELA OLHA A PÁGINA: a foto da janela → o que aparece nela que responde. '' = sem a visão: segue só com o texto"""
    try: import intelecto; return intelecto.olha(pg.screenshot(), 'Esta é a foto da página que abri pesquisando "%s". Diga em 2 ou 3 linhas, em português, o que APARECE nela que responde a isso (os produtos e os preços, o prato, os nomes) e se há um aviso cobrindo a página. Só o que está na foto: o que não der para ler, não diga.' % q[:120])[:VISTO]
    except Exception: return ''


def cookies(pg, cam, pediu):
    """O AVISO DE COOKIES cobre a página: ela recusa. O site só deixa aceitar? Conta ao dono, uma vez por site (pediu), e ele toca pela câmera se quiser"""
    try:
        if not re.search(r'cookie', pg.inner_text('body')[:8000], re.I): return
        B = pg.evaluate(BOTOES); L = pg.locator('button,a,[role=button],input[type=button],input[type=submit]'); recusa = next((i for i, t in B if RECUSA.match(t)), None)
        if recusa is not None: cam.aponta(L.nth(recusa)); L.nth(recusa).click(timeout=3000); cam.espera(500); return
        aceita, onde = next((t for i, t in B if ACEITA.match(t)), None), _site(pg.url)
        if aceita and onde not in pediu and cam.olhando():
            pediu.add(onde); cam.passo('%s só deixa "%s" os cookies. Eu não aceito sozinha, senhor: se quiser, toque no botão pela câmera.' % (onde, aceita)); cam.espera(7000, toca=True)
    except Exception: pass


# ── a câmera ──────────────────────────────────────────────────────────────────────────────

class Camera:
    """A CÂMERA DA PESQUISA, no balão da conversa: o filme vai direto do PC ao celular (central/video), e o toque dele volta pelo mesmo caminho. O passo diz ao app qual câmera abrir.
    Sem conversa, ou sem vídeo, a pesquisa segue igual"""
    def __init__(self, pg):
        self.pg, self.T, self.t, self.erro, self.ouve = pg, None, 0.0, None, quem_ouve.quem()
        if not self.ouve: return
        try: import video; self.T = video.Transmissor(pg.context, pg, video.SinalEscritorio(CAMERA), W, H, DPR, lambda *a: None)
        except Exception as e: self.erro = '%s: %s' % (type(e).__name__, str(e)[:80])

    def passo(self, texto):
        if self.ouve: self.ouve('passo', 'camera:%s|%s' % (CAMERA, texto) if self.T else texto)

    def estado(self): return self.T.estado() if self.T else 'o transmissor não abriu (%s)' % self.erro if self.erro else 'sem conversa, sem câmera'
    def olhando(self): return bool(self.T and self.T.ligado())      # ele já vê o filme, e não só pediu

    def fecha(self):
        if self.T: self.T.fecha()

    def espera_ele(self):
        """dá tempo de a câmera abrir no balão: ele vê desde o começo"""
        comecou = time.time()
        while self.T and not self.olhando() and time.time() - comecou < VER: self.espera(500)

    def espera(self, ms, toca=False):
        """espera atendendo a câmera, uma vez por segundo. toca = os toques dele viram cliques na página"""
        ate = time.time() + ms / 1000
        while True:
            if self.T:
                if time.time() - self.t >= 1: self.t = time.time(); self.T.volta()
                for x, y in self.T.toques() if toca else (): self.pg.mouse.click(x * W, y * H)
            if time.time() >= ate: return
            self.pg.wait_for_timeout(min(250, max(1, int((ate - time.time()) * 1000))))

    def desce(self, vezes, volta=False):
        """devagar, como quem lê"""
        for _ in range(vezes): self.pg.mouse.wheel(0, int(H * .75)); self.espera(900)
        if volta: self.pg.evaluate('()=>scrollTo({top:0,behavior:"smooth"})'); self.espera(700)

    def aponta(self, alvo):
        try: b = alvo.bounding_box(); self.pg.evaluate("([x,y])=>{const d=document.getElementById('__stellaP');if(d){d.style.left=x+'px';d.style.top=y+'px'}}", [b['x'] + b['width'] / 2, b['y'] + b['height'] / 2]); self.espera(550)
        except Exception: pass


if __name__ == '__main__': print(responde(' '.join(sys.argv[1:])))
