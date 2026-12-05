# IDEIAS 27 · imagem do selo do Argus como ele é hoje (motor/selo.py): o arquivo que a rodada completa grava + as 3 respostas do selo.py
from PIL import Image,ImageDraw,ImageFont
Fo='/usr/share/fonts/opentype/inter/'; M='/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf'
ft=ImageFont.truetype(Fo+'Inter-SemiBold.otf',34); fb=ImageFont.truetype(Fo+'Inter-SemiBold.otf',24); f=ImageFont.truetype(Fo+'Inter-Regular.otf',22); fm=ImageFont.truetype(M,21); fs=ImageFont.truetype(Fo+'Inter-Regular.otf',18)
W,H=1560,1100; o=Image.new('RGB',(W,H),'#F9F6F5'); d=ImageDraw.Draw(o)
d.text((48,40),'O selo do Argus — como ele é hoje',fill='#2A1F27',font=ft)
d.text((48,92),'Ilustração do arquivo real (work/stella/robos/argus/selos/app.json). Hoje NENHUM selo existe: nem app nem site passaram a rodada completa.',fill='#72656D',font=f)
# 1 o arquivo
d.text((48,160),'1 · O ARQUIVO QUE A RODADA COMPLETA GRAVA (só com 0 falhas e autoprova ok)',fill='#5A2443',font=fb)
d.rounded_rectangle((48,204,820,470),12,fill='#1E1A1D'); y=228
for l in ['{','  "setor":  "app",','  "commit": "1cbbfe8e4a…",     ← vale só para ESTE commit','  "data":   "2026-11-30 09:20",','  "resumo": "completa · 0 falhas"','}']:
  d.text((76,y),l,fill='#F4EEEC',font=fm); y+=38
# selo visual
cx,cy=1160,338; d.ellipse((cx-150,cy-150,cx+150,cy+150),outline='#5A2443',width=6); d.ellipse((cx-128,cy-128,cx+128,cy+128),outline='#5A2443',width=2)
for t,yy,fn in [('ARGUS',-62,fb),('SELO DADO',-22,ft),('app · 1cbbfe8e',34,f),('30/11 09:20',66,fs)]:
  w=d.textlength(t,font=fn); d.text((cx-w/2,cy+yy),t,fill='#5A2443',font=fn)
# 2 as respostas
d.text((48,520),'2 · ANTES DO PUSH: python3 work/stella/robos/argus/motor/selo.py app   → uma destas respostas',fill='#5A2443',font=fb)
R=[('#2E7D4F','PODE PUBLICAR','selo do Argus ok (1cbbfe8e, 2026-11-30 09:20)'),
   ('#B3261E','NÃO PUBLICA','sem selo do Argus (a rodada completa não passou)   ← o que dá HOJE no app e no site'),
   ('#B3261E','NÃO PUBLICA','o selo é do commit 1cbbfe8e, e o que vai subir é 9a635c9c   (mudou algo depois do selo)'),
   ('#B3261E','NÃO PUBLICA','há mudança fora do commit do selo (src/, www/ ou build.js)')]
y=566
for c,t,m in R:
  d.rounded_rectangle((48,y,W-48,y+76),10,outline='#D9CDCA',width=2,fill='#FFFFFF'); d.rounded_rectangle((64,y+20,250,y+56),6,fill=c)
  w=d.textlength(t,font=fs); d.text((157-w/2,y+28),t,fill='white',font=fs); d.text((272,y+25),m,fill='#2A1F27',font=fm); y+=92
# 3 o buraco
d.text((48,y+16),'3 · O BURACO DE HOJE',fill='#5A2443',font=fb)
d.text((48,y+56),'O selo.py só responde se a sessão LEMBRAR de rodá-lo. O GitHub (main sem proteção) aceita o push mesmo com "NÃO PUBLICA".',fill='#2A1F27',font=f)
d.text((48,y+90),'A ligação proposta: o GitHub só aceita o push no main se o selo daquele commit existir — aí não depende de ninguém lembrar.',fill='#2A1F27',font=f)
o.save('esboco-27a-selo-do-argus.jpg',quality=90); print(o.size)
