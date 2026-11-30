# IDEIAS 21b · o menu (e a sacola) na PÁGINA DA PEÇA. HOJE = site do ar (página do Lucien, menu de hoje) · PROPOSTA = página da peça aprovada
# (B1 v21 + Avaliações v5) + camada-desce.js v3. Quadro a quadro (30 qps exatos). Sequência: abre a peça, rola até as Avaliações, ☰ abre e fecha
# (volta ao mesmo ponto da página), sacola abre e fecha.
import sys,os,json,base64,shutil,subprocess,importlib.util
AQ=os.path.dirname(os.path.abspath(__file__)); I='/home/claude/lafouch/work/ideias/18-inicio-inteiro'; sys.path.insert(0,I); import roda
from playwright.sync_api import sync_playwright
sp=importlib.util.spec_from_file_location('ra','/home/claude/lafouch/work/ideias/20-avaliacoes/roda-aval.py'); ra=importlib.util.module_from_spec(sp); sp.loader.exec_module(ra)
exec(open(AQ+'/video.py').read().split("def grava")[0].split("from playwright")[1].split("\n",1)[1])  # FR, F3, PRE, TOPO
def grava(prop,pasta):
  shutil.rmtree(pasta,ignore_errors=True); os.makedirs(pasta); Q=[]; n=[0]
  with sync_playwright() as pw:
    if prop:
      b,pg=ra.pagina(pw,'pagina')
      pg.evaluate("([f,g])=>{const s=document.createElement('style');s.textContent='@font-face{font-family:Fraunces;font-weight:500 700;src:url(data:font/woff2;base64,'+f+')}@font-face{font-family:Fraunces;font-weight:100 400;src:url(data:font/woff2;base64,'+g+')}';document.head.appendChild(s)}",[FR,F3])
      pg.evaluate(TOPO); pg.evaluate(open(AQ+'/camada-desce.js').read())
    else:
      b,pg=roda.abre(pw); pg.goto('http://localhost:8811/?kit=1&ref=SL2290'); pg.wait_for_timeout(3000)
    pg.evaluate(roda.FORCA); pg.wait_for_timeout(800)
    def foto(): fn='%s/q%05d.png'%(pasta,n[0]); pg.screenshot(path=fn); Q.append(fn); n[0]+=1
    def segura(ms):
      for _ in range(round(ms/33.33)): Q.append(Q[-1])
    def toca(sel,ms):
      antes=pg.evaluate("document.getAnimations().length")
      if sel=='ESC': pg.keyboard.press('Escape')
      elif sel=='VOLTA': pg.evaluate("history.back()")
      else: pg.tap(sel)
      pg.wait_for_timeout(30)
      pg.evaluate("n=>{window.__an=document.getAnimations().slice(n);window.__an.forEach(a=>a.pause())}",antes)
      for k in range(round(ms/33.33)+1): pg.evaluate("t=>window.__an.forEach(a=>a.currentTime=t)",k*33.33); foto()
      pg.evaluate("window.__an.forEach(a=>{try{a.finish()}catch(e){a.play()}})"); pg.wait_for_timeout(200)
    def rola(alvo,ms=900):
      pg.evaluate("""(()=>{let m=null,d=0;for(const e of document.querySelectorAll('.scrim.pg, .scrim.pg *')){const k=getComputedStyle(e).overflowY;if(!/auto|scroll/.test(k))continue;const x=e.scrollHeight-e.clientHeight;if(x>d){d=x;m=e}}window.__rol=m;return d})()"""); y0=pg.evaluate("window.__rol.scrollTop"); y1=pg.evaluate(alvo)
      for k in range(round(ms/33.33)+1):
        t=k/round(ms/33.33); e=1-(1-t)**3; pg.evaluate("y=>{const p=window.__rol;p.style.scrollBehavior='auto';p.scrollTop=y}",y0+(y1-y0)*e); foto()
    foto(); segura(600)
    rola("(()=>{const p=window.__rol;const e=document.querySelector('.lx-av-sec')||document.querySelector('#prv')||document.querySelector('.navrh')||p.lastElementChild;return Math.max(0,e.getBoundingClientRect().top-p.getBoundingClientRect().top+p.scrollTop-24)})()")
    segura(500)
    fechar='#bagbtn' if prop else '#mnb'
    toca('#mnb',1000); segura(800)
    if prop: toca('#bagbtn',1400)
    else: toca('ESC',600)
    segura(600)
    toca('#bagbtn',1000); segura(800)
    if prop: toca('#bagbtn',1400)
    else: toca('ESC',600)
    segura(600); b.close()
  with open(pasta+'/l.txt','w') as f:
    for fn in Q: f.write("file '%s'\nduration 0.033333\n"%fn)
    f.write("file '%s'\n"%Q[-1])
  out=pasta+'/v.mp4'; subprocess.run(['ffmpeg','-y','-loglevel','error','-f','concat','-safe','0','-i',pasta+'/l.txt','-vf','scale=780:1688,fps=30','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p',out],check=True); return out
FT='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
lab=lambda t,c: "pad=iw:ih+80:0:80:color=white,drawtext=fontfile=%s:text='%s':x=20:y=20:fontsize=40:fontcolor=%s"%(FT,t,c)
h=grava(False,'/tmp/vc-b-hoje'); p=grava(True,'/tmp/vc-b-prop')
fc="[0:v]%s,tpad=stop_mode=clone:stop_duration=2[a];[1:v]%s,tpad=stop_mode=clone:stop_duration=2[b];[a][b]hstack=inputs=2[v]"%(lab('HOJE','#6b6763'),lab('PROPOSTA','#8d3a69'))
subprocess.run(['ffmpeg','-y','-loglevel','error','-i',h,'-i',p,'-filter_complex',fc,'-map','[v]','-r','30','-c:v','libx264','-preset','veryfast','-crf','23','-pix_fmt','yuv420p','-movflags','+faststart',AQ+'/esboco-21b-menu-na-peca-celular.mp4'],check=True)
print('ok')
