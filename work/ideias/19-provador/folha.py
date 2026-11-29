import sys
from PIL import Image, ImageDraw, ImageFont
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',26); fb=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',30)
def ph(p,h=1500):
    im=Image.open(p).convert('RGB'); return im.resize((int(im.width*h/im.height),h))
def folha(out,titulo,hoje,prop,comp):
    H=[(ph(p),t) for p,t in hoje]; P=[(ph(p),t) for p,t in prop]; w=(H+P)[0][0].width
    n=len(H)+len(P); W=48+n*(w+32)+40+820
    o=Image.new('RGB',(W,1500+260),'#e6dedb'); d=ImageDraw.Draw(o)
    d.text((48,30),titulo,fill='#2a1f27',font=fb)
    d.text((48,90),'HOJE',fill='#2a1f27',font=fb); d.text((48+len(H)*(w+32),90),'PROPOSTA',fill='#943d6f',font=fb)
    for i,(im,t) in enumerate(H+P):
        x=48+i*(w+32); o.paste(im,(x,150)); d.text((x,150+1500+16),t,fill='#2a1f27',font=f)
    x=48+n*(w+32)+20; y=150; d.text((x,y),'Comparador Hoje × Proposta',fill='#2a1f27',font=fb); y+=56
    for t in comp: d.text((x,y),t,fill='#2a1f27',font=f); y+=42
    o.save(out,quality=88); print(out,o.size)
