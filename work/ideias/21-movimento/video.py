# IDEIAS 21 · vídeo das camadas descendo do topo. ÚLTIMO APROVADO = metade direita do esboco-08k2-lado-celular.mp4 (08k2, 23/11) · PROPOSTA = camada-desce.js sobre o site do ar.
# Mesma sequência e tempos do 08k2: ☰, conta, busca, sacola; cada um abre (1,7 s) e fecha (1,1 s). Celular lado a lado.
import sys,os,base64,shutil,subprocess; sys.path.insert(0,'/home/claude/lafouch/work/ideias/18-inicio-inteiro'); import roda
from playwright.sync_api import sync_playwright
AQ=os.path.dirname(os.path.abspath(__file__)); RM='rm' in sys.argv
I='/home/claude/lafouch/work/ideias/18-inicio-inteiro'
FR=base64.b64encode(open('/home/claude/lafouch/work/stella/robos/argus/motor/letras/site/fraunces-latin-600-normal.woff2','rb').read()).decode()
F3=base64.b64encode(open(AQ+'/fraunces-latin-400-normal.woff2','rb').read()).decode()  # Fraunces 400 completa (@fontsource, OFL)
# sem a nuvem (não responde daqui) o Início não tem "Os mais pedidos": o esboço repete as Novidades (mesmas peças reais) só para o Início aprovado montar
PRE="""(()=>{const s=document.querySelectorAll('#home .hsh.hsh1'),g=document.querySelectorAll('#home .hg');if(s.length==1&&g.length){const a=s[0].cloneNode(true),b=g[0].cloneNode(true);g[0].after(a);a.after(b)}})()"""
TOPO="""(()=>{const s=document.createElement('style');s.textContent=`#bagbtn .badge{min-width:16px!important;width:auto!important;height:16px!important;padding:0 4px!important;font:500 10px/16px Inter,sans-serif!important;top:4px!important;right:2px!important;left:auto!important;background:#5A2443!important}
.logo{background:#5A2443!important;-webkit-mask:var(--logo) center/contain no-repeat;mask:var(--logo) center/contain no-repeat}
header svg *,.lxb svg *{stroke-width:1.2px;vector-effect:non-scaling-stroke}`;document.head.appendChild(s);
const bb=document.querySelector('#bagbtn');const sv=bb.querySelector('svg');if(sv)sv.outerHTML='<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" aria-hidden="true"><path d="M5 8h14l-1 12H6L5 8z"/><path d="M9 8V6.5a3 3 0 0 1 6 0V8"/></svg>';
const bd=bb.querySelector('.badge');if(bd)bd.textContent='2'})()"""
def grava(pasta):
  shutil.rmtree(pasta,ignore_errors=True); os.makedirs(pasta)
  with sync_playwright() as pw:
    b,pg=roda.abre(pw)
    if RM: pg.emulate_media(reduced_motion='reduce')
    # base = o Início APROVADO (atendente.js v94, com a esfera) + o topo aprovado (logo escuro, ícone de sacola, número só com peça — B1 v15/v18)
    pg.evaluate(PRE); pg.evaluate("s=>{try{eval(s)}catch(e){}}",open(I+'/atendente.js').read()); pg.wait_for_timeout(800)
    pg.evaluate("([f,g])=>{const s=document.createElement('style');s.textContent='@font-face{font-family:Fraunces;font-weight:500 700;src:url(data:font/woff2;base64,'+f+')}@font-face{font-family:Fraunces;font-weight:100 400;src:url(data:font/woff2;base64,'+g+')}';document.head.appendChild(s)}",[FR,F3])
    pg.evaluate(TOPO); pg.evaluate(roda.FORCA); pg.evaluate(open(AQ+'/camada-desce.js').read()); pg.wait_for_timeout(800)
    # quadro a quadro no tempo exato (30 qps): cada animação é pausada e posta no instante t — o vídeo não depende da velocidade do simulador
    Q=[]; n=[0]
    def foto(): fn='%s/q%05d.png'%(pasta,n[0]); pg.screenshot(path=fn); Q.append(fn); n[0]+=1
    def segura(ms):
      for _ in range(round(ms/33.33)): Q.append(Q[-1])
    def toca(sel,ms):
      antes=pg.evaluate("document.getAnimations().length"); pg.tap(sel)
      pg.evaluate("n=>{window.__an=document.getAnimations().slice(n);window.__an.forEach(a=>a.pause())}",antes)
      for k in range(round(ms/33.33)+1):
        pg.evaluate("t=>window.__an.forEach(a=>a.currentTime=t)",k*33.33); foto()
      pg.evaluate("window.__an.forEach(a=>a.finish())")
    foto(); segura(700)
    for sel in ('#mnb','#contabtn','#sbtn','#bagbtn'):
      toca(sel,1000); segura(700); toca('#bagbtn',1400); segura(400)
    b.close()
  with open(pasta+'/l.txt','w') as f:
    for fn in Q: f.write("file '%s'\nduration 0.033333\n"%fn)
    f.write("file '%s'\n"%Q[-1])
  out=pasta+'/v.mp4'; subprocess.run(['ffmpeg','-y','-loglevel','error','-f','concat','-safe','0','-i',pasta+'/l.txt','-vf','scale=780:1688,fps=30','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p',out],check=True); return out
FT='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
lab=lambda t,c: "pad=iw:ih+80:0:80:color=white,drawtext=fontfile=%s:text='%s':x=20:y=20:fontsize=40:fontcolor=%s"%(FT,t,c)
v=grava('/tmp/vc-desce'+('-rm' if RM else ''))
K=AQ+'/../08-menu-luxo/esboco-08k2-lado-celular.mp4'
nome='esboco-21a-camadas-descem'+('-reduzir-movimento' if RM else '')+'-celular.mp4'
fc="[0:v]crop=780:1688:780:80,%s,tpad=stop_mode=clone:stop_duration=3[a];[1:v]%s,tpad=stop_mode=clone:stop_duration=3[b];[a][b]hstack=inputs=2[v]"%(lab('ULTIMO APROVADO (08k2)','#6b6763'),lab('PROPOSTA (desce do topo)' if not RM else 'PROPOSTA (reduzir movimento)','#8d3a69'))
subprocess.run(['ffmpeg','-y','-loglevel','error','-i',K,'-i',v,'-filter_complex',fc,'-map','[v]','-r','30','-c:v','libx264','-preset','veryfast','-crf','23','-pix_fmt','yuv420p','-movflags','+faststart',AQ+'/'+nome],check=True)
print(nome)
