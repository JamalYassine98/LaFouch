import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
# A PESQUISA NA INTERNET, PELO NAVEGADOR DO PC (dono 28/12: "deixa ela clicar então… EU sou quem vai utilizar a Stella" · quer uma busca completa e grátis · "se aparecer o eu não sou robô ela pede MINHA A
# PERMISSÃO para eu tocar" · 29/12 07:16: "faz a melhoria de pesquisa que eu te pedi antes"). Até 29/12 a pesquisa era um programa que pedia a página por baixo (sem navegador): o Google e o DuckDuckGo o
# barravam, o Bing vinha vazio — e ela ficava sem nada para ler. Aqui ela faz como uma pessoa: abre o navegador do PC (o mesmo Chrome dos olhos do Argus: kit/sim), entra no site de busca, clica na caixa,
# escreve, aperta Enter, LÊ o que apareceu e abre a primeira página. Sem disfarce: o navegador se apresenta como é. O site pediu a prova de que não é um robô → ela NÃO toca nem contorna: passa ao
# próximo site e conta; se todos pedirem, diz que precisa do toque do dono.
#   responde(o que procurar) → o texto do que LEU (os resultados com o endereço, e o começo da primeira página), ou a verdade de por que não leu. Nunca completa de cabeça.
import os, re, time, urllib.parse
SITES = (('DuckDuckGo', 'https://duckduckgo.com/'), ('Bing', 'https://www.bing.com/'), ('Google', 'https://www.google.com/'))   # na ordem em que ela tenta
CAIXA = 'textarea[name=q], input[name=q]'   # a caixa de busca dos três
PROVA = re.compile(r'captcha|not a robot|n[aã]o sou um rob[oô]|unusual traffic|tr[aá]fego incomum|verify (that )?you( are|.re) (a )?human|confirme que (voc[eê] )?[eé] humano|/sorry/|challenge|bots tamb[eé]m usam|feita por um ser humano|made by a human', re.I)   # a página que pede a prova de que não é um robô
DA_CASA = re.compile(r'\b(clientes?|pedidos?|vendas?|senha|chave|(nossa|minha) loja)\b', re.I)   # o que é da casa não vai para a internet
ESPERA = 12000    # ms que ela espera uma página; a que não vem, ela conta que não veio
VISTO = 260   # as letras do que ela VIU em cada página (a visão: intelecto.olha)
ACHADOS, TRECHO, PAGINA, LER = 6, 60, 520, 3   # quantos resultados ela olha · as letras de cada título · as letras que conta de cada página · quantas páginas ela abre e lê (cabe no que uma consulta devolve: ferramentas.TAM)
# o que apareceu: cada título (h2/h3) que é, ou tem, um link para FORA do site de busca, com o texto do bloco dele
LE = r"""(mx)=>{const fora=h=>{try{const u=new URL(h);return /^https?:$/.test(u.protocol)&&!/(duckduckgo|bing|google|microsoft|msn)\./.test(u.hostname)}catch(e){return false}};
  const vis=e=>{const r=e.getBoundingClientRect();return r.width>0&&r.height>0}; const out=[],vi=new Set();
  for(const h of document.querySelectorAll('h2,h3')){ if(!vis(h)) continue; const a=h.closest('a')||h.querySelector('a')||(h.parentElement&&h.parentElement.closest('a')); if(!a||!fora(a.href)||vi.has(a.href)) continue;
    const t=h.innerText.trim(); if(t.length<4) continue; let b=h,x=''; for(let i=0;i<4&&b.parentElement;i++){b=b.parentElement; x=b.innerText.replace(/\s+/g,' ').trim(); if(x.length>t.length+60) break}
    vi.add(a.href); out.push({t, u:a.href, x:x.replace(t,'').trim()}); if(out.length>=mx) break}
  return out}"""
# o texto de uma página: os parágrafos de verdade (frases), sem menu nem rodapé
TEXTO = r"""()=>{const r=document.querySelector('article')||document.querySelector('main')||document.body; return [...r.querySelectorAll('p')].map(p=>p.innerText.replace(/\s+/g,' ').trim()).filter(t=>t.length>80).slice(0,6).join(' ')}"""


CAMERA = casa.OLHOS_TODOS[-1]   # "ela pega o olho" (dono 28/12): a pesquisa é filmada pela última câmera do Argus (as dele são dadas a partir da primeira) — a mesma apresentação do vídeo (central/video: SinalEscritorio)
W, H, DPR = 420, 560, 2            # a janela da pesquisa: em pé, para caber no balão da conversa e dar para tocar
VER, TOQUE = 15, 90                # s que ela espera o senhor abrir a câmera antes de começar · s que espera o toque dele na prova
# O PONTEIRO DELA (o esboço aprovado 28/12): uma bolinha de luz que anda até onde ela vai clicar — só um desenho por cima da página, não toca em nada
PONTEIRO = """(()=>{const mk=()=>{if(document.getElementById('__stellaP'))return;const d=document.createElement('div');d.id='__stellaP';
  d.style.cssText='position:fixed;left:50%;top:70%;width:22px;height:22px;margin:-11px 0 0 -11px;border-radius:50%;border:2px solid #8fdcff;background:#8fdcff55;box-shadow:0 0 12px #6fd0ff;z-index:2147483647;pointer-events:none;transition:left .45s ease,top .45s ease';
  document.documentElement.appendChild(d)};document.addEventListener('DOMContentLoaded',mk);if(document.readyState!=='loading')mk()})()"""


def _abre(pw):
    """o navegador do PC, como ele é (kit/sim: o mesmo dos olhos), numa janela em pé"""
    sys.path.insert(0, casa.kit()); import sim
    b = pw.chromium.launch(executable_path=sim.EXE, args=sim.ARGS); pg = b.new_context(viewport={'width': W, 'height': H}, device_scale_factor=DPR, locale='pt-BR').new_page(); pg.add_init_script(PONTEIRO); return b, pg


def _casa(u): return urllib.parse.urlparse(u).hostname or u


class Camera:
    """A CÂMERA DA PESQUISA, NO BALÃO DA CONVERSA (o roteiro aprovado 28/12: avisa → a câmera abre no balão → ele vê ao vivo → fecha → a resposta): o passo vai ao balão pela conversa (escada.ouvinte: 'passo') e diz ao app
    qual câmera abrir; o filme é o do Transmissor (central/video), direto PC → celular; e o toque dele na câmera chega pela mesma ligação. Sem conversa (rodando à mão) ou sem vídeo, a pesquisa segue igual, sem câmera."""
    def __init__(self, pg):
        self.pg, self.T, self.t, self.erro = pg, None, 0.0, None
        e_ = sys.modules.get('escada'); self.ouve = e_.ouvinte() if e_ else None
        if not self.ouve: return
        try: sys.path.insert(0, casa.central()); import video; self.T = video.Transmissor(pg.context, pg, video.SinalEscritorio(CAMERA), W, H, DPR, lambda *a: None)
        except Exception as e: self.T = None; self.erro = '%s: %s' % (type(e).__name__, str(e)[:80])
        # O QUE JÁ ESTAVA PENDENTE NÃO É PARA ESTA CÂMERA (dono 31/12 11:27: "só fechar o que está pendente"): o pedido de filme que ficou de uma pesquisa anterior continuava na caixa, e a câmera nova
        # respondia a ELE primeiro — uma ligação com ninguém do outro lado, que caía (o registro: "caiu 1"), e o pedido de agora ficava para depois. Ela nasce antes de o balão saber dela (o passo, abaixo): o que
        # estiver na caixa neste instante é velho, por lógica, e fica marcado como já visto
        if self.T:
            try: sys.path.insert(0, casa.robo('argus', 'motor')); import aovivo; self.T.visto = (aovivo.le('stellaVideoPede/' + CAMERA) or {}).get('id')
            except Exception as e: self.erro = 'ler o que estava pendente: %s: %s' % (type(e).__name__, str(e)[:80])

    def passo(self, texto):
        if self.ouve: self.ouve('passo', 'camera:%s|%s' % (CAMERA, texto) if self.T else texto)

    def estado(self):   # em que ponto a câmera ficou, para a pesquisa contar (video.Transmissor.estado)
        return self.T.estado() if self.T else 'o transmissor não abriu (%s)' % self.erro if self.erro else 'sem conversa, sem câmera'

    def olhando(self): return bool(self.T and self.T.ligado())   # ele já VÊ o filme (e não só pediu)

    def desce(self, vezes, volta=False):
        """desce a página devagar, como quem lê (e volta ao alto, se pedido)"""
        for _ in range(vezes): self.pg.mouse.wheel(0, int(H * .75)); self.espera(900)
        if volta: self.pg.evaluate('()=>scrollTo({top:0,behavior:"smooth"})'); self.espera(700)

    def espera(self, ms, toca=False):
        """espera atendendo a câmera (a apresentação uma vez por segundo; o navegador sempre) · toca = os toques dele na câmera viram cliques na página"""
        import time; fim = time.time() + ms / 1000
        while True:
            if self.T:
                if time.time() - self.t >= 1: self.t = time.time(); self.T.volta()
                for x, y in (self.T.toques() if toca else ()): self.pg.mouse.click(x * W, y * H)
            if time.time() >= fim: return
            self.pg.wait_for_timeout(min(250, max(1, int((fim - time.time()) * 1000))))

    def aponta(self, loc):
        try: b = loc.bounding_box(); self.pg.evaluate("([x,y])=>{const d=document.getElementById('__stellaP');if(d){d.style.left=x+'px';d.style.top=y+'px'}}", [b['x'] + b['width'] / 2, b['y'] + b['height'] / 2]); self.espera(550)
        except Exception: pass

    def fecha(self):
        if self.T: self.T.fecha()


# O AVISO DE COOKIES (dono 29/12 08:21 "Aprovado": ela recusa o que der; onde o site só deixa aceitar, quem decide é ele): o aviso cobre a página, e ela veria metade
RECUSA = re.compile(r'^\s*(recusar|rejeitar|negar|n[aã]o aceit\w+|apenas (os )?(necess|essenc)\w+|somente (os )?(necess|essenc)\w+|s[oó] (os )?(necess|essenc)\w+|continuar sem aceitar|reject|decline|deny|necessary only|only necessary|rechazar)( tod[oa]s| all)?( (os )?cookies)?\s*$', re.I)
ACEITA = re.compile(r'^\s*(aceit\w+|concordo|estou de acordo|entendi|ok|prosseguir|accept|agree|got it|i agree|acepto|aceptar)( tod[oa]s| all)?( (os )?cookies)?\s*$', re.I)
BOTOES = "()=>[...document.querySelectorAll('button,a,[role=button],input[type=button],input[type=submit]')].map((e,i)=>{const r=e.getBoundingClientRect();return r.width>0&&r.height>0?[i,(e.innerText||e.value||'').trim().slice(0,40)]:null}).filter(Boolean)"


def cookies(pg, cam, pediu):
    """o aviso de cookies desta página: RECUSA quando o site deixa; quando só deixa aceitar, ela não aceita — conta ao dono, que toca pela câmera se quiser (uma vez por site: `pediu`)"""
    try:
        if not re.search(r'cookie', pg.inner_text('body')[:8000], re.I): return   # sem aviso de cookies, nenhum botão é tocado
        B = pg.evaluate(BOTOES); L = pg.locator('button,a,[role=button],input[type=button],input[type=submit]')
        r = next((i for i, t in B if RECUSA.match(t)), None)
        if r is not None: cam.aponta(L.nth(r)); L.nth(r).click(timeout=3000); cam.espera(500); return
        a = next((t for i, t in B if ACEITA.match(t)), None); h = _casa(pg.url)
        if a and h not in pediu and cam.olhando():
            pediu.add(h); cam.passo('%s só deixa "%s" os cookies. Eu não aceito sozinha, senhor: se quiser, toque no botão pela câmera.' % (h, a)); cam.espera(7000, toca=True)
    except Exception: pass


def ve(pg, q):
    """ELA OLHA A PÁGINA (a visão do Intelecto): a foto do que está na janela → o que aparece nela que serve à pesquisa, ou '' (sem a visão, segue só com o texto)"""
    try: sys.path.insert(0, casa.cerebro()); import intelecto; return intelecto.olha(pg.screenshot(), 'Esta é a foto da página que abri pesquisando "%s". Diga em 2 ou 3 linhas, em português, o que APARECE nela que responde a isso (os produtos e os preços, o prato, os nomes) e se há um aviso cobrindo a página. Só o que está na foto: o que não der para ler, não diga.' % q[:120])[:VISTO]
    except Exception: return ''


def _prova(pg):
    try: return bool(PROVA.search(pg.url + ' ' + pg.inner_text('body')[:3000]))
    except Exception: return False


def procura(pg, nome, site, q, cam):
    """UM site de busca, como uma pessoa: entra, clica na caixa, escreve, Enter, lê → ([{t, u, x}], por que não). A prova de robô ELA não toca: se o senhor está olhando pela câmera, pede o toque dele e espera"""
    pg.goto(site, wait_until='domcontentloaded', timeout=ESPERA); cam.espera(700)
    if pg.locator(CAIXA).count() and not PROVA.search(pg.url):
        c = pg.locator(CAIXA).first; cam.aponta(c); c.click(timeout=ESPERA)
        for letra in q: c.type(letra); cam.espera(35)
        c.press('Enter')
        for _ in range(int(ESPERA / 500)):
            cam.espera(500)
            if pg.evaluate("()=>document.querySelectorAll('h2 a, a h2, h3 a, a h3').length>2") or _prova(pg): break
    A = pg.evaluate(LE, ACHADOS)
    if A or not _prova(pg): return A, '' if A else ('não trouxe resultado' if pg.locator(CAIXA).count() else 'não mostrou a caixa de busca')
    if not cam.olhando(): return [], 'pediu a prova de que não sou um robô'
    cam.passo('Preciso do seu toque, senhor: o %s pede a prova de que não sou um robô. Toque na câmera.' % nome)
    for _ in range(TOQUE * 2):
        cam.espera(500, toca=True); A = pg.evaluate(LE, ACHADOS)
        if A: cam.passo('obrigada, senhor: lendo o que apareceu…'); return A, ''
    return [], 'pediu a prova de que não sou um robô, e o toque do senhor não veio'


def responde(busca, robo=None, abre=_abre):
    q = ' '.join(str(busca or '').split()).strip(' ?!.,:')[:200]
    if len(q) < 3: return 'NÃO PESQUISEI: faltou dizer o que procurar.'
    if DA_CASA.search(q): return 'NÃO PESQUISEI: isso é assunto da casa, e não vai para a internet.'
    from playwright.sync_api import sync_playwright
    import time; nao = []; pediu = set(); camera = ''
    with sync_playwright() as pw:
        b, pg = abre(pw); cam = Camera(pg)
        try:
            cam.passo('abrindo o navegador do PC…'); t0 = time.time()
            while cam.T and not cam.olhando() and time.time() - t0 < VER: cam.espera(500)   # dá tempo de a câmera abrir no balão: ele vê desde o começo
            for nome, site in SITES:
                cam.passo('pesquisando no %s…' % nome)
                try: A, porque = procura(pg, nome, site, q, cam)
                except Exception as e: A, porque = [], 'não abriu (%s)' % type(e).__name__
                if not A: nao.append('%s %s' % (nome, porque)); continue
                cam.passo('olhando o que apareceu no %s…' % nome); cam.desce(2, volta=True)
                diz = ['PESQUISEI "%s" no %s, pelo navegador do PC. APARECERAM: %s.' % (q, nome, ' · '.join('%s [%s]' % (a['t'][:TRECHO], _casa(a['u'])) for a in A))]; li = 0
                for a in A:   # E NAVEGA (dono 29/12 07:47: "ela olha uma mísera coisa e fecha… O que custa ela dar um browse?"): abre as páginas, uma a uma, desce lendo e volta — até ler LER delas (a que não tem texto, como um vídeo, não conta)
                    if li >= LER: break
                    try:
                        cam.passo('abrindo %s…' % _casa(a['u'])); L = pg.locator('a[href="%s"]' % a['u'].replace('"', '\\"')).first
                        try:
                            if L.count() and L.is_visible(): L.scroll_into_view_if_needed(timeout=3000); cam.aponta(L)   # o ponteiro vai até o resultado que ela escolheu
                        except Exception: pass
                        pg.goto(a['u'], wait_until='domcontentloaded', timeout=ESPERA); cam.espera(1200); cookies(pg, cam, pediu); t = '' if _prova(pg) else pg.evaluate(TEXTO)
                        cam.passo('olhando %s…' % _casa(a['u'])); v = '' if _prova(pg) else ve(pg, q)   # ELA VÊ a página (a foto) e LÊ o texto dela: a que só tem imagem (os produtos de uma loja) também conta
                        if t or v: li += 1; cam.passo('lendo %s…' % _casa(a['u'])); cam.desce(3); diz.append('EM %s%s%s' % (_casa(a['u']), ' VI: ' + v if v else '', ' · LI: ' + t[:PAGINA] if t else ''))
                        pg.go_back(wait_until='domcontentloaded', timeout=ESPERA); cam.espera(600)
                    except Exception: pass
                if not li: diz.append('Abri as páginas e nenhuma tinha o que ler nem ver (páginas fechadas): só os títulos acima.')
                return '\n'.join(diz)
        finally:
            camera = cam.estado(); cam.fecha(); b.close()
            try: open(os.path.join(casa.pc_central(), 'camera.log'), 'a', encoding='utf-8').write('%s %s\n' % (time.strftime('%d/%m %H:%M:%S'), camera))   # o estado inteiro da câmera, a cada pesquisa (no registro da conversa ele sai cortado)
            except OSError: pass
    return 'NÃO CONSEGUI LER NADA sobre "%s": %s. A câmera: %s.%s' % (q, '; '.join(nao), camera, ' Não toquei na prova: preciso do toque do senhor, pela câmera.' if any('robô' in n for n in nao) else '')


if __name__ == '__main__': print(responde(' '.join(sys.argv[1:])))
