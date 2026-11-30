# IDEIAS 22 · revisão tela a tela com o dono (29/11 16:33 "vamos fazer juntos") — 1ª tela: CATÁLOGO. Mapa do HOJE: FICA / SAI / REFAZ / DECIDIR.
# Fotos: site real no simulador do kit (catalogo.html), começo e mais abaixo. Base das propostas: os aprovados (Início v51, B1 v21, IDEIAS 21).
from PIL import Image, ImageDraw, ImageFont
F='/usr/share/fonts/opentype/inter/'
f=ImageFont.truetype(F+'Inter-Regular.otf',24); fb=ImageFont.truetype(F+'Inter-SemiBold.otf',24)
ft=ImageFont.truetype(F+'Inter-SemiBold.otf',38); fn=ImageFont.truetype(F+'Inter-Bold.otf',20)
COR={'FICA':'#2f7d4f','SAI':'#b3261e','REFAZ':'#a8650f','DECIDIR':'#1f5f8b'}
def marca(d,x,y,n,v,r=17):
    d.ellipse((x-r,y-r,x+r,y+r),fill=COR[v],outline='white',width=3); t=str(n); w=d.textlength(t,font=fn); d.text((x-w/2,y-12),t,fill='white',font=fn)
def texto(d,x,y,t,fo,larg,cor='#2a1f27',lh=31):
    l=''
    for p in t.split():
        if l and d.textlength(l+' '+p,font=fo)>larg: d.text((x,y),l,fill=cor,font=fo); y+=lh; l=p
        else: l=(l+' '+p).strip()
    if l: d.text((x,y),l,fill=cor,font=fo); y+=lh
    return y
k=0.62; G=44
fotos=[Image.open('/tmp/inv/cat-1.png'),Image.open('/tmp/inv/cat-2.png')]
fotos=[im.resize((int(im.width*k),int(im.height*k))) for im in fotos]
# (foto, y_css, lado, n, veredito) — lado 0 = margem esquerda, 1 = direita
mk=[(0,37,1,1,'REFAZ'),(0,320,0,2,'REFAZ'),(0,101,0,3,'REFAZ'),(0,138,0,4,'FICA'),(0,138,1,5,'REFAZ'),(0,186,0,6,'FICA'),(0,240,0,7,'REFAZ'),(0,250,1,8,'DECIDIR'),
    (0,315,1,9,'REFAZ'),(0,398,0,10,'SAI'),(0,429,1,11,'SAI'),(0,452,0,12,'REFAZ'),(0,498,0,13,'REFAZ'),(0,600,0,14,'FICA'),(1,760,1,15,'REFAZ')]
L=[(n,v) for (_,_,_,n,v) in mk]
itens={
1:('Topo antigo: carrinho com "0" sempre à mostra, logo no vinho claro','Topo aprovado: ícone de sacola, número pequeno só com peça, logo na versão escura #5A2443, fundo papel claro #F9F6F5 (aprovados B1 v15/v18 e 29/11 16:04).'),
2:('Fundo rosa antigo (#FBF7FA)','Papel #F4EEEC: o catálogo é vitrine, de olhar (regra dos fundos, 29/11).'),
3:('"‹ Início" no vinho claro, seta fora do eixo do menu','Vinho profundo #5A2443 e a seta sob o botão do menu (esboço 122 / B1 v18).'),
4:('Título "Catálogo"','Fica, na letra dos títulos (Fraunces 400, 28 px).'),
5:('"Filtros ›" no vinho claro','Fica o lugar e a palavra; passa para o vinho profundo.'),
6:('Abas Todos · Feminino · Masculino · Unissex','Ficam; texto cinza #72656D, a ativa escura e sublinhada no vinho (abas aprovadas 08m).'),
7:('Cartão branco com borda e canto grande','Vira a FOLHA do cartão aprovado no Início (v51: folha por peça, canto 18, sem sombra, sem borda).'),
8:('Coração em cada cartão','A decidir. Na página da peça ele foi para a barra de cima; Madë e JMM não põem coração no cartão. Recomendo tirar do cartão (o cartão fica só a peça).'),
9:('Foto da peça com caixa branca','Recorte pelo contorno (aprovado 29/11 16:04): a peça pousa direto na folha.'),
10:('"LaFouch · acetato" + código (GR3340)','Sai. Entra o NOME do Semp (ex.: Bastien), como no cartão aprovado v51. O código fica na página da peça.'),
11:('Selo "UV400" em cada solar','Sai do cartão; a proteção fica em "Detalhes e medidas" na página da peça (informação técnica).'),
12:('Bolinha de cor mesmo com UMA cor','Só com 2+ cores (v51), nos anéis de 12 px aprovados nas sugestões.'),
13:('Preço grande e em negrito (26 px)','"Cor · preço" em letra normal, embaixo do nome (v51: ex. "Ônix · R$ 95").'),
14:('Duas colunas, peças em grade','Fica.'),
15:('Botão verde do WhatsApp (canto de baixo, ao rolar)','A esfera da atendente (aprovada 28/11), no mesmo lugar e tamanho em todas as páginas.'),
}
W=G+fotos[0].width+G+fotos[1].width+G+2*(560+30)+40; H=max(fotos[0].height,fotos[1].height)+150
o=Image.new('RGB',(W,H),'#ffffff'); d=ImageDraw.Draw(o)
d.text((G,34),'Catálogo · mapa do HOJE (site no ar, celular)  ·  verde fica · vermelho sai · laranja refaz · azul você decide',fill='#2a1f27',font=ft)
xs=[G,G+fotos[0].width+G]
for i,im in enumerate(fotos): o.paste(im,(xs[i],120)); d.rectangle((xs[i],120,xs[i]+im.width-1,120+im.height-1),outline='#e0d5d2')
for fi,y,lado,n,v in mk:
    X=xs[fi]-G//2 if lado==0 else xs[fi]+fotos[fi].width+G//2-2
    marca(d,X,120+int(y*2*k),n,v)
x=xs[1]+fotos[1].width+G+10; y=120; larg=560
for n,v in sorted(set(L)):
    nome,mot=itens[n]
    need=34*(1+int(d.textlength(nome,font=fb)/(larg-50)))+31*(1+int(d.textlength(mot,font=f)/(larg-50)))+14
    if y+need>H-30: x+=larg+30; y=120
    marca(d,x+17,y+15,n,v); y=texto(d,x+46,y,f'{v} · {nome}',fb,larg-46,cor=COR[v]); y=texto(d,x+46,y+2,mot,f,larg-46)+14
o.save('inventario-catalogo.jpg',quality=88); print(o.size)
