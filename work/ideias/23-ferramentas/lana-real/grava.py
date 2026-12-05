# IDEIAS 23 · grava a conversa com a Lana DE VERDADE (motor do site, relógio controlado = quadro a quadro exato) → ../esboco-23d-conversa-lana-real.mp4
# uso: python3 grava.py            (vídeo inteiro)   ·   python3 grava.py 3 37 50   (só fotos nesses segundos, para conferir)
import os,sys,shutil,subprocess; AQ=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,AQ); import expoe; kit=expoe.prepara()
LX=os.path.join(kit.SITE,'lx'); os.makedirs(LX,exist_ok=True)
for a,b in [('../topo.png','topo.png'),('../../21-movimento/fraunces-latin-400-normal.woff2','fr400.woff2'),('/home/claude/lafouch/work/stella/robos/argus/motor/letras/site/fraunces-latin-600-normal.woff2','fr600.woff2')]:
  shutil.copy(os.path.join(AQ,a) if not a.startswith('/') else a, os.path.join(LX,b))
from playwright.sync_api import sync_playwright
so=[float(x) for x in sys.argv[1:]]; fps=30; D='/tmp/lxreal'; shutil.rmtree(D,ignore_errors=True); os.makedirs(D)
with sync_playwright() as pw:
  kit.serve(kit.SITE,kit.PS); b,c=kit.ctx(pw); c.add_init_script("localStorage.setItem('lf_lang','pt');try{sessionStorage.setItem('lf_ni','1')}catch(e){}")
  c.add_init_script("(()=>{let s=20261129;Math.random=function(){s=(s*1664525+1013904223)>>>0;return s/4294967296}})()")
  pg=c.new_page(); pg.clock.install(time=1764460000000); pg.clock.pause_at(1764460001000);  # relógio PARADO: só anda com run_for (nada de deriva enquanto fotografa)
  pg.goto('http://localhost:8811/?kit=1'); pg.clock.run_for(4000)
  pg.evaluate("([css,body])=>{const s=document.createElement('style');s.textContent=css;document.head.appendChild(s);const d=document.createElement('div');d.id='lxdemo';d.innerHTML=body;document.documentElement.appendChild(d)}",[open(AQ+'/demo.css').read(),open(AQ+'/demo-body.html').read()])
  pg.evaluate(open(AQ+'/demo.js').read()); pg.clock.run_for(600)
  pg.evaluate("document.fonts.ready.then(()=>1)"); pg.evaluate("LXMONTA()"); pg.evaluate("LXF(0)")
  dur=pg.evaluate('LXDUR'); n=int(dur*fps); alvo=set(int(round(x*fps)) for x in so)
  for k in range(n):
    if k: pg.clock.run_for(int(round(k*1000/fps))-int(round((k-1)*1000/fps)))
    if so and k not in alvo: continue
    pg.evaluate('LXF(%f)'%(k/fps)); pg.screenshot(path=D+'/%05d.png'%k)
    if so: print(k/fps, pg.evaluate("(()=>{const m=window.__lana;return [m.ponOn,getComputedStyle(m.el.querySelector('.pon')).opacity,m.len,m.exp,m.modo,m.ocioso,m.emGesto()].join(' ')})()"))
    if so and k>=max(alvo): break
  b.close()
if so: print(sorted(os.listdir(D))); sys.exit()
out=os.path.join(AQ,'..','esboco-23d-conversa-lana-real.mp4')
subprocess.run(['ffmpeg','-y','-loglevel','error','-framerate',str(fps),'-i',D+'/%05d.png','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-movflags','+faststart',out],check=True); print(os.path.getsize(out))
