# ESBOCO 09/12 — FILA 145 dentro do montável da reunião nova: OS OLHOS (olho ⇄ seta ⇄ barrinha I) e A OBRA (a câmera de quem
# implementa). HOJE (o app real, base.txt = v668) × PROPOSTA (base + mudanca.patch), no celular do dono (aparelhos.DONO, só escuro,
# letra 1×). Nada desenhado por cima: tudo é o app rodando. Simulador = só filtro; a prova de verdade é no celular do dono (18b).
#   python3 work/esbocos/reuniao-nova/fotos_olhos.py → esboco_olhos.jpg + esboco_olhos.mp4 + comparador_olhos.json
import sys, os, json, pathlib, base64, shutil, subprocess, time
sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa
R = casa.raiz(); D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, R + '/work/stella/robos/argus/motor'); sys.path.insert(0, R + '/work/kit')
import esboco, loja, aparelhos, sim, retrato, compara
import js as J
from playwright.sync_api import sync_playwright
OUT = '/tmp/olhos_f'; shutil.rmtree(OUT, ignore_errors=True); os.makedirs(OUT)
BASE = open(D + '/base.txt').read().strip()
esboco.serve(esboco._monta('/tmp/olh_hoje', BASE), 8887); esboco.serve(esboco.prepara('reuniao-nova', BASE), 8888)
W, Hh, dpr, toque = aparelhos.FAIXA[aparelhos.DONO]
def abre(pw, porta, video=None):
    b = pw.chromium.launch(executable_path=sim.EXE, args=sim.ARGS + ['--host-resolver-rules=MAP lafouch-teste 127.0.0.1'])
    if video: c = b.new_context(viewport={'width': W, 'height': Hh}, device_scale_factor=1, is_mobile=bool(toque), has_touch=bool(toque), locale='pt-BR', color_scheme='dark', service_workers='block', record_video_dir=video, record_video_size={'width': W, 'height': Hh}, timezone_id=aparelhos.FUSO)
    else: c = sim.contexto(b, W, Hh, toque=toque, dpr=dpr, lingua='pt-BR', escuro=True, sem_trabalhador=True, fuso=aparelhos.FUSO)
    for u in ('**/firestore.googleapis.com/**', '**/*.googleapis.com/**', '**/esboco.json', '**/open.er-api.com/**', '**/lamoneda.com.py/**'):
        c.route(u, lambda r: r.fulfill(status=404, body=''))
    c.add_init_script("try{sessionStorage.setItem('lf_ni','1')}catch(e){}")
    pg = c.new_page(); base = 'http://lafouch-teste:%d/' % porta
    d = loja.cenario('normal'); pg.goto(base + 'version.json'); pg.evaluate(loja.POE, [loja.CHAVE, d['ls'], d['big']])
    E = []; pg.on('pageerror', lambda e: E.append(str(e)))
    pg.evaluate("u=>location.replace(u)", base + 'index.html#test'); pg.wait_for_function('window.__LF', timeout=20000)
    return b, c, pg, E
def tela(pg, v): pg.evaluate("t=>window.__LF.setView(t)", v); pg.wait_for_timeout(900)
def foto(pg, n): pg.screenshot(path=OUT + '/' + n + '.png')
def pecas(fr): fr.evaluate(J.js('base')); return fr.evaluate(retrato.COLETA)
ORDEM = "o=>{window.__tvCumpre(o);return 1}"   # sem esperar: a foto sai no meio do gesto
CHEGARAM = "n=>document.querySelectorAll('#comodos iframe').length===n&&[...document.querySelectorAll('#comodos iframe')].every(f=>f.contentWindow.__lfComodo)"
def comodo(pg, ses): return next(f for f in pg.frames if 'comodo=' + ses in f.url)
OBRA = "o=>window.__olhosPC(o)"
def obra(passo, estado='construindo'): return {'APP': {'faz': 'Fila 145', 'tela': 'ajustes', 'nome': 'Ajustes', 'passo': passo, 'de': 5, 'estado': estado}}
P = {}; ERR = {}
with sync_playwright() as pw:
    # ---------- HOJE (v668): o ponteiro redondo, na tela do dono ----------
    b, c, pg, E = abre(pw, 8887)
    tela(pg, 'ajustes'); P['h1'] = pecas(pg)
    pg.evaluate("()=>window.__tvEsboco({estado:'testando',codigo:'123456',vence:Date.now()+3600000})")
    pg.evaluate("()=>{const e=[...document.querySelectorAll('button,[data-act]')].find(x=>x.offsetParent&&(x.innerText||'').includes('Sincroniza'));const q=e.getBoundingClientRect();window.__tvRato(q.left+q.width/2,q.top+q.height/2,'ESBOCO')}")
    pg.wait_for_timeout(1200); foto(pg, 'h1')
    tela(pg, 'argus'); pg.wait_for_timeout(1200); foto(pg, 'h2'); P['h2'] = pecas(pg)
    ERR['hoje'] = E; b.close()
    # ---------- PROPOSTA (o montável) ----------
    VID = '/tmp/olhos_v'; shutil.rmtree(VID, ignore_errors=True)
    b, c, pg, E = abre(pw, 8888, video=VID); t0 = time.time()
    tela(pg, 'estoque')
    pg.evaluate("s=>window.__tvEsboco({estado:'testando',codigo:'123456',vence:Date.now()+3600000,sessoes:s})", ['ESBOCO'])
    pg.wait_for_function(CHEGARAM, arg=1, timeout=30000)
    pg.evaluate("o=>window.__tvCumpre(o)", {'n': 1, 'faz': 'view', 'id': 'ajustes', 'sessao': 'ESBOCO'})
    tela(pg, 'mesa')   # o senhor entra no cômodo da ESBOCO pela câmera dela (a visita): vê o olho dela trabalhando
    cam = pg.locator('[data-act="reuCam"][data-id="ESBOCO"]').first; cam.scroll_into_view_if_needed(); pg.wait_for_timeout(600); cam.click()
    pg.wait_for_timeout(1400); ini = time.time() - t0
    es = comodo(pg, 'ESBOCO')
    # 1. LER: o olho passa pelas peças, a íris acompanha, pisca
    pg.evaluate(ORDEM, {'n': 2, 'faz': 'coleta', 'modo': 'retrato', 'sessao': 'ESBOCO'}); pg.wait_for_timeout(900); foto(pg, 'p1')
    P['p1'] = pecas(es); pg.wait_for_timeout(1400)
    # 2. TOCAR: a seta, a ponta no centro de "Sincronização", a onda
    nomes = es.evaluate("()=>window.__argus.tocaveis().map(e=>window.__argus.nome(e))"); alvo = next(n for n in nomes if 'incroniza' in n)
    pg.evaluate(ORDEM, {'n': 3, 'faz': 'toca', 'nome': alvo, 'sessao': 'ESBOCO'}); pg.wait_for_timeout(880); foto(pg, 'p2'); pg.wait_for_timeout(1600)
    # 3. ESCREVER: a barrinha I na busca do Inventário
    pg.evaluate("o=>window.__tvCumpre(o)", {'n': 4, 'faz': 'view', 'id': 'estoque', 'sessao': 'ESBOCO'}); pg.wait_for_timeout(600)
    campo = es.evaluate("()=>{const i=[...document.querySelectorAll('#v-estoque input')].find(x=>x.type!=='file'&&x.offsetParent);return i.placeholder||i.getAttribute('aria-label')||i.name||i.id}")
    pg.evaluate(ORDEM, {'n': 5, 'faz': 'digita', 'campo': campo, 'texto': 'Kazwini', 'sessao': 'ESBOCO'}); pg.wait_for_timeout(1080); foto(pg, 'p3'); pg.wait_for_timeout(1500)
    # 4. A OBRA: a mesa fecha; o senhor no escritório do Argus; o PC conta "APP construindo Ajustes, passo 2 de 5"
    pg.evaluate("()=>window.__tvEsboco({estado:'desligado',codigo:''})"); tela(pg, 'argus')
    pg.evaluate(OBRA, obra(1)); pg.wait_for_function(CHEGARAM, arg=1, timeout=30000); pg.wait_for_timeout(1800)
    pg.evaluate(OBRA, obra(2)); pg.wait_for_timeout(1800); foto(pg, 'p4'); P['p4'] = pecas(pg)
    pg.locator('.saMon.obra').first.click(); pg.wait_for_timeout(1200)   # entrar na obra: a visita
    pg.evaluate(OBRA, obra(3)); pg.wait_for_timeout(700); foto(pg, 'p5'); pg.wait_for_timeout(1200)
    pg.evaluate(OBRA, obra(4)); pg.wait_for_timeout(1800)
    pg.evaluate(OBRA, obra(5, 'testando')); pg.wait_for_timeout(1800)
    tela(pg, 'estoque'); pg.evaluate(OBRA, obra(5, 'pronto')); pg.wait_for_timeout(1200); foto(pg, 'p6')
    pg.locator('.lfTopo button').click(); pg.wait_for_timeout(1600)
    ERR['proposta'] = E; v = pg.video.path(); c.close(); b.close()
print('erros', ERR)
if not shutil.which('ffmpeg'): print('sem ffmpeg aqui: o MP4 fica para onde houver (a folha de quadros sai igual)')
else: subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-ss', '%.2f' % max(0, ini - 0.3), '-i', v, '-vf', 'scale=816:-2:flags=lanczos', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '23', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', D + '/esboco_olhos.mp4'], check=True)
# ---------- o COMPARADOR Hoje × Proposta ----------
def lista(a, b_): return [{'peça': x[0], 'o que': x[1], 'hoje': x[2], 'proposta': x[3]} for x in compara.compara(a, b_)]
CMP = {'1. Ajustes com a sessão trabalhando (Hoje 1, a tela do dono × Proposta 1, o cômodo da ESBOCO na visita)': lista(P['h1'], P['p1']),
       '2. o escritório do Argus (Hoje 2 × Proposta 4, com a obra da APP)': lista(P['h2'], P['p4'])}
json.dump(CMP, open(D + '/comparador_olhos.json', 'w'), ensure_ascii=False, indent=1, default=str)
for k, x in CMP.items(): print(k, '→', len(x), 'diferenças')
# ---------- a folha (regra 11): Hoje em cima, Proposta embaixo ----------
H = [('h1', '1. o ponteiro redondo (na tela do dono)'), ('h2', '2. o escritório: "APP · no PC"')]
Pp = [('p1', '1. lendo = o OLHO (íris que lê)'), ('p2', '2. tocando = a SETA, a ponta no centro'), ('p3', '3. escrevendo = a barrinha I'),
      ('p4', '4. a obra: "APP · 2 de 5" ao vivo'), ('p5', '5. dentro da obra: passo 3 de 5'), ('p6', '6. pronto: "Senhor, venha ver"')]
def img(n): return 'data:image/png;base64,' + base64.b64encode(open(OUT + '/' + n + '.png', 'rb').read()).decode()
def linha(rot, cor, cenas): return '<h2 style="color:%s">%s</h2><div class="l">' % (cor, rot) + ''.join('<figure><figcaption>%s</figcaption><img src="%s"></figure>' % (t, img(n)) for n, t in cenas) + '</div>'
html = ('<html><body style="margin:0;padding:24px 30px;background:#0e0b0d;color:#f0f0f0;font:700 18px DejaVu Sans,sans-serif;width:%dpx">' % (6 * 460) +
        '<style>h1{font-size:30px;margin:0 0 16px}h2{font-size:28px;margin:24px 0 8px}.l{display:flex;gap:30px}figure{margin:0;width:430px}figcaption{margin:0 0 8px}img{width:430px;display:block}</style>' +
        '<h1>FILA 145 no montável da reunião nova — os olhos (olho ⇄ seta ⇄ barrinha I) e a obra de quem implementa</h1>' + linha('HOJE (v668)', '#aaa', H) + linha('PROPOSTA (montável)', '#f096b4', Pp) + '</body></html>')
open(OUT + '/folha.html', 'w').write(html)
with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path=sim.EXE, args=sim.ARGS); pg = b.new_page(viewport={'width': 6 * 460 + 60, 'height': 800})
    pg.goto('file://' + OUT + '/folha.html'); pg.wait_for_timeout(500)
    pg.screenshot(path=D + '/esboco_olhos.jpg', full_page=True, type='jpeg', quality=85); b.close()
print('esboco_olhos.jpg · esboco_olhos.mp4')
