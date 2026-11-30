# IDEIAS 22 · sacola → entrega → pagamento: fotos HOJE e PROPOSTA (sacola.js) → esboco-22b-sacola-pagamento-celular.jpg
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
    pg=c.new_page(); pg.goto('http://localhost:8811/?kit=1&ref=SL2290'); pg.wait_for_timeout(3000)
    if prop:
      pg.evaluate("([f,g])=>{const s=document.createElement('style');s.textContent='@font-face{font-family:Fraunces;font-weight:500 700;src:url(data:font/woff2;base64,'+f+')}@font-face{font-family:Fraunces;font-weight:100 400;src:url(data:font/woff2;base64,'+g+')}';document.head.appendChild(s)}",[FR,F3])
      pg.evaluate(TOPO); pg.evaluate(open(M+'/camada-desce.js').read()); pg.evaluate("s=>{try{eval(s)}catch(e){}}",AT); pg.evaluate(open(AQ+'/sacola.js').read())
      pg.evaluate("(()=>{const bd=document.querySelector('#bagbtn .badge');if(bd)bd.textContent='1'})()")
    pg.evaluate(roda.FORCA)
    clica(pg,'^Comprar'); pg.wait_for_timeout(1200); clica(pg,'Finalizar compra'); shot(pg,pre+'-1.png')
    clica(pg,'Prosseguir com o pagamento'); shot(pg,pre+'-2.png')
    clica(pg,'^\\s*Delivery'); pg.wait_for_timeout(500); clica(pg,'PedidosYa'); shot(pg,pre+'-3.png',True)
    clica(pg,'Forma de pagamento|Escolher o pagamento'); pg.wait_for_timeout(700); clica(pg,'^PIX'); shot(pg,pre+'-4.png',True)
    b.close()
if 'so-monta' not in sys.argv:
  if 'so-prop' not in sys.argv: grava(False,'/tmp/inv/sH')
  grava(True,'/tmp/inv/sP')
from PIL import Image, ImageDraw, ImageFont
F='/usr/share/fonts/opentype/inter/'; fb=ImageFont.truetype(F+'Inter-SemiBold.otf',28); ft=ImageFont.truetype(F+'Inter-SemiBold.otf',36); f=ImageFont.truetype(F+'Inter-Regular.otf',23)
tit=['Sacola','Entrega','Entrega · Delivery','Pagamento · PIX']
k=0.5; cols=[]
for i in range(4):
  a=Image.open(f'/tmp/inv/sH-{i+1}.png'); p=Image.open(f'/tmp/inv/sP-{i+1}.png'); cols.append((a.resize((int(a.width*k),int(a.height*k))),p.resize((int(p.width*k),int(p.height*k)))))
W=48+sum(a.width+p.width+16+40 for a,p in cols); Hh=max(max(a.height,p.height) for a,p in cols)
o=Image.new('RGB',(W,Hh+260),'white'); d=ImageDraw.Draw(o); d.text((48,26),'Sacola → Entrega → Pagamento · celular · em cada etapa: HOJE (esquerda) × PROPOSTA (direita)',fill='#2a1f27',font=ft)
x=48
for t,(a,p) in zip(tit,cols):
  d.text((x,84),t,fill='#2a1f27',font=fb); d.text((x,118),'HOJE',fill='#72656D',font=f); d.text((x+a.width+16,118),'PROPOSTA',fill='#5A2443',font=f)
  o.paste(a,(x,150)); o.paste(p,(x+a.width+16,150)); d.rectangle((x,150,x+a.width-1,150+a.height-1),outline='#e0d5d2'); d.rectangle((x+a.width+16,150,x+a.width+16+p.width-1,150+p.height-1),outline='#e0d5d2'); x+=a.width+p.width+16+40
T='Aplicado: topo aprovado · papel claro nas etapas (de usar) · "Sua sacola" em Fraunces · etapas em texto (Sacola · Entrega · Pagamento) · linha de peça padrão com o nome do Semp, sem caixa e sem verde · "Remover" em texto · barra do total sem sombra · botões cheios no vinho profundo em caixa alta · "‹ etapa anterior" · Retirar/Delivery = escolha de dois lados · endereço, transportadoras e pagamento em linhas finas com ✓ · campos em linhas finas · PIX em preto (manual da marca Pix) · a esfera da atendente SAI da sacola e do pagamento (foco na compra; ela cobria o botão principal). O preço diferente (R$ 95 × R$ 125) continua: é conserto por dentro da SITE.'
y=150+Hh+24; l=''
for w in T.split():
  if d.textlength(l+' '+w,font=f)>W-96: d.text((48,y),l,fill='#2a1f27',font=f); y+=32; l=w
  else: l=(l+' '+w).strip()
d.text((48,y),l,fill='#2a1f27',font=f); o=o.crop((0,0,W,y+48))
o.save(AQ+'/esboco-22b-sacola-pagamento-celular.jpg',quality=90); print(o.size)
