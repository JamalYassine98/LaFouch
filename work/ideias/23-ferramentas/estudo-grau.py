# IDEIAS 23 · estudo do "Descubra o seu grau" inteiro (HOJE, simulador) → estudo-grau-hoje.jpg
from PIL import Image, ImageDraw, ImageFont
F='/usr/share/fonts/opentype/inter/'; f=ImageFont.truetype(F+'Inter-Regular.otf',22); fb=ImageFont.truetype(F+'Inter-SemiBold.otf',22); ft=ImageFont.truetype(F+'Inter-SemiBold.otf',36); fh=ImageFont.truetype(F+'Inter-SemiBold.otf',24); fn=ImageFont.truetype(F+'Inter-Bold.otf',18)
COR={'FICA':'#2f7d4f','SAI':'#b3261e','REFAZ':'#a8650f','DECIDIR':'#1f5f8b','ACHADO':'#6b2fa0'}
def marca(d,x,y,n,v,r=15):
  d.ellipse((x-r,y-r,x+r,y+r),fill=COR[v],outline='white',width=3); t=str(n); w=d.textlength(t,font=fn); d.text((x-w/2,y-11),t,fill='white',font=fn)
def texto(d,x,y,t,fo,larg,cor='#2a1f27',lh=28):
  l=''
  for p in t.split():
    if l and d.textlength(l+' '+p,font=fo)>larg: d.text((x,y),l,fill=cor,font=fo); y+=lh; l=p
    else: l=(l+' '+p).strip()
  if l: d.text((x,y),l,fill=cor,font=fo); y+=lh
  return y
tel=[('01','1 · Abertura'),('02','2 · Preparando'),('04','3 · Frase sem lente'),('05','4 · Lente +3.00'),('06','5 · Frase pequena'),('24','6 · Lente +1.50'),('41','7 · Resultado')]
ims=[Image.open('hoje/%s.png'%a) for a,_ in tel]; ims=[i.resize((i.width*2//5,i.height*2//5)) for i in ims]
G=28; W=G+sum(i.width+G for i in ims); o=Image.new('RGB',(W,2000),'white'); d=ImageDraw.Draw(o)
d.text((G,24),'Descubra o seu grau · o teste inteiro HOJE (celular, simulador) · 41 telas do começo ao resultado',fill='#2a1f27',font=ft)
x=G
for (a,t),i in zip(tel,ims): d.text((x,84),t,fill='#2a1f27',font=fh); o.paste(i,(x,122)); d.rectangle((x,122,x+i.width-1,122+i.height-1),outline='#e0d5d2'); x+=i.width+G
y0=122+ims[0].height+40
A=[('FICA','Frases da vida real no quadro ("Bom café!", "Leia a bula antes.", "Não use se violado."): já é a ideia 2 que eu propus.'),
('FICA','O quadro é a "lente": a moldura com o grau em cima (+3.00, +1.50…) e o texto do tamanho que você leria com ela.'),
('FICA','A câmera só mede a distância (nada é gravado), confere a luz ("Feito com pouca luz…") e no computador manda para o celular pelo QR.'),
('FICA','Resultado honesto: grau + faixa provável, "na dúvida fique com o menor", − e + para ajustar, e o botão para ver os óculos daquele grau.'),
('FICA','Voz da Lana com legenda sempre na tela (bom para quem ouve mal ou está sem som).'),
('ACHADO','O teste é LONGO: com grau baixo foram 36 perguntas (começa no +3.00 e desce de 0,25 em 0,25, com 2 a 3 confirmações por lente). A tela promete "em 1 minuto".'),
('ACHADO','Não pergunta a idade. A idade é o melhor ponto de partida para óculos de leitura (a vista cansada aumenta com os anos): começar perto do grau provável cortaria o teste pela metade ou mais.'),
('ACHADO','Os botões ficam claros (parecem desligados) enquanto a Lana fala: para quem tem mais idade parece que travou.'),
('ACHADO','Letras pequenas demais para o público: a nota "A tela não muda o foco do olho…" (≈ 10 px) e as 16 bolinhas do progresso.'),
('ACHADO','O texto do quadro e o título aparecem numa letra de fora (a Fraunces não carregou) — vai para a SITE conferir.'),
('ACHADO','"Não vejo o seu rosto" aparece mesmo sem a câmera ligada no simulador — conferir num celular real.'),
('REFAZ','Tudo que já aprovamos (topo, papel claro, botões, som, sem WhatsApp), com o tamanho maior para o público: texto 18, botões 56 px.')]
y=y0; col=0; larg=(W-3*G)//2
for n,(v,t) in enumerate(A,1):
  xx=G+col*(larg+G)
  marca(d,xx+15,y+13,n,v); yn=texto(d,xx+40,y,v+' · '+t,f,larg-40)+14
  if n==6: col=1; y=y0
  else: y=yn
  ymax=max(locals().get('ymax',0),yn)
o=o.crop((0,0,W,ymax+30)); o.save('estudo-grau-hoje.jpg',quality=88); print(o.size)
