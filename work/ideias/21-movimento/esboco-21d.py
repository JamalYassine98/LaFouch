# IDEIAS 21d · tudo junto (revista, ambiente, peça, menu, logo) com o fundo B — dono 29/11 15:59 "então tudo fica equilibrado?"
from PIL import Image, ImageDraw, ImageFont
F='/usr/share/fonts/opentype/inter/'
fb=ImageFont.truetype(F+'Inter-SemiBold.otf',26); f=ImageFont.truetype(F+'Inter-Regular.otf',22); ft=ImageFont.truetype(F+'Inter-SemiBold.otf',36)
telas=[('Revista · capa','/tmp/inv/home-aprov.png'),('Ambiente · peça','/tmp/inv/oB-0.png'),('Menu · papel claro','/tmp/inv/oB-2.png'),('Sacola · papel claro','/tmp/inv/oS-2.png')]
W=48+4*(330+32)+20; o=Image.new('RGB',(W,1500),'#ffffff'); d=ImageDraw.Draw(o)
d.text((48,30),'Tudo junto: revista, ambiente, peça, menu e logo · celular (fundo B)',fill='#2a1f27',font=ft)
x=48
for t,p in telas:
  im=Image.open(p).resize((330,714)); d.text((x,96),t,fill='#2a1f27',font=fb); o.paste(im,(x,140)); d.rectangle((x,140,x+329,853),outline='#e0d5d2'); x+=362
sx=48+3*362; d.rounded_rectangle((sx+6,140+148,sx+92,140+340),radius=14,outline='#b3261e',width=4); d.ellipse((sx+70,140+128,sx+106,140+164),fill='#b3261e'); d.text((sx+82,140+130),'1',fill='white',font=fb)
y=890; d.text((48,y),'Uma família de cor: o mesmo matiz quente, só muda a claridade · contraste medido',fill='#2a1f27',font=fb); y+=48
sw=[('#F4EEEC','papel · olhar',''),('#F9F6F5','papel claro · usar',''),('#2A1F27','tinta · texto','13,8:1 no papel'),('#72656D','cinza · texto pequeno','4,8:1 no papel'),('#5A2443','vinho · logo e ação','10,3:1 no papel'),('#943D6F','cor oficial','estojo, flanela, sacola')]
xx=48
for c,n,k in sw:
  d.rectangle((xx,y,xx+200,y+100),fill=c,outline='#e0d5d2'); d.text((xx,y+110),c,fill='#2a1f27',font=fb); d.text((xx,y+144),n,fill='#2a1f27',font=f); d.text((xx,y+172),k,fill='#72656D',font=f); xx+=236
y+=230
for t in ['Equilibrado: papel, papel claro, tinta, cinza e vinho são da mesma família quente; o logo e os botões no vinho profundo; as fotos do Semp no ambiente B ponte também são quentes.',
          '1 · Um toque que falta: as fotos de catálogo ainda chegam com caixa BRANCA (fria) na sacola, na busca e nos cartões. A regra já aprovada no B1 v21 (recorte pelo contorno, uma vez, ao subir a foto) passa a valer em todo lugar: a peça pousa direto no papel.',
          '2 · O cinza dos textos pequenos passa para #72656D (o de hoje, #7D6F77, dá 4,1:1 no papel, abaixo do mínimo 4,5).']:
  linha=''
  for p in t.split():
    if d.textlength(linha+' '+p,font=f)>W-110: d.text((48,y),linha,fill='#2a1f27',font=f); y+=30; linha=p
    else: linha=(linha+' '+p).strip()
  d.text((48,y),linha,fill='#2a1f27',font=f); y+=44
o=o.crop((0,0,W,y+16)); o.save('esboco-21d-tudo-junto.jpg',quality=90); print(o.size)
