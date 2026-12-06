# ESBOCO 05/12 23:0x — CONVERSAS · PARTE 3: O MODO CONVERSA (dono 22:19–22:31: falar sem segurar o microfone; o globo pulsa com a voz,
# prévia aprovada "gostei"). HOJE = as partes 1 e 2 aprovadas × PROPOSTA = o mudanca.patch novo. A voz aqui é simulada (o simulador
# não tem microfone): o desenho é o de api.ouvindo(ligado, nível, texto), o mesmo que a voz de verdade chama.
import sys, os, json, time
L = '/home/claude/lafouch'
sys.path.insert(0, L + '/work/stella/robos/argus/motor'); sys.path.insert(0, L + '/work/kit')
import esboco, loja, aparelhos, sim
from playwright.sync_api import sync_playwright
from PIL import Image, ImageDraw, ImageFont
D = os.path.dirname(os.path.abspath(__file__)); OUT = '/tmp/reu8'; os.makedirs(OUT, exist_ok=True)
BASE = open(D + '/base.txt').read().strip()
H = esboco._monta('/tmp/argus_reu8_hoje', BASE, '/tmp/reu_patch_parte2.patch'); P = esboco.prepara('reuniao', BASE)
esboco.serve(H, 8886); esboco.serve(P, 8887)
W, Hh, dpr, toque = aparelhos.FAIXA[aparelhos.DONO]
def abre(pw, porta):
    b = pw.chromium.launch(executable_path=sim.EXE, args=sim.ARGS + ['--host-resolver-rules=MAP lafouch-teste 127.0.0.1'])
    c = sim.contexto(b, W, Hh, toque=toque, dpr=dpr, lingua='pt-BR', escuro=True, sem_trabalhador=True, fuso=aparelhos.FUSO)
    c.route('**/firestore.googleapis.com/**', lambda r: r.fulfill(status=404, body=''))
    # o simulador não tem voz: um reconhecimento de mentira só para o microfone APARECER (o desenho do modo vem por api.ouvindo)
    c.add_init_script("try{sessionStorage.setItem('lf_ni','1')}catch(e){};window.webkitSpeechRecognition=window.webkitSpeechRecognition||function(){this.start=function(){};this.abort=function(){}}")
    pg = c.new_page(); base = 'http://lafouch-teste:%d/' % porta
    d = loja.cenario('normal'); pg.goto(base + 'version.json'); pg.evaluate(loja.POE, [loja.CHAVE, d['ls'], d['big']])
    pg.evaluate("u=>location.replace(u)", base + 'index.html#test'); pg.wait_for_function('window.__LF', timeout=20000)
    return b, pg
CEN = {'hoje': (8886, 'mesa', None), 'desligado': (8887, 'mesa', None), 'ouvindo': (8887, 'mesa', (0.85, 'Titan, o que tem para')),
       'baixo': (8887, 'mesa', (0.15, 'Titan, o que tem para hoje?')), 'argus': (8887, 'argus', (0.6, 'Argus, conferiu a versão'))}
out = {}
with sync_playwright() as pw:
    for nome, (porta, tela, ouve) in CEN.items():
        b, pg = abre(pw, porta); E = []; pg.on('pageerror', lambda e: E.append(str(e)))
        pg.evaluate("t=>window.__LF.setView(t)", tela); pg.wait_for_timeout(3500)
        cv = '#msConversa' if tela == 'mesa' else '#saConversa'
        if ouve: pg.evaluate("([s,n,t])=>document.querySelector(s)._cv.ouvindo(true,n,t)", [cv, ouve[0], ouve[1]]); pg.wait_for_timeout(700)
        r = {'erros': E}
        if nome == 'ouvindo':   # só o que começa com um nome vira mensagem (a loja falando em volta é ignorada)
            r['chamado'] = pg.evaluate("s=>{const a=document.querySelector(s)._cv;return ['Titan, o que tem para hoje?','titan o que tem','O cliente quer a armação','Titanic é um filme','  Argus, confere','Stella, bom dia','Elía, oi'].map(x=>[x,a.chamado(x)])}", cv)
            r['mic'] = pg.evaluate("s=>{const m=document.querySelector(s+' .cvMic');return [m.hidden,m.getAttribute('aria-label'),m.getAttribute('aria-pressed')]}", cv)
        out[nome] = r; pg.screenshot(path=OUT + '/%s.png' % nome); b.close()
print(json.dumps(out, ensure_ascii=False, indent=1))
ims = [Image.open(OUT + '/%s.png' % f).convert('RGB') for f in CEN]
w, h = ims[0].size; g = 40; top = 90
fol = Image.new('RGB', (len(ims) * w + (len(ims) + 1) * g, h + top + g), (28, 28, 32)); dr = ImageDraw.Draw(fol)
fn = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 40)
for i, (im, t) in enumerate(zip(ims, ['HOJE · Mesa', 'PROPOSTA · desligado', 'Ouvindo · voz alta', 'Ouvindo · voz baixa', 'Sala do Argus'])):
    x = g + i * (w + g); fol.paste(im, (x, top)); dr.text((x, 24), t, fill=(240, 240, 240), font=fn)
fol.save(D + '/esboco_modo_conversa.jpg', quality=85)
