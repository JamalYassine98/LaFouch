# IDEIAS 22 · Sair da conta A (embaixo) × B (à direita), Google conectado → esboco-22d-sair-da-conta.jpg
import sys,os,base64; AQ='/home/claude/lafouch/work/ideias/22-padrao-telas'; M='/home/claude/lafouch/work/ideias/21-movimento'; I='/home/claude/lafouch/work/ideias/18-inicio-inteiro'
sys.path.insert(0,'/home/claude/lafouch/work/kit'); import kit; sys.path.insert(0,I); import roda
h=open(M+'/video.py').read(); h=h[h.index('FR=base64'):h.index('def grava')]; RM=False; AQ0=AQ; AQ=M; exec(h); AQ=AQ0
AT=open(I+'/atendente.js').read(); AT=AT[AT.find("\n(()=>{const st=document.createElement('style')"):]
from playwright.sync_api import sync_playwright
ROL="(()=>{let m=null,d=0;for(const e of document.querySelectorAll('#layer *, .scrim, .scrim *')){const k=getComputedStyle(e).overflowY;if(!/auto|scroll/.test(k))continue;const x=e.scrollHeight;if(e.offsetParent&&x>d){d=x;m=e}}return d})()"
def clica(pg,rx): return pg.evaluate("rx=>{const b=[...document.querySelectorAll('button,a')].filter(b=>b.offsetParent&&new RegExp(rx,'i').test(b.innerText||''));if(!b.length)return 'nao';b[b.length-1].click();return 'ok'}",rx)
def shot(pg,nome,toda=False):
  pg.wait_for_timeout(900)
  if toda:
    h=pg.evaluate(ROL); pg.set_viewport_size({'width':390,'height':max(844,min(int(h)+90,3200))}); pg.wait_for_timeout(500)
  pg.screenshot(path=nome); pg.set_viewport_size({'width':390,'height':844}); pg.wait_for_timeout(300)
def grava(prop,pre):
  with sync_playwright() as pw:
    kit.prep_site(); kit.serve(kit.SITE,kit.PS)
    b,c=kit.ctx(pw); c.add_init_script("localStorage.setItem('lf_lang','pt');localStorage.setItem('lf_conta',%r);localStorage.setItem('lf_auth',%r);try{sessionStorage.setItem('lf_ni','1')}catch(e){}"%(kit.CONTA,kit.AUTH))
    pg=c.new_page(); pg.goto('http://localhost:8811/?kit=1'); pg.wait_for_timeout(2500)
    if prop:
      pg.evaluate("([f,g])=>{const s=document.createElement('style');s.textContent='@font-face{font-family:Fraunces;font-weight:500 700;src:url(data:font/woff2;base64,'+f+')}@font-face{font-family:Fraunces;font-weight:100 400;src:url(data:font/woff2;base64,'+g+')}';document.head.appendChild(s)}",[FR,F3])
      pg.evaluate(TOPO); pg.evaluate("(()=>{const s=document.createElement('style');s.textContent='.top{background:#F9F6F5!important}html:has(.scrim.acc) a.wa,html:has(.scrim.acc) .lfat{display:none!important}';document.head.appendChild(s)})()")
      pg.evaluate(FLAG); pg.evaluate(open(AQ+'/conta.js').read()); pg.evaluate("(()=>{const bd=document.querySelector('#bagbtn .badge');document.querySelectorAll('#bagbtn .badge,#bagbtn [class*=badge],#bagbtn b,#bagbtn span').forEach(e=>{if(/^\\d+$/.test(e.textContent.trim()))e.style.display='none'})})()")
    pg.evaluate(roda.FORCA); pg.click('#contabtn'); shot(pg,pre+'.png',True)
    b.close()
V=[('baixo','maria.gonzalez@gmail.com','A · Sair embaixo'),('direita','maria.gonzalez@gmail.com','B · Sair à direita')]
if 'so-monta' not in sys.argv:
  for n,(sa,go,_) in enumerate(V):
    TOPO2=TOPO
    import builtins
    def g2(prop,pre,sa=sa,go=go):
      pass
    globals()['FLAG']="window.__lxaSemCartao=1;window.__lxaSair=%r;window.__lxaGoogle=%r"%(sa,go)
    grava(True,'/tmp/inv/sair-%d'%n)
from PIL import Image, ImageDraw, ImageFont
F='/usr/share/fonts/opentype/inter/'; fb=ImageFont.truetype(F+'Inter-SemiBold.otf',26); ft=ImageFont.truetype(F+'Inter-SemiBold.otf',34); f=ImageFont.truetype(F+'Inter-Regular.otf',22)
ims=[Image.open('/tmp/inv/sair-%d.png'%n) for n in range(len(V))]; ims=[i.resize((i.width//2,i.height//2)) for i in ims]; Hh=max(i.height for i in ims)
W=48+len(ims)*(390+40); o=Image.new('RGB',(W+520,Hh+260),'white'); d=ImageDraw.Draw(o)
d.text((48,26),'Sair da conta com o Google conectado · celular',fill='#2a1f27',font=ft)
for n,im in enumerate(ims):
  x=48+n*430; d.text((x,90),V[n][2],fill='#5A2443' if n==1 else '#2a1f27',font=fb); o.paste(im,(x,135)); d.rectangle((x,135,x+im.width-1,135+im.height-1),outline='#e0d5d2')
import re
zx=W; d.text((zx,90),'Zoom no bloco da conta',fill='#2a1f27',font=fb); zy=135
for n,im in enumerate(ims):
  z=im.crop((0,int(im.height*0.66),im.width,int(im.height*0.66)+190)).resize((468,int(190*1.2)))
  d.text((zx,zy),V[n][2],fill='#72656D',font=f); o.paste(z,(zx,zy+32)); d.rectangle((zx,zy+32,zx+467,zy+32+z.height-1),outline='#e0d5d2'); zy+=z.height+80
y=135+Hh+30
for l in ['Recomendo B: "Sair" fica na mesma linha da conta que ele encerra, à direita, onde o polegar alcança.','Em B, o "Sair da conta" vira só "Sair": a linha já diz de qual conta é.']:
  d.text((48,y),l,fill='#2a1f27',font=f); y+=32
o.save(AQ+'/esboco-22d-sair-da-conta.jpg',quality=90); print(o.size)
