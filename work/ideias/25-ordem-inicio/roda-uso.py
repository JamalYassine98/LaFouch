# IDEIAS 25b · "Para cada uso" com toque de REVISTA: HOJE × A (mosaico: Solar grande à esquerda, Leitura e Armações empilhadas) × B (Solar deitado em cima, duas embaixo) → esboco-25b-para-cada-uso.jpg
import sys,os; AQ=os.path.dirname(os.path.abspath(__file__)); sys.argv=['x']
src=open(AQ+'/roda.py').read(); src=src[:src.index('with sync_playwright() as pw:')]
src=src.replace("  pg.wait_for_timeout(1500)\n","  pg.wait_for_timeout(1500)\n  return foto(pg,b,out)\n")
exec(src)
def foto(pg,b,out):
  y=pg.evaluate("(()=>{const h=[...document.querySelectorAll('#home h2')].find(e=>/Para cada uso/.test(e.textContent));return h.getBoundingClientRect().top+scrollY})()")
  pg.evaluate(f'scrollTo(0,{y-90})'); pg.wait_for_timeout(700); pg.screenshot(path=out); b.close()
from PIL import Image,ImageDraw,ImageFont
with sync_playwright() as pw:
  pagina(pw,0,'/tmp/u0.png')
  for v in 'AB': D['uso']=v; pagina(pw,1,f'/tmp/u{v}.png')
Fo='/usr/share/fonts/opentype/inter/'; ft=ImageFont.truetype(Fo+'Inter-SemiBold.otf',30); fh=ImageFont.truetype(Fo+'Inter-SemiBold.otf',24); f=ImageFont.truetype(Fo+'Inter-Regular.otf',21)
ims=[Image.open(p).convert('RGB') for p in ('/tmp/u0.png','/tmp/uA.png','/tmp/uB.png')]; ims=[i.resize((i.width//2,i.height//2)) for i in ims]
G=32; W=G+3*(ims[0].width+G)
T='O 735 px de hoje tinha o toque de revista (uma foto grande e duas pequenas), só era alto demais; as 3 fotos iguais lado a lado viravam tabela. A · MOSAICO (recomendado): Solar grande à esquerda e Leitura e Armações empilhadas à direita — tamanhos diferentes, como página de revista, ~320 px. B · Solar deitado em cima e as duas embaixo — mais perto do de hoje, ~420 px. Nos dois: nome em Fraunces sobre a foto, sem flecha (dono 07:36), o grande em 28 e os pequenos em 18 (cabem sem quebrar).'
dm=ImageDraw.Draw(Image.new('RGB',(1,1))); ls=[];l=''
for w in T.split():
  if dm.textlength(l+' '+w,font=f)>W-2*G: ls.append(l); l=w
  else: l=(l+' '+w).strip()
ls.append(l)
o=Image.new('RGB',(W,116+ims[0].height+40+len(ls)*30+30),'white'); d=ImageDraw.Draw(o)
d.text((G,24),'Início · Para cada uso (celular) · HOJE × A × B',fill='#2A1F27',font=ft)
for k,(im,t) in enumerate(zip(ims,['HOJE (735 px)','A · mosaico (recomendo)','B · deitado + duas'])):
  x=G+k*(im.width+G); d.text((x,78),t,fill='#72656D' if k==0 else '#5A2443',font=fh); o.paste(im,(x,116)); d.rectangle((x,116,x+im.width-1,116+im.height-1),outline='#D9CDCA')
y=116+ims[0].height+28
for l in ls: d.text((G,y),l,fill='#2A1F27',font=f); y+=30
o.save(AQ+'/esboco-25b-para-cada-uso.jpg',quality=88); print(o.size)
