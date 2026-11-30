# IDEIAS 24 · Guias e Dúvidas: mapa do HOJE (site com o Início aprovado, simulador do kit).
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
nomes=[('Dúvidas frequentes','m-ajuda.png'),('Dicas e cuidados','m-dicas.png'),('Guia (artigo)','m-guia-tipos.png')]
fotos=[Image.open(p) for _,p in nomes]; fotos=[im.resize((int(im.width*k),int(im.height*k))) for im in fotos]
mk=[(0,24,0,1,'REFAZ'),(0,62,0,2,'REFAZ'),(0,88,1,3,'FICA'),(0,150,0,4,'DECIDIR'),(0,610,1,5,'ACHADO'),(0,780,1,6,'FICA'),(0,400,1,15,'FICA'),
    (1,160,0,7,'REFAZ'),(1,134,1,8,'SAI'),(1,190,1,9,'ACHADO'),(1,330,0,10,'FICA'),
    (2,40,1,11,'REFAZ'),(2,67,0,12,'SAI'),(2,140,0,13,'FICA'),(2,580,0,14,'REFAZ')]
itens={
1:('Topo antigo (carrinho com o 0)','Topo aprovado: sacola de traço fino, sem o número quando vazia.'),
2:('"‹ Ajuda" em vinho','"‹ Ajuda" em tinta 15, como todos os voltar aprovados.'),
3:('Título "Dúvidas frequentes" em Fraunces','Fica, no tamanho das ferramentas (24).'),
4:('Todas as respostas abertas, uma lista comprida','Recomendo: cada pergunta numa linha com ⌄ que abre no lugar (regra 16: ler = ⌄), uma aberta por vez; a lista cabe numa tela. Você decide: abertas ou ⌄.'),
5:('Textos velhos: "carrinho", "o teste de leitura com o Mochi"','"sacola" (aprovado) e "Teste de leitura" sem nome de personagem até a Lana nova.'),
6:('A atendente (esfera)','Fica: aqui é exatamente onde a cliente precisa de ajuda.'),
7:('Cartões em caixa rosa com degradê','Como os cartões do catálogo aprovado: foto na folha pedra, texto ao lado, linha fina entre eles, sem caixa nem degradê.'),
8:('Rótulos vinho em caixa alta ("SEU ROSTO", "SOL"…)','Saem: um título por cartão já diz o assunto.'),
9:('"Qual óculos combina com o meu rosto?" abre o formato antigo (6 desenhos)','O Provador substituiu o formato: abre o Provador virtual.'),
10:('Os 4 guias (rosto, tipos, UV400, limpar)','Fica o conteúdo; cada guia abre como página.'),
11:('O guia abre numa janela no meio da tela, com ×, por cima do Início','Vira página, com a navegação editorial aprovada e "‹ Dicas e cuidados".'),
12:('"ESCOLHA CERTA" em vinho, caixa alta','Sai: o título já diz.'),
13:('Título e subtítulos em Fraunces, texto 15','Fica: título 24, subtítulos 20, texto 15 em tinta.'),
14:('Caixa "IMPORTANTE" rosa','Quadro fino como o aprovado (linha tinta, sem rosa); título em Fraunces 20.'),
15:('Fundo papel','Fica papel #F4EEEC: são páginas de LER (regra dos fundos aprovada).'),
}
W=G+sum(im.width+G for im in fotos)+ 2*(560+26)+30; H=max(im.height for im in fotos)+140
H=max(H, 1000)
o=Image.new('RGB',(W,H),'#ffffff'); d=ImageDraw.Draw(o)
d.text((G,26),'Guias e Dúvidas · HOJE · verde fica · vermelho sai · laranja refaz · azul decide · roxo achado',fill='#2a1f27',font=ft)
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
o=o.crop((0,0,W,H)); o.save('inventario-guias-duvidas.jpg',quality=88); print(o.size)
