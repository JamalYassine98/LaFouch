import sys;from PIL import Image,ImageDraw,ImageFont
F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',26);f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',20)
def junta(id_,titulo,crop,saida,notas):
  ims=[];W=420
  for t in ('escuro','claro'):
    for n in ('hoje','proposta'):
      im=Image.open('/tmp/eb/%s_%s_%s.png'%(id_,n,t)).convert('RGB')
      y0,y1=crop if crop else (0,im.size[1])
      im=im.crop((0,y0,im.size[0],min(y1,im.size[1])));im=im.resize((W,int(im.size[1]*W/im.size[0])))
      ims.append(('HOJE (v641)' if n=='hoje' else 'PROPOSTA','%s'%t,im))
  H=max(i.size[1] for *_,i in ims);S=Image.new('RGB',(24+len(ims)*(W+24),110+H+40+34*len(notas)),(246,244,241));d=ImageDraw.Draw(S)
  d.text((24,20),titulo,font=F,fill=(30,20,26));x=24
  for a,b,i in ims:
    d.text((x,62),a,font=f,fill=(148,61,111) if a=='PROPOSTA' else (90,90,90));d.text((x,84),b,font=f,fill=(120,120,120));S.paste(i,(x,110));x+=W+24
  y=110+H+24
  for n in notas: d.text((24,y),n,font=f,fill=(30,20,26));y+=34
  S.save(saida,quality=88);print(saida,S.size)
