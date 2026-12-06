# ESBOCO 05/12 22:4x — CONVERSAS: PARTE 1, A CAIXA PADRÃO (dono 22:21–22:28: o desenho aprovado das Conversas da Stella, 03/12 09:09
# opção A, vira o de TODAS as conversas). HOJE = o patch aprovado até 21:47 × PROPOSTA = o mudanca.patch novo.
import sys, os, json, time
L = '/home/claude/lafouch'
sys.path.insert(0, L + '/work/stella/robos/argus/motor'); sys.path.insert(0, L + '/work/kit')
import esboco, loja, aparelhos, sim
from playwright.sync_api import sync_playwright
from PIL import Image, ImageDraw, ImageFont
D = os.path.dirname(os.path.abspath(__file__)); OUT = '/tmp/reu6'; os.makedirs(OUT, exist_ok=True)
BASE = open(D + '/base.txt').read().strip()
H = esboco._monta('/tmp/argus_reu6_hoje', BASE, '/tmp/reu_patch_parte1_antes.patch'); P = esboco.prepara('reuniao', BASE)
esboco.serve(H, 8881); esboco.serve(P, 8882)
W, Hh, dpr, toque = aparelhos.FAIXA[aparelhos.DONO]
ONTEM = time.strftime('%Y-%m-%dT15:00:00.000Z', time.gmtime(time.time() - 2 * 86400)); AGORA = lambda s: time.strftime('%Y-%m-%dT%H:%M:%S.000Z', time.gmtime(time.time() - s))   # anteontem, à tarde (fica em 'Antes' em qualquer fuso)
MESA = {'ate': '23:40', 'chama': ['ARGUS', 'APP', 'ESBOCO'], 'quem': {
    'ARGUS': {'faz': 'na mesa', 'tela': 'Preços', 'foto': 'reu-cam/argus.jpg', 'ponteiro': {'x': 50, 'y': 40}},
    'ESBOCO': {'faz': 'na mesa', 'tela': 'Reunião', 'foto': 'reu-cam/esboco.jpg', 'ponteiro': {'x': 30, 'y': 60}}}}
MSGS_ANTES = [{'de': 'dono', 'texto': 'ESBOCO, como ficou a Reunião?', 'em': ONTEM}, {'de': 'claude', 'sessao': 'ESBOCO', 'texto': 'Pronta: câmeras, chat e ponteiros.', 'em': ONTEM}]
EU = {'de': 'dono', 'texto': 'Argus, confere a tela Preços?', 'em': AGORA(60)}
ELE = {'de': 'claude', 'sessao': 'ARGUS', 'texto': 'Conferido: 11 preços para corrigir, nenhum erro na tela.', 'em': AGORA(30)}
def abre(pw, porta):
    b = pw.chromium.launch(executable_path=sim.EXE, args=sim.ARGS + ['--host-resolver-rules=MAP lafouch-teste 127.0.0.1'])
    c = sim.contexto(b, W, Hh, toque=toque, dpr=dpr, lingua='pt-BR', escuro=True, sem_trabalhador=True, fuso=aparelhos.FUSO)
    c.route('**/firestore.googleapis.com/**', lambda r: r.fulfill(status=404, body=''))
    c.route('**/esboco.json', lambda r: r.fulfill(status=404, body=''))
    c.add_init_script("try{sessionStorage.setItem('lf_ni','1')}catch(e){}")
    pg = c.new_page(); base = 'http://lafouch-teste:%d/' % porta
    d = loja.cenario('normal'); pg.goto(base + 'version.json'); pg.evaluate(loja.POE, [loja.CHAVE, d['ls'], d['big']])
    pg.evaluate("u=>location.replace(u)", base + 'index.html#test'); pg.wait_for_function('window.__LF', timeout=20000)
    pg.route('**/reu-cam/*.jpg', lambda r: r.fulfill(path=D + '/img/' + r.request.url.rsplit('/', 1)[1]))
    return b, pg
def mesa(pg, msgs):
    pg.evaluate("t=>window.__LF.setView(t)", 'reuniao'); pg.wait_for_timeout(800)
    pg.evaluate("o=>window.__reuEsboco(o)", MESA)
    pg.evaluate("()=>window.__tvEsboco({estado:'testando',codigo:'123456',vence:Date.now()+3600000})"); pg.wait_for_timeout(500)
    for m in msgs: pg.evaluate("m=>window.__tvMsg(m)", m)
    pg.wait_for_timeout(900)
CEN = {'hoje_eu': (8881, MSGS_ANTES + [EU], None), 'prop_eu': (8882, MSGS_ANTES + [EU], None),
       'hoje_resp': (8881, MSGS_ANTES + [EU, ELE], None), 'prop_resp': (8882, MSGS_ANTES + [EU, ELE], None),
       'hoje_conv': (8881, MSGS_ANTES + [EU, ELE], 'abre'), 'prop_conv': (8882, MSGS_ANTES + [EU, ELE], 'abre'),
       'hoje_fora': (8881, MSGS_ANTES + [EU, ELE], 'inicio'), 'prop_fora': (8882, MSGS_ANTES + [EU, ELE], 'inicio'),
       'hoje_argus': (8881, [], 'argus'), 'prop_argus': (8882, [], 'argus')}
out = {}
with sync_playwright() as pw:
    for nome, (porta, msgs, extra) in CEN.items():
        b, pg = abre(pw, porta); E = []; pg.on('pageerror', lambda e: E.append(str(e)))
        if extra == 'argus':
            pg.evaluate("t=>window.__LF.setView(t)", 'argus'); pg.wait_for_timeout(1500)
            pg.evaluate("()=>{__LF.S.saConv=[{de:'dono',texto:'Argus, tudo certo hoje?',em:new Date(Date.now()-90000).toISOString()},{de:'argus',texto:'Tudo em ordem: 3 conferências, nenhum susto.',em:new Date().toISOString()}];__LF.setView('argus')}"); pg.wait_for_timeout(1500)
        else:
            mesa(pg, msgs)
            if extra == 'abre':
                if pg.locator('#tvConversa .cvHist').count(): pg.evaluate("()=>document.querySelector('#tvConversa .cvHist').click()")
                else: pg.focus('#tvConversa input')   # hoje: tocar na caixa abria a conversa
                pg.wait_for_timeout(900)
            if extra == 'inicio': pg.evaluate("t=>window.__LF.setView(t)", 'inicio'); pg.wait_for_timeout(900); pg.evaluate("()=>document.querySelector('#tvConversa .tvBola').click()"); pg.wait_for_timeout(900)
        out[nome] = {'erros': E}; pg.screenshot(path=OUT + '/%s.png' % nome); b.close()
print(json.dumps(out, ensure_ascii=False))
def folha(fs, tit, arq):
    ims = [Image.open(OUT + '/%s.png' % f).convert('RGB') for f in fs]
    w, h = ims[0].size; g = 40; top = 90
    fol = Image.new('RGB', (len(ims) * w + (len(ims) + 1) * g, h + top + g), (28, 28, 32)); dr = ImageDraw.Draw(fol)
    fn = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 40)
    for i, (im, t) in enumerate(zip(ims, tit)):
        x = g + i * (w + g); fol.paste(im, (x, top)); dr.text((x, 24), t, fill=(240, 240, 240), font=fn)
    fol.save(D + '/' + arq, quality=85)
folha(['hoje_eu', 'prop_eu', 'hoje_resp', 'prop_resp'], ['HOJE · você falou', 'PROPOSTA · você falou', 'HOJE · o Argus respondeu', 'PROPOSTA · respondeu'], 'esboco_conversas_reuniao.jpg')
folha(['hoje_conv', 'prop_conv', 'hoje_fora', 'prop_fora', 'hoje_argus', 'prop_argus'], ['HOJE · abrir', 'PROPOSTA · Conversas', 'HOJE · outra tela', 'PROPOSTA · outra tela', 'HOJE · Sala do Argus', 'PROPOSTA · Sala'], 'esboco_conversas_janela.jpg')
