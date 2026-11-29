# Parte A do redesenho de luxo (dono 29/11 09:38–09:40): inventário de cada elemento — FICA / SAI / REFAZ.
# Fotos de /tmp/inv (cap.py: site aprovado + aprov-peca + part3b + grau-peca; provador.js em cada estado).
from PIL import Image, ImageDraw, ImageFont
F='/usr/share/fonts/opentype/inter/'
f=ImageFont.truetype(F+'Inter-Regular.otf',27); fb=ImageFont.truetype(F+'Inter-SemiBold.otf',27)
ft=ImageFont.truetype(F+'Inter-SemiBold.otf',42); fh=ImageFont.truetype(F+'Inter-SemiBold.otf',32); fn=ImageFont.truetype(F+'Inter-Bold.otf',22)
COR={'FICA':'#2f7d4f','SAI':'#b3261e','REFAZ':'#a8650f'}
def marca(d,x,y,n,v,r=19):
    d.ellipse((x-r,y-r,x+r,y+r),fill=COR[v],outline='white',width=3)
    t=str(n); w=d.textlength(t,font=fn); d.text((x-w/2,y-14),t,fill='white',font=fn)
def texto(d,x,y,t,fo,larg,cor='#2a1f27',lh=35):
    linha=''
    for p in t.split():
        if linha and d.textlength(linha+' '+p,font=fo)>larg: d.text((x,y),linha,fill=cor,font=fo); y+=lh; linha=p
        else: linha=(linha+' '+p).strip()
    if linha: d.text((x,y),linha,fill=cor,font=fo); y+=lh
    return y
def lista(d,x,y,itens,larg,ymax):
    x0=x
    for n,v,nome,motivo in itens:
        need=80+35*(1+int(d.textlength(motivo,font=f)/(larg-50)))+16
        if y+need>ymax: x+=larg+40; y=COL_Y
        marca(d,x+19,y+17,n,v); y=texto(d,x+48,y,f'{v} · {nome}',fb,larg-50,cor=COR[v],lh=36)
        y=texto(d,x+48,y+2,motivo,f,larg-50)+16
    return x,y
COL_Y=130
def monta(out,titulo,img,itens,achados,larg=640,ncol=2):
    W=48+img.size[0]+48+ncol*(larg+40)+8; H=max(img.size[1]+180,1900)
    o=Image.new('RGB',(W,H),'#f4eeec'); d=ImageDraw.Draw(o); d.text((48,36),titulo,fill='#2a1f27',font=ft)
    o.paste(img,(48,COL_Y)); x0=48+img.size[0]+48
    x,y=lista(d,x0,COL_Y,itens,larg,H-60)
    y+=10; d.text((x,y),'Achados medidos',fill='#943d6f',font=fh); y+=46
    for a in achados: y=texto(d,x,y,'· '+a,f,larg)+6
    o.convert('RGB').save(out,quality=88); print(out,o.size)

# ---------- A1 · página da peça ----------
P0=Image.open('/tmp/inv/peca-full.png').crop((0,0,780,3260)); k=0.58
P0=P0.resize((int(780*k),int(3260*k))); GU=52
P=Image.new('RGB',(P0.size[0]+2*GU,P0.size[1]),'#f4eeec'); P.paste(P0,(GU,0)); d=ImageDraw.Draw(P); s=2*k
peca=[ # (x_css,y_css,n,veredito,nome,motivo)
 (14,37,1,'FICA','Topo do site','família do site inteiro; os ícones dele entram na família única de ícones (achado 3), decisão do site todo.'),
 (14,105,2,'FICA','‹ Início','volta com o nome do destino (regra aprovada).'),
 (26,160,3,'REFAZ','Foto dentro de cartão branco','a moldura branca com borda separa a peça do ambiente B ponte; a peça fica solta no papel, largura toda, e desliza para as outras fotos (o giro do Semp).'),
 (335,189,4,'REFAZ','Coração na foto','traço grosso (2 px) de app; mesmo traço fino do ícone do Provador.'),
 (30,447,5,'SAI','Chip "Toque para ampliar"','pílula escura em cima da peça; tocar e abrir com dois dedos já é natural, não precisa avisar.'),
 (343,440,6,'SAI','Marca d\'água LF na foto','marca de luxo não carimba a própria foto; a peça é a estrela.'),
 (24,511,7,'REFAZ','Botão Provador virtual','o botão fica (aprovado); o ícone sai fino demais: um ícone só, com o mesmo traço visível do oficial em qualquer tamanho.'),
 (24,601,8,'REFAZ','Cor: miniatura numa caixa','a escolha da cor vira a bolinha da cor real (acetato, metal), sem caixa; o nome da cor ao lado.'),
 (24,704,9,'REFAZ','Grau: caixinhas','o "+3,00" fica cortado na borda (L4) e são 5 caixas com borda; vira uma linha fina de valores, o escolhido em tinta forte.'),
 (24,763,10,'REFAZ','"AC1055 · ARMAÇÃO · ACETATO"','o código não aparece para a cliente (nome do Semp no lugar); categoria e material numa linha calma, sem caixa alta.'),
 (24,805,11,'REFAZ','Nome "Céleste"','é a estrela, mas hoje parece menor que o preço; nome maior, preço abaixo, mais leve.'),
 (24,853,12,'REFAZ','Preço "R$ 100" grosso','preto grosso (peso 700) grita como oferta; preço calmo, peso normal.'),
 (24,921,13,'SAI','Etiquetas "Feminino" e "Acetato"','repetem o que a linha de cima já diz; pílula com ícone é cara de loja de departamento.'),
 (24,996,14,'REFAZ','Descrição automática','"Cores: Rosa. Medidas: 48-21-145" repete cor e medidas; vira a frase da peça (estudo §18).'),
 (24,1134,15,'REFAZ','Medidas em 3 cartões','caixas com borda; viram linhas finas (regra 15) com os números em Fraunces.'),
 (24,1226,16,'SAI','Quantidade − 1 +','óculos se compra um; a quantidade fica na sacola (o atacado tem a página própria).'),
 (250,1226,17,'REFAZ','"Comprar · R$ 100" com degradê','degradê, brilho e sombra vinho e o preço repetido; cor sólida, só "Comprar", o único botão cheio da página.'),
 (24,1420,18,'REFAZ','"Mais Armações" em caixas','caixas com código e nome da marca; usam os cartões aprovados do início (nome · cor · preço, sem caixa).'),
 (24,1573,19,'SAI','Trilha "Catálogo › Armações › AC1055"','no celular repete o "‹ Início" e mostra o código.'),
 (0,0,20,'FICA','Rodapé e atendente','família do site e atendente aprovados (fora do recorte).'),
]
for x,y,n,v,_,_ in peca:
    if n<20: marca(d,(P.size[0]-GU//2) if x>200 else GU//2,int(y*s),n,v)
monta('/home/claude/lafouch/work/ideias/19-provador/luxo/inventario-A1-peca.jpg',
 'Parte A · Inventário · página da peça · celular',P,
 [(n,v,nm,m) for x,y,n,v,nm,m in peca],
 ['Letra: 14 combinações de tamanho e peso (7 tamanhos, de 11 a 16 px; 6 pesos, até 900). Luxo usa 3 ou 4.',
  'Cantos: 8 raios diferentes (10, 12, 14, 16, 25, 99, 999 px, círculo).',
  'Ícones: traço de 1,9 a 2,4 px no coração, compartilhar, etiquetas e sacola; o do Provador tem 0,47 px. São duas famílias.',
  'Caixa alta com 3 espaçamentos de letra diferentes (Cor, Grau/Medidas, Lente).',
  'Sombras: só o Comprar e a quantidade; brilho vinho no Comprar.'],larg=600,ncol=2)

# ---------- A2 · provador ----------
k=0.3; s=2*k; T=[('lendo','1 · lendo'),('provando','2 · combinam'),('todas','3 · todas'),('medidas','4 · medidas'),('giro','5 · giro'),('peca','6 · a partir da peça'),('comparar','7 · comparar'),('galeria','8 · galeria')]
tw,th=int(780*k),int(1688*k); G=Image.new('RGB',(4*tw+3*16,2*th+16+2*40),'#f4eeec'); gd=ImageDraw.Draw(G)
ms={ # estado: [(x_css,y_css,n,v)]
 'lendo':[(330,130,1,'FICA'),(40,35,2,'FICA'),(100,211,3,'FICA'),(300,507,4,'REFAZ'),(60,556,6,'FICA'),(40,662,7,'REFAZ')],
 'provando':[(250,480,5,'REFAZ'),(361,556,8,'REFAZ'),(30,616,9,'REFAZ'),(40,674,10,'FICA')],
 'todas':[(304,556,11,'FICA')],
 'medidas':[(194,591,12,'FICA'),(300,692,13,'REFAZ')],
 'giro':[(194,650,14,'REFAZ')],
 'peca':[(230,674,15,'REFAZ'),(300,480,16,'REFAZ')],
 'comparar':[(98,253,17,'FICA'),(150,424,18,'REFAZ')],
 'galeria':[(181,422,19,'FICA')]}
fs=ImageFont.truetype(F+'Inter-SemiBold.otf',24)
for i,(st,nm) in enumerate(T):
    im=Image.open(f'/tmp/inv/prv-{st}.png').resize((tw,th)); dd=ImageDraw.Draw(im)
    for x,y,n,v in ms[st]: marca(dd,int(x*s),int(y*s),n,v,r=16)
    X=(i%4)*(tw+16); Y=(i//4)*(th+56); gd.text((X,Y),nm,fill='#2a1f27',font=fs); G.paste(im,(X,Y+36))
prv=[
 (1,'FICA','Câmera em tela cheia, o rosto em cima','é a experiência; nada por cima do rosto além do necessário.'),
 (2,'FICA','‹ Início','volta com o nome do destino.'),
 (3,'FICA','Oval fino da leitura','linha fina, calma; é ele que mostra a leitura.'),
 (4,'REFAZ','Barra de progresso','barra de carregamento é cara de app comum; o próprio oval se completa enquanto lê.'),
 (5,'REFAZ','Pílula escura "Rosto oval · tamanho ideal"','caixa escura em cima da foto; o resultado vai para a folha, embaixo do título, e a foto fica limpa.'),
 (6,'FICA','Folha clara com título em Fraunces','mesma família do site (papel B ponte, Fraunces).'),
 (7,'REFAZ','Texto de explicação comprido','3 linhas para ler enquanto a câmera abre; uma frase curta só ("Olhe de frente").'),
 (8,'REFAZ','Contador "6 de 17"','contador é linguagem de loja online; "6 combinam com você" ou nada.'),
 (9,'REFAZ','Peças em caixinhas cinza','caixas com borda vinho na escolhida; as peças ficam soltas no papel, a escolhida marcada por um traço fino embaixo.'),
 (10,'FICA','"Bastien · Ônix · R$ 95   Ver a peça ›"','nome · cor · preço, como aprovado.'),
 (11,'FICA','Pontinho "combinam" em Todas','sinal pequeno e calmo.'),
 (12,'FICA','Régua Justa · Ideal · Larga','mostra o tamanho sem número técnico.'),
 (13,'REFAZ','Números 53 · 18 · 140 · 136','4 números técnicos em fila; ficam no "⌄ medidas" para quem quiser.'),
 (14,'REFAZ','Miniaturas do giro com graus (−35°…)','graus são linguagem técnica; a armação gira junto com o rosto, sem fileira de ângulos.'),
 (15,'REFAZ','"Guardada ✓" em texto','guardar usa o coração, o mesmo símbolo do site em todo lugar.'),
 (16,'REFAZ','Pílula "Comparar (3) ›" na foto','segunda caixa escura em cima do rosto; vai para a folha, ao lado do nome.'),
 (17,'FICA','Comparar em grade de fotos','é a ideia aprovada: ver o próprio rosto com cada peça.'),
 (18,'REFAZ','Medidas "47 · 22 · 145 mm" em cada foto','número técnico repetido; fica só nome · cor · preço. "Tirar" fica.'),
 (19,'FICA','Galeria em tela cheia, deslizando','é o gesto de quem compara fotos; fecha arrastando para baixo.'),
]
monta('/home/claude/lafouch/work/ideias/19-provador/luxo/inventario-A2-provador.jpg','Parte A · Inventário · provador virtual (8 estados) · celular',G,prv,
 ['Movimento: 0 transições e 0 animações; tudo troca de uma vez, em corte seco (vai para a parte C).',
  'Letra: 10 combinações; título em Fraunces 22 e 23 px (dois tamanhos para a mesma função).',
  'Cantos: 16, 18 e 8 px.',
  'Ícones: traço 1,8 (cadeado) ao lado do Provador de 0,6: duas famílias.',
  'A frase do cadeado se repete em 4 estados; basta uma vez, na leitura.'],larg=600,ncol=2)
