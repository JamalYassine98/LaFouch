"""Retratos HOJE × PROPOSTA dos robôs conversando (falas inventadas) + comparação elemento a elemento.
Uso: /home/jamal/.argus/venv/bin/python <esta pasta>/retratos.py (a raiz é a pasta acima que tem o build.js)
HOJE = cópia temporária de www/ com app.js e style.css do HEAD (apagada no fim)."""
import os, sys, json, shutil, subprocess, threading, functools, datetime
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from playwright.sync_api import sync_playwright
from PIL import Image, ImageDraw, ImageFont, ImageChops

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = AQUI
while not os.path.exists(os.path.join(RAIZ, 'build.js')): RAIZ = os.path.dirname(RAIZ)
sys.path.insert(0, os.path.join(RAIZ, 'work', 'kit')); from sim import letras_conf
ENV = dict(os.environ, FONTCONFIG_FILE=letras_conf('android'))
SAIDA = os.path.join(AQUI, 'retratos'); os.makedirs(SAIDA, exist_ok=True)
HOJE = os.path.join(AQUI, '_hoje')

class Q(SimpleHTTPRequestHandler):
    def log_message(self, *a): pass

def serve(pasta):
    s = ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(Q, directory=pasta))
    threading.Thread(target=s.serve_forever, daemon=True).start()
    return s, 'http://localhost:%d/index.html#test' % s.server_port

agora = datetime.datetime.now(datetime.timezone.utc)
def iso(seg=0, dias=0): return (agora - datetime.timedelta(seconds=seg, days=dias)).strftime('%Y-%m-%dT%H:%M:%S.000Z')

DONO = {'de': 'dono', 'texto': 'Stella, dá para fazer uma promoção no Dia das Mães?', 'em': iso(60)}
P_TITAN = {'de': 'stella', 'com': 'titan', 'pergunta': 'Titan, o senhor quer uma promoção para o Dia das Mães. Que desconto cabe sem prejuízo?'}
R_TITAN = 'Até 15%. Acima disso, 10 preços ficam abaixo do custo.'
P_SEMP = {'de': 'stella', 'com': 'semp', 'pergunta': 'Semp, com até 15% de desconto, que campanha de Dia das Mães você faria?'}
R_SEMP = 'Um kit presente com cartão, anunciado uma semana antes.'
T = dict(P_TITAN, resposta=R_TITAN); S_ = dict(P_SEMP, resposta=R_SEMP)
def pensando(col): return {'de': 'stella', 'texto': '', 'em': iso(50), 'pensando': 1, 'pedidos': [], 'passo': 'perguntando ao Titan…', 'colegas': col}
def pronta(col, texto='Dá sim, senhor. O Titan me confirmou que cabe até 15% sem prejuízo.'): return {'de': 'stella', 'texto': texto, 'em': iso(40), 'colegas': col}
def semcol(L): return [{k: v for k, v in m.items() if k != 'colegas'} for m in L]

CENAS = {
    '1a-aberta-sem-resposta': ([DONO, pensando([P_TITAN])], False),
    '1b-aberta-com-resposta': ([DONO, pensando([T])], False),
    '2a-dobrada-fechada': ([DONO, pronta([T])], False),
    '2b-dobrada-tocada': ([DONO, pronta([T])], True),
    '3a-dois-dobrada': ([DONO, pronta([T, S_], 'Dá sim, senhor: até 15%, e o Semp sugere um kit presente.')], False),
    '3b-dois-aberta': ([DONO, pronta([T, S_], 'Dá sim, senhor: até 15%, e o Semp sugere um kit presente.')], True),
    '4-tres-colegas': ([DONO, pronta([T, dict(S_, com='laulinet'), dict(S_, com='lulinet')])], False),
    '7-nao-respondeu': ([DONO, pronta([P_TITAN, S_], 'O Semp sugere um kit presente, senhor. O Titan ainda não me respondeu sobre o desconto.')], True),
}
SEM = [  # conversa SEM colegas e com um dia de antes
    {'de': 'dono', 'texto': 'Titan, quanto custa o frete de teste?', 'em': iso(300, 1)},
    {'de': 'titan', 'texto': 'No exemplo, G$ 25.000, senhor.', 'em': iso(290, 1)},
    DONO, {'de': 'stella', 'texto': 'Posso preparar as ideias, senhor.', 'em': iso(40)},
]

ANTES6 = [  # a correção: um dia de antes com várias falas, a do dono em duas linhas (a hora saía do balão)
    {'de': 'dono', 'texto': 'Titan, quanto custa o frete de teste para uma caixa pequena?', 'em': iso(300, 1)},
    {'de': 'titan', 'texto': 'No exemplo, G$ 25.000, senhor.', 'em': iso(290, 1)},
    {'de': 'dono', 'texto': 'E para duas caixas?', 'em': iso(280, 1)},
    {'de': 'titan', 'texto': 'No exemplo, G$ 40.000, senhor.', 'em': iso(270, 1)},
    {'de': 'stella', 'texto': 'Anotei os dois valores.', 'em': iso(260, 1)},
    DONO, {'de': 'stella', 'texto': 'Posso preparar as ideias, senhor.', 'em': iso(40)},
]

DUMP = """() => { const L = document.querySelector('#chatUnico .tvLista'), b0 = L.getBoundingClientRect(), b = { x: b0.x + parseFloat(getComputedStyle(L).paddingLeft), y: b0.y };   // x a partir do CONTEÚDO da lista (a caixa ganhou folga dos lados)
 return [...L.querySelectorAll('*')].map(e => { const r = e.getBoundingClientRect(), s = getComputedStyle(e);
  return { tag: e.tagName.toLowerCase(), cls: e.getAttribute('class') || '', col: !!e.closest('.cvCol'),
   tx: [...e.childNodes].filter(n => n.nodeType === 3).map(n => n.textContent).join('').trim(),
   x: Math.round(r.x - b.x), y: Math.round((r.y - b.y)*10)/10, w: Math.round(r.width), h: Math.round(r.height*10)/10,
   est: [s.fontSize, s.color, s.backgroundColor, s.padding, s.margin, s.display].join(' | ') }; }); }"""
MEDE = """() => { const L = document.querySelector('#chatUnico .tvLista'), lr = L.getBoundingClientRect(), o = { lista: [Math.round(lr.width), Math.round(lr.height), L.scrollWidth, L.clientWidth, L.scrollHeight, Math.round(L.scrollTop)] };
 const s = L.querySelector('.cvCol>summary'); if (s) { const sp = s.querySelector('span'), r = s.getBoundingClientRect();
   o.linha = [r.x, r.width, r.height].map(Math.round); o.texto = sp.textContent; o.cortado = sp.scrollWidth > sp.clientWidth; o.aberta = s.parentElement.open;
   const h = document.elementFromPoint(r.x + r.width/2, r.y + r.height/2); o.topoNoCentro = !!(h && s.contains(h)); }
 const c = L.querySelector('.cvCol'); if (c) { const k = [...c.children].filter(e => e.getClientRects().length), R = k.map(e => e.getBoundingClientRect());
   const dv = c.querySelector(':scope>.cvDentro') || c, K = [...dv.children].filter(e => e.tagName !== 'SUMMARY' && e.getClientRects().length), B = K.map(e => e.getBoundingClientRect());
   o.vaos = B.slice(1).map((r, i) => Math.round((r.top - B[i].bottom)*10)/10);
   if (s && c.open && B.length) o.vaoSummary = Math.round((B[0].top - s.getBoundingClientRect().bottom)*10)/10;
   const prox = c.nextElementSibling; if (prox) o.vaoAteFala = Math.round(prox.getBoundingClientRect().top - c.getBoundingClientRect().bottom);
   o.acima = c.previousElementSibling ? Math.round(c.getBoundingClientRect().top - c.previousElementSibling.getBoundingClientRect().bottom) : null;
   o.colX = Math.round(c.getBoundingClientRect().x - lr.x - parseFloat(getComputedStyle(L).paddingLeft));
   o.margemCvL = getComputedStyle(c.querySelector('.cvL') || c).margin; }
 o.fora = [...L.querySelectorAll('*')].filter(e => { const r = e.getBoundingClientRect(); return r.width && (r.right > lr.right + .5 || r.left < lr.left - .5 || e.scrollWidth > e.clientWidth + 1 && getComputedStyle(e).overflowX === 'visible' && getComputedStyle(e).display !== 'inline'); }).map(e => e.className || e.tagName);
 o.rostos = [...L.querySelectorAll('img')].map(i => i.getAttribute('src') + (i.naturalWidth ? '' : ' (QUEBRADA)'));
 o.titulo = (document.querySelector('#chatUnico .cvEst') || {}).textContent;
 return o; }"""

VAOS_ANTES = """() => { const d = document.querySelector('#chatUnico .cvAnt[open]'), dv = d.querySelector(':scope>.cvDentro') || d, B = [...dv.children].filter(e => e.tagName !== 'SUMMARY').map(e => e.getBoundingClientRect()), s = d.querySelector('summary').getBoundingClientRect();
 return { linha: Math.round(s.height*10)/10, vaoSummary: B[0].top - s.bottom, vaos: B.slice(1).map((r, i) => Math.round((r.top - B[i].bottom)*10)/10) }; }"""
# só o conserto do vão, aplicado no HOJE: se depois disso der 0 pixel, a diferença do Antes aberto é só ele
SO_CONSERTO = '.cvz .cvAnt[open]::details-content{display:flex;flex-direction:column;gap:8px}'

SETA = """() => [...document.querySelectorAll('#chatUnico summary')].map(s => { const c = e => { const r = e.getBoundingClientRect(); return Math.round((r.top + r.height/2)*10)/10; }; return { texto: c(s.querySelector('span')), seta: c(s.querySelector('.dbSt')), linha: c(s) }; })"""
# rolando até o fim, a última fala aparece inteira?
ROLA = """() => { const L = document.querySelector('#chatUnico .tvLista'), a = L.scrollTop; L.scrollTop = 1e6; const r = L.getBoundingClientRect(), u = L.lastElementChild.getBoundingClientRect(); return { inteira: u.bottom <= r.bottom + .5, antes: Math.round(a), fim: Math.round(L.scrollTop) }; }"""

def abre(b, url, w, h, erros):
    c = b.new_context(viewport={'width': w, 'height': h}, device_scale_factor=2, color_scheme='dark', service_workers='block', has_touch=True, is_mobile=True, reduced_motion='reduce')
    c.route('**/*', lambda r: r.continue_() if r.request.url.startswith('http://localhost') else r.abort())
    c.add_init_script("try{sessionStorage.setItem('lf_ni','1')}catch(e){}")
    pg = c.new_page(); pg.on('pageerror', lambda e: erros.append(str(e)))
    pg.goto(url); pg.wait_for_function('!!(window.__LF && window.__chatEsboco)', timeout=15000)
    return c, pg

def mostra(pg, L):
    pg.evaluate('L => window.__chatEsboco(L)', L); pg.wait_for_timeout(700)

def lado(a, b, destino, rotulo):
    A, B = Image.open(a).convert('RGB'), Image.open(b).convert('RGB')
    f = ImageFont.load_default(size=26)
    im = Image.new('RGB', (A.width + B.width + 24, A.height + 56), (70, 70, 78)); d = ImageDraw.Draw(im)
    d.text((12, 12), 'HOJE  -  ' + rotulo, fill=(255, 255, 255), font=f); d.text((A.width + 36, 12), 'PROPOSTA  -  ' + rotulo, fill=(120, 210, 255), font=f)
    im.paste(A, (0, 56)); im.paste(B, (A.width + 24, 56)); im.save(destino, quality=88)

def difpx(a, b):
    A, B = Image.open(a).convert('RGB'), Image.open(b).convert('RGB')
    d = ImageChops.difference(A, B); box = d.getbbox()
    return sum(1 for p in d.getdata() if p != (0, 0, 0)), box

def compara(H, P):
    """elemento a elemento: a chave é etiqueta+classe+texto+ordem"""
    def chave(L):
        n = {}; o = {}
        for e in L:
            k = (e['tag'], e['cls'], e['tx']); n[k] = n.get(k, 0) + 1; o[k + (n[k], e['col'])] = e
        return o
    h, p = chave(H), chave(P)
    novos = [k for k in p if k not in h]; sumiu = [k for k in h if k not in p]
    mud = []
    for k in h:
        if k in p:
            d = {c: (h[k][c], p[k][c]) for c in ('x', 'y', 'w', 'h', 'est') if h[k][c] != p[k][c]}
            if d: mud.append((k[0], k[1], k[2][:30], d))
    return {'apareceu': ['%s.%s "%s"' % (k[0], k[1], k[2][:40]) for k in novos], 'sumiu': ['%s.%s "%s"' % (k[0], k[1], k[2][:40]) for k in sumiu], 'mudou': mud}

def main():
    shutil.rmtree(HOJE, ignore_errors=True)
    shutil.copytree(os.path.join(RAIZ, 'www'), HOJE)
    for n in ('app.js', 'style.css'):
        open(os.path.join(HOJE, n), 'wb').write(subprocess.check_output(['git', 'show', 'HEAD:www/' + n], cwd=RAIZ))
    sh, uh = serve(HOJE); sp, up = serve(os.path.join(RAIZ, 'www'))
    tmp = os.path.join(AQUI, '_tmp'); os.makedirs(tmp, exist_ok=True)
    try:
        with sync_playwright() as p:
            b = p.chromium.launch(args=['--no-sandbox'], env=ENV)
            print('chromium', b.version)
            for w, h in ((390, 844), (360, 740)):
                t = '%dx%d' % (w, h); erros = []
                ch, pgh = abre(b, uh, w, h, erros); cp, pgp = abre(b, up, w, h, erros)
                for nome, (L, toca) in CENAS.items():
                    fh, fp = os.path.join(tmp, 'h.png'), os.path.join(tmp, 'p.png')
                    mostra(pgh, semcol(L)); mostra(pgp, L)
                    # parte de fechada: a lista guarda o que estava aberto
                    pgp.evaluate("() => document.querySelectorAll('#chatUnico details.cvCol[open]').forEach(d => d.open = false)")
                    if toca:
                        pgp.locator('#chatUnico .cvCol>summary').tap(); pgp.wait_for_timeout(300)
                    pgh.screenshot(path=fh); pgp.screenshot(path=fp)
                    lado(fh, fp, os.path.join(SAIDA, '%s-%s.jpg' % (nome, t)), nome + ' ' + t)
                    print('\n==', nome, t, json.dumps(pgp.evaluate(MEDE), ensure_ascii=False))
                    c = compara(pgh.evaluate(DUMP), pgp.evaluate(DUMP))
                    print('  apareceu', c['apareceu']); print('  sumiu', c['sumiu'])
                    for m in c['mudou']: print('  mudou', m[:3], m[3])
                    print('  seta', pgp.evaluate(SETA), '| rolado', pgp.evaluate(ROLA))
                # o que fica aberto depois de redesenhar (fala nova) e o toque que fecha
                L = CENAS['2a-dobrada-fechada'][0]
                mostra(pgp, L)
                pgp.evaluate("() => document.querySelectorAll('#chatUnico details.cvCol[open]').forEach(d => d.open = false)")
                est = lambda: pgp.evaluate("() => [...document.querySelectorAll('#chatUnico details[data-k]')].map(d => d.dataset.k.split('|')[0] + ':' + d.open)")
                pgp.locator('#chatUnico .cvCol>summary').tap(); a1 = est()
                mostra(pgp, L + [{'de': 'dono', 'texto': 'Obrigado.', 'em': iso(5)}]); a2 = est()
                pgp.locator('#chatUnico .cvCol>summary').tap(); a3 = est()
                mostra(pgp, L + [{'de': 'dono', 'texto': 'Obrigado.', 'em': iso(5)}, {'de': 'stella', 'texto': 'Às ordens.', 'em': iso(1)}]); a4 = est()
                print('\nTOQUE/REDESENHO', t, 'tocou', a1, '| fala nova', a2, '| tocou de novo', a3, '| outra fala', a4)
                # pensando (aberta) -> pronta: dobra
                mostra(pgp, [DONO, pensando([T])]); mostra(pgp, [DONO, pronta([T])]); print('pensando->pronta', est())
                # SEM colegas, com dia de antes dobrado (e depois aberto)
                for nome, L5, toca in (('5-sem-colegas', SEM, False), ('5b-sem-colegas-antes-aberto', SEM, True), ('6-correcao-antes', ANTES6, True)):
                    fh, fp = os.path.join(tmp, 'h.png'), os.path.join(tmp, 'p.png')
                    ch.close(); cp.close(); ch, pgh = abre(b, uh, w, h, erros); cp, pgp = abre(b, up, w, h, erros)
                    mostra(pgh, L5); mostra(pgp, L5)
                    if toca:
                        for pg in (pgh, pgp): pg.locator('#chatUnico .cvAnt>summary').tap(); pg.wait_for_timeout(300)
                    pgh.screenshot(path=fh); pgp.screenshot(path=fp)
                    lado(fh, fp, os.path.join(SAIDA, '%s-%s.jpg' % (nome, t)), nome + ' ' + t)
                    n, box = difpx(fh, fp); c = compara(pgh.evaluate(DUMP), pgp.evaluate(DUMP))
                    print(nome, t, 'PIXELS diferentes:', n, box, '| elementos', c)
                    if toca:
                        print('  Antes aberto HOJE', pgh.evaluate(VAOS_ANTES), '| PROPOSTA', pgp.evaluate(VAOS_ANTES))
                        pgh.add_style_tag(content=SO_CONSERTO); pgh.wait_for_timeout(300); pgh.screenshot(path=fh)
                        print('  HOJE + só o conserto × PROPOSTA: PIXELS diferentes:', difpx(fh, fp), '|', pgh.evaluate(VAOS_ANTES))
                print('erros de página', t, erros)
                ch.close(); cp.close()
            b.close()
    finally:
        sh.shutdown(); sp.shutdown()
        shutil.rmtree(HOJE, ignore_errors=True); shutil.rmtree(tmp, ignore_errors=True)

main()
