# ESBOCO 29/11 — prévia da Mesa com os retratos do Flow (recortados das folhas do dono), sem mexer no app: entram por cima, só na foto
import sys,base64,os;sys.argv=['x'];sys.path.insert(0,'/home/claude/lafouch/work/kit');sys.path.insert(0,'/home/claude/lafouch/work/argus/motor');import kit,esboco,esb
from playwright.sync_api import sync_playwright
R='/home/claude/lafouch/work/argus/esbocos/mesa-stella/retratos/'
IM={k:'data:image/jpeg;base64,'+base64.b64encode(open(R+f+'.jpg','rb').read()).decode() for k,f in (('argus','argus'),('titan','titan'),('semp','semp'),('luna','lulinet'),('mochi','laulinet'),('elia','elia'))}
COR={'argus':'#C9CED6','titan':'#B8975A','semp':'#D9A1B8','luna':'#E8E4DC','mochi':'#E7B4C3','elia':'#E6C98A'}
JS="""([IM,COR])=>{const ns='http://www.w3.org/2000/svg';const svg=document.querySelector('.msSvg');if(!svg)return 0;
 const defs=document.createElementNS(ns,'defs');svg.prepend(defs);
 svg.querySelectorAll('.msC').forEach(g=>{const k=g.dataset.id,c=g.querySelector('circle'),x=+c.getAttribute('cx'),y=+c.getAttribute('cy'),r=30;
  const cp=document.createElementNS(ns,'clipPath');cp.id='cp-'+k;const cc=document.createElementNS(ns,'circle');cc.setAttribute('cx',x);cc.setAttribute('cy',y);cc.setAttribute('r',r);cp.append(cc);defs.append(cp);
  const im=document.createElementNS(ns,'image');im.setAttribute('href',IM[k]);im.setAttribute('x',x-r);im.setAttribute('y',y-r);im.setAttribute('width',2*r);im.setAttribute('height',2*r);im.setAttribute('clip-path','url(#cp-'+k+')');
  c.setAttribute('r',r+2);c.style.fill='none';c.style.stroke=g.classList.contains('on')?COR[k]:'var(--line2,#333)';c.style.strokeWidth=g.classList.contains('on')?'1.5':'1';
  g.querySelector('.msLetra').remove();g.insertBefore(im,c);const t=g.querySelector('.msNome');t.setAttribute('y',+t.getAttribute('y')+(k==='argus'?-8:8));});
 svg.querySelectorAll('.msFio').forEach(l=>l.style.opacity='.35');return 1}"""
JAN="""([IM,k])=>{const h=document.querySelector('.ljJn .ljHd');if(!h)return 0;const i=document.createElement('img');i.src=IM[k];i.style.cssText='width:40px;height:40px;border-radius:50%;object-fit:cover;margin-right:12px;flex:none';h.style.alignItems='center';h.prepend(i);return 1}"""
with sync_playwright() as pw:
  esboco.serve(esboco.prepara('mesa-stella'),8802)
  for esc in (True,False):
    t='escuro' if esc else 'claro'
    b,pg,E=esb.abre(pw,8802,esc,[('t','Stella ·')]);print(pg.evaluate(JS,[IM,COR]));pg.wait_for_timeout(400)
    pg.add_style_tag(content='#mainnav,.tabbar,nav{visibility:hidden}');pg.screenshot(path='/tmp/eb/ret_mesa_%s.png'%t);b.close()
    for k in ('titan','elia','argus'):
      b,pg,E=esb.abre(pw,8802,esc,[('t','Stella ·'),('seat',k)]);pg.evaluate(JS,[IM,COR]);print(pg.evaluate(JAN,[IM,k]));pg.wait_for_timeout(300)
      pg.screenshot(path='/tmp/eb/ret_%s_%s.png'%(k,t));b.close()
