# ESBOCO 07/12 — ESCRITÓRIO DO ARGUS: um Argus só na tela (dono 04:32 "Sim esboço"). HOJE × PROPOSTA.
import sys, os, json, time
L = '/home/claude/lafouch'
sys.path.insert(0, L + '/work/stella/robos/argus/motor'); sys.path.insert(0, L + '/work/kit')
import esboco, loja, aparelhos, sim
from playwright.sync_api import sync_playwright
from PIL import Image, ImageDraw, ImageFont
D = os.path.dirname(os.path.abspath(__file__)); OUT = '/tmp/escarg'; os.makedirs(OUT, exist_ok=True)
BASE = open(D + '/base.txt').read().strip()
H = esboco._monta('/tmp/argus_escarg_hoje', BASE, None); P = esboco.prepara('escritorio-argus', BASE)
esboco.serve(H, 8885); esboco.serve(P, 8886)
W, Hh, dpr, toque = aparelhos.FAIXA[aparelhos.DONO]
AG = lambda s: time.strftime('%Y-%m-%dT%H:%M:%S.000Z', time.gmtime(time.time() - s))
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
ARGUS = {'ate': '', 'chama': ['ARGUS'], 'quem': {'ARGUS': {'faz': 'na mesa', 'tela': 'Preços', 'foto': 'reu-cam/argus.jpg', 'ponteiro': {'x': 50, 'y': 40}}}}
def cena(pg, mesa, pres):
    pg.route('**/reu-cam/*.jpg', lambda r: r.fulfill(path=L + '/work/esbocos/reuniao/img/' + r.request.url.rsplit('/', 1)[1]))
    if mesa:
        pg.evaluate("o=>window.__reuEsboco(o)", ARGUS)
        pg.evaluate("()=>window.__tvEsboco({estado:'testando',codigo:'123456',vence:Date.now()+3600000})")
    pg.evaluate("p=>{window.__LF.S.stellaPres=p}", pres)
    pg.evaluate("t=>window.__LF.setView(t)", 'argus'); pg.wait_for_timeout(1500)
    pg.evaluate("t=>window.__LF.setView(t)", 'argus'); pg.wait_for_timeout(800)
out = {}
CEN = [('hoje_mesa', 8885, True, {'argus': 'pc'}), ('prop_mesa', 8886, True, {'argus': 'pc'}),
       ('hoje_pc', 8885, False, {'argus': 'pc'}), ('prop_pc', 8886, False, {'argus': 'pc'}),
       ('hoje_fora', 8885, False, {}), ('prop_fora', 8886, False, {})]
with sync_playwright() as pw:
    for nome, porta, mesa, pres in CEN:
        b, pg = abre(pw, porta); E = []; pg.on('pageerror', lambda e: E.append(str(e)))
        cena(pg, mesa, pres)
        out[nome] = {'erros': E, 'est': pg.evaluate("()=>(document.querySelector('.saEst')||{}).textContent")}
        pg.screenshot(path=OUT + '/%s.png' % nome); b.close()
print(json.dumps(out, ensure_ascii=False))
ims = [Image.open(OUT + '/%s.png' % f).convert('RGB') for f, *_ in CEN]
tit = ['HOJE · na Reunião', 'PROPOSTA · na Reunião', 'HOJE · no PC', 'PROPOSTA · no PC', 'HOJE · fora do ar', 'PROPOSTA · fora do ar']
w, h = ims[0].size; g = 40; top = 90
fol = Image.new('RGB', (len(ims) * w + (len(ims) + 1) * g, h + top + g), (28, 28, 32)); dr = ImageDraw.Draw(fol)
fn = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 40)
for i, (im, t) in enumerate(zip(ims, tit)):
    x = g + i * (w + g); fol.paste(im, (x, top)); dr.text((x, 24), t, fill=(240, 240, 240), font=fn)
fol.save(D + '/esboco_escritorio.jpg', quality=85)
