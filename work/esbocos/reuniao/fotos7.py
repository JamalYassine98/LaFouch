# ESBOCO 05/12 22:5x — CONVERSAS · PARTE 2: A MESA DA STELLA (aprovada 03/12 08:40–09:09: a caixa única + as falas em balão no lugar
# de cada robô, quem fala cresce, o balão nunca cobre outro retrato) com a caixa padrão da parte 1 (aprovada 22:38).
import sys, os, json, time
L = '/home/claude/lafouch'
sys.path.insert(0, L + '/work/stella/robos/argus/motor'); sys.path.insert(0, L + '/work/kit')
import esboco, loja, aparelhos, sim
from playwright.sync_api import sync_playwright
from PIL import Image, ImageDraw, ImageFont
D = os.path.dirname(os.path.abspath(__file__)); OUT = '/tmp/reu7'; os.makedirs(OUT, exist_ok=True)
BASE = open(D + '/base.txt').read().strip()
H = esboco._monta('/tmp/argus_reu7_hoje', BASE, '/tmp/reu_patch_parte1_antes.patch'); P = esboco.prepara('reuniao', BASE)
esboco.serve(H, 8883); esboco.serve(P, 8884)
W, Hh, dpr, toque = aparelhos.FAIXA[aparelhos.DONO]
AG = lambda s: time.strftime('%Y-%m-%dT%H:%M:%S.000Z', time.gmtime(time.time() - s))
CONVS = {
  'vazia': [],
  'eu': [{'de': 'dono', 'texto': 'Argus, conferiu a versão nova?', 'em': AG(5)}],
  'argus': [{'de': 'dono', 'texto': 'Argus, conferiu a versão nova?', 'em': AG(60)}, {'de': 'argus', 'texto': 'Conferi a v655: selo dado, nenhuma tela diferente do esboço.', 'em': AG(5)}],
  'titan': [{'de': 'dono', 'texto': 'Titan, o que tem para hoje?', 'em': AG(60)}, {'de': 'titan', 'texto': 'Hoje: 11 preços para corrigir e o câmbio subiu 2,1%.', 'em': AG(5)}],
}
def abre(pw, porta, conv):
    b = pw.chromium.launch(executable_path=sim.EXE, args=sim.ARGS + ['--host-resolver-rules=MAP lafouch-teste 127.0.0.1'])
    c = sim.contexto(b, W, Hh, toque=toque, dpr=dpr, lingua='pt-BR', escuro=True, sem_trabalhador=True, fuso=aparelhos.FUSO)
    c.route('**/firestore.googleapis.com/**', lambda r: r.fulfill(status=404, body=''))
    c.add_init_script("try{sessionStorage.setItem('lf_ni','1')}catch(e){}")
    pg = c.new_page(); base = 'http://lafouch-teste:%d/' % porta
    d = loja.cenario('normal'); pg.goto(base + 'version.json'); pg.evaluate(loja.POE, [loja.CHAVE, d['ls'], d['big']])
    pg.evaluate("u=>location.replace(u)", base + 'index.html#test'); pg.wait_for_function('window.__LF', timeout=20000)
    pg.evaluate("c=>{__LF.S.msConv=c}", conv)
    pg.evaluate("t=>window.__LF.setView(t)", 'mesa'); pg.wait_for_timeout(4000)
    return b, pg
CEN = {'hoje': (8883, 'titan'), 'vazia': (8884, 'vazia'), 'eu': (8884, 'eu'), 'argus': (8884, 'argus'), 'titan': (8884, 'titan'), 'conversas': (8884, 'titan')}
out = {}
with sync_playwright() as pw:
    for nome, (porta, conv) in CEN.items():
        b, pg = abre(pw, porta, CONVS[conv]); E = []; pg.on('pageerror', lambda e: E.append(str(e)))
        if nome == 'conversas': pg.evaluate("()=>document.querySelector('#msConversa .cvHist').click()"); pg.wait_for_timeout(900)
        out[nome] = {'erros': E, 'balao': pg.evaluate("()=>{const b=document.getElementById('msBalao');return b?[b.textContent,b.style.left,b.style.top]:null}")}
        pg.screenshot(path=OUT + '/%s.png' % nome); b.close()
print(json.dumps(out, ensure_ascii=False))
ims = [Image.open(OUT + '/%s.png' % f).convert('RGB') for f in CEN]
w, h = ims[0].size; g = 40; top = 90
fol = Image.new('RGB', (len(ims) * w + (len(ims) + 1) * g, h + top + g), (28, 28, 32)); dr = ImageDraw.Draw(fol)
fn = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 40)
for i, (im, t) in enumerate(zip(ims, ['HOJE · Mesa', 'PROPOSTA · caixa', 'Você falou', 'O Argus responde', 'O Titan (com a IA)', 'Conversas'])):
    x = g + i * (w + g); fol.paste(im, (x, top)); dr.text((x, 24), t, fill=(240, 240, 240), font=fn)
fol.save(D + '/esboco_conversas_stella.jpg', quality=85)
