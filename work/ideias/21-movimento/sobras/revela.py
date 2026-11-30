# IDEIAS 21 · sobras do mapa do movimento (itens 6 e 10): no Início aprovado, cada BLOCO entra uma vez quando aparece
# (opacidade + sobe 8 px, 420 ms, a curva única) e cada FOTO surge da miniatura borrada para a nítida no lugar já reservado.
# Rolagem simulada quadro a quadro (30 q/s) → ../esboco-21g-revelar-ao-rolar.mp4
import sys,os,subprocess,shutil,base64; AQ=os.path.dirname(os.path.abspath(__file__))
I='/home/claude/lafouch/work/ideias/18-inicio-inteiro'; M='/home/claude/lafouch/work/ideias/21-movimento'; sys.path.insert(0,I); import roda
h=open(M+'/video.py').read(); AQ0=AQ; AQ=M; exec(h[h.index('FR=base64'):h.index('def grava')]); exec(h[h.index('PRE='):h.index('\n',h.index('PRE='))]); AQ=AQ0
from playwright.sync_api import sync_playwright
JS=r"""(()=>{const bz=(x1,y1,x2,y2)=>x=>{let lo=0,hi=1,t=.5;for(let i=0;i<40;i++){t=(lo+hi)/2;const xt=3*(1-t)**2*t*x1+3*(1-t)*t*t*x2+t**3;if(xt<x)lo=t;else hi=t}return 3*(1-t)**2*t*y1+3*(1-t)*t*t*y2+t**3};
const E=bz(.165,.84,.44,1),cl=x=>Math.max(0,Math.min(1,x));
const home=document.querySelector('#home')||document.querySelector('main');const B=[...home.children].filter(e=>e.getClientRects().length&&e.offsetHeight>40);
const IM=[...home.querySelectorAll('img')].filter(e=>e.getClientRects().length&&e.offsetWidth>60);
const ent=new Map();const V=innerHeight;
B.forEach(b=>{if(b.getBoundingClientRect().top<V*0.92)ent.set(b,-9)});IM.forEach(m=>{if(m.getBoundingClientRect().top<V*0.92)ent.set(m,-9)});
const Y1=Math.min(document.scrollingElement.scrollHeight-V,2600);
window.RF=t=>{/* rola devagar de 0,8 s a 6,8 s, como um dedo que lê */const p=cl((t-0.8)/6.0),y=Y1*(p<.5?2*p*p:1-Math.pow(-2*p+2,2)/2);scrollTo(0,y);
  for(const b of B){if(!ent.has(b)&&b.getBoundingClientRect().top<V*0.92)ent.set(b,t);const t0=ent.get(b);const q=t0==null?0:t0<0?1:E(cl((t-t0)/0.42));b.style.opacity=q.toFixed(3);b.style.transform='translateY('+((1-q)*8).toFixed(2)+'px)'}
  for(const m of IM){if(!ent.has(m)&&m.getBoundingClientRect().top<V*0.92)ent.set(m,t);const t0=ent.get(m);const q=t0==null?0:t0<0?1:E(cl((t-t0)/0.42));m.style.filter='blur('+((1-q)*10).toFixed(2)+'px)'}};
RF(0);return [B.length,IM.length,Y1]})()"""
D='/tmp/rev'; shutil.rmtree(D,ignore_errors=True); os.makedirs(D)
with sync_playwright() as pw:
  b,pg=roda.abre(pw); pg.evaluate(PRE); AT=open(I+'/atendente.js').read(); i=AT.find("\n(()=>{const st=document.createElement('style')"); pg.evaluate("s=>{try{eval(s)}catch(e){}}",AT[:i]); pg.evaluate("s=>{try{eval(s)}catch(e){}}",AT[i:]); pg.wait_for_timeout(800)
  pg.evaluate("([f,g])=>{const s=document.createElement('style');s.textContent='@font-face{font-family:Fraunces;font-weight:500 700;src:url(data:font/woff2;base64,'+f+')}@font-face{font-family:Fraunces;font-weight:100 400;src:url(data:font/woff2;base64,'+g+')}';document.head.appendChild(s)}",[FR,F3])
  pg.evaluate(TOPO); pg.evaluate(roda.FORCA)
  pg.evaluate("(()=>{const t=document.querySelectorAll('#home .hsh.hsh1');if(t[1]){const h=t[1].querySelector('h2,.h2');if(h)h.textContent='Os mais pedidos'}})()")
  for y in range(0,5000,500): pg.evaluate(f'scrollTo(0,{y})'); pg.wait_for_timeout(60)
  pg.evaluate('scrollTo(0,0)'); pg.wait_for_timeout(500); pg.evaluate("document.documentElement.style.scrollBehavior='auto'")
  print(pg.evaluate(JS))
  for k in range(int(7.6*30)): pg.evaluate('RF(%f)'%(k/30)); pg.screenshot(path=D+'/%05d.png'%k)
  b.close()
out=os.path.join(AQ,'..','esboco-21g-revelar-ao-rolar.mp4')
subprocess.run(['ffmpeg','-y','-loglevel','error','-framerate','30','-i',D+'/%05d.png','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-movflags','+faststart',out],check=True); print(os.path.getsize(out))
