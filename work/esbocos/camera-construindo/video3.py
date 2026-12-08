# ESBOCO 08/12 v3.1 (dono: a barrinha não pisca; os olhos na cor dos olhos do Argus) — OS OLHOS E O PONTEIRO, O TIME TRABALHANDO (dono 08/12 23:5x): olhando = um OLHO (a íris acompanha o que lê e ele
# pisca); interagindo = o PONTEIRO como o do navegador do Claude (a seta; escrevendo = a barrinha I); "ver vocês trabalhando como um time".
# Sobre o app REAL (v668, Peças/Inventário, os dados de verdade): a ESBOCO lê os cartões; a APP vai à busca, vira a barrinha I e
# escreve "Kazwini" (a busca filtra de verdade); vira a seta e toca no cartão (abre de verdade); a ESBOCO acompanha e lê o detalhe.
#   python3 work/esbocos/camera-construindo/video3.py → esboco_olhos_ponteiro.mp4
import sys, os, subprocess, shutil, time
L = '/home/claude/lafouch'; D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, L + '/work/stella/robos/argus/motor'); sys.path.insert(0, L + '/work/kit')
import esboco, loja, aparelhos, sim
from playwright.sync_api import sync_playwright
esboco.serve(esboco._monta('/tmp/rn_hoje', '0047d68df'), 8895)
W, Hh, dpr, toque = aparelhos.FAIXA[aparelhos.DONO]
VID = '/tmp/camvid3'; shutil.rmtree(VID, ignore_errors=True)
CSS = """
.olh{--c:#a9cde0;--iris:#8fdcff;--ix:0px;--iy:0px;position:fixed;left:0;top:0;z-index:99999;pointer-events:none;transition:transform .7s var(--lux-in)}
.olh .o{position:absolute;left:-17px;top:-10px;width:34px;height:20px;border-radius:50%;border:2px solid var(--c);background:color-mix(in srgb,var(--c) 10%,#0b0d12);box-shadow:0 0 8px color-mix(in srgb,var(--iris) 45%,transparent);box-sizing:border-box;transition:transform .3s var(--lux-in),opacity .2s var(--lux-out)}
.olh .o::after{content:"";position:absolute;left:50%;top:50%;width:10px;height:10px;margin:-5px 0 0 -5px;border-radius:50%;background:radial-gradient(circle,#fff 0 25%,var(--iris) 55%,#3a8fb8 100%);box-shadow:0 0 6px var(--iris);transform:translate(var(--ix),var(--iy));transition:transform .35s var(--lux-in)}
.olh.pisca .o{animation:olPisca .22s var(--lux-out)}
@keyframes olPisca{50%{transform:scaleY(.1)}}
.olh em{position:absolute;left:20px;top:10px;padding:2px 8px;border-radius:8px;background:var(--c);color:var(--bg);font:700 12px/16px system-ui,sans-serif;font-style:normal;white-space:nowrap}
/* o PONTEIRO (a seta do navegador) e a BARRINHA I: nascem da ponta, no lugar do olho */
.olh svg{position:absolute;left:-2px;top:-2px;width:22px;height:26px;opacity:0;transform:scale(.4);transform-origin:2px 2px;transition:transform .3s var(--lux-in),opacity .2s var(--lux-out);filter:drop-shadow(0 2px 4px rgba(0,0,0,.6))}
.olh .ib{position:absolute;left:-1px;top:-12px;width:2px;height:24px;background:var(--c);opacity:0;transition:opacity .2s var(--lux-out)}
.olh .ib::before,.olh .ib::after{content:"";position:absolute;left:-4px;width:10px;height:2px;background:var(--c)}.olh .ib::before{top:0}.olh .ib::after{bottom:0}
.olh.seta .o,.olh.texto .o{opacity:0;transform:scale(.3)}
.olh.seta svg{opacity:1;transform:none}
.olh.texto .ib{opacity:1}   /* firme enquanto escreve (o dono: não pisca) */
.olh.seta em,.olh.texto em{left:22px;top:22px}
.olh.esq em{left:auto;right:20px}.olh.esq.seta em,.olh.esq.texto em{right:4px}
.olh .w{position:absolute;left:-14px;top:-14px;width:28px;height:28px;border-radius:50%;border:2px solid var(--c);box-sizing:border-box;opacity:0}
.olh.toque .w{animation:olOnda .5s var(--lux-out) forwards}
@keyframes olOnda{from{opacity:1;transform:scale(.6)}to{opacity:0;transform:scale(2)}}
@media (prefers-reduced-motion:reduce){.olh,.olh .o,.olh .o::after,.olh svg{transition:none}.olh.pisca .o,.olh.toque .w{animation:none}}
"""
JS = r"""
async (css) => {
  const st = document.createElement('style'); st.textContent = css; document.head.appendChild(st);
  const dorme = ms => new Promise(r => setTimeout(r, ms));
  const novo = (nome, cls) => { const e = document.createElement('div'); e.className = 'olh ' + (cls || '');
    e.innerHTML = '<span class="w"></span><span class="o"></span><span class="ib"></span><svg viewBox="0 0 22 26"><path d="M2 2 L2 21 L7 16.5 L10.5 24 L13.8 22.6 L10.4 15.2 L17 15.2 Z" fill="var(--c)" stroke="#0b0d12" stroke-width="1.6" stroke-linejoin="round"/></svg><em>' + nome + '</em>';
    document.body.appendChild(e); return e; };
  const vai = (e, x, y, ms) => { e.classList.toggle('esq', x > innerWidth - 120); /* perto da borda o nome passa para a esquerda (L4: cabe) */ e.style.transitionDuration = (ms || 700) + 'ms'; e.style.transform = 'translate(' + Math.round(x) + 'px,' + Math.round(y) + 'px)'; return dorme(ms || 700); };
  const olha = (e, dx, dy) => { e.style.setProperty('--ix', dx + 'px'); e.style.setProperty('--iy', dy + 'px'); };
  const pisca = async e => { e.classList.remove('pisca'); void e.offsetWidth; e.classList.add('pisca'); await dorme(240); e.classList.remove('pisca'); };
  const centro = el => { const q = el.getBoundingClientRect(); return [q.left + q.width / 2, q.top + q.height / 2]; };
  const ES = novo('Claude · ESBOCO'), AP = novo('Claude · APP');
  ES.style.transition = AP.style.transition = 'none'; await vai(ES, innerWidth * 0.3, innerHeight * 0.62, 0); await vai(AP, innerWidth * 0.75, innerHeight * 0.3, 0);
  void ES.offsetWidth; ES.style.transition = AP.style.transition = '';
  await dorme(500);
  // a ESBOCO LÊ os cartões: o olho anda devagar e a íris acompanha a leitura (da esquerda para a direita)
  const cards = [...document.querySelectorAll('#v-estoque [data-act], #v-estoque button')].filter(b => b.offsetParent && b.getBoundingClientRect().top > innerHeight * 0.45 && b.getBoundingClientRect().width > 100).slice(0, 2);
  (async () => { for (const dx of [-3, 0, 3, -3, 0, 3]) { olha(ES, dx, 1); await dorme(380); } })();
  for (const c of cards) { const [x, y] = centro(c); await vai(ES, x, y - 40, 900); }
  await pisca(ES);
  // a APP vai à busca: o olho vira a BARRINHA I e escreve
  const busca = [...document.querySelectorAll('#v-estoque input')].find(i => i.type !== 'file' && i.offsetParent); const [bx, by] = centro(busca);
  olha(AP, -3, 2); await vai(AP, bx - 60, by, 800); AP.classList.add('texto'); await dorme(350);
  busca.focus();
  for (const ch of 'Kazwini') { busca.value += ch; busca.dispatchEvent(new Event('input', { bubbles: true })); await vai(AP, bx - 60 + busca.value.length * 9, by, 120); await dorme(90); }
  await dorme(700); AP.classList.remove('texto'); busca.blur(); await dorme(300);
  olha(ES, 0, -3); await vai(ES, bx, by + 60, 700); await pisca(ES);
  // a APP vira a SETA e toca no cartão (abre de verdade); a ESBOCO acompanha
  const card = [...document.querySelectorAll('#v-estoque [data-act], #v-estoque button')].find(b => b.offsetParent && (b.innerText || '').includes('Óculos de leitura Kazwini') && b.getBoundingClientRect().height > 120);
  const [cx, cy] = centro(card); olha(AP, 0, 3);
  await vai(AP, cx, cy - 30, 800); AP.classList.add('seta'); await dorme(450); await vai(AP, cx, cy, 350);
  AP.classList.remove('toque'); void AP.offsetWidth; AP.classList.add('toque'); await dorme(200); card.click(); await dorme(900);
  AP.classList.remove('seta'); await dorme(300); await pisca(AP);
  await vai(ES, innerWidth * 0.45, innerHeight * 0.35, 800);
  (async () => { for (const dx of [-3, 0, 3, -3, 3]) { olha(ES, dx, 0); await dorme(380); } })();
  await vai(AP, innerWidth * 0.78, innerHeight * 0.55, 900); await pisca(ES); await dorme(1600);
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
    pg.evaluate("t=>window.__LF.setView(t)", 'estoque'); pg.wait_for_timeout(1000)
    ini = time.time() - t0
    pg.evaluate(JS, CSS)
    v = pg.video.path(); c.close(); b.close()
out = D + '/esboco_olhos_ponteiro.mp4'
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-ss', '%.2f' % max(0, ini - 0.2), '-i', v, '-vf', 'scale=816:-2:flags=lanczos', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '22', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', out], check=True)
print(out, os.path.getsize(out) // 1024, 'KB')
