# IDEIAS 26c · VÍDEO do Avaliar a compra na janela de baixo (dono 30/11 11:09: "bem fluido e bem feito"), quadro a quadro, 60 q/s
# Base: Minha conta 22c aprovada (pedido em linhas, número Fraunces 17, "Avaliar a compra ›") · camadas aprovadas (0,7 s, curva (.165,.84,.44,1),
# conteúdo 250 ms depois, fecha numa descida só) · troca no lugar: o formulário se apaga e o obrigado acende, a janela muda de altura na mesma curva.
import sys,os,subprocess,shutil
G22='/home/claude/lf-sync/work/ideias/22-padrao-telas'; src=open(G22+'/roda-conta.py').read()
exec(src[:src.index("def grava(prop,pre):")])
AQ='/home/claude/lf-sync/work/ideias/26-destacar'
JS=open(AQ+'/video.js').read()
D='/tmp/v26'; shutil.rmtree(D,ignore_errors=True); os.makedirs(D)
FPS=60; DUR=11.6
with sync_playwright() as pw:
  kit.prep_site(); kit.serve(kit.SITE,kit.PS)
  b,c=kit.ctx(pw); c.add_init_script("localStorage.setItem('lf_lang','pt');localStorage.setItem('lf_conta',%r);localStorage.setItem('lf_auth',%r);try{sessionStorage.setItem('lf_ni','1')}catch(e){}"%(kit.CONTA,kit.AUTH))
  pg=c.new_page(); pg.goto('http://localhost:8811/?kit=1'); pg.wait_for_timeout(2500)
  pg.evaluate("([f,g])=>{const s=document.createElement('style');s.textContent='@font-face{font-family:Fraunces;font-weight:500 700;src:url(data:font/woff2;base64,'+f+')}@font-face{font-family:Fraunces;font-weight:100 400;src:url(data:font/woff2;base64,'+g+')}';document.head.appendChild(s)}",[FR,F3])
  pg.evaluate(TOPO); pg.evaluate("(()=>{const s=document.createElement('style');s.textContent='.top{background:#F9F6F5!important}html:has(.scrim.acc) a.wa,html:has(.scrim.acc) .lfat{display:none!important}';document.head.appendChild(s)})()")
  pg.evaluate('window.__lxaSemCartao=1'); pg.evaluate(open(G22+'/conta.js').read())
  pg.evaluate(roda.FORCA); pg.click('#contabtn'); pg.wait_for_timeout(900)
  pg.evaluate("t=>{const b=[...document.querySelectorAll('.mct>button,button,a')].find(b=>b.offsetParent&&b.innerText.trim()===t);b&&b.click()}",'Pedidos'); pg.wait_for_timeout(900)
  pg.add_script_tag(content=JS); print(pg.evaluate("LXV.monta()")); pg.wait_for_timeout(800)
  n=int(DUR*FPS)
  for k in range(n):
    pg.evaluate("t=>LXV.RF(t)",k/FPS); pg.screenshot(path=D+'/%05d.png'%k)
  b.close()
out=AQ+'/esboco-26c-avaliar-janela.mp4'
subprocess.run(['ffmpeg','-y','-loglevel','error','-framerate',str(FPS),'-i',D+'/%05d.png','-vf','scale=780:-2','-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','-movflags','+faststart',out],check=True); print(os.path.getsize(out))
