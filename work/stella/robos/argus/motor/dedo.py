# ARGUS · A MÃO (um lugar só; aprovado 25/11 08:13; porta.toque). Todo toque do Argus passa aqui: põe o dedo no meio do botão e solta, com
# eventos de toque de verdade (no PC, o botão do mouse de verdade) — nunca "clique por comando", que pula o que o dedo dispara.
# A VISÃO OLHA ENQUANTO ELA TOCA (dono 01/01 08:10: é como se estivesse testando como ele testaria): com a visão aberta na página
# (cerebro/visao.py), cada gesto fica marcado nela, e ela assiste até o movimento acabar. Sem ela (a loja cheia, em que só o tempo importa,
# e o Android emulado), só a página diz que acabou.
# Vale no simulador (Playwright) e no Android emulado (CDP direto): quem chama dá uma MÃO = (ev, envia).
#   ev(código, arg) roda um código na página · envia(método, parâmetros) manda um comando CDP.
import time
from js import js
ALVO = "(i)=>window.__argus.alvo(i)"; DEPOIS = "()=>window.__argus.depois()"
ATE_LA = "(i)=>{const e=window.__argus.tocaveis()[i];if(!e)return 0;e.scrollIntoView({block:'center',behavior:'instant'});const r=e.getBoundingClientRect();return [r.left,r.top,r.width,r.height]}"
VIGIA = "()=>{const v=window.__argusVigia;v&&v.mo.disconnect();return window.__argus.vigia()}"; ASSENTA = js('assenta')
PINTOU = "()=>new Promise(r=>{requestAnimationFrame(()=>requestAnimationFrame(()=>r(1)));window.__argusReal.st(r,1000)})"   # o app já respondeu, e o navegador já desenhou (1 s no máximo: na foto, os quadros são de mentira)
class Mao:
    def __init__(self, ev, envia, espera=lambda ms: time.sleep(ms / 1000)): self.ev, self.envia, self.espera, self.visao, self.contexto, self.arquivos = ev, envia, espera, None, None, []
def mao(x):
    """Uma página do Playwright vira uma Mão (a ligação CDP fica guardada na própria página)."""
    if isinstance(x, Mao): return x
    if not hasattr(x, '_argus_mao'):
        s = x.context.new_cdp_session(x)
        x._argus_mao = Mao(lambda c, a=None: x.evaluate(c, a), lambda m, p: s.send(m, p), x.wait_for_timeout); x._argus_mao.contexto = x.context; x.on('filechooser', lambda f: x._argus_mao.arquivos.append(f))
    return x._argus_mao
def com_visao(pg):
    """A mão desta página, com a visão aberta: daqui em diante ela assiste a tudo. Primeiro vê a tela parada: o que já se mexia antes do toque não é do toque."""
    import visao
    m = mao(pg); v = pg.viewport_size; m.visao = visao.Visao(v['width'], v['height'], m.ev('()=>devicePixelRatio')); m.visao.assiste(pg)
    marca(m, 'olhar a tela parada'); assenta(m); return m
def marca(m, o_que, onde=None):
    """Vai começar um gesto: a página e a visão contam daqui. onde = a peça tocada: o que acende debaixo do dedo é a resposta dela."""
    m.ev(VIGIA); m.visao and m.visao.marca(o_que, onde=onde)
def assenta(m, ate=4.0):
    """Espera o movimento acabar → segundos do gesto até o último movimento; None = não acabou nesse tempo. Primeiro a página diz que nada
    mais muda nem corre nela (motor/js/assenta.js); depois a visão confirma, porque vê o que a página não sabe de si (um desenho, um vídeo). Só
    com a visão não basta: com a máquina carregada os quadros atrasam, e “nenhum quadro” parece parado no meio do caminho (medido 01/01)."""
    ms = m.ev(ASSENTA, int(ate * 1000)); s = m.visao.assenta(ate) if m.visao else 0
    return None if ms is None or s is None else max(ms / 1000, s)
def toca_xy(m, x, y, toque=True):
    m = mao(m)
    if toque:
        m.envia('Input.dispatchTouchEvent', {'type': 'touchStart', 'touchPoints': [{'x': x, 'y': y}]}); m.espera(50)
        m.envia('Input.dispatchTouchEvent', {'type': 'touchEnd', 'touchPoints': []})
    else:
        for t in ('mousePressed', 'mouseReleased'):
            m.envia('Input.dispatchMouseEvent', {'type': t, 'x': x, 'y': y, 'button': 'left', 'clickCount': 1}); m.espera(30)
def toque(m, i, nome=''):
    """Toca o botão i da lista do que se pode tocar. Devolve None (não achou), ou de onde se tocou: {'x', 'y', 'sy'}, com {'coberto': nome} se
    há outra coisa por cima (o dedo pega ela, como no celular). O instante de antes, para DEPOIS dizer o que o toque fez, é o da tela já
    rolada até o botão: o que a rolagem mudou não é do toque."""
    m = mao(m)
    marca(m, 'rolar até o botão'); onde = m.ev(ATE_LA, i)   # (sem avisar, a visão veria a tela pular sem ninguém pedir)
    if not onde: return None
    m.ev(PINTOU); r = m.ev(ALVO, i); c = m.contexto
    if not r: return None
    r.update(quando=time.time(), fora=len(c._argus_fora) if c is not None else 0, paginas=len(c.pages) if c is not None else 0, arquivos=len(m.arquivos))
    marca(m, 'tocar em “%s”' % nome, onde); toca_xy(m, r['x'], r['y'], r.get('toque', True)); return r
def toca_sel(m, sel):
    """Toca no meio da peça achada pelo seletor (ex.: as teclas do PIN). Devolve False se ela não está na tela."""
    m = mao(m); r = m.ev("(s)=>{const e=document.querySelector(s);if(!e||!window.__argus.vis(e))return null;e.scrollIntoView({block:'center',behavior:'instant'});const q=e.getBoundingClientRect();return {x:q.left+q.width/2,y:q.top+q.height/2,toque:navigator.maxTouchPoints>0}}", sel)
    if r: toca_xy(m, r['x'], r['y'], r['toque'])
    return bool(r)
def arrasta(m, x, y0, y1, passos=12):
    """Encosta em (x, y0), arrasta até y1 e solta. Um jeito só para rolar e para fechar a janela."""
    m = mao(m)
    m.envia('Input.dispatchTouchEvent', {'type': 'touchStart', 'touchPoints': [{'x': x, 'y': y0}]})
    for k in range(1, passos + 1):
        m.envia('Input.dispatchTouchEvent', {'type': 'touchMove', 'touchPoints': [{'x': x, 'y': y0 + (y1 - y0) * k / passos}]}); m.espera(16)
    m.espera(120)   # o dedo para antes de soltar: solto em velocidade, a tela segue deslizando, e o Chrome engole o toque seguinte
    m.envia('Input.dispatchTouchEvent', {'type': 'touchEnd', 'touchPoints': []})
def ate_certo(m, olha, vale, espera=1.0):
    """O CERTO VALE NA HORA; o errado, só depois de o app ter tido o tempo inteiro (<espera> segundos): assim ninguém chama de defeito o que
    só demorou um pouco. → o que se viu por último"""
    fim = time.time() + espera; x = olha()
    while not vale(x) and time.time() < fim: m.espera(60); x = olha()
    return x
def fez(m, r, certo=None, espera=1000):
    """O que o toque r fez: sai para · abre a janela de baixo · abre o menu · abre ali · troca a escolha · mostra aviso · nada. Fez o que se
    esperava (certo, o do retrato): diz na hora. Fez outra coisa: só depois de <espera> ms do toque."""
    m = mao(m); c = m.contexto
    def agora():
        sai = [u for u, tipo in (c._argus_fora[r['fora']:] if c is not None else []) if tipo == 'document']
        if sai: return 'abre fora: ' + sai[0].split('/')[2]   # a página (ou uma aba nova) tentou ir para outro lugar (WhatsApp, Instagram, mapa…)
        if len(m.arquivos) > r['arquivos']: return 'abre fora: as fotos do aparelho'   # a janela do aparelho, de escolher um arquivo: a página não fica sabendo
        if c is not None and len(c.pages) > r['paginas']: return 'abre outra página: /' + c.pages[-1].url.split('/', 3)[-1]   # aba nova com outra página do site
        d = m.ev(DEPOIS); return ('coberto por: %s · ' % r['coberto'] + d) if r.get('coberto') else d
    return ate_certo(m, agora, lambda f: f == certo, r['quando'] + espera / 1000 - time.time())
def faz(m, i, espera=1000):
    """Toca e diz o que o toque fez, para quem só quer saber isso (o mapa do app). Sem a visão, espera o tempo dado, às cegas."""
    m = mao(m); r = toque(m, i)
    if not r: return 'não achado'
    assenta(m) if m.visao else m.espera(espera); return fez(m, r, espera=espera)
