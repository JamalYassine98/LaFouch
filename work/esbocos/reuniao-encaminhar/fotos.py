# ESBOCO 06/12 19:3x — ITEM 8 · ENCAMINHAR O LUGAR (dono 19:10: "1. Encaminhar o lugar, mais fácil").
# Base: o LaFouch Teste v655 como está no ramo da APP (origin/app/atualiza-ao-vivo). HOJE = o que existe. PROPOSTA = a direção, desenhada
# por cima das telas reais (a linha "em <tela>" na sua fala e a câmera da sessão no mesmo lugar). O montável vem com o ok da direção.
import sys, os, subprocess
L = '/home/claude/lafouch'
sys.path.insert(0, L + '/work/stella/robos/argus/motor'); sys.path.insert(0, L + '/work/kit')
import esboco, loja, aparelhos, sim
from playwright.sync_api import sync_playwright
from PIL import Image, ImageDraw, ImageFont
D = os.path.dirname(os.path.abspath(__file__)); OUT = '/tmp/reu_enc'; os.makedirs(OUT, exist_ok=True); os.makedirs(D + '/img', exist_ok=True)
BASE = subprocess.check_output(['git', '-C', L, 'rev-parse', 'origin/app/atualiza-ao-vivo'], text=True).strip()
H = esboco._monta('/tmp/argus_reu_enc', BASE); esboco.serve(H, 8891)
W, Hh, dpr, toque = aparelhos.FAIXA[aparelhos.DONO]
AGORA = '2026-12-06T22:31:00.000Z'

def abre(pw):
    b = pw.chromium.launch(executable_path=sim.EXE, args=sim.ARGS + ['--host-resolver-rules=MAP lafouch-teste 127.0.0.1'])
    c = sim.contexto(b, W, Hh, toque=toque, dpr=dpr, lingua='pt-BR', escuro=True, sem_trabalhador=True, fuso=aparelhos.FUSO)
    c.route('**/firestore.googleapis.com/**', lambda r: r.fulfill(status=404, body=''))
    c.route('**/reu-cam/*.jpg', lambda r: r.fulfill(path=D + '/img/' + r.request.url.rsplit('/', 1)[1]))
    c.add_init_script("try{sessionStorage.setItem('lf_ni','1')}catch(e){}")
    pg = c.new_page(); base = 'http://lafouch-teste:8891/'
    d = loja.cenario('normal'); pg.goto(base + 'version.json'); pg.evaluate(loja.POE, [loja.CHAVE, d['ls'], d['big']])
    pg.evaluate("u=>location.replace(u)", base + 'index.html#test'); pg.wait_for_function('window.__LF', timeout=20000); pg.wait_for_timeout(1500)
    return b, pg

def mesa(pg, quem):
    pg.evaluate("q=>{window.__reuEsboco({ate:'20:08',quem:q}); window.__tvEsboco({estado:'testando',codigo:'909128',vence:Date.now()+3e6})}", quem)

ONDE = 'em Peças · Inventário'
CSS_ONDE = ".cvOnde{display:block;margin-top:4px;font-size:12px;line-height:16px;opacity:.72;letter-spacing:.01em}"

# 1) a foto que a câmera da ESBOCO mostra: o aparelho DELA aberto no mesmo lugar que o dono (Peças)
with sync_playwright() as pw:
    b, pg = abre(pw); pg.evaluate("t=>window.__LF.setView(t)", 'estoque'); pg.wait_for_timeout(1500)
    pg.screenshot(path=OUT + '/c.png'); Image.open(OUT + '/c.png').convert('RGB').resize((W, Hh)).save(D + '/img/esboco.jpg', quality=80)
    pg.evaluate("t=>window.__LF.setView(t)", 'inicio'); pg.wait_for_timeout(1200)
    pg.screenshot(path=OUT + '/c.png'); Image.open(OUT + '/c.png').convert('RGB').resize((W, Hh)).save(D + '/img/esboco_inicio.jpg', quality=80); b.close()

QUEM_HOJE = {'ARGUS': {'faz': 'na mesa', 'tela': 'Início', 'foto': '', 'ponteiro': {'x': 50, 'y': 50}},
             'ESBOCO': {'faz': 'na mesa', 'tela': 'Início', 'foto': 'reu-cam/esboco_inicio.jpg', 'ponteiro': {'x': 50, 'y': 50}, 'aqui': True}}
QUEM_PROP = {'ARGUS': QUEM_HOJE['ARGUS'],
             'ESBOCO': {'faz': 'olhando o que você encaminhou', 'tela': 'Peças', 'foto': 'reu-cam/esboco.jpg', 'ponteiro': {'x': 82, 'y': 31}, 'aqui': True}}
FALA_DONO = 'ESBOCO, olha esse filtro, está errado'
CEN = [
    ('hoje', 'HOJE · Peças: você aponta', QUEM_HOJE, 'estoque', [
        {'de': 'dono', 'texto': FALA_DONO, 'em': AGORA},
        {'de': 'claude', 'sessao': 'ESBOCO', 'texto': 'Não sei em que tela você está. Pode me mandar um print?', 'em': AGORA}], False),
    ('hoje_cam', 'HOJE · a câmera da ESBOCO', QUEM_HOJE, 'reuniao', None, False),
    ('prop', 'PROPOSTA · a sua fala leva o lugar', QUEM_PROP, 'estoque', [
        {'de': 'dono', 'texto': FALA_DONO, 'em': AGORA},
        {'de': 'claude', 'sessao': 'ESBOCO', 'texto': 'Abri Peças · Inventário no meu aparelho: vejo o filtro.', 'em': AGORA}], True),
    ('prop_cam', 'PROPOSTA · a câmera dela no mesmo lugar', QUEM_PROP, 'reuniao', None, True),
]
fotos = []
with sync_playwright() as pw:
    for nome, tit, quem, tela, msgs, prop in CEN:
        b, pg = abre(pw); E = []; pg.on('pageerror', lambda e: E.append(str(e)))
        pg.evaluate("t=>window.__LF.setView(t)", tela); mesa(pg, quem); pg.wait_for_timeout(1500)
        if msgs:
            for m in msgs: pg.evaluate("m=>window.__tvMsg(m)", m)
            pg.evaluate("()=>window.__tvAbre(true)"); pg.wait_for_timeout(1200)
            if prop:
                pg.add_style_tag(content=CSS_ONDE)
                pg.evaluate("t=>{const b=[...document.querySelectorAll('#tvConversa .tvB.eu')].pop(); if(b) b.insertAdjacentHTML('beforeend','<small class=\"cvOnde\">'+t+'</small>')}", ONDE)
                pg.wait_for_timeout(300)
        pg.screenshot(path=OUT + '/%s.png' % nome); fotos.append((tit, OUT + '/%s.png' % nome))
        if E: print(nome, 'ERROS:', E[:3])
        b.close()

# lado a lado, com o título de cada quadro
ims = [Image.open(p).convert('RGB') for _, p in fotos]; w, h = ims[0].size; topo = 64; gap = 24
folha = Image.new('RGB', (len(ims) * w + (len(ims) - 1) * gap, h + topo), (14, 14, 18)); dr = ImageDraw.Draw(folha)
try: f = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 30)
except Exception: f = ImageFont.load_default()
for i, ((tit, _), im) in enumerate(zip(fotos, ims)):
    x = i * (w + gap); folha.paste(im, (x, topo)); dr.text((x + 8, 16), tit, fill=(235, 235, 240) if i < 2 else (120, 220, 160), font=f)
folha.save(D + '/esboco.jpg', quality=85); print('ok', D + '/esboco.jpg', folha.size)
