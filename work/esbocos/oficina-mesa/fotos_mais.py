# ESBOCO 06/12 22:1x — o "+" para chamar mais com a mesa aberta (dono 21:53). HOJE = o ramo da APP + o vídeo V1 × PROPOSTA = + mais-sessoes.patch
import sys, os, subprocess
L = '/home/claude/lafouch'
sys.path.insert(0, L + '/work/stella/robos/argus/motor'); sys.path.insert(0, L + '/work/kit')
import esboco, loja, aparelhos, sim
from playwright.sync_api import sync_playwright
from PIL import Image, ImageDraw, ImageFont
D = os.path.dirname(os.path.abspath(__file__)); OUT = '/tmp/mais'; os.makedirs(OUT, exist_ok=True)
BASE = subprocess.check_output(['git', '-C', L, 'rev-parse', 'origin/app/atualiza-ao-vivo'], text=True).strip()
H = esboco._monta('/tmp/argus_mais_hoje', BASE, L + '/work/esbocos/mesa-video/video-app.patch'); P = esboco._monta('/tmp/argus_mais_prop', BASE, '/tmp/prop_mais.patch')
esboco.serve(H, 8898); esboco.serve(P, 8899)
W, Hh, dpr, toque = aparelhos.FAIXA[aparelhos.DONO]
QUEM = {'ARGUS': {'faz': 'na mesa', 'tela': 'Início', 'foto': '', 'ponteiro': {'x': 50, 'y': 50}}, 'APP': {'faz': 'na mesa', 'tela': 'Início', 'foto': '', 'ponteiro': {'x': 50, 'y': 50}}}
def abre(pw, porta):
    b = pw.chromium.launch(executable_path=sim.EXE, args=sim.ARGS + ['--host-resolver-rules=MAP lafouch-teste 127.0.0.1'])
    c = sim.contexto(b, W, Hh, toque=toque, dpr=dpr, lingua='pt-BR', escuro=True, sem_trabalhador=True, fuso=aparelhos.FUSO)
    c.route('**/firestore.googleapis.com/**', lambda r: r.fulfill(status=404, body=''))
    c.add_init_script("try{sessionStorage.setItem('lf_ni','1')}catch(e){}")
    pg = c.new_page(); base = 'http://lafouch-teste:%d/' % porta
    d = loja.cenario('normal'); pg.goto(base + 'version.json'); pg.evaluate(loja.POE, [loja.CHAVE, d['ls'], d['big']])
    pg.evaluate("u=>location.replace(u)", base + 'index.html#test'); pg.wait_for_function('window.__LF', timeout=20000); pg.wait_for_timeout(1200)
    pg.evaluate("q=>{window.__LF.S.reuChama=['ARGUS','APP','ESBOCO']; window.__reuEsboco({ate:'22:54',quem:q,chama:['ARGUS','APP','ESBOCO']}); window.__tvEsboco({estado:'testando',codigo:'027371',vence:Date.now()+3e6})}", QUEM)
    pg.evaluate("()=>window.__LF.setView('reuniao')"); pg.wait_for_timeout(900)
    return b, pg
fotos = []
with sync_playwright() as pw:
    for nome, tit, porta, toca in [('hoje', 'HOJE · mesa aberta', 8898, False), ('prop', 'PROPOSTA · o "+" ao lado do título', 8899, False), ('janela', 'PROPOSTA · Chamar mais', 8899, True)]:
        b, pg = abre(pw, porta)
        if toca: pg.click('[data-act=reuMais]'); pg.wait_for_timeout(900)
        pg.screenshot(path=OUT + '/%s.png' % nome); fotos.append((tit, OUT + '/%s.png' % nome)); b.close()
ims = [Image.open(p).convert('RGB') for _, p in fotos]; w, h = ims[0].size; topo = 64; gap = 24
folha = Image.new('RGB', (len(ims) * w + (len(ims) - 1) * gap, h + topo), (14, 14, 18)); dr = ImageDraw.Draw(folha)
f = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 30)
for i, ((tit, _), im) in enumerate(zip(fotos, ims)):
    x = i * (w + gap); folha.paste(im, (x, topo)); dr.text((x + 8, 16), tit, fill=(235, 235, 240) if i == 0 else (120, 220, 160), font=f)
folha.save(D + '/esboco_mais.jpg', quality=85); print('ok')
