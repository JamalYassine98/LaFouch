# IDEIAS 22 · 2ª tela: SACOLA (carrinho) → ENTREGA → PAGAMENTO. Mapa do HOJE (site no ar, simulador do kit, cliente de teste logada).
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
nomes=[('Sacola (hoje "Seu carrinho")','sac-carrinho.png'),('Entrega','sac-entrega.png'),('Entrega · Delivery','sac-delivery-toda.png'),('Pagamento · PIX','sac-pix-toda.png')]
fotos=[Image.open(p) for _,p in nomes]; fotos=[im.resize((int(im.width*k),int(im.height*k))) for im in fotos]
# (foto, y_css, lado, n, veredito)
mk=[(0,24,0,1,'REFAZ'),(0,70,0,2,'REFAZ'),(0,100,0,3,'REFAZ'),(0,180,0,4,'REFAZ'),(0,222,1,5,'FICA'),(0,225,0,6,'ACHADO'),(0,475,0,7,'REFAZ'),(0,540,0,8,'FICA'),
    (1,72,0,9,'REFAZ'),(1,141,0,10,'REFAZ'),(1,220,0,11,'REFAZ'),
    (2,333,0,12,'REFAZ'),(2,375,1,13,'FICA'),(2,500,0,14,'REFAZ'),(2,680,1,15,'FICA'),(2,725,0,16,'REFAZ'),
    (3,135,0,17,'FICA'),(3,370,0,18,'DECIDIR'),(3,500,0,19,'REFAZ'),(3,700,0,20,'REFAZ'),(3,660,1,21,'REFAZ'),(3,300,1,22,'REFAZ')]
itens={
1:('Topo antigo (carrinho com número)','Topo aprovado: ícone de sacola, número pequeno só com peça, logo escuro, papel claro.'),
2:('Título "Seu carrinho · 1 item"','"Sua sacola" em Fraunces 28 (08m; "carrinho" → "sacola", B1 29/11); "· 1 peça" em cinza 15.'),
3:('Passos 1 Carrinho › 2 Entrega › 3 Pagamento com números em círculos','Ficam as 3 etapas, em texto: Sacola · Entrega · Pagamento, cinza 13 e a atual em tinta. Saem os círculos e o "Carrinho".'),
4:('Peça numa caixa branca com o x de remover, código em cima, "Óculos de sol LaFouch quadrado", SUBTOTAL verde','Linha de peça padrão (08m): foto recortada, nome do Semp (Lucien) em Fraunces 17, "Âmbar · SL2290" cinza 13, preço 15 sem verde; "Remover" em texto pequeno no lugar do x.'),
5:('Quantidade − 1 +','Fica (aprovado 29/11 10:33: cada peça com − N +), em traço fino, sem caixa.'),
6:('Preço diferente: R$ 95 na página da peça e R$ 125 na sacola','Erro de lógica (o preço vem de dois lugares). Vai à SITE como conserto "por dentro": um preço só, de um lugar só.'),
7:('Barra do total branca com sombra; botão VERDE "Prosseguir com o pagamento"','Barra em papel claro com linha fina em cima, sem sombra; botão cheio no vinho profundo, caixa alta 13 (padrão B1); total em letra normal.'),
8:('"Continuar comprando"','Fica, como link discreto no vinho profundo.'),
9:('"‹ Voltar ao carrinho"','"‹ Sacola" (o nome da etapa anterior, regra 16), vinho profundo, seta sob o botão do menu.'),
10:('"Como você recebe?" dentro de uma caixa','Pergunta como título simples (Fraunces 20), sem caixa.'),
11:('Retirar na loja / Delivery em caixas grandes com fundo rosa e ✓','Escolha de dois lados (regra 15: 2–3 opções); a explicação curta da escolhida aparece embaixo.'),
12:('Endereço "Casa" em caixa rosa com ✓','Linha fina: "Casa · Calle Los Lapachos 123…" com ✓ em tinta.'),
13:('"+ Outro endereço"','Fica ("+" em texto, regra 16), no vinho profundo.'),
14:('Transportadoras em caixas brancas','Linhas finas de 56 px: nome · prazo cinza · "pago na entrega" cinza; ✓ na escolhida.'),
15:('Aviso "Escolha a transportadora."','Fica: é o aviso padrão do site (A5).'),
16:('Botão VERDE "Forma de pagamento"','Vinho profundo, caixa alta; o texto diz o que faz: "ESCOLHER O PAGAMENTO".'),
17:('"Confira antes de pagar" + Seus dados / Entrega com "Editar ›"','Fica a ideia (o resumo antes de pagar); título em Fraunces 20, rótulos no padrão (caixa alta 13 espaçada, cinza).'),
18:('PIX e Transferência em caixas, com ícones coloridos','A decidir: recomendo linhas finas com o símbolo oficial do PIX em tinta (monocromático) — o símbolo dá confiança; o banco com ícone de traço da casa.'),
19:('Nacionalidade e CPF em caixas','Campos em linhas finas (regra 15): rótulo cinza 13 e só a linha de baixo, que fica vinho no foco.'),
20:('Botão VERDE "Confirmar e pagar"','Vinho profundo, caixa alta 13, 56 px.'),
21:('Fundo das etapas: o rosa antigo','Papel claro #F9F6F5: sacola, entrega e pagamento são de USAR (29/11 16:04).'),
22:('Opção escolhida pintada de rosa com borda vinho','Sai o fundo rosa: a escolha aparece pelo ✓ e pela linha, sem pintar a caixa (menos cor, mais calma).'),
}
W=G+sum(im.width+G for im in fotos)+ 3*(500+26)+30; H=max(im.height for im in fotos)+140
H=max(H, 1500)
o=Image.new('RGB',(W,H),'#ffffff'); d=ImageDraw.Draw(o)
d.text((G,26),'Sacola → Entrega → Pagamento · mapa do HOJE (celular)  ·  verde fica · vermelho sai · laranja refaz · azul você decide · roxo achado',fill='#2a1f27',font=ft)
x=G; xs=[]
for (t,_),im in zip(nomes,fotos):
    d.text((x,82),t,fill='#2a1f27',font=fh); o.paste(im,(x,120)); d.rectangle((x,120,x+im.width-1,120+im.height-1),outline='#e0d5d2'); xs.append(x); x+=im.width+G
for fi,y,lado,n,v in mk:
    X=xs[fi]-G//2 if lado==0 else xs[fi]+fotos[fi].width+G//2-2
    marca(d,X,120+int(y*2*k),n,v)
x0=x; x=x0; y=120; larg=500
for n in sorted(itens):
    v=[m[4] for m in mk if m[3]==n][0]; nome,mot=itens[n]
    need=30*(1+int(d.textlength(nome,font=fb)/(larg-46)))+28*(1+int(d.textlength(mot,font=f)/(larg-46)))+12
    if y+need>H-24: x+=larg+26; y=120
    marca(d,x+15,y+13,n,v); y=texto(d,x+40,y,f'{v} · {nome}',fb,larg-40,cor=COR[v],lh=28); y=texto(d,x+40,y+2,mot,f,larg-40)+12
o=o.crop((0,0,W,H)); o.save('inventario-sacola.jpg',quality=88); print(o.size)
