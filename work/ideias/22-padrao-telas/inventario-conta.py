# IDEIAS 22 · 3ª tela: MINHA CONTA (Perfil, Endereços, Pedidos, Cartões). Mapa do HOJE (site no ar, simulador do kit, cliente de teste logada).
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
nomes=[('Minha conta · Perfil','conta-perfil.png'),('Endereços','conta-endereços.png'),('Pedidos','conta-pedidos.png'),('Cartões','conta-cartões.png')]
fotos=[Image.open(p) for _,p in nomes]; fotos=[im.resize((int(im.width*k),int(im.height*k))) for im in fotos]
mk=[(0,24,0,1,'REFAZ'),(0,880,0,2,'REFAZ'),(0,100,0,3,'REFAZ'),(0,66,0,4,'FICA'),(0,130,0,5,'REFAZ'),(0,186,0,6,'REFAZ'),(0,163,1,7,'FICA'),(0,415,0,8,'REFAZ'),(0,449,0,9,'REFAZ'),
    (0,497,0,10,'REFAZ'),(0,553,0,11,'REFAZ'),(0,620,0,12,'FICA'),(0,710,1,13,'SAI'),
    (1,195,0,14,'REFAZ'),(1,257,0,15,'REFAZ'),(2,167,0,16,'REFAZ'),(3,167,0,17,'REFAZ')]
itens={
1:('Topo antigo','Topo aprovado; a conta abre como camada que DESCE do topo, com o x de fechar no lugar da sacola (aprovado 29/11).'),
2:('Fundo rosa antigo','Papel claro #F9F6F5: a conta é de usar.'),
3:('Toda a conta dentro de um cartão com borda','Sem caixa por fora: o conteúdo fica direto na camada, com a margem de 16 px (08m).'),
4:('"Minha conta" + o nome da cliente','Fica: "Minha conta" em Fraunces 28 e o nome em cinza 15 (08m).'),
5:('Abas em pílula vinho (Perfil · Endereços · Pedidos · Cartões)','Abas da vitrine: texto 15 cinza, a ativa escura com traço vinho embaixo; sai a pílula (08m).'),
6:('Campos em caixas (nome, e-mail, telefone, nacionalidade, CPF)','Linhas finas (regra 15): rótulo cinza 13 e só a linha de baixo, que fica vinho no foco.'),
7:('Rótulos dos campos','Ficam, em cinza 13.'),
8:('Aviso "Falta documento…" numa caixa','Texto cinza 13 logo abaixo do campo do documento, sem caixa (como no pagamento aprovado).'),
9:('Botão VERDE "Salvar"','Vinho profundo, caixa alta 13, 56 px ("SALVAR").'),
10:('"Conta do Google" numa caixa','Linha fina com o "G" oficial do Google (as cores dele não se mudam) e o estado em cinza.'),
11:('"Sair da conta" como botão grande de contorno com ícone','Link discreto em tinta, sem caixa (o secundário do 08m).'),
12:('"Excluir minha conta" em vermelho com a explicação','Fica: vermelho = perigo (regra 17); a confirmação mantém "Voltar" embaixo do botão vermelho (regra 15).'),
13:('Botão verde do WhatsApp por cima da conta','Sai enquanto a camada está aberta: foco (aprovado 29/11 nas camadas).'),
14:('Endereço "Casa" num cartão com lápis e lixeira em círculos','Linha fina: "Casa", endereço e referência em cinza; "Editar" e "Remover" em texto pequeno (sem círculos).'),
15:('"+ Adicionar endereço" numa caixa tracejada','"+ Adicionar endereço" em texto no vinho profundo ("+" em texto, regra 16), como o "+ Outro endereço" aprovado.'),
16:('Pedidos vazio: frase numa caixa','Tela vazia padrão (regra 15): ícone de traço + "Você ainda não fez nenhum pedido" + "Quando comprar, seus pedidos aparecem aqui." + "Ver catálogo ›". Com pedidos: linhas finas, número em Fraunces 17, situação em texto pequeno, "Avaliar a compra ›" no entregue (59g).'),
17:('Cartões: "Carregando…" numa caixa','Estado "carregando" padrão do site, sem caixa (regra 17: carregando, erro, sem internet e salvo iguais em todo lugar).'),
}
W=G+sum(im.width+G for im in fotos)+ 3*(500+26)+30; H=max(im.height for im in fotos)+140
H=max(H, 1500)
o=Image.new('RGB',(W,H),'#ffffff'); d=ImageDraw.Draw(o)
d.text((G,26),'Minha conta · mapa do HOJE (celular)  ·  verde fica · vermelho sai · laranja refaz · azul você decide · roxo achado',fill='#2a1f27',font=ft)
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
o=o.crop((0,0,W,H)); o.save('inventario-conta.jpg',quality=88); print(o.size)
