# ESBOCO 08/12 noite — O CARTÃO QUE SE ADAPTA (escritório do Argus), corrigido depois do "isto está ERRADO" do dono:
# sem linha de aviso (a câmera fica amarela e o aviso entra em Pendências como "novo"), o rosto no MESMO azul da tela, o rosto menor.
# HOJE (o app real, 0047d68df) × PROPOSTA (todos os aprovados — a reunião única — + o cartão B). Simulador = só filtro; a prova é na mesa.
import sys, os, json, time, base64
L = '/home/claude/lafouch'
sys.path.insert(0, L + '/work/stella/robos/argus/motor'); sys.path.insert(0, L + '/work/kit')
import esboco, loja, aparelhos, sim
from playwright.sync_api import sync_playwright
from PIL import Image, ImageDraw, ImageFont
D = os.path.dirname(os.path.abspath(__file__)); OUT = '/tmp/escb'; os.makedirs(OUT, exist_ok=True)
BASE = open(D + '/base.txt').read().strip()
H = esboco._monta('/tmp/argus_escb_hoje', BASE, D + '/gancho_hoje.patch'); P = esboco.prepara('escritorio-b', BASE)
esboco.serve(H, 8885); esboco.serve(P, 8886)
W, Hh, dpr, toque = aparelhos.FAIXA[aparelhos.DONO]
IMG = L + '/work/esbocos/reuniao/img/'
def url(f): return 'data:image/jpeg;base64,' + base64.b64encode(open(IMG + f, 'rb').read()).decode()
FOTOS = {'stellaArgus/app/1-agora.jpg': url('esboco.jpg'), 'stellaArgus/app/2-agora.jpg': url('app.jpg'), 'stellaArgus/app/6-agora.jpg': url('nuvem.jpg'),
         'av/agora.jpg': url('nuvem.jpg'), 'av/aprovado.jpg': url('app.jpg')}
RODA = {'que': 'app', 'rodada': 'r1', 'feitas': 9, 'total': 24, 'toques': 31, 'avisos': 1, 'quando': 1,
        'olhos': [{'n': 1, 'tela': 'Peças', 'estado': 'conf'}, {'n': 2, 'tela': 'Clientes', 'estado': 'conf'}, {'n': 6, 'tela': 'Ajustes', 'estado': 'at'}],
        'aviso': {'olho': 6, 'texto': 'Ajustes: o botão Salvar não está na tela', 'zona': {'t': 40, 'h': 8, 'l': 6, 'r': 6}, 'fotos': {'agora': 'av/agora.jpg', 'aprovado': 'av/aprovado.jpg'}}}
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
def cena(pg, roda, pend, toca):
    pg.evaluate("t=>window.__LF.setView(t)", 'argus'); pg.wait_for_timeout(1200)
    if roda: pg.evaluate("a=>window.__saEsboco(a[0],a[1])", [RODA, FOTOS])
    pg.wait_for_timeout(1500)
    if pend:   # o dedo do dono em Pendências (a abertura de verdade)
        el = pg.query_selector('#v-argus [data-act=saPend]'); el.tap() if toque else el.click(); pg.wait_for_timeout(900)
    if toca:   # o dedo do dono na câmera amarela (o olho 6, Plantas)
        el = pg.query_selector('#v-argus [data-act=saOlho][data-id="6"]')
        if el: el.scroll_into_view_if_needed(); el.tap() if toque else el.click()
        else: pg.evaluate("()=>{window.__LF.S.saVez=6;window.__LF.setView('argcam')}")   # hoje a câmera 6 não está à vista: o mesmo lugar
        pg.wait_for_timeout(1500)
CEN = [('parado', False, False, False), ('trabalhando', True, False, False), ('pendencias', True, True, False), ('camera', True, False, True)]
TIT = {'parado': 'parado', 'trabalhando': 'trabalhando', 'pendencias': 'Pendências aberta', 'camera': 'tocar na câmera amarela'}
out = {}
with sync_playwright() as pw:
    for lado, porta in (('hoje', 8885), ('prop', 8886)):
        for nome, roda, pend, toca in CEN:
            b, pg = abre(pw, porta); E = []; pg.on('pageerror', lambda e: E.append(str(e)))
            cena(pg, roda, pend, toca)
            out[lado + '_' + nome] = {'erros': E, 'view': pg.evaluate("()=>window.__LF.S.view")}
            pg.screenshot(path=OUT + '/%s_%s.png' % (lado, nome)); b.close()
print(json.dumps(out, ensure_ascii=False))
fn = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 40)
for nome, *_ in CEN:   # um arquivo por tela: celular Hoje × Proposta lado a lado (regra 11)
    ims = [Image.open(OUT + '/%s_%s.png' % (l, nome)).convert('RGB') for l in ('hoje', 'prop')]
    w, h = ims[0].size; g = 40; top = 90
    fol = Image.new('RGB', (2 * w + 3 * g, h + top + g), (28, 28, 32)); dr = ImageDraw.Draw(fol)
    for i, (im, t) in enumerate(zip(ims, ('HOJE · ', 'PROPOSTA · '))):
        x = g + i * (w + g); fol.paste(im, (x, top)); dr.text((x, 24), t + TIT[nome], fill=(240, 240, 240), font=fn)
    fol.save(D + '/esboco_%s.jpg' % nome, quality=85)

# A ABERTURA DE PENDÊNCIAS em quadros (regra 11: sem GIF) — 0 · 80 · 160 · 260 · 420 ms depois do toque, e o fechar
with sync_playwright() as pw:
    b, pg = abre(pw, 8886); cena(pg, True, False, False); Q = []
    el = pg.query_selector('#v-argus [data-act=saPend]'); el.tap() if toque else el.click()
    t0 = time.time()
    for ms in (0, 80, 160, 260, 420):
        pg.wait_for_timeout(max(0, ms - int((time.time() - t0) * 1000))); f = OUT + '/abre_%d.png' % ms; pg.screenshot(path=f, clip={'x': 0, 'y': 0, 'width': W, 'height': 620}); Q.append((f, '%d ms' % ms))
    pg.wait_for_timeout(400); el = pg.query_selector('#v-argus [data-act=saPend]'); el.tap() if toque else el.click(); pg.wait_for_timeout(200)
    f = OUT + '/fecha_200.png'; pg.screenshot(path=f, clip={'x': 0, 'y': 0, 'width': W, 'height': 620}); Q.append((f, 'fechando'))
    pg.wait_for_timeout(500); f = OUT + '/fechado.png'; pg.screenshot(path=f, clip={'x': 0, 'y': 0, 'width': W, 'height': 620}); Q.append((f, 'fechado')); b.close()
ims = [Image.open(f).convert('RGB') for f, _ in Q]; w, h = ims[0].size; g = 30; top = 90
fol = Image.new('RGB', (len(ims) * w + (len(ims) + 1) * g, h + top + g), (28, 28, 32)); dr = ImageDraw.Draw(fol)
for i, (im, (_, t)) in enumerate(zip(ims, Q)):
    x = g + i * (w + g); fol.paste(im, (x, top)); dr.text((x, 24), 'PROPOSTA · ' + t, fill=(240, 240, 240), font=fn)
fol.save(D + '/esboco_pendencias_abrindo.jpg', quality=85)
