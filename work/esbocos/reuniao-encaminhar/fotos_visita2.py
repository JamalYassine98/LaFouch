# ESBOCO 06/12 20:0x — A VISITA, MONTÁVEL (visita.patch sobre o ramo da APP, origin/app/atualiza-ao-vivo). Aprovada 19:41 ("Excelente"
# + "o mesmo princípio para o Argus no escritório dele"). HOJE = o app sem a mudança × PROPOSTA = o app COM o visita.patch (o código real).
# No escritório do Argus a foto do olho vem da nuvem (stellaArgus): aqui ela é posta no lugar dela, só para a foto.
import sys, os, subprocess
L = '/home/claude/lafouch'
sys.path.insert(0, L + '/work/stella/robos/argus/motor'); sys.path.insert(0, L + '/work/kit')
import esboco, loja, aparelhos, sim
from playwright.sync_api import sync_playwright
from PIL import Image, ImageDraw, ImageFont
D = os.path.dirname(os.path.abspath(__file__)); OUT = '/tmp/reu_vis2'; os.makedirs(OUT, exist_ok=True)
BASE = subprocess.check_output(['git', '-C', L, 'rev-parse', 'origin/app/atualiza-ao-vivo'], text=True).strip()
H = esboco._monta('/tmp/argus_vis_hoje', BASE); P = esboco._monta('/tmp/argus_vis_prop', BASE, D + '/visita.patch')
esboco.serve(H, 8893); esboco.serve(P, 8894)
W, Hh, dpr, toque = aparelhos.FAIXA[aparelhos.DONO]
AGORA = '2026-12-06T22:09:00.000Z'

def abre(pw, porta):
    b = pw.chromium.launch(executable_path=sim.EXE, args=sim.ARGS + ['--host-resolver-rules=MAP lafouch-teste 127.0.0.1'])
    c = sim.contexto(b, W, Hh, toque=toque, dpr=dpr, lingua='pt-BR', escuro=True, sem_trabalhador=True, fuso=aparelhos.FUSO)
    c.route('**/firestore.googleapis.com/**', lambda r: r.fulfill(status=404, body=''))
    c.route('**/reu-cam/*.jpg', lambda r: r.fulfill(path=D + '/img/' + r.request.url.rsplit('/', 1)[1]))
    c.add_init_script("try{sessionStorage.setItem('lf_ni','1')}catch(e){}")
    pg = c.new_page(); base = 'http://lafouch-teste:%d/' % porta
    d = loja.cenario('normal'); pg.goto(base + 'version.json'); pg.evaluate(loja.POE, [loja.CHAVE, d['ls'], d['big']])
    pg.evaluate("u=>location.replace(u)", base + 'index.html#test'); pg.wait_for_function('window.__LF', timeout=20000); pg.wait_for_timeout(1500)
    return b, pg

QUEM = {'ARGUS': {'faz': 'na mesa', 'tela': 'Ajustes', 'foto': 'reu-cam/argus_ajustes.jpg', 'ponteiro': {'x': 86, 'y': 93}, 'aqui': True}}
FALA = [{'de': 'dono', 'texto': 'Argus, abre Ajustes', 'em': AGORA},
        {'de': 'claude', 'sessao': 'ARGUS', 'texto': 'Feito: toquei em "Ajustes": fui de Início para Ajustes.', 'em': AGORA}]
RODADA = {'que': 'app', 'feitas': 3, 'total': 9, 'olhos': [{'n': 1, 'tela': 'Peças', 'estado': 'at', 'feitos': [{'tela': 'Início', 'res': 'ok'}], 'fila': ['Vender']}],
          'aviso': {'olho': 1, 'texto': 'Em Peças o filtro "Todos" saiu da linha: 4 px abaixo do aprovado.', 'fotos': {}, 'zona': {'t': 30, 'h': 6, 'l': 4, 'r': 4}}}

def reu(pg):
    pg.evaluate("q=>{window.__reuEsboco({ate:'20:08',quem:q}); window.__tvEsboco({estado:'testando',codigo:'909128',vence:Date.now()+3e6})}", QUEM)
    pg.evaluate("()=>window.__LF.setView('reuniao')"); pg.wait_for_timeout(800)
    pg.evaluate("()=>{const b=document.querySelector('[data-act=reuCam][data-id=ARGUS]'); b&&b.click()}"); pg.wait_for_timeout(1000)
    for m in FALA: pg.evaluate("m=>window.__tvMsg(m)", m)
    pg.wait_for_timeout(1200)
def esc(pg):
    pg.evaluate("r=>{window.__LF.S.argusRodada=r; window.__LF.setView('argus')}", RODADA); pg.wait_for_timeout(600)
    pg.evaluate("()=>{const b=document.querySelector('[data-act=saOlho]'); b&&b.click()}"); pg.wait_for_timeout(1000)
    if pg.evaluate("()=>window.__LF.S.view") != 'argcam': pg.evaluate("()=>window.__LF.setView('argcam')"); pg.wait_for_timeout(800)
    # a foto do olho (na vida real vem do Storage do teste): a tela de Peças, no lugar dela
    pg.evaluate("u=>{const t=document.querySelector('#v-argcam .saTela'); if(t){t.innerHTML='<img alt=\"\" src=\"'+u+'\">'+(t.querySelector('.saZona')?t.querySelector('.saZona').outerHTML:'')}}", 'reu-cam/esboco.jpg')
    pg.wait_for_timeout(800)
CEN = [('reu_hoje', 'REUNIÃO · HOJE', 8893, reu), ('reu_prop', 'REUNIÃO · VISITA', 8894, reu),
       ('esc_hoje', 'ESCRITÓRIO DO ARGUS · HOJE', 8893, esc), ('esc_prop', 'ESCRITÓRIO · VISITA', 8894, esc)]
fotos = []
with sync_playwright() as pw:
    for nome, tit, porta, faz in CEN:
        b, pg = abre(pw, porta); E = []; pg.on('pageerror', lambda e: E.append(str(e)))
        faz(pg); pg.screenshot(path=OUT + '/%s.png' % nome); fotos.append((tit, OUT + '/%s.png' % nome))
        if E: print(nome, 'ERROS:', E[:3])
        print(nome, pg.evaluate("()=>[__LF.S.view, document.documentElement.className]"))
        b.close()
ims = [Image.open(p).convert('RGB') for _, p in fotos]; w, h = ims[0].size; topo = 64; gap = 24
folha = Image.new('RGB', (len(ims) * w + (len(ims) - 1) * gap, h + topo), (14, 14, 18)); dr = ImageDraw.Draw(folha)
f = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 30)
for i, ((tit, _), im) in enumerate(zip(fotos, ims)):
    x = i * (w + gap); folha.paste(im, (x, topo)); dr.text((x + 8, 16), tit, fill=(235, 235, 240) if i % 2 == 0 else (120, 220, 160), font=f)
folha.save(D + '/esboco_visita_montavel.jpg', quality=85); print('ok', folha.size)
