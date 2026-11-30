# IDEIAS 25c · ficha de foto do Semp sobre o Início aprovado (mosaico A + Feminino|Masculino sem flecha) → esboco-25c-ficha-de-foto.jpg
import sys,os; AQ=os.path.dirname(os.path.abspath(__file__))
src=open(AQ+'/roda.py').read(); src=src[:src.index('with sync_playwright() as pw:')]
src=src.replace("  pg.wait_for_timeout(1500)\n","  pg.wait_for_timeout(1500)\n  return foto(pg,b,out)\n")
exec(src)
def foto(pg,b,out):
  pg.add_script_tag(content=open(AQ+'/guia.js').read()); pg.evaluate("LXGUIA()")
  r=[]
  for sel in ["[...document.querySelectorAll('#home h2')].find(e=>/Para cada uso/.test(e.textContent))","document.querySelector('#home .lfx-gen')"]:
    y=pg.evaluate("(()=>{const e="+sel+";return e.getBoundingClientRect().top+scrollY})()"); pg.evaluate(f'scrollTo(0,{y-90})'); pg.wait_for_timeout(700)
    p=out.replace('.png',f'-{len(r)}.png'); pg.screenshot(path=p,clip={'x':0,'y':60,'width':390,'height':440 if not r else 330}); r.append(p)
  b.close(); return r
from PIL import Image,ImageDraw,ImageFont
with sync_playwright() as pw: fs=pagina(pw,1,'/tmp/g.png')
Fo='/usr/share/fonts/opentype/inter/'; ft=ImageFont.truetype(Fo+'Inter-SemiBold.otf',30); fh=ImageFont.truetype(Fo+'Inter-SemiBold.otf',24); f=ImageFont.truetype(Fo+'Inter-Regular.otf',21)
ims=[Image.open(p).convert('RGB') for p in fs]
G=32; W=G+ims[0].width+G+560+G
T=['FICHA DE FOTO — uma só para as 5 fotos (3 do Para cada uso + Feminino e Masculino): vertical 3:4, 1800 × 2400.',
 'Tracejado = onde ficam o ROSTO e os ÓCULOS (do terço de cima até o meio).',
 'Listrado = o terço de baixo: o nome em Fraunces e o véu escuro moram ali — fundo calmo, sem detalhe importante.',
 'As caixas pequenas do mosaico têm ~117 px de largura no celular: a foto precisa ser BEM FECHADA (rosto e óculos enchendo o quadro); de longe vira borrão.',
 'Mesma luz quente de cima à esquerda das outras fotos do Início; uma peça por foto, que exista no catálogo daquele uso.',
 'As fotos de hoje que NÃO passariam: Solar (rosto cortado no nariz, óculos embaixo do tracejado) e Armações (homem de longe, contra a luz).',
 'Já com a flecha tirada do Feminino | Masculino (dono 08:33).']
ims=[i.resize((i.width//2,i.height//2)) for i in ims]
W=G+ims[0].width+G+520+G; tx=G+ims[0].width+G
dm=ImageDraw.Draw(Image.new('RGB',(1,1))); blocos=[]
for t in T:
  ls=[];l=''
  for w in t.split():
    if dm.textlength(l+' '+w,font=f)>W-tx-G: ls.append(l); l=w
    else: l=(l+' '+w).strip()
  blocos.append(ls+[l])
Ht=116+sum(len(b)*28+16 for b in blocos); Hi=116+sum(i.height+G for i in ims)
o=Image.new('RGB',(W,max(Ht,Hi)+24),'white'); d=ImageDraw.Draw(o)
d.text((G,24),'Início · ficha de foto para o Semp (celular)',fill='#2A1F27',font=ft)
d.text((G,74),'PROPOSTA aprovada (mosaico A + Feminino | Masculino) com a guia por cima',fill='#5A2443',font=fh)
y=116
for im in ims: o.paste(im,(G,y)); d.rectangle((G,y,G+im.width-1,y+im.height-1),outline='#D9CDCA'); y+=im.height+G
y=116
for b in blocos:
  for l in b: d.text((tx,y),l,fill='#2A1F27',font=f); y+=28
  y+=16
o.save(AQ+'/esboco-25c-ficha-de-foto.jpg',quality=88); print(o.size)
