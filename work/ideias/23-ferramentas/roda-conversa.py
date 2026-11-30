# IDEIAS 23 · fotos das 5 etapas da conversa (conversa.html) → esboco-23b-conversa-lana.jpg
import os; AQ=os.path.dirname(os.path.abspath(__file__))
from playwright.sync_api import sync_playwright
from PIL import Image, ImageDraw, ImageFont
with sync_playwright() as pw:
  b=pw.chromium.launch(args=['--allow-file-access-from-files']); pg=b.new_page(viewport={'width':390,'height':844},device_scale_factor=2)
  for t in range(1,6):
    pg.goto('file://'+AQ+'/conversa.html?t=%d'%t); pg.wait_for_timeout(700); pg.screenshot(path='/tmp/cv%d.png'%t)
  b.close()
F='/usr/share/fonts/opentype/inter/'; ft=ImageFont.truetype(F+'Inter-SemiBold.otf',36); fh=ImageFont.truetype(F+'Inter-SemiBold.otf',26); f=ImageFont.truetype(F+'Inter-Regular.otf',22)
tit=['1 · Chegada','2 · Idade','3 · Preparar','4 · Medida','5 · Resultado']
ims=[Image.open('/tmp/cv%d.png'%t) for t in range(1,6)]; ims=[i.resize((i.width//2,i.height//2)) for i in ims]
G=32; W=G+5*(390+G); o=Image.new('RGB',(W,844+300),'white'); d=ImageDraw.Draw(o)
d.text((G,24),'A conversa da Lana na tela · celular · roteiro aprovado + fluidez (esboço)',fill='#2a1f27',font=ft)
for k,i in enumerate(ims):
  x=G+k*(390+G); d.text((x,84),tit[k],fill='#2a1f27',font=fh); o.paste(i,(x,124)); d.rectangle((x,124,x+389,124+843),outline='#e0d5d2')
y=124+844+28
for l in ['Texto 18–20 e botões de 56 px para o público de mais idade · fala da Lana sempre em legenda · "Etapa 1 de 4" em texto (sai as 16 bolinhas) ·',
          'falar é o caminho principal, os botões ficam como plano B · o quadro do consultório com a lente em cima · a Lana atual é só marcador de lugar.']:
  d.text((G,y),l,fill='#2a1f27',font=f); y+=32
o=o.crop((0,0,W,y+24)); o.save(AQ+'/esboco-23b-conversa-lana.jpg',quality=90); print(o.size)
