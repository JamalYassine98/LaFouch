# IDEIAS 22 · catálogo: fotos HOJE e PROPOSTA (começo e mais abaixo) → esboco-22a-catalogo-celular.jpg
import sys,base64; AQ='/home/claude/lafouch/work/ideias/22-padrao-telas'; M='/home/claude/lafouch/work/ideias/21-movimento'; I='/home/claude/lafouch/work/ideias/18-inicio-inteiro'; sys.path.insert(0,I); import roda
h=open(M+'/video.py').read(); h=h[h.index('FR=base64'):h.index('def grava')]; RM=False; AQ0=AQ; AQ=M; exec(h); AQ=AQ0
AT=open(I+'/atendente.js').read(); AT=AT[AT.find("\n(()=>{const st=document.createElement('style')"):]
from playwright.sync_api import sync_playwright
def fotos(prop,pre):
  with sync_playwright() as pw:
    b,pg=roda.abre(pw); pg.goto('http://localhost:8811/catalogo.html?kit=1'); pg.wait_for_timeout(3000)
    if prop:
      pg.evaluate("([f,g])=>{const s=document.createElement('style');s.textContent='@font-face{font-family:Fraunces;font-weight:500 700;src:url(data:font/woff2;base64,'+f+')}@font-face{font-family:Fraunces;font-weight:100 400;src:url(data:font/woff2;base64,'+g+')}';document.head.appendChild(s)}",[FR,F3])
      pg.evaluate(TOPO); pg.evaluate(open(M+'/camada-desce.js').read()); pg.evaluate("s=>{try{eval(s)}catch(e){}}",AT); pg.evaluate(open(AQ+'/catalogo.js').read())
    pg.evaluate(roda.FORCA); pg.wait_for_timeout(900); pg.screenshot(path=pre+'-1.png')
    pg.evaluate("(()=>{const e=document.querySelector('#vscr')||document.scrollingElement;e.scrollTop=700})()"); pg.wait_for_timeout(700); pg.screenshot(path=pre+'-2.png'); b.close()
import os
if 'so-monta' not in sys.argv: fotos(False,'/tmp/inv/catH'); fotos(True,'/tmp/inv/catP')
from PIL import Image, ImageDraw, ImageFont
F='/usr/share/fonts/opentype/inter/'; fb=ImageFont.truetype(F+'Inter-SemiBold.otf',30); ft=ImageFont.truetype(F+'Inter-SemiBold.otf',38); f=ImageFont.truetype(F+'Inter-Regular.otf',24)
ims=[Image.open(p).resize((390,844)) for p in ['/tmp/inv/catH-1.png','/tmp/inv/catP-1.png','/tmp/inv/catH-2.png','/tmp/inv/catP-2.png']]
W=48+4*(390+24)+24; o=Image.new('RGB',(W,844+260),'white'); d=ImageDraw.Draw(o); d.text((48,28),'Catálogo · celular · HOJE × PROPOSTA (começo e mais abaixo)',fill='#2a1f27',font=ft)
x=48
for i,(t,c) in enumerate([('HOJE','#2a1f27'),('PROPOSTA','#5A2443'),('HOJE','#2a1f27'),('PROPOSTA','#5A2443')]):
  d.text((x,96),t,fill=c,font=fb); o.paste(ims[i],(x,140)); d.rectangle((x,140,x+389,983),outline='#e0d5d2'); x+=414
T='Aplicado: topo aprovado · fundo papel · ‹ Início e Filtros › no vinho profundo · abas cinza com a ativa sublinhada no vinho · cartão = folha do Início v51 (nome do Semp + "Cor · preço") · sem coração (dono 16:39) · sem UV400 · bolinhas só com 2+ cores · foto pousada na folha · esfera da atendente. Nomes do Semp que faltavam = provisórios.'
y=1004; l=''
for p in T.split():
  if d.textlength(l+' '+p,font=f)>W-96: d.text((48,y),l,fill='#2a1f27',font=f); y+=34; l=p
  else: l=(l+' '+p).strip()
d.text((48,y),l,fill='#2a1f27',font=f)
o.save(AQ+'/esboco-22a-catalogo-celular.jpg',quality=90); print(o.size)
