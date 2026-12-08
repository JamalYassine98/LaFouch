# ESBOCO 08/12 v2 — o dono: "uma animação FIEL à construção do esboço" + "os OLHOS se transformam em PONTEIROS (animação suave) na
# hora que vão clicar". Sobre o app REAL (v668): o cômodo da APP (Ajustes) se constrói com as PEÇAS DE VERDADE da tela, na ordem do
# desenho (marca → título → cada bloco: o rótulo, a linha que se desenha, o ícone, o texto, o valor); depois o OLHO da APP olha a tela,
# anda até "Sincronização", vira PONTEIRO, toca (a onda; a linha abre de verdade) e volta a ser olho. A mesma curva do app (.46 s).
#   python3 work/esbocos/camera-construindo/video2.py → esboco_construindo_v2.mp4
import sys, os, subprocess, shutil, time
L = '/home/claude/lafouch'; D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, L + '/work/stella/robos/argus/motor'); sys.path.insert(0, L + '/work/kit')
import esboco, loja, aparelhos, sim
from playwright.sync_api import sync_playwright
esboco.serve(esboco._monta('/tmp/rn_hoje', '0047d68df'), 8895)
W, Hh, dpr, toque = aparelhos.FAIXA[aparelhos.DONO]
VID = '/tmp/camvid2'; shutil.rmtree(VID, ignore_errors=True)
CSS = """
.cnEsc{opacity:0;transform:translateY(8px);transition:opacity .46s var(--lux-in),transform .46s var(--lux-in)}
.cnEsc.cnOn{opacity:1;transform:none}
.cnLin{clip-path:inset(0 100% 0 0);transition:clip-path .46s var(--lux-in)} .cnLin.cnOn{clip-path:inset(0 0 0 0)}
#cnEt{position:fixed;left:16px;right:16px;bottom:96px;z-index:99998;display:flex;align-items:center;gap:8px;height:44px;padding:0 16px;border-radius:22px;background:var(--panel);border:1px solid var(--line);font-size:14px;color:var(--fg)}
#cnEt i{width:8px;height:8px;border-radius:50%;background:var(--ok);flex:none} #cnEt span{margin-left:auto;color:var(--mute);font-variant-numeric:tabular-nums}
#cnEt b{position:absolute;left:16px;right:16px;bottom:-1px;height:2px;border-radius:1px;background:var(--accent-fg);transform-origin:0 0;transform:scaleX(0);transition:transform .46s var(--lux-in)}
/* O OLHO que vira PONTEIRO: o mesmo traço e a mesma cor do ponteiro (.tvRato); olho = amêndoa com a íris; ponteiro = o anel */
#cnOlho{--rato:var(--accent-fg);position:fixed;left:0;top:0;z-index:99999;pointer-events:none;transition:transform .46s var(--lux-in)}
#cnOlho .o{position:absolute;left:-17px;top:-10px;width:34px;height:20px;border-radius:50% / 50%;border:2px solid var(--rato);background:color-mix(in srgb,var(--rato) 18%,transparent);box-sizing:border-box;transition:all .46s var(--lux-in)}
#cnOlho .o::after{content:"";position:absolute;left:50%;top:50%;width:10px;height:10px;margin:-5px 0 0 -5px;border-radius:50%;background:var(--rato);transition:transform .46s var(--lux-in)}
#cnOlho.pt .o{left:-14px;top:-14px;width:28px;height:28px;background:color-mix(in srgb,var(--rato) 30%,transparent)}
#cnOlho.pt .o::after{transform:scale(0)}
#cnOlho em{position:absolute;left:20px;top:12px;padding:2px 8px;border-radius:8px;background:var(--rato);color:var(--bg);font:700 12px/16px inherit;font-style:normal;white-space:nowrap;opacity:.0;transition:opacity .2s var(--lux-out)}
#cnOlho.pt em{opacity:1}
#cnOlho .w{position:absolute;left:-14px;top:-14px;width:28px;height:28px;border-radius:50%;border:2px solid var(--rato);box-sizing:border-box;opacity:0}
#cnOlho.toque .w{animation:cnOnda .5s var(--lux-out) forwards}
@keyframes cnOnda{from{opacity:1;transform:scale(1)}to{opacity:0;transform:scale(2.2)}}
@media (prefers-reduced-motion:reduce){.cnEsc,.cnLin,#cnOlho,#cnOlho .o,#cnOlho .o::after{transition:none}#cnOlho.toque .w{animation:none}}
"""
JS = r"""
async (css) => {
  const st = document.createElement('style'); st.textContent = css; document.head.appendChild(st);
  const dorme = ms => new Promise(r => setTimeout(r, ms)), o0 = document.getElementById('v-ajustes'), v = o0.cloneNode(true); o0.id = 'cnOriginal'; o0.style.display = 'none'; o0.after(v);   // a cópia fica com o id (o estilo da tela vale nela)
  // as peças de verdade, na ordem do desenho
  const P = [];
  P.push([document.querySelector('.brand')]); P.push([v.querySelector('.top')]);
  v.querySelectorAll('.ajBl').forEach(bl => {
    P.push([bl.querySelector('.ajBt')]);
    bl.querySelectorAll('.ajS').forEach(s => { P.push(['lin', s]); const r = s.querySelector('.ajR'); P.push([...(r ? r.children : [])]); });
  });
  P.forEach(g => g.forEach(e => { if (e === 'lin' || !e) return; e.classList.add(g[0] === 'lin' ? 'cnLin' : 'cnEsc'); }));
  P.filter(g => g[0] === 'lin').forEach(g => { g[1].classList.add('cnLin'); [...g[1].querySelectorAll('.ajR > *')].forEach(x => x.classList.add('cnEsc')); });
  const et = document.createElement('div'); et.id = 'cnEt'; et.innerHTML = '<i></i>APP · construindo Ajustes<span></span><b></b>'; document.body.appendChild(et);
  const passo = n => { et.querySelector('span').textContent = 'passo ' + n + ' de 5'; et.querySelector('b').style.transform = 'scaleX(' + n / 5 + ')'; };
  document.getElementById('cnAntes').remove(); passo(1); await dorme(700);
  for (let k = 0; k < P.length; k++) {
    const g = P[k];
    if (g[0] === 'lin') g[1].classList.add('cnOn');   // (não 'on': na tela de Ajustes, .ajS.on = o bloco aberto)
    else for (const e of g) { if (e) { e.classList.add('cnOn'); await dorme(110); } }
    passo(1 + Math.floor(k * 4 / P.length)); await dorme(g[0] === 'lin' ? 260 : 120);
  }
  passo(5); await dorme(500); et.firstChild.nextSibling.textContent = 'APP · testando'; et.querySelector('span').textContent = '';
  // O OLHO olha a tela, anda até o botão, vira PONTEIRO, toca e volta a ser olho
  const o = document.createElement('div'); o.id = 'cnOlho'; o.innerHTML = '<span class="w"></span><span class="o"></span><em>Claude · APP</em>'; document.body.appendChild(o);
  const vai = (x, y) => { o.style.transform = 'translate(' + Math.round(x) + 'px,' + Math.round(y) + 'px)'; return dorme(520); };
  o.style.transition = 'none'; await vai(innerWidth * 0.62, innerHeight * 0.30); void o.offsetWidth; o.style.transition = '';
  await dorme(500); await vai(innerWidth * 0.35, innerHeight * 0.42); await dorme(350); await vai(innerWidth * 0.7, innerHeight * 0.55); await dorme(350);
  const alvo = [...v.querySelectorAll('.ajR')].find(b => (b.innerText || '').includes('Sincroniza')), q = alvo.getBoundingClientRect();
  await vai(q.left + q.width * 0.45, q.top + q.height / 2); await dorme(150);
  o.classList.add('pt'); await dorme(650);                     // o olho vira ponteiro
  o.classList.remove('toque'); void o.offsetWidth; o.classList.add('toque'); await dorme(1100);
  o.classList.remove('pt'); await dorme(700);                  // e volta a ser olho
  await vai(q.left + q.width * 0.45, q.top + q.height * 2.4); await dorme(1500);
}
"""
with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path=sim.EXE, args=sim.ARGS + ['--host-resolver-rules=MAP lafouch-teste 127.0.0.1'])
    c = b.new_context(viewport={'width': W, 'height': Hh}, device_scale_factor=1, is_mobile=bool(toque), has_touch=bool(toque), locale='pt-BR', color_scheme='dark', service_workers='block', record_video_dir=VID, record_video_size={'width': W, 'height': Hh})
    c.route('**/firestore.googleapis.com/**', lambda r: r.fulfill(status=404, body=''))
    c.route('**/esboco.json', lambda r: r.fulfill(status=404, body=''))
    c.add_init_script("try{sessionStorage.setItem('lf_ni','1')}catch(e){}")
    t0 = time.time(); pg = c.new_page(); base = 'http://lafouch-teste:8895/'
    d = loja.cenario('normal'); pg.goto(base + 'version.json'); pg.evaluate(loja.POE, [loja.CHAVE, d['ls'], d['big']])
    pg.evaluate("u=>location.replace(u)", base + 'index.html#test'); pg.wait_for_function('window.__LF', timeout=20000)
    pg.evaluate("t=>window.__LF.setView(t)", 'ajustes'); pg.wait_for_timeout(800)
    pg.evaluate("()=>{document.querySelectorAll('.brand,#v-ajustes .top,#v-ajustes .ajBt,#v-ajustes .ajR > *').forEach(e=>{e.style.opacity=0});document.querySelectorAll('#v-ajustes .ajS').forEach(e=>e.style.clipPath='inset(0 100% 0 0)')}")
    pg.wait_for_timeout(300)
    pg.evaluate("()=>{document.querySelectorAll('[style*=opacity],[style*=clip]').forEach(e=>{e.style.opacity='';e.style.clipPath=''})}") if False else None
    pg.evaluate("""css=>{document.querySelectorAll('.brand,#v-ajustes .top,#v-ajustes .ajBt,#v-ajustes .ajR > *,#v-ajustes .ajS').forEach(e=>{e.style.opacity='';e.style.clipPath=''});
      const s=document.createElement('style');s.textContent='.brand,#v-ajustes .top,#v-ajustes .ajBt,#v-ajustes .ajR > *,#cnCopia .top,#cnCopia .ajBt,#cnCopia .ajR > *{opacity:0}#v-ajustes .ajS,#cnCopia .ajS{clip-path:inset(0 100% 0 0)}';s.id='cnAntes';document.head.appendChild(s)}""", CSS)
    ini = time.time() - t0
    pg.evaluate(JS.replace("const st = document.createElement('style');", "const st = document.createElement('style');"), CSS)
    v = pg.video.path(); c.close(); b.close()
out = D + '/esboco_construindo_v2.mp4'
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-ss', '%.2f' % max(0, ini - 0.2), '-i', v, '-vf', 'scale=816:-2:flags=lanczos', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '23', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', out], check=True)
print(out, os.path.getsize(out) // 1024, 'KB')
