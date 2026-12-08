# ESBOCO 07/12 — PENSAR E CONFERIR (ponto 2 da Stella): a mesma conversa, a resposta de hoje × a da proposta. A tela não muda; muda o que ela diz.
import sys, os, json, time
L = '/home/claude/lafouch'
sys.path.insert(0, L + '/work/stella/robos/argus/motor'); sys.path.insert(0, L + '/work/kit')
import esboco, loja, aparelhos, sim
from playwright.sync_api import sync_playwright
from PIL import Image, ImageDraw, ImageFont
D = os.path.dirname(os.path.abspath(__file__)); OUT = '/tmp/racioc'; os.makedirs(OUT, exist_ok=True)
BASE = open(D + '/../reuniao-atas/base.txt').read().strip()
H = esboco._monta('/tmp/argus_racioc', BASE, None)
esboco.serve(H, 8889)
W, Hh, dpr, toque = aparelhos.FAIXA[aparelhos.DONO]
AG = lambda s: time.strftime('%Y-%m-%dT%H:%M:%S.000Z', time.gmtime(time.time() - s))
AG = lambda s: time.strftime('%Y-%m-%dT%H:%M:%S.000Z', time.gmtime(time.time() - s))
P1 = {'de': 'dono', 'texto': 'Argus, por que o botão Salvar sumiu dos Ajustes?', 'em': AG(120)}
P2 = {'de': 'dono', 'texto': 'Argus, conferi 19 das 27 telas. Quantas faltam?', 'em': AG(60)}
HOJE = [P1, {'de': 'claude', 'sessao': 'ARGUS', 'texto': 'É por causa da atualização 5.2, senhor: ela tirou a permissão do botão.', 'em': AG(110)},
        P2, {'de': 'claude', 'sessao': 'ARGUS', 'texto': 'Faltam 9 telas, senhor.', 'em': AG(50)}]
PROP = [P1, {'de': 'claude', 'sessao': 'ARGUS', 'texto': 'Não sei a causa, senhor. Na tela de Ajustes o botão Salvar não aparece; para saber o porquê, preciso ver o caso dessa tela no gravador.', 'em': AG(110)},
        P2, {'de': 'claude', 'sessao': 'ARGUS', 'texto': 'Faltam 8 telas, senhor (27 − 19).', 'em': AG(50)}]
def abre(pw, porta):
    b = pw.chromium.launch(executable_path=sim.EXE, args=sim.ARGS + ['--host-resolver-rules=MAP lafouch-teste 127.0.0.1'])
    c = sim.contexto(b, W, Hh, toque=toque, dpr=dpr, lingua='pt-BR', escuro=True, sem_trabalhador=True, fuso=aparelhos.FUSO)
    c.route('**/firestore.googleapis.com/**', lambda r: r.fulfill(status=404, body=''))
    c.route('**/esboco.json', lambda r: r.fulfill(status=404, body=''))
    c.add_init_script("try{sessionStorage.setItem('lf_ni','1')}catch(e){}")
    pg = c.new_page(); base = 'http://lafouch-teste:%d/' % porta
    d = loja.cenario('normal'); pg.goto(base + 'version.json'); pg.evaluate(loja.POE, [loja.CHAVE, d['ls'], d['big']])
    pg.evaluate("u=>location.replace(u)", base + 'index.html#test'); pg.wait_for_function('window.__LF', timeout=20000)
    return b, pg
def mesa(pg, msgs):
    pg.evaluate("t=>window.__LF.setView(t)", 'reuniao'); pg.wait_for_timeout(800)
    pg.evaluate("o=>window.__reuEsboco(o)", {'ate': '', 'chama': ['APP', 'ESBOCO', 'PC'], 'quem': {}})
    pg.evaluate("()=>window.__tvEsboco({estado:'testando',codigo:'123456',vence:Date.now()+3600000})"); pg.wait_for_timeout(500)
    for m in msgs: pg.evaluate("m=>window.__tvMsg(m)", m)
    pg.wait_for_timeout(600); pg.evaluate("()=>window.__tvAbre(true)"); pg.wait_for_timeout(900)
def cena(pg, msgs):
    pg.evaluate("t=>window.__LF.setView(t)", 'reuniao'); pg.wait_for_timeout(800)
    pg.evaluate("o=>window.__reuEsboco(o)", {'ate': '', 'chama': ['ARGUS'], 'quem': {}})
    pg.evaluate("()=>window.__tvEsboco({estado:'testando',codigo:'123456',vence:Date.now()+3600000})"); pg.wait_for_timeout(400)
    for m in msgs: pg.evaluate("m=>window.__tvMsg(m)", m)
    pg.wait_for_timeout(500); pg.evaluate("()=>window.__tvAbre(true)"); pg.wait_for_timeout(900)
out = {}
with sync_playwright() as pw:
    for nome, msgs in (('hoje', HOJE), ('prop', PROP)):
        b, pg = abre(pw, 8889); E = []; pg.on('pageerror', lambda e: E.append(str(e)))
        cena(pg, msgs); out[nome] = E; pg.screenshot(path=OUT + '/%s.png' % nome); b.close()
print(json.dumps(out, ensure_ascii=False))
ims = [Image.open(OUT + '/%s.png' % f).convert('RGB') for f in ('hoje', 'prop')]
tit = ['HOJE · a resposta inventa', 'PROPOSTA · pensa e confere']
w, h = ims[0].size; g = 40; top = 90
fol = Image.new('RGB', (len(ims) * w + (len(ims) + 1) * g, h + top + g), (28, 28, 32)); dr = ImageDraw.Draw(fol)
fn = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 40)
for i, (im, t) in enumerate(zip(ims, tit)):
    xx = g + i * (w + g); fol.paste(im, (xx, top)); dr.text((xx, 24), t, fill=(240, 240, 240), font=fn)
fol.save(D + '/esboco_pensar_conferir.jpg', quality=85)
