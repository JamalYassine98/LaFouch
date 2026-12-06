# ESBOCO 05/12 21:2x — CHAMAR › (era COPIAR CHAMADO 21:1x) (dono 21:08: o acordar sozinho foi encerrado; quem chama é o dono). Na câmera de quem foi
# marcado e ainda não chegou: "Copiar chamado" → o dono cola na conversa daquela sessão; ela entra com a própria chave.
# HOJE = o patch aprovado (antes desta mudança, /tmp/reu_patch_antes.patch) × PROPOSTA = o mudanca.patch novo.
import sys, os, json
L = '/home/claude/lafouch'
sys.path.insert(0, L + '/work/stella/robos/argus/motor'); sys.path.insert(0, L + '/work/kit')
import esboco, loja, aparelhos, sim
from playwright.sync_api import sync_playwright
from PIL import Image, ImageDraw, ImageFont
D = os.path.dirname(os.path.abspath(__file__)); OUT = '/tmp/reu5'; os.makedirs(OUT, exist_ok=True)
BASE = open(D + '/base.txt').read().strip()
H = esboco._monta('/tmp/argus_reu5_hoje', BASE, sys.argv[1] if len(sys.argv) > 1 else '/tmp/reu_patch_antes.patch'); P = esboco.prepara('reuniao', BASE)
esboco.serve(H, 8891); esboco.serve(P, 8892)
W, Hh, dpr, toque = aparelhos.FAIXA[aparelhos.DONO]
CHEGA = {'ate': '21:40', 'chama': ['ARGUS', 'APP', 'ESBOCO', 'NUVEM', 'PC'], 'quem': {
    'ARGUS': {'faz': 'chegou', 'tela': 'Início', 'foto': 'reu-cam/argus.jpg', 'ponteiro': {'x': 50, 'y': 40}}}}
def abre(pw, porta):
    b = pw.chromium.launch(executable_path=sim.EXE, args=sim.ARGS + ['--host-resolver-rules=MAP lafouch-teste 127.0.0.1'])
    c = sim.contexto(b, W, Hh, toque=toque, dpr=dpr, lingua='pt-BR', escuro=True, sem_trabalhador=True, fuso=aparelhos.FUSO)
    # o endereço de teste não é https: a área de transferência de verdade não existe aqui; uma de mentira guarda o texto (no app é a real)
    c.add_init_script("if(!navigator.clipboard){let T='';Object.defineProperty(navigator,'clipboard',{value:{writeText:t=>{T=t;return Promise.resolve()},readText:()=>Promise.resolve(T)}})}")
    c.route('**/firestore.googleapis.com/**', lambda r: r.fulfill(status=404, body=''))
    c.route('**/esboco.json', lambda r: r.fulfill(status=404, body=''))
    # a lista dos endereços (o status monta das assinaturas): APP e NUVEM conhecidos; ESBOCO de propósito sem (só copia)
    c.route('**/sessoes.json', lambda r: r.fulfill(json={'APP': 'https://claude.ai/code/session_01Vj5GPTfG5eDogMGwkzQs1t', 'NUVEM': 'https://claude.ai/code/session_01NUVEMexemplo', 'PC': 'javascript:alert(1)'}))
    c.add_init_script("window.__abriu=[];window.open=u=>{window.__abriu.push(u);return null}")
    c.add_init_script("try{sessionStorage.setItem('lf_ni','1')}catch(e){}")
    pg = c.new_page(); base = 'http://lafouch-teste:%d/' % porta
    d = loja.cenario('normal'); pg.goto(base + 'version.json'); pg.evaluate(loja.POE, [loja.CHAVE, d['ls'], d['big']])
    pg.evaluate("u=>location.replace(u)", base + 'index.html#test'); pg.wait_for_function('window.__LF', timeout=20000)
    pg.route('**/reu-cam/*.jpg', lambda r: r.fulfill(path=D + '/img/' + r.request.url.rsplit('/', 1)[1]))
    return b, pg
CEN = {'hoje': (8891, False), 'prop': (8892, False), 'copiado': (8892, True)}
out = {}
with sync_playwright() as pw:
    for nome, (porta, copia) in CEN.items():
        b, pg = abre(pw, porta); E = []; pg.on('pageerror', lambda e: E.append(str(e)))
        pg.evaluate("t=>window.__LF.setView(t)", 'reuniao'); pg.wait_for_timeout(1200)
        pg.evaluate("o=>window.__reuEsboco(o)", CHEGA); pg.wait_for_timeout(900)
        r = {'botoes': pg.evaluate("()=>[...document.querySelectorAll('.reuChama')].map(b=>{const q=b.getBoundingClientRect();return [b.dataset.id,b.textContent,Math.round(q.width),Math.round(q.height),getComputedStyle(b).opacity]})")}
        if copia:
            pg.click('.reuChama[data-id=ESBOCO]'); pg.wait_for_timeout(300); r['sem_endereco'] = pg.evaluate("()=>window.__abriu.slice()")
            pg.click('.reuChama[data-id=APP]'); pg.wait_for_timeout(700)
            r['copiado'] = pg.evaluate("()=>navigator.clipboard.readText()")
            r['abriu'] = pg.evaluate("()=>window.__abriu")
            r['aviso'] = pg.evaluate("()=>{const t=document.getElementById('lfToast');return t?t.textContent:''}")
        r['erros'] = E; out[nome] = r
        pg.screenshot(path=OUT + '/%s.png' % nome); b.close()
print(json.dumps(out, ensure_ascii=False, indent=1))
ims = [Image.open(OUT + '/%s.png' % f).convert('RGB') for f in CEN]
w, h = ims[0].size; g = 40; top = 90
fol = Image.new('RGB', (len(ims) * w + (len(ims) + 1) * g, h + top + g), (28, 28, 32)); dr = ImageDraw.Draw(fol)
fn = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 40)
for i, (im, t) in enumerate(zip(ims, ['HOJE · chamando…', 'PROPOSTA · Chamar ›', 'Tocou no do APP'])):
    x = g + i * (w + g); fol.paste(im, (x, top)); dr.text((x, 24), t, fill=(240, 240, 240), font=fn)
fol.save(D + '/esboco_chamar.jpg', quality=85)
