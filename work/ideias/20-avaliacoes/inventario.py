# IDEIAS 20 · Avaliações — PARTE A: inventário do que o site faz hoje (FICA / SAI / REFAZ), com o porquê e a fonte.
# Foto: cap-hoje.py (site real no simulador; textos das avaliações marcados EXEMPLO). Medidas: DOM do site no simulador.
from PIL import Image, ImageDraw, ImageFont
F='/usr/share/fonts/opentype/inter/'
f=ImageFont.truetype(F+'Inter-Regular.otf',26); fb=ImageFont.truetype(F+'Inter-SemiBold.otf',26)
ft=ImageFont.truetype(F+'Inter-SemiBold.otf',40); fh=ImageFont.truetype(F+'Inter-SemiBold.otf',30); fn=ImageFont.truetype(F+'Inter-Bold.otf',22)
COR={'FICA':'#2f7d4f','SAI':'#b3261e','REFAZ':'#a8650f','NOVO':'#5A2443'}
def marca(d,x,y,n,v,r=19):
    d.ellipse((x-r,y-r,x+r,y+r),fill=COR[v],outline='white',width=3); t=str(n); w=d.textlength(t,font=fn); d.text((x-w/2,y-14),t,fill='white',font=fn)
def texto(d,x,y,t,fo,larg,cor='#2a1f27',lh=34):
    l=''
    for p in t.split():
        if l and d.textlength(l+' '+p,font=fo)>larg: d.text((x,y),l,fill=cor,font=fo); y+=lh; l=p
        else: l=(l+' '+p).strip()
    if l: d.text((x,y),l,fill=cor,font=fo); y+=lh
    return y
im=Image.open('/tmp/inv/hoje-com.png').crop((0,2*1100+440,780,2*1100+1800)); k=0.62; im=im.resize((int(im.width*k),int(im.height*k)))
GU=50; P=Image.new('RGB',(im.width+2*GU,im.height),'#f4eeec'); P.paste(im,(GU,0)); d=ImageDraw.Draw(P)
y0=440  # topo do recorte (px da foto 2x)
for n,v,yy,xx in [(1,'REFAZ',757,20),(2,'REFAZ',860,20),(3,'REFAZ',1070,20),(4,'REFAZ',1300,20),(5,'FICA',1305,760),(6,'SAI',1700,20)]:
    marca(d,GU//2 if xx<700 else GU+im.width+GU//2,int((yy-y0)*k)+8,n,v)
itens=[
 (1,'REFAZ','Seção solta no fim, depois do caminho "Catálogo › Solares", com título vinho em caixa alta','Vira a 5ª linha ⌄ da página da peça aprovada (B1): "Avaliações · 4,8 (23)". Ler = linha ⌄ que abre no lugar (regra 16); JMM, Oliver Peoples e Moscot põem tudo o que é leitura em linhas (ESTUDO §42). Continua no fim da página, como o dono pediu em 07/11.'),
 (2,'REFAZ','Número 4,8 grande + 5 estrelas douradas','O dourado (#C9952B) não é cor do site (regra 17: verde, vermelho, amarelo, vinho). Estrelas em tinta, pequenas; o número na letra da página. A nota só aparece com 5 avaliações ou mais (Baymard: nota alta com poucas avaliações gera desconfiança).'),
 (3,'REFAZ','Barras 5★…1★ que não fazem nada','Tocar numa barra filtra a lista (Baymard: a distribuição pesa mais que os textos e as pessoas querem ler as notas baixas). Medido: o começo das barras varia de 40 a 43 px e o fim, de 341 a 348 px, porque "83%" e "0%" têm larguras diferentes → números de mesma largura (regra 14).'),
 (4,'REFAZ','Cada avaliação numa caixa com borda (folga de 14 px)','Linhas finas, sem caixa, como o resto do ambiente aprovado (regra 15); 14 px está fora da escala 8/16/24 (regra 14 L3).'),
 (5,'FICA','"✓ Compra verificada · retirou na loja/delivery"','É o que dá confiança: só quem comprou (pedido entregue) avalia — a nuvem confere. Fica o texto; o peso cai de negrito 12 px para normal (o verde continua: é "certo").'),
 (6,'SAI','Todas as avaliações empilhadas na página (até 200)','Ficam as 3 mais recentes + "Ver todas as 23 ›", que abre uma TELA própria com "‹ Lucien" (lista longa = lugar, regra 16 — corrige o meu §44, que dizia janela de baixo; janela é para tarefa).'),
 (7,'FICA','Sem avaliações = a seção não aparece','Convidar a avaliar ali não serve: quem vê a página ainda não comprou. Com 1 a 4: a linha mostra só "Avaliações (3)", sem nota.'),
 (8,'FICA','Pedir a opinião só depois de entregue, em Minha conta › Pedidos ("Avaliar a compra ›", 59g) e moderar no app (Site › Avaliações, 58g)','Aprovados (17/11 e 22/11). Não muda nada.'),
 (9,'SAI','Foto da cliente — fica para depois, em estudo à parte (dono 29/11 14:13)','Mexe em Minha conta (pôr e tirar a foto), na política de privacidade (Lei 7593/2025, plena em nov/2027) e na promessa das câmeras (provador e guia: nada sai do celular). Delicado: estudo separado.'),
]
W=P.width+48*2+2*(640+40); H=max(P.height+170,2050)
o=Image.new('RGB',(W,H),'#f4eeec'); dd=ImageDraw.Draw(o)
dd.text((48,36),'Avaliações · inventário do HOJE (site no ar, página do Lucien) · celular',fill='#2a1f27',font=ft)
o.paste(P,(48,120)); x=48+P.width+48; y=120; larg=640
for n,v,nome,motivo in itens:
    need=40+34*(1+int(dd.textlength(nome,font=fb)/(larg-50)))+34*(1+int(dd.textlength(motivo,font=f)/(larg-50)))+18
    if y+need>H-60: x+=larg+40; y=120
    marca(dd,x+19,y+17,n,v); y=texto(dd,x+48,y,f'{v} · {nome}',fb,larg-50,cor=COR[v])
    y=texto(dd,x+48,y+2,motivo,f,larg-50)+18
y+=6; dd.text((x,y),'Achado no código',fill='#5A2443',font=fh); y+=44
y=texto(dd,x,y,'· O site embrulha a função das avaliações depois (lf-site.js linha 4968: var _avP=avalPinta) para esconder a seção vazia e tirar o botão "Escrever". É remendo (regra 12): no novo, uma função só faz tudo isso.',f,larg)+6
y=texto(dd,x,y,'· Os textos das avaliações nesta foto são EXEMPLO: a nuvem não responde deste computador e o site ainda não tem avaliação de verdade.',f,larg)
o.save('inventario-avaliacoes.jpg',quality=88); print(o.size)
