# ESBOCO 07/12 — A ATA DA REUNIÃO e o lugar do histórico (dono 07/12). HOJE × PROPOSTA.
import sys, os, json, time
L = '/home/claude/lafouch'
sys.path.insert(0, L + '/work/stella/robos/argus/motor'); sys.path.insert(0, L + '/work/kit')
import esboco, loja, aparelhos, sim
from playwright.sync_api import sync_playwright
from PIL import Image, ImageDraw, ImageFont
D = os.path.dirname(os.path.abspath(__file__)); OUT = '/tmp/reuatas'; os.makedirs(OUT, exist_ok=True)
BASE = open(D + '/base.txt').read().strip()
H = esboco._monta('/tmp/argus_reuatas_hoje', BASE, None); P = esboco.prepara('reuniao-atas', BASE)
esboco.serve(H, 8887); esboco.serve(P, 8888)
W, Hh, dpr, toque = aparelhos.FAIXA[aparelhos.DONO]
AG = lambda s: time.strftime('%Y-%m-%dT%H:%M:%S.000Z', time.gmtime(time.time() - s))
AG = lambda s: time.strftime('%Y-%m-%dT%H:%M:%S.000Z', time.gmtime(time.time() - s))
ATAS = [{'cod': '099747', 'em': AG(9 * 3600), 'min': 312, 'titulo': 'Uma Stella só e o projeto voz',
         'decidido': [{'t': 'Conversa de grupo: sem nome segue com quem o senhor chamou; arrastar para responder', 'hora': '04:16'},
                      {'t': 'A Stella mora na nuvem e fica mais forte com o PC', 'hora': '04:48'}],
         'pendente': [{'quem': 'APP', 't': 'implementar o arrastar para responder'}, {'quem': 'NUVEM', 't': 'ligar as chaves ao trabalho da nuvem'},
                      {'quem': 'Senhor', 't': 'ver no celular o esboço do escritório do Argus'}],
         'feito': [{'quem': 'ESBOCO', 't': 'um Argus só: o mesmo atendimento na Reunião e no escritório'}, {'quem': 'NUVEM', 't': 'regras do cérebro da Stella'}],
         'msgs': [{'de': 'dono', 'texto': 'Esboço, tenho uma proposta'}, {'de': 'claude', 'sessao': 'ESBOCO', 'texto': 'Pode dizer, senhor, estou ouvindo.'}]},
        {'cod': '977556', 'em': AG(30 * 3600), 'min': 95, 'titulo': 'Mesa sem prazo e a câmera do Argus',
         'decidido': [{'t': 'A mesa não vence pelo relógio', 'hora': '23:40'}], 'pendente': [], 'feito': [{'quem': 'NUVEM', 't': 'mesa sem prazo publicada no teste'}], 'msgs': []}]
MESA = {'ate': '', 'chama': ['ARGUS', 'ESBOCO'], 'quem': {'ARGUS': {'faz': 'na mesa', 'tela': 'Preços', 'foto': 'reu-cam/argus.jpg', 'ponteiro': {'x': 50, 'y': 40}},
        'ESBOCO': {'faz': 'na mesa', 'tela': 'Reunião', 'foto': 'reu-cam/esboco.jpg', 'ponteiro': {'x': 30, 'y': 60}}}}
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
def cena(pg, porta, tela, ata_aberta=False):
    pg.route('**/reu-cam/*.jpg', lambda r: r.fulfill(path=L + '/work/esbocos/reuniao/img/' + r.request.url.rsplit('/', 1)[1]))
    pg.evaluate("t=>window.__LF.setView(t)", 'reuniao'); pg.wait_for_timeout(800)
    pg.evaluate("o=>window.__reuEsboco(o)", MESA)
    pg.evaluate("()=>window.__tvEsboco({estado:'testando',codigo:'123456',vence:Date.now()+3600000})"); pg.wait_for_timeout(500)
    if porta == 8888: pg.evaluate("a=>window.__reuAtas(a)", ATAS)
    if tela == 'atas':
        pg.evaluate("()=>document.querySelector('[data-id=reuatas]').click()"); pg.wait_for_timeout(900)
        if ata_aberta: pg.evaluate("()=>document.querySelector('.reuAta').open=true"); pg.wait_for_timeout(300)
    if tela == 'hist':
        pg.evaluate("()=>document.querySelector('#tvConversa .cvHist').click()"); pg.wait_for_timeout(900)
    if tela == 'fundo': pg.evaluate("()=>scrollTo(0,document.body.scrollHeight)"); pg.wait_for_timeout(500)
CEN = [('hoje', 8887, 'fundo'), ('hoje_hist', 8887, 'hist'), ('prop', 8888, 'fundo'), ('prop_atas', 8888, 'atas'), ('prop_ata', 8888, 'atas', True)]
out = {}
with sync_playwright() as pw:
    for x in CEN:
        nome, porta, tela = x[:3]
        b, pg = abre(pw, porta); E = []; pg.on('pageerror', lambda e: E.append(str(e)))
        cena(pg, porta, tela, len(x) > 3)
        out[nome] = E; pg.screenshot(path=OUT + '/%s.png' % nome); b.close()
print(json.dumps(out, ensure_ascii=False))
ims = [Image.open(OUT + '/%s.png' % x[0]).convert('RGB') for x in CEN]
tit = ['HOJE · Reunião', 'HOJE · o histórico', 'PROPOSTA · Reunião', 'PROPOSTA · Reuniões', 'PROPOSTA · a ata']
w, h = ims[0].size; g = 40; top = 90
fol = Image.new('RGB', (len(ims) * w + (len(ims) + 1) * g, h + top + g), (28, 28, 32)); dr = ImageDraw.Draw(fol)
fn = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 40)
for i, (im, t) in enumerate(zip(ims, tit)):
    xx = g + i * (w + g); fol.paste(im, (xx, top)); dr.text((xx, 24), t, fill=(240, 240, 240), font=fn)
fol.save(D + '/esboco_atas.jpg', quality=85)
