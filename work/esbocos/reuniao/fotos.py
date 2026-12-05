# ESBOCO 05/12 — A REUNIÃO (o quadrado "Esboços" aprovado 02/12 v3 virou a nossa mesa de reunião): Hoje × Proposta, no LaFouch Teste v654.
# O app abre em http://lafouch-teste:<porta>/ (o nome da casca do APK de teste) para o canal dizer "teste". As CÂMERAS são fotos de
# verdade do próprio v654 (cada sessão com uma tela aberta no aparelho dela); quem está na mesa entra por __reuEsboco (a sala, na versão real).
import sys, os, json
L = '/home/claude/lafouch'
sys.path.insert(0, L + '/work/stella/robos/argus/motor'); sys.path.insert(0, L + '/work/kit')
import esboco, loja, aparelhos, sim
from playwright.sync_api import sync_playwright
from PIL import Image
D = os.path.dirname(os.path.abspath(__file__)); OUT = '/tmp/reu'; os.makedirs(OUT, exist_ok=True); os.makedirs(D + '/img', exist_ok=True)
BASE = open(D + '/base.txt').read().strip()
H = esboco._monta('/tmp/argus_reu_hoje', BASE); P = esboco.prepara('reuniao', BASE)
esboco.serve(H, 8881); esboco.serve(P, 8882)
LISTA = [{'id': 'mesa-compartilhada', 'nome': 'Mesa compartilhada', 'desde': '05/12', 'onde': 'Reunião'},
         {'id': 'laboratorio-estrutura', 'nome': 'Estrutura do laboratório', 'desde': '05/12', 'onde': 'LaFouch Teste'}]
W, Hh, dpr, toque = aparelhos.FAIXA[aparelhos.DONO]
def abre(pw, porta):
    b = pw.chromium.launch(executable_path=sim.EXE, args=sim.ARGS + ['--host-resolver-rules=MAP lafouch-teste 127.0.0.1'])
    c = sim.contexto(b, W, Hh, toque=toque, dpr=dpr, lingua='pt-BR', escuro=True, sem_trabalhador=True, fuso=aparelhos.FUSO)
    c.route('**/teste/esbocos/lista.json', lambda r: r.fulfill(json=LISTA))
    c.route('**/esboco.json', lambda r: r.fulfill(status=404, body=''))
    c.route('**/reu-cam/*.jpg', lambda r: r.fulfill(path=D + '/img/' + r.request.url.rsplit('/', 1)[1]))
    c.add_init_script("try{sessionStorage.setItem('lf_ni','1')}catch(e){}")
    pg = c.new_page(); base = 'http://lafouch-teste:%d/' % porta
    d = loja.cenario('normal'); pg.goto(base + 'version.json'); pg.evaluate(loja.POE, [loja.CHAVE, d['ls'], d['big']])
    pg.goto(base + 'index.html#test'); pg.wait_for_function('window.__LF', timeout=20000); pg.wait_for_timeout(1500)
    return b, pg
# 1) as câmeras: o que cada um tem aberto no SEU aparelho (fotos de verdade do v654)
CAMS = {'argus': 'fx', 'app': 'clientes', 'esboco': 'estoque', 'nuvem': 'ajustes'}
SALA = {'ate': '17:40', 'quem': {
    'ARGUS': {'faz': 'conferindo', 'tela': 'Câmbio', 'foto': 'reu-cam/argus.jpg', 'ponteiro': {'x': 78, 'y': 34}},
    'APP': {'faz': 'implementando', 'tela': 'Clientes', 'foto': 'reu-cam/app.jpg', 'ponteiro': {'x': 88, 'y': 21}},
    'ESBOCO': {'faz': 'montando o esboço', 'tela': 'Peças', 'foto': 'reu-cam/esboco.jpg', 'ponteiro': {'x': 30, 'y': 55}},
    'NUVEM': {'faz': 'conferindo os dados', 'tela': 'Ajustes', 'foto': 'reu-cam/nuvem.jpg', 'ponteiro': {'x': 60, 'y': 45}}}}
out = {}
with sync_playwright() as pw:
    for k, v in CAMS.items():
        b, pg = abre(pw, 8881); pg.evaluate("t=>window.__LF.setView(t)", v); pg.wait_for_timeout(1200)
        pg.screenshot(path=OUT + '/c.png'); Image.open(OUT + '/c.png').convert('RGB').resize((W, Hh)).save(D + '/img/%s.jpg' % k, quality=80); b.close()
    import copy
    CHAMADO = copy.deepcopy(SALA); CHAMADO['quem']['ESBOCO']['aqui'] = True
    MSG = [{'de': 'dono', 'texto': 'ESBOCO, vem ver o filtro de Peças', 'em': '17:22'},
           {'de': 'claude', 'sessao': 'ESBOCO', 'texto': 'Estou aqui, já vejo a sua tela.', 'em': '17:22'}]
    CEN = {'hoje_inicio': (8881, None, [('v', 'inicio')]),
           'inicio': (8882, SALA, [('v', 'inicio'), ('rola',)]),
           'reuniao': (8882, SALA, [('v', 'reuniao')]),
           'camera': (8882, SALA, [('v', 'reuniao'), ('act', 'reuCam', 'APP')]),
           'pecas_bola': (8882, SALA, [('v', 'estoque')]),
           'pecas_conversa': (8882, CHAMADO, [('v', 'estoque'), ('abre',)]),
           'pecas_chamado': (8882, CHAMADO, [('v', 'estoque'), ('aponta',)]),
           'pip_aberta': (8882, CHAMADO, [('v', 'estoque'), ('pip',)]),
           'pip_volta': (8882, CHAMADO, [('v', 'estoque'), ('pip',), ('volta',)])}
    for nome, (porta, sala, passos) in CEN.items():
        b, pg = abre(pw, porta); E = []; pg.on('pageerror', lambda e: E.append(str(e)))
        if sala:   # a mesa aberta = a sala do laboratório ligada (a conversa e as câmeras vivem com ela)
            pg.evaluate("()=>window.__tvEsboco({estado:'testando',codigo:'123456',vence:Date.now()+3000000})")
            pg.evaluate("m=>m.forEach(x=>window.__tvMsg(x))", MSG)
            pg.evaluate("o=>window.__reuEsboco(o)", sala); pg.wait_for_timeout(500)
        for p in passos:
            if p[0] == 'pip':   # tocar na câmera pequena (um toque, sem arrastar) = ela cresce
                b2 = pg.query_selector('#reuPip .reuMini').bounding_box(); pg.mouse.click(b2['x'] + 40, b2['y'] + 60)
            elif p[0] == 'volta': pg.evaluate("()=>document.querySelector('#v-reucam .nvVs').click()")
            elif p[0] == 'aponta':   # o ponteiro do ESBOCO na tela do dono, no botão do filtro (ele foi chamado para ver isso)
                pg.evaluate("()=>{const b=[...document.querySelectorAll('#v-estoque button')].filter(x=>{const r=x.getBoundingClientRect();return x.offsetParent&&r.right>innerWidth-80&&r.top>300&&r.top<500})[0];const q=b.getBoundingClientRect();window.__tvRato(q.left+q.width/2,q.top+q.height/2,'ESBOCO')}")
            elif p[0] == 'abre': pg.evaluate("()=>window.__tvAbre(true)")
            elif p[0] == 'rola': pg.evaluate("()=>{const t=document.querySelector('[data-act=reuniao]'); t&&t.scrollIntoView({block:'center',behavior:'instant'})}")
            elif p[0] == 'v': pg.evaluate("t=>window.__LF.setView(t)", p[1])
            else: pg.evaluate("a=>document.querySelector('[data-act='+a[0]+'][data-id='+a[1]+']').click()", [p[1], p[2]])
            pg.wait_for_timeout(1000)
        out[nome] = {'view': pg.evaluate("()=>__LF.S.view"), 'volta': pg.evaluate("()=>{const v=document.querySelector('#v-'+__LF.S.view+' .nvVs');return v&&v.textContent}"), 'erros': E}
        pg.screenshot(path=OUT + '/%s.png' % nome); b.close()
print(json.dumps(out, ensure_ascii=False))
# a folha do esboço: Hoje × Proposta lado a lado (celular do dono)
fs = ['hoje_inicio', 'inicio', 'reuniao', 'camera', 'pecas_bola', 'pecas_conversa', 'pecas_chamado', 'pip_aberta', 'pip_volta']
tit = ['HOJE · Início', 'PROPOSTA · Início', 'Reunião', 'Câmera aberta', 'Outra tela: o chat', 'Chamo o ESBOCO', 'Ele aparece', 'Toco: cresce', '‹ Peças: volto']
from PIL import ImageDraw, ImageFont
ims = [Image.open(OUT + '/%s.png' % f).convert('RGB') for f in fs]
w, h = ims[0].size; g = 40; top = 90
fol = Image.new('RGB', (len(ims) * w + (len(ims) + 1) * g, h + top + g), (28, 28, 32)); dr = ImageDraw.Draw(fol)
try: fn = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 40)
except Exception: fn = None
for i, (im, t) in enumerate(zip(ims, tit)):
    x = g + i * (w + g); fol.paste(im, (x, top)); dr.text((x, 24), t, fill=(240, 240, 240), font=fn)
fol.save(D + '/esboco.jpg', quality=85)
