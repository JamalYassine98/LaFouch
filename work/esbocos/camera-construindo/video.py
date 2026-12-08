# ESBOCO 08/12 — A CÂMERA DE QUEM ESTÁ CONSTRUINDO (ideia do dono: "melhor que isso, uma animação simples de construção").
# Desenho por cima do app REAL (v668, a Reunião com as câmeras de hoje): na câmera da APP, a moldura da tela em que ela mexe se
# monta peça por peça (a mesma curva do app), com o assunto e o andamento de verdade; pronta = vira a tela de verdade + "Senhor, venha ver".
#   python3 work/esbocos/camera-construindo/video.py  → work/esbocos/camera-construindo/esboco_construindo.mp4
import sys, os, base64, subprocess, glob, shutil
L = '/home/claude/lafouch'; D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, L + '/work/stella/robos/argus/motor'); sys.path.insert(0, L + '/work/kit')
import esboco, loja, aparelhos, sim
from playwright.sync_api import sync_playwright
esboco.serve(esboco._monta('/tmp/rn_hoje', '0047d68df'), 8895)
W, Hh, dpr, toque = aparelhos.FAIXA[aparelhos.DONO]
VID = '/tmp/camvid'; shutil.rmtree(VID, ignore_errors=True)
pronta = 'data:image/png;base64,' + base64.b64encode(open('/tmp/reunova/comodo_esboco.png', 'rb').read()).decode()   # a tela de Ajustes de verdade (fotos de reuniao-nova)
argus = 'data:image/png;base64,' + base64.b64encode(open('/tmp/reunova/comodo_argus.png', 'rb').read()).decode()
CSS = """
.cnObra{position:absolute;inset:0;background:var(--bg);overflow:hidden}
.cnObra i{position:absolute;left:8%;right:8%;border-radius:4px;background:color-mix(in srgb,var(--fg) 14%,transparent);transform:translateY(12px);opacity:0;transition:transform .46s var(--lux-in),opacity .46s var(--lux-in)}
.cnObra i.on{transform:none;opacity:1}
.cnObra i.t{height:3%;left:30%;right:30%;top:7%} .cnObra i.h{height:4%;right:45%;top:15%}
.cnObra i.r{height:4.5%;border-radius:3px}
.cnObra img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;opacity:0;transition:opacity .46s var(--lux-out)}
.cnObra img.on{opacity:1}
.cnPasso{position:absolute;left:0;right:0;top:0;height:3px;background:color-mix(in srgb,var(--fg) 12%,transparent)}
.cnPasso b{display:block;height:100%;width:0;background:var(--accent-fg);transition:width .46s var(--lux-in)}
.cnQual{position:absolute;left:0;right:0;top:76%;text-align:center;font-size:12px;color:var(--mute);transition:opacity .2s var(--lux-out)}
@media (prefers-reduced-motion:reduce){.cnObra i,.cnObra img,.cnPasso b{transition:none}}
#pxAviso{position:fixed;left:16px;right:16px;top:96px;z-index:99999;display:flex;gap:16px;align-items:center;padding:16px;border-radius:16px;background:var(--panel);border:1px solid var(--line);box-shadow:0 8px 24px rgba(0,0,0,.5);transform:translateY(-140%);transition:transform .46s var(--lux-in)}
#pxAviso.on{transform:none}
#pxAviso p{margin:0;flex:1;font-size:15px;line-height:1.4;color:var(--fg)} #pxAviso small{display:block;font-size:12px;color:var(--mute)}
#pxAviso button{flex:none;min-height:44px;padding:0 16px;border-radius:22px;border:1px solid var(--accent-fg);background:none;color:var(--accent-fg);font:inherit;font-size:15px}
"""
JS = r"""
async ([pronta]) => {
  const st = document.createElement('style'); st.textContent = window.__cnCss; document.head.appendChild(st);
  const cam = [...document.querySelectorAll('.reuCam')].find(c => c.dataset.id === 'APP');
  const tela = cam.querySelector('.saTela'), et = cam.querySelector('.saEt');
  const ob = document.createElement('span'); ob.className = 'cnObra';
  const pecas = ['t', 'h'].concat([30, 38, 46, 58, 66, 74, 82].map(y => 'r:' + y));
  ob.innerHTML = pecas.map(p => p.startsWith('r:') ? '<i class="r" style="top:' + p.slice(2) + '%"></i>' : '<i class="' + p + '"></i>').join('') +
    '<img alt="" src="' + pronta + '"><span class="cnPasso"><b></b></span><span class="cnQual"></span>';
  tela.innerHTML = ''; tela.appendChild(ob);
  const dorme = ms => new Promise(r => setTimeout(r, ms));
  const passo = (n, de) => { et.innerHTML = '<i></i>APP · construindo'; ob.querySelector('.cnQual').textContent = 'Ajustes · passo ' + n + ' de ' + de; ob.querySelector('.cnPasso b').style.width = (n / de * 100) + '%'; };
  const I = [...ob.querySelectorAll('i')];
  passo(1, 5); await dorme(900);
  for (let k = 0; k < I.length; k++) { I[k].classList.add('on'); if (k === 2) passo(2, 5); if (k === 5) passo(3, 5); if (k === 7) passo(4, 5); await dorme(520); }
  await dorme(500); passo(5, 5); await dorme(600);
  ob.querySelector('img').classList.add('on'); await dorme(700);
  et.innerHTML = '<i></i>APP · pronto'; ob.querySelector('.cnQual').style.opacity = 0;
  await dorme(1300);
  const a = document.createElement('div'); a.id = 'pxAviso';
  a.innerHTML = '<p><small>Claude · APP</small>Senhor, venha ver: Ajustes › Sincronização</p><button type="button">Ir ›</button>';
  document.body.appendChild(a); void a.offsetWidth; a.classList.add('on'); await dorme(2600);
}
"""
with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path=sim.EXE, args=sim.ARGS + ['--host-resolver-rules=MAP lafouch-teste 127.0.0.1'])
    c = sim.contexto(b, W, Hh, toque=toque, dpr=dpr, lingua='pt-BR', escuro=True, sem_trabalhador=True, fuso=aparelhos.FUSO, record_video_dir=VID, record_video_size={'width': W, 'height': Hh}) if 'record_video_dir' in sim.contexto.__code__.co_varnames else None
    if c is None:
        c = b.new_context(viewport={'width': W, 'height': Hh}, device_scale_factor=1, is_mobile=bool(toque), has_touch=bool(toque), locale='pt-BR', color_scheme='dark', service_workers='block', record_video_dir=VID, record_video_size={'width': W, 'height': Hh})
    c.route('**/firestore.googleapis.com/**', lambda r: r.fulfill(status=404, body=''))
    c.route('**/esboco.json', lambda r: r.fulfill(status=404, body=''))
    c.add_init_script("try{sessionStorage.setItem('lf_ni','1')}catch(e){}")
    pg = c.new_page(); base = 'http://lafouch-teste:8895/'
    d = loja.cenario('normal'); pg.goto(base + 'version.json'); pg.evaluate(loja.POE, [loja.CHAVE, d['ls'], d['big']])
    pg.evaluate("u=>location.replace(u)", base + 'index.html#test'); pg.wait_for_function('window.__LF', timeout=20000)
    pg.evaluate("t=>window.__LF.setView(t)", 'reuniao'); pg.wait_for_timeout(600)
    pg.evaluate("o=>window.__reuEsboco(o)", {'ate': '', 'chama': [], 'quem': {
        'ARGUS': {'faz': 'conferindo', 'tela': 'Vendas', 'foto': argus}, 'APP': {'faz': 'construindo', 'tela': 'Ajustes', 'foto': argus}}})
    pg.wait_for_timeout(400); pg.evaluate("c=>{window.__cnCss=c}", CSS)
    pg.evaluate("()=>{document.querySelectorAll('.reuCam .tvRato').forEach(r=>r.remove());document.querySelectorAll('.reuCam .saEt').forEach(e=>{e.lastChild.textContent=e.lastChild.textContent.replace(' · ',' · em ')})}")
    pg.wait_for_timeout(600); pg.evaluate(JS, [pronta]); pg.wait_for_timeout(300)
    v = pg.video.path(); c.close(); b.close()
out = D + '/esboco_construindo.mp4'
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-ss', '1.6', '-i', v, '-vf', 'scale=816:-2:flags=lanczos', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '24', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', out], check=True)
print(out, os.path.getsize(out) // 1024, 'KB')
