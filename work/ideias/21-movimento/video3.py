# IDEIAS 21e · vídeo do "cinema" na página da peça. APROVADO (B1 v21: foto no lugar do vídeo, som no canto) × PROPOSTA (cinema.js).
# Quadro a quadro (30 qps). Sequência: topo da peça → rola até o filme → ele entra sozinho → pausa → toca → rola para as Avaliações (ele para).
import sys,os,base64,shutil,subprocess,importlib.util
AQ=os.path.dirname(os.path.abspath(__file__)); I='/home/claude/lafouch/work/ideias/18-inicio-inteiro'; sys.path.insert(0,I); import roda
sp=importlib.util.spec_from_file_location('ra','/home/claude/lafouch/work/ideias/20-avaliacoes/roda-aval.py'); ra=importlib.util.module_from_spec(sp); sp.loader.exec_module(ra)
h=open(AQ+'/video.py').read(); h=h[h.index('FR=base64'):h.index('def grava')]; RM=False; exec(h)
from playwright.sync_api import sync_playwright
ROL="(()=>{let m=null,d=0;for(const e of document.querySelectorAll('.scrim.pg, .scrim.pg *')){const k=getComputedStyle(e).overflowY;if(!/auto|scroll/.test(k))continue;const x=e.scrollHeight-e.clientHeight;if(x>d){d=x;m=e}}window.__rol=m;return d})()"
def grava(prop,rm,pasta):
  shutil.rmtree(pasta,ignore_errors=True); os.makedirs(pasta); Q=[]; n=[0]
  with sync_playwright() as pw:
    b,pg=ra.pagina(pw,'pagina')
    if rm: pg.emulate_media(reduced_motion='reduce')
    pg.evaluate("([f,g])=>{const s=document.createElement('style');s.textContent='@font-face{font-family:Fraunces;font-weight:500 700;src:url(data:font/woff2;base64,'+f+')}@font-face{font-family:Fraunces;font-weight:100 400;src:url(data:font/woff2;base64,'+g+')}';document.head.appendChild(s)}",[FR,F3])
    pg.evaluate(TOPO); pg.evaluate(open(AQ+'/camada-desce.js').read())
    if prop: pg.evaluate(open(AQ+'/cinema.js').read())
    pg.evaluate(roda.FORCA); pg.evaluate(ROL); pg.wait_for_timeout(800)
    tk=(lambda dt: pg.evaluate("d=>window.CIN&&CIN.tick(d)",dt)) 
    def foto(): tk(33.33); fn='%s/q%05d.png'%(pasta,n[0]); pg.screenshot(path=fn); Q.append(fn); n[0]+=1
    def espera(ms):
      for _ in range(round(ms/33.33)): foto()
    def rola(alvo,ms=1200):
      y0=pg.evaluate("window.__rol.scrollTop"); y1=pg.evaluate(alvo); N=round(ms/33.33)
      for k in range(N+1):
        t=k/N; e=1-(1-t)**3; pg.evaluate("y=>{const p=window.__rol;p.style.scrollBehavior='auto';p.scrollTop=y}",y0+(y1-y0)*e); foto()
    para=lambda sel,off: "(()=>{const p=window.__rol;const e=document.querySelector('%s');return Math.max(0,e.getBoundingClientRect().top-p.getBoundingClientRect().top+p.scrollTop-%d)})()"%(sel,off)
    espera(700)
    rola(para('.lx6 .lx-video',120)) if prop else rola(para('.lx6 .lx-video',120))
    espera(2500)
    if prop: pg.evaluate("CIN.aperta()")
    espera(1200)
    if prop: pg.evaluate("CIN.aperta()")
    espera(1800)
    rola(para('.lx-av-sec',24)); espera(900)
    b.close()
  with open(pasta+'/l.txt','w') as f:
    for fn in Q: f.write("file '%s'\nduration 0.033333\n"%fn)
    f.write("file '%s'\n"%Q[-1])
  out=pasta+'/v.mp4'; subprocess.run(['ffmpeg','-y','-loglevel','error','-f','concat','-safe','0','-i',pasta+'/l.txt','-vf','scale=780:1688,fps=30','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p',out],check=True); return out
FT='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
lab=lambda t,c: "pad=iw:ih+80:0:80:color=white,drawtext=fontfile=%s:text='%s':x=20:y=20:fontsize=36:fontcolor=%s"%(FT,t,c)
rm='rm' in sys.argv
a=grava(False,rm,'/tmp/vc-e-aprov'); p=grava(True,rm,'/tmp/vc-e-prop')
nome='esboco-21e-cinema'+('-reduzir-movimento' if rm else '')+'-celular.mp4'
fc="[0:v]%s[a];[1:v]%s[b];[a][b]hstack=inputs=2[v]"%(lab('APROVADO (foto no lugar)','#6b6763'),lab('PROPOSTA (cinema v2)' if not rm else 'PROPOSTA (reduzir movimento)','#8d3a69'))
subprocess.run(['ffmpeg','-y','-loglevel','error','-i',a,'-i',p,'-filter_complex',fc,'-map','[v]','-r','30','-c:v','libx264','-preset','veryfast','-crf','23','-pix_fmt','yuv420p','-movflags','+faststart',AQ+'/'+nome],check=True)
print(nome)
