# IDEIAS 23 · ferramentas: MOCHI (Descubra o grau). Mapa do HOJE (simulador do kit).
from PIL import Image, ImageDraw, ImageFont
F='/usr/share/fonts/opentype/inter/'
f=ImageFont.truetype(F+'Inter-Regular.otf',22); fb=ImageFont.truetype(F+'Inter-SemiBold.otf',22)
ft=ImageFont.truetype(F+'Inter-SemiBold.otf',36); fh=ImageFont.truetype(F+'Inter-SemiBold.otf',26); fn=ImageFont.truetype(F+'Inter-Bold.otf',18)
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
k=0.5; G=38
nomes=[('Mochi · Descubra o grau (abertura)','mochi-hoje.png')]
fotos=[Image.open(p) for _,p in nomes]; fotos=[im.resize((int(im.width*k),int(im.height*k))) for im in fotos]
mk=[(0,36,0,1,'REFAZ'),(0,98,0,2,'REFAZ'),(0,99,1,3,'REFAZ'),(0,175,1,4,'DECIDIR'),(0,247,0,5,'SAI'),(0,287,0,6,'ACHADO'),(0,400,0,7,'REFAZ'),(0,360,1,8,'FICA'),
    (0,515,0,9,'REFAZ'),(0,515,1,10,'SAI'),(0,700,0,11,'REFAZ'),(0,807,1,12,'SAI'),(0,445,0,13,'ACHADO')]
itens={
1:('Topo antigo (carrinho com o 0)','Topo aprovado: sacola de traço fino, sem o número quando está vazia.'),
2:('"‹ Início" em vinho e negrito','"‹ Início" em tinta 15, sem negrito, como o "‹ etapa anterior" aprovado no pagamento.'),
3:('Botão de som num círculo com borda','O ícone de som da família aprovada (29/11): traço fino, sem círculo sobre o papel, no canto de cima à direita.'),
4:('Fala da Mochi numa caixa branca com sombra','Recomendo: legenda em texto 15 tinta, sem caixa, logo abaixo do topo (é a legenda da voz, então fica sempre). Você decide: sem caixa ou balão.'),
5:('"DESCUBRA O SEU GRAU" em vinho, caixa alta','Sai: repete o título logo abaixo. Uma ideia por tela.'),
6:('Título numa letra que não é a nossa (o celular trocou por outra)','A Fraunces não carregou aqui: vai para a SITE conferir. Na proposta: Fraunces 28, peso normal.'),
7:('Aviso em caixa dupla rosa, com uma pílula e "Não funciona" em vinho','Três linhas soltas sem caixa, linha fina em cima; "Não funciona" em tinta, peso 500 (o vinho é só para ação).'),
8:('A Mochi apontando para o botão','Fica: é a personagem que guia o teste.'),
9:('"Começar" em pílula rosa-vinho antiga, 52 px, negrito','Igual aos botões aprovados: vinho profundo, cantos de 2 px, 44 px, caixa alta 13 ("COMEÇAR").'),
10:('O botão pulsa duas vezes quando a Mochi aponta','Sai o pulso: a Mochi apontando já guia. Movimento só onde ajuda (regra das animações aprovada).'),
11:('Fundo rosa antigo','Papel claro #F9F6F5: o teste é ferramenta de usar.'),
12:('Botão verde do WhatsApp por cima','Sai durante o teste: foco (como nas camadas, na sacola e na conta).'),
13:('"Não substitui o oftalmologista" aparece duas vezes (na fala e no aviso)','Achado de texto: fica só no aviso; a fala diz só "Antes, um aviso importante".'),
}
W=G+sum(im.width+G for im in fotos)+ 2*(560+26)+30; H=max(im.height for im in fotos)+140
H=max(H, 1000)
o=Image.new('RGB',(W,H),'#ffffff'); d=ImageDraw.Draw(o)
d.text((G,26),'Mochi · HOJE · verde fica · vermelho sai · laranja refaz · azul decide · roxo achado',fill='#2a1f27',font=ft)
x=G; xs=[]
for (t,_),im in zip(nomes,fotos):
    d.text((x,82),t,fill='#2a1f27',font=fh); o.paste(im,(x,120)); d.rectangle((x,120,x+im.width-1,120+im.height-1),outline='#e0d5d2'); xs.append(x); x+=im.width+G
for fi,y,lado,n,v in mk:
    X=xs[fi]-G//2 if lado==0 else xs[fi]+fotos[fi].width+G//2-2
    marca(d,X,120+int(y*2*k),n,v)
x0=x; x=x0; y=120; larg=560
for n in sorted(itens):
    v=[m[4] for m in mk if m[3]==n][0]; nome,mot=itens[n]
    need=30*(1+int(d.textlength(nome,font=fb)/(larg-46)))+28*(1+int(d.textlength(mot,font=f)/(larg-46)))+12
    if y+need>H-24: x+=larg+26; y=120
    marca(d,x+15,y+13,n,v); y=texto(d,x+40,y,f'{v} · {nome}',fb,larg-40,cor=COR[v],lh=28); y=texto(d,x+40,y+2,mot,f,larg-40)+12
o=o.crop((0,0,W,H)); o.save('inventario-mochi.jpg',quality=88); print(o.size)
