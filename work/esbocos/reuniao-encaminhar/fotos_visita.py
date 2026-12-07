# ESBOCO 06/12 19:3x — A CÂMERA ABERTA VIRA UMA "VISITA" (dono 19:33: "ocupando a tela inteira como se eu te desse uma visita").
# Base: LaFouch Teste v655 do ramo da APP. HOJE = a câmera aberta (quadro pequeno). PROPOSTA = a tela da sessão na tela inteira, desenhada
# por cima da tela real (o montável vem com o ok, como no item 8).
import sys, os, subprocess
L = '/home/claude/lafouch'
sys.path.insert(0, L + '/work/stella/robos/argus/motor'); sys.path.insert(0, L + '/work/kit')
import esboco, loja, aparelhos, sim
from playwright.sync_api import sync_playwright
from PIL import Image, ImageDraw, ImageFont
D = os.path.dirname(os.path.abspath(__file__)); OUT = '/tmp/reu_vis'; os.makedirs(OUT, exist_ok=True); os.makedirs(D + '/img', exist_ok=True)
BASE = subprocess.check_output(['git', '-C', L, 'rev-parse', 'origin/app/atualiza-ao-vivo'], text=True).strip()
WWW = '/tmp/argus_reu_enc/www'
if not os.path.exists(WWW + '/index.html'): WWW = esboco._monta('/tmp/argus_reu_enc', BASE)
esboco.serve(WWW, 8892)
W, Hh, dpr, toque = aparelhos.FAIXA[aparelhos.DONO]
AGORA = '2026-12-06T22:09:00.000Z'

def abre(pw):
    b = pw.chromium.launch(executable_path=sim.EXE, args=sim.ARGS + ['--host-resolver-rules=MAP lafouch-teste 127.0.0.1'])
    c = sim.contexto(b, W, Hh, toque=toque, dpr=dpr, lingua='pt-BR', escuro=True, sem_trabalhador=True, fuso=aparelhos.FUSO)
    c.route('**/firestore.googleapis.com/**', lambda r: r.fulfill(status=404, body=''))
    c.route('**/reu-cam/*.jpg', lambda r: r.fulfill(path=D + '/img/' + r.request.url.rsplit('/', 1)[1]))
    c.add_init_script("try{sessionStorage.setItem('lf_ni','1')}catch(e){}")
    pg = c.new_page(); base = 'http://lafouch-teste:8892/'
    d = loja.cenario('normal'); pg.goto(base + 'version.json'); pg.evaluate(loja.POE, [loja.CHAVE, d['ls'], d['big']])
    pg.evaluate("u=>location.replace(u)", base + 'index.html#test'); pg.wait_for_function('window.__LF', timeout=20000); pg.wait_for_timeout(1500)
    return b, pg

# a foto do aparelho do Argus: o app de teste dele, em Ajustes, com a faixa "ARGUS NA MESA" (como chega pela câmera)
with sync_playwright() as pw:
    b, pg = abre(pw); pg.evaluate("()=>window.__tvEsboco({estado:'sessao',quem:'ARGUS'})"); pg.evaluate("t=>window.__LF.setView(t)", 'ajustes'); pg.wait_for_timeout(1500)
    pg.screenshot(path=OUT + '/c.png'); Image.open(OUT + '/c.png').convert('RGB').resize((W, Hh)).save(D + '/img/argus_ajustes.jpg', quality=82); b.close()

QUEM = {'ARGUS': {'faz': 'na mesa', 'tela': 'Ajustes', 'foto': 'reu-cam/argus_ajustes.jpg', 'ponteiro': {'x': 86, 'y': 93}, 'aqui': True}}
FALA = [{'de': 'dono', 'texto': 'Argus, abre Ajustes', 'em': AGORA},
        {'de': 'claude', 'sessao': 'ARGUS', 'texto': 'Feito: toquei em "Ajustes": fui de Início para Ajustes.', 'em': AGORA}]
# A VISITA: a tela dele ocupa a tela inteira do seu celular (sem o seu topo, a sua barra e a sua faixa); por cima, só o que é seu:
# uma pílula "‹ Reunião" no alto (sai da visita) e a conversa como o botão redondo de sempre; a resposta dele aparece em balão.
CSS = """
body.reuVisita #canalFaixa, body.reuVisita #mainnav, body.reuVisita .appTop, body.reuVisita header, body.reuVisita #v-reucam .top,
body.reuVisita #v-reucam .saCab, body.reuVisita #tvConversa{display:none!important}
.reuRedondo{position:fixed;right:16px;bottom:96px;z-index:60;width:56px;height:56px;border-radius:50%;border:0;display:grid;place-items:center;
  background:var(--accent);color:#1a1016;box-shadow:0 4px 16px rgba(0,0,0,.4)}.reuRedondo svg{width:24px;height:24px}
body.reuVisita #v-reucam{padding:0!important;margin:0!important}
body.reuVisita #v-reucam .saCam{position:fixed;inset:0;width:100vw!important;height:100vh!important;margin:0!important;border:0;border-radius:0;box-shadow:none;z-index:50}
body.reuVisita #v-reucam .saCam .saTela img{object-fit:cover;object-position:top}
.reuPilula{position:fixed;left:16px;top:48px;z-index:60;display:inline-flex;align-items:center;gap:8px;min-height:44px;padding:0 16px;border-radius:22px;
  background:rgba(13,17,23,.86);border:1px solid var(--accent);color:#fff;font-size:14px;letter-spacing:.02em;backdrop-filter:blur(8px)}
.reuPilula b{font-weight:600}
.reuBalao{position:fixed;left:16px;right:88px;bottom:96px;z-index:60;padding:12px 16px;border-radius:16px;background:rgba(22,27,34,.94);border:1px solid rgba(255,255,255,.14);
  color:#fff;font-size:15px;line-height:20px}.reuBalao small{display:block;opacity:.7;font-size:12px;margin-bottom:4px}
"""
def visita(pg, balao):
    pg.add_style_tag(content=CSS)
    pg.evaluate("""b=>{document.body.classList.add('reuVisita');
      document.body.insertAdjacentHTML('beforeend','<button class="reuPilula">‹ Reunião</button>');
      const ic=document.querySelector('#tvConversa .cvHist svg');
      document.body.insertAdjacentHTML('beforeend','<button class="reuRedondo" aria-label="Conversa">'+(ic?ic.outerHTML:'')+'</button>');
      if(b) document.body.insertAdjacentHTML('beforeend','<p class="reuBalao"><small>Argus · 19:09</small>'+b+'</p>');}""", balao)
CEN = [('hoje', 'HOJE · câmera aberta', False, None),
       ('visita', 'PROPOSTA · a visita (tela inteira)', True, None),
       ('visita_fala', 'PROPOSTA · ele responde em balão', True, 'Feito: toquei em "Ajustes": fui de Início para Ajustes.')]
fotos = []
with sync_playwright() as pw:
    for nome, tit, prop, balao in CEN:
        b, pg = abre(pw); E = []; pg.on('pageerror', lambda e: E.append(str(e)))
        pg.evaluate("q=>{window.__reuEsboco({ate:'20:08',quem:q}); window.__tvEsboco({estado:'testando',codigo:'909128',vence:Date.now()+3e6})}", QUEM)
        pg.evaluate("()=>window.__LF.setView('reuniao')"); pg.wait_for_timeout(800)
        pg.evaluate("()=>{const b=document.querySelector('[data-act=reuCam][data-id=ARGUS]'); b&&b.click()}"); pg.wait_for_timeout(1200)
        if not prop:
            for m in FALA: pg.evaluate("m=>window.__tvMsg(m)", m)
            pg.wait_for_timeout(800)
        else: visita(pg, balao); pg.wait_for_timeout(600)
        pg.screenshot(path=OUT + '/%s.png' % nome); fotos.append((tit, OUT + '/%s.png' % nome))
        if E: print(nome, 'ERROS:', E[:3])
        b.close()
ims = [Image.open(p).convert('RGB') for _, p in fotos]; w, h = ims[0].size; topo = 64; gap = 24
folha = Image.new('RGB', (len(ims) * w + (len(ims) - 1) * gap, h + topo), (14, 14, 18)); dr = ImageDraw.Draw(folha)
f = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 30)
for i, ((tit, _), im) in enumerate(zip(fotos, ims)):
    x = i * (w + gap); folha.paste(im, (x, topo)); dr.text((x + 8, 16), tit, fill=(235, 235, 240) if i == 0 else (120, 220, 160), font=f)
folha.save(D + '/esboco_visita.jpg', quality=85); print('ok', folha.size)
