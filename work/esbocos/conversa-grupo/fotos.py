# ESBOCO 07/12 — CONVERSA DE GRUPO, parte B: arrastar o balão de uma sessão para responder (aprovado 04:16). HOJE × PROPOSTA.
import sys, os, json, time
L = '/home/claude/lafouch'
sys.path.insert(0, L + '/work/stella/robos/argus/motor'); sys.path.insert(0, L + '/work/kit')
import esboco, loja, aparelhos, sim
from playwright.sync_api import sync_playwright
from PIL import Image, ImageDraw, ImageFont
D = os.path.dirname(os.path.abspath(__file__)); OUT = '/tmp/cgrupo'; os.makedirs(OUT, exist_ok=True)
BASE = open(D + '/base.txt').read().strip()
H = esboco._monta('/tmp/argus_cgrupo_hoje', BASE, None); P = esboco.prepara('conversa-grupo', BASE)
esboco.serve(H, 8883); esboco.serve(P, 8884)
W, Hh, dpr, toque = aparelhos.FAIXA[aparelhos.DONO]
AG = lambda s: time.strftime('%Y-%m-%dT%H:%M:%S.000Z', time.gmtime(time.time() - s))
MSGS = [{'de': 'dono', 'texto': 'Esboço, como ficou a Reunião?', 'em': AG(300)},
        {'de': 'claude', 'sessao': 'ESBOCO', 'texto': 'Pronta: câmeras, chat e ponteiros. Falta o senhor ver no celular.', 'em': AG(280)},
        {'de': 'claude', 'sessao': 'APP', 'texto': 'v668 no Teste: o ‹ Início da Reunião volta ao mesmo ponto.', 'em': AG(200)},
        {'de': 'claude', 'sessao': 'PC', 'texto': 'Stella religada às 01:10 com o main.', 'em': AG(120)}]
RESP = {'de': 'dono', 'texto': 'Já está no meu celular?', 'em': AG(30), 'responde': {'sessao': 'APP', 'em': MSGS[2]['em']}}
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
ARRASTA = """([ate, solta])=>{const b=[...document.querySelectorAll('#tvConversa .tvLista .cvL')].find(e=>e.textContent.includes('v668'));
  const r=b.getBoundingClientRect(), y=r.top+r.height/2, x=r.left+40;
  const t=(X)=>new Touch({identifier:1,target:b,clientX:X,clientY:y});
  b.dispatchEvent(new TouchEvent('touchstart',{bubbles:true,touches:[t(x)],changedTouches:[t(x)]}));
  for(let i=1;i<=6;i++) b.dispatchEvent(new TouchEvent('touchmove',{bubbles:true,touches:[t(x+ate*i/6)],changedTouches:[t(x+ate*i/6)]}));
  if(solta) b.dispatchEvent(new TouchEvent('touchend',{bubbles:true,touches:[],changedTouches:[t(x+ate)]}));}"""
out = {}
CEN = [('hoje', 8883, MSGS, None), ('arrasta', 8884, MSGS, 'meio'), ('cita', 8884, MSGS, 'solta'), ('enviada', 8884, MSGS + [RESP], None)]
with sync_playwright() as pw:
    for nome, porta, msgs, gesto in CEN:
        b, pg = abre(pw, porta); E = []; pg.on('pageerror', lambda e: E.append(str(e)))
        mesa(pg, msgs)
        if gesto == 'meio': pg.evaluate(ARRASTA, [64, False]); pg.wait_for_timeout(100)
        if gesto == 'solta': pg.evaluate(ARRASTA, [64, True]); pg.wait_for_timeout(600); pg.evaluate("()=>document.activeElement&&document.activeElement.blur()")
        if gesto == 'solta': pg.fill('#tvConversa input', 'Já está no meu celular?')
        out[nome] = {'erros': E, 'cita': pg.evaluate("()=>{const f=document.querySelector('#tvConversa .cvCitaCx');return f?!f.hidden:null}")}
        pg.screenshot(path=OUT + '/%s.png' % nome); b.close()
print(json.dumps(out, ensure_ascii=False))
ims = [Image.open(OUT + '/%s.png' % f).convert('RGB') for f, *_ in CEN]
tit = ['HOJE · Conversas', 'PROPOSTA · arrastando', 'PROPOSTA · respondendo', 'PROPOSTA · enviada']
w, h = ims[0].size; g = 40; top = 90
fol = Image.new('RGB', (len(ims) * w + (len(ims) + 1) * g, h + top + g), (28, 28, 32)); dr = ImageDraw.Draw(fol)
fn = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 40)
for i, (im, t) in enumerate(zip(ims, tit)):
    x = g + i * (w + g); fol.paste(im, (x, top)); dr.text((x, 24), t, fill=(240, 240, 240), font=fn)
fol.save(D + '/esboco_responder.jpg', quality=85)
