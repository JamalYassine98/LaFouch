# IDEIAS 25 · mapa da ORDEM dos blocos do Início aprovado (+ Quem já usa 20c) → inventario-ordem-inicio.jpg
import json,os
from PIL import Image,ImageDraw,ImageFont
AQ=os.path.dirname(os.path.abspath(__file__)); L=json.load(open(AQ+'/blocos.json')); F=json.load(open(AQ+'/faixa.json'))
Fo='/usr/share/fonts/opentype/inter/'; fb=ImageFont.truetype(Fo+'Inter-SemiBold.otf',22); f=ImageFont.truetype(Fo+'Inter-Regular.otf',19); ft=ImageFont.truetype(Fo+'Inter-SemiBold.otf',30); fn=ImageFont.truetype(Fo+'Inter-SemiBold.otf',20)
COR={'FICA':'#2E7D4F','SOBE':'#5A2443','DESCE':'#5A2443','ACHADO':'#B07A00','DIMINUI':'#B07A00'}
# blocos de hoje: (nº, nome, arquivo, y-no-print, altura)
B=[(1,'Capa · destaque da semana','/tmp/b00.png',0,844),(2,'Faixa: Provador · Teste de leitura · garantias','/tmp/b0f.png',60,F[1])]
nomes={1:'Feminino | Masculino',2:'Novidades',4:'Lucien (visto no rosto)',5:'Para cada uso (Solar · Leitura · Armações)',6:'Os mais pedidos',8:'Como fica no rosto',9:'Quem já usa',10:'Para lojistas',11:'Novidades e ofertas primeiro',12:'Rodapé'}
n=3
for k,x in enumerate(L,1):
  if k in (3,7): continue
  h=x['h']+(L[k]['h']+8 if k in (2,6) else 0)
  B.append((n,nomes[k],f'/tmp/b{k:02d}.png',60,h)); n+=1
V={1:('FICA','Abre com uma peça e uma cena: o luxo começa pela imagem.'),
 2:('FICA','As ferramentas que só a La Fouch tem + delivery, pagamento e retirada logo depois da capa: tira as dúvidas cedo.'),
 3:('DESCE → 6','Feminino | Masculino é a escolha SECUNDÁRIA em óculos (quase tudo serve a todos). Com fotos de pessoas, funciona como pausa entre as fileiras.'),
 4:('FICA → 4','Primeira fileira de peças: o que chegou.'),
 5:('FICA → 5','Pausa editorial entre duas fileiras: uma peça só, no rosto.'),
 6:('SOBE → 3','A escolha PRINCIPAL: sol, leitura e armação são produtos diferentes. Hoje está no meio da página; quem vem pela leitura (o público maior) precisa achar logo. ACHADO: 735 px é alto demais para um bloco de escolha.'),
 7:('FICA → 7','Segunda fileira. ACHADO: nunca repetir peça que já está em Novidades (uma peça só aparece uma vez no Início).'),
 8:('FICA → 8','O vídeo mostra o óculos vivo. ACHADO: os cartões usam a referência (AC1050) em vez do nome do Semp.'),
 9:('FICA → 9','Aprovado 06:57: prova de quem comprou, logo depois do rosto.'),
 10:('FICA → 10','Lojista é outro público: perto do fim, sem cortar o caminho da cliente.'),
 11:('FICA → 11','ACHADO: o título repete "Novidades" (bloco 4); sugestão de nome à parte.'),
 12:('FICA → 12','Rodapé.')}
TW=170; G=24; X0=G; TX=X0+TW+40; W=1120
th=[]
for nb,nome,arq,y0,h in B:
  im=Image.open(arq).convert('RGB'); y0p=y0*2; hp=min(int(h*2),im.height-y0p); c=im.crop((0,y0p,im.width,y0p+hp)); c=c.resize((TW,int(c.height*TW/c.width))); th.append(c)
H=110+sum(max(t.height,150)+G for t in th)+60
o=Image.new('RGB',(W,H),'white'); d=ImageDraw.Draw(o)
d.text((G,24),'Início · ORDEM dos blocos (celular) · mapa de HOJE e a proposta',fill='#2A1F27',font=ft)
d.text((G,66),'Número = posição hoje · seta = posição proposta. Verde fica, vinho muda de lugar, amarelo é achado.',fill='#72656D',font=f)
y=110
def quebra(t,x,y,fn,larg,cor):
  l=''
  for w in t.split():
    if d.textlength(l+' '+w,font=fn)>larg: d.text((x,y),l,fill=cor,font=fn); y+=26; l=w
    else: l=(l+' '+w).strip()
  d.text((x,y),l,fill=cor,font=fn); return y+26
for (nb,nome,_,_,_),t in zip(B,th):
  o.paste(t,(X0,y)); d.rectangle((X0,y,X0+TW-1,y+t.height-1),outline='#D9CDCA')
  v,mot=V[nb]; c=COR['FICA'] if v.startswith('FICA') else COR['SOBE']
  d.ellipse((X0-12,y-12,X0+16,y+16),fill=c,outline='white',width=3); w=d.textlength(str(nb),font=fn); d.text((X0+2-w/2,y-10),str(nb),fill='white',font=fn)
  yy=quebra(f'{nb} · {nome}',TX,y,fb,W-TX-G,'#2A1F27'); yy=quebra(v,TX,yy+2,fb,W-TX-G,c)
  partes=mot.split('ACHADO:'); yy=quebra(partes[0],TX,yy+4,f,W-TX-G,'#2A1F27')
  if len(partes)>1: quebra('ACHADO:'+partes[1],TX,yy+2,f,W-TX-G,COR['ACHADO'])
  y+=max(t.height,150)+G
o=o.crop((0,0,W,y+20)); o.save(AQ+'/inventario-ordem-inicio.jpg',quality=88); print(o.size)
