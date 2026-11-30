# junta HOJE × PROPOSTA (Início inteiro, celular) com a legenda → esboco-25a-ordem-inicio.jpg
import os
from PIL import Image,ImageDraw,ImageFont
AQ=os.path.dirname(os.path.abspath(__file__)); Fo='/usr/share/fonts/opentype/inter/'
ft=ImageFont.truetype(Fo+'Inter-SemiBold.otf',30); fh=ImageFont.truetype(Fo+'Inter-SemiBold.otf',24); f=ImageFont.truetype(Fo+'Inter-Regular.otf',21); fb=ImageFont.truetype(Fo+'Inter-SemiBold.otf',21)
a=Image.open('/tmp/io-hoje.png'); b=Image.open('/tmp/io-prop.png'); a,b=[i.resize((i.width//2,i.height//2)) for i in (a,b)]
G=32; W=G+a.width+G+b.width+G
T=[('1 · Ordem','capa · faixa · PARA CADA USO · Novidades · Lucien · FEMININO | MASCULINO · Os mais pedidos · Como fica no rosto · Quem já usa · lojistas · avisos · rodapé. A escolha principal (sol, leitura, armação) vem logo depois da faixa; Feminino | Masculino vira a pausa com pessoas entre as duas fileiras.'),
 ('2 · Para cada uso em mosaico','de 735 px para ~320 px SEM perder o toque de revista: Solar grande à esquerda, Leitura e Armações empilhadas à direita (tamanhos diferentes; as 3 iguais viravam tabela — ver esboco-25b, A × B); nome em Fraunces sobre a foto, sem flecha.'),
 ('3 · Uma peça, uma vez','"Os mais pedidos" pula toda peça que já aparece acima (Novidades, Lucien, Quem já usa) e completa com as próximas mais pedidas — a regra do dono de 28/11 17:17 vira lógica, num lugar só. Aqui: Élise sai (já está em Novidades) e entram Colette e Rémy.'),
 ('4 · Nome do Semp no vídeo','"Como fica no rosto" mostra Élise · Ametista · R$ 40 em vez de AC1050 · R$ 40, igual a todo cartão de peça. Exceção a decidir: o vídeo mostra peças que também estão em Novidades (são as que têm vídeo).'),
 ('5 · Avisos','título "Antes de todo mundo" (es: "Antes que nadie") — não repete "Novidades".')]
dm=ImageDraw.Draw(Image.new('RGB',(1,1)))
def linhas(t,fn,larg):
  out=[];l=''
  for w in t.split():
    if dm.textlength(l+' '+w,font=fn)>larg: out.append(l); l=w
    else: l=(l+' '+w).strip()
  return out+[l]
L=[(t,linhas(x,f,W-2*G)) for t,x in T]; HT=sum(34+len(x)*28+12 for _,x in L)+40
o=Image.new('RGB',(W,116+max(a.height,b.height)+HT),'white'); d=ImageDraw.Draw(o)
d.text((G,24),'Início inteiro (celular) · ordem dos blocos · HOJE × PROPOSTA',fill='#2A1F27',font=ft)
d.text((G,78),'HOJE (Início aprovado + Quem já usa)',fill='#72656D',font=fh); d.text((2*G+a.width,78),'PROPOSTA',fill='#5A2443',font=fh)
o.paste(a,(G,116)); o.paste(b,(2*G+a.width,116)); d.rectangle((G,116,G+a.width-1,116+a.height-1),outline='#D9CDCA'); d.rectangle((2*G+a.width,116,2*G+a.width+b.width-1,116+b.height-1),outline='#D9CDCA')
y=116+max(a.height,b.height)+28
for t,ls in L:
  d.text((G,y),t,fill='#5A2443',font=fb); y+=32
  for l in ls: d.text((G,y),l,fill='#2A1F27',font=f); y+=28
  y+=12
o.save(AQ+'/esboco-25a-ordem-inicio.jpg',quality=86); print(o.size)
