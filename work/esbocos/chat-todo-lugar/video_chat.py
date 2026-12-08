# ESBOCO 08/12 — o VÍDEO de como funcionaria o chat único (dono 08/12: "me dá um vídeo… tecnicamente deveria ser um ÚNICO chat,
# mesmas cores, mesmo tudo, sem chat duplicado"). Desenho por cima do app real (base 0236a38f9), com as classes REAIS da conversa:
# UMA conversa só (#pxChat) que atravessa as telas com as mesmas mensagens e as mesmas cores; as três de hoje (tvConversa, msConversa,
# saConversa) somem. Fechada = o rosto no topo; na Reunião e na Stella, a mesma caixa presa embaixo.
#   python3 video_chat.py  → esboco_chat.mp4
import sys, os, time, glob, shutil, subprocess
L = '/home/claude/lafouch'
sys.path.insert(0, L + '/work/stella/robos/argus/motor'); sys.path.insert(0, L + '/work/kit')
import esboco, loja, aparelhos, sim
from playwright.sync_api import sync_playwright
D = os.path.dirname(os.path.abspath(__file__)); TMP = '/tmp/chattodo/video'; shutil.rmtree(TMP, True); os.makedirs(TMP)
BASE = open(D + '/base.txt').read().strip()
H = '/tmp/argus_chattodo_hoje/www'
if not os.path.isdir(H): H = esboco._monta('/tmp/argus_chattodo_hoje', BASE, None)
esboco.serve(H, 8891)
W, Hh, dpr, toque = aparelhos.FAIXA[aparelhos.DONO]

CSS = open(D + '/chat_unico.css').read()
JS = open(D + '/chat_unico.js').read()
LEG = []   # (segundo, legenda)
with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path=sim.EXE, args=sim.ARGS + ['--host-resolver-rules=MAP lafouch-teste 127.0.0.1'])
    c = b.new_context(viewport={'width': W, 'height': Hh}, device_scale_factor=2, has_touch=True, is_mobile=True, locale='pt-BR',
                      color_scheme='dark', service_workers='block', timezone_id=aparelhos.FUSO, bypass_csp=True)
    T0 = time.time()
    c.route('**/firestore.googleapis.com/**', lambda r: r.fulfill(status=404, body=''))
    c.route('**/esboco.json', lambda r: r.fulfill(status=404, body=''))
    c.add_init_script("try{sessionStorage.setItem('lf_ni','1')}catch(e){}")
    pg = c.new_page(); base = 'http://lafouch-teste:8891/'
    d = loja.cenario('normal'); pg.goto(base + 'version.json'); pg.evaluate(loja.POE, [loja.CHAVE, d['ls'], d['big']])
    pg.evaluate("u=>location.replace(u)", base + 'index.html#test'); pg.wait_for_function('window.__LF', timeout=20000)
    pg.route('**/reu-cam/*.jpg', lambda r: r.fulfill(path=L + '/work/esbocos/reuniao/img/' + r.request.url.rsplit('/', 1)[1]))
    pg.evaluate("t=>window.__LF.setView(t)", 'estoque'); pg.wait_for_timeout(800)
    pg.add_style_tag(content=CSS); pg.evaluate(JS); pg.wait_for_timeout(300)
    # os quadros pela tela do próprio Chrome (screencast): nítidos, no tamanho real do celular (2×), cada um com o seu segundo
    QD = []; cdp = c.new_cdp_session(pg)
    def quadro(ev):
        QD.append((ev['metadata']['timestamp'], ev['data'])); cdp.send('Page.screencastFrameAck', {'sessionId': ev['sessionId']})
    cdp.on('Page.screencastFrame', quadro)
    cdp.send('Page.startScreencast', {'format': 'jpeg', 'quality': 90, 'maxWidth': W * 2, 'maxHeight': Hh * 2, 'everyNthFrame': 1})
    T0 = time.time()
    E = []; pg.on('pageerror', lambda e: E.append(str(e)))
    leg = lambda t: LEG.append((time.time() - T0, t))
    px = lambda f, *a: pg.evaluate('a=>window.PX.%s(...a)' % f, list(a))
    espera = pg.wait_for_timeout

    leg('Peças: a conversa fechada é o rosto no topo, do lado do sino'); espera(2500)
    leg('Um robô responde: o aviso desce do topo e some sozinho')
    px('responde', 'titan', 'Titan', 'Três peças estão acabando. Toque para ver.'); espera(3500)
    leg('Tocar no rosto abre a conversa — uma só, com todos'); px('toca', '#pxRosto'); espera(500); px('abre', True); espera(2600)
    leg('Tocar num robô = o escritório dele (a mesma conversa, só ele)'); pg.evaluate("()=>document.querySelector('.pxFichas [data-f=titan]').scrollIntoView({inline:'center',block:'nearest',behavior:'smooth'})"); espera(500); px('toca', '.pxFichas [data-f=titan]'); espera(400); px('filtra', 'titan'); espera(2200)
    px('toca', '.pxFichas [data-f=""]'); espera(400); px('filtra', ''); espera(800)
    leg('Escrever: chame pelo nome'); px('toca', '#pxChat input'); espera(300)
    pg.locator('#pxChat input').press_sequentially('Argus, confere o filtro comigo', delay=55); espera(400)
    px('toca', '#pxChat .tvEnv'); espera(200); px('envia'); espera(1400)
    px('responde', 'argus', 'Argus', 'Conferido, senhor: o filtro está certo.'); espera(2400)
    leg('Fecha arrastando para baixo; segue trabalhando'); px('abre', False); espera(900)
    px('tocaNav', 'Vender'); espera(250)
    pg.evaluate("()=>{const e=[...document.querySelectorAll('button,a')].find(x=>x.textContent.trim()==='Vender'&&x.getBoundingClientRect().top>innerHeight-120);e?e.click():window.__LF.setView('vendas')}")
    espera(300); px('tela'); espera(1300)
    leg('Segurar o rosto: fale. O que você diz aparece EMBAIXO, no lugar do chat'); px('segura', True); espera(300)
    for w in 'Semp, separa o redondo dourado para o giro'.split(' '):
        px('ouve', w); espera(260)
    espera(700); leg('Soltou: enviado. EM CIMA, só o que o robô responde'); px('segura', False); espera(1500)
    px('responde', 'semp', 'Semp', 'Separado, senhor. Já está na lista do giro.'); espera(3200)
    leg('Reunião: a MESMA conversa, presa embaixo — mesmas cores, mesmas mensagens')
    pg.evaluate("t=>window.__LF.setView(t)", 'reuniao'); espera(300)
    pg.evaluate("o=>window.__reuEsboco&&window.__reuEsboco(o)", {'ate': '', 'chama': ['ARGUS', 'ESBOCO'], 'quem': {}}); px('tela'); espera(2600)
    px('toca', '#pxChat .tvCx'); espera(300); px('abre', True); espera(2600); px('abre', False); espera(700)
    leg('Stella: a MESMA conversa de novo — não existe outro chat')
    pg.evaluate("t=>window.__LF.setView(t)", 'mesa'); espera(300); px('tela'); espera(2600)
    px('toca', '#pxChat .tvCx'); espera(300); px('abre', True); espera(3000)
    leg(''); espera(600)
    cdp.send('Page.stopScreencast'); print('erros:', E[:3], 'quadros:', len(QD)); c.close(); b.close()

# a montagem: cada quadro + a faixa da legenda (PIL, duas linhas se precisar) → uma sequência de 30 quadros por segundo → MP4
import base64, io, textwrap
from PIL import Image, ImageDraw, ImageFont
F = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 26)
t0 = QD[0][0]   # o relógio do screencast é o mesmo de parede (segundos): a legenda entra no seu instante (T0 + s)
def legenda(seg):
    x = ''
    for s, tx in LEG:
        if T0 + s <= t0 + seg: x = tx
    return x
quad = [(ts - t0, Image.open(io.BytesIO(base64.b64decode(d))).convert('RGB')) for ts, d in QD]
w, h = quad[0][1].size; FPS = 30; fim = quad[-1][0] + 0.5; n = 0; k = 0; cache = {}
while n / FPS < fim:
    seg = n / FPS
    while k + 1 < len(quad) and quad[k + 1][0] <= seg: k += 1
    tx = legenda(seg)
    chave = (k, tx)
    if chave not in cache:
        cache.clear(); im = Image.new('RGB', (w, h + 150), 'white'); im.paste(quad[k][1], (0, 0)); dr = ImageDraw.Draw(im)
        for i, ln in enumerate(textwrap.wrap(tx, int(w / 16))[:3]):
            dr.text((w // 2, h + 32 + i * 38), ln, fill='black', font=F, anchor='mm')
        cache[chave] = im
    cache[chave].save(TMP + '/f%05d.jpg' % n, quality=92); n += 1
OUT = D + '/esboco_chat.mp4'
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', str(FPS), '-i', TMP + '/f%05d.jpg', '-vf', 'scale=trunc(iw/2)*2:trunc(ih/2)*2',
                '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', OUT], check=True)
print('pronto', OUT, os.path.getsize(OUT) // 1024, 'KB', '%.1f s' % (n / FPS))
