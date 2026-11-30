# IDEIAS 21 · Movimento, vídeo e acessibilidade — PARTE A: inventário (FICA / SAI / REFAZ / NOVO), medido no site real (mede-hoje.py) e no código (catalogo).
from PIL import Image, ImageDraw, ImageFont
F='/usr/share/fonts/opentype/inter/'
f=ImageFont.truetype(F+'Inter-Regular.otf',25); fb=ImageFont.truetype(F+'Inter-SemiBold.otf',25)
ft=ImageFont.truetype(F+'Inter-SemiBold.otf',40); fh=ImageFont.truetype(F+'Inter-SemiBold.otf',30); fn=ImageFont.truetype(F+'Inter-Bold.otf',21)
COR={'FICA':'#2f7d4f','SAI':'#b3261e','REFAZ':'#a8650f','NOVO':'#5A2443','DECIDIR':'#1f5f8b'}
def marca(d,x,y,n,v,r=18):
    d.ellipse((x-r,y-r,x+r,y+r),fill=COR[v]); t=str(n); w=d.textlength(t,font=fn); d.text((x-w/2,y-13),t,fill='white',font=fn)
def texto(d,x,y,t,fo,larg,cor='#2a1f27',lh=33):
    l=''
    for p in t.split():
        if l and d.textlength(l+' '+p,font=fo)>larg: d.text((x,y),l,fill=cor,font=fo); y+=lh; l=p
        else: l=(l+' '+p).strip()
    if l: d.text((x,y),l,fill=cor,font=fo); y+=lh
    return y
itens=[
 ('MOVIMENTO',None),
 (1,'FICA','Com "reduzir movimento" ligado, nada se mexe','Medido: 0 de 22 animações rodam (início e página da peça). Fica — mas hoje a regra está espalhada em 34 lugares do código; vira um lugar só.'),
 (2,'FICA','Camadas (menu, busca, sacola) que crescem do botão: 420 ms abrir, 280 ms fechar, curva .16,1,.3,1','Aprovado 22/11 (Fila 61). É a base de todo o resto: o mesmo tempo e a mesma curva para tudo (regra 17).'),
 (3,'FICA','Destaque do Início: foto surge da miniatura borrada, fica nítida, respira 3% em 10 s, fusão de 1,4 s','Aprovado 22/11. A mesma ideia passa a valer para TODA foto (item 6).'),
 (4,'REFAZ','Tempos e curvas: só no Início e na página da peça rodam 7 tempos (220, 280, 300, 320, 450, 500, 600 ms); no código há ~25 curvas e ~100 animações próprias','Vira um sistema só, num lugar do código: abrir 420 · fechar 280 · curva .16,1,.3,1. Medido por programa (A1–A6). É o que dá a sensação Apple: tudo se mexe do mesmo jeito.'),
 (5,'REFAZ','Toque: hoje dois jeitos (fundo tinge 6% e o botão encolhe para 95%)','Um só: o leve escurecido do A4 (aprovado 18/11), igual em todo botão; nada encolhe.'),
 (6,'REFAZ','Fotos aparecem com dois tempos (220 e 450 ms) e podem pular','Uma regra: o lugar da foto já reservado (A6, nada pula) e ela surge da miniatura borrada para a nítida, 420 ms.'),
 (7,'REFAZ','O "‹ voltar" da peça entra sozinho (botão 500 ms, seta 600 ms)','Vem junto com a página, sem movimento próprio (como o 61: o conteúdo vem com a camada).'),
 (8,'SAI','Botão flutuante "toca o sino" duas vezes (3 s) para chamar atenção','Luxo não chama, espera. A esfera da atendente aprovada já tem o movimento dela.'),
 (9,'SAI','Bolinha das "Últimas unidades" pulsando sem parar','Aprovado 28/11: aviso discreto. Pulsar para sempre também falha a acessibilidade (item 13).'),
 (10,'NOVO','Revelar ao rolar (Apple)','Cada BLOCO entra uma vez quando aparece: opacidade + sobe 8 px, 420 ms, a curva única; nunca some de novo; sem cascata item por item. Com "reduzir movimento": já aparece.'),
 ('VÍDEO DA PEÇA',None),
 (11,'NOVO','Vídeo como parte do ambiente (ESTUDO §45)','Mesmo cenário e largura das fotos, sem caixa; 1º quadro igual à foto; toca só quando aparece, mudo, laço de 6–10 s, para quando sai; legenda curta embaixo.'),
 (12,'NOVO','Pausar + som no canto de cima','Hoje o esboço aprovado só tem o som. A regra de acessibilidade WCAG 2.2.2 exige pausar o que se mexe sozinho por mais de 5 s ao lado de outro conteúdo.'),
 ('ACESSIBILIDADE',None),
 (13,'DECIDIR','Esfera da atendente com fios girando sem parar (aprovada 28/11)','Pela mesma regra 2.2.2, girar para sempre precisa de pausa. Minha recomendação: gira ao aparecer (3 s) e para; volta a girar só quando a atendente está respondendo. Com "reduzir movimento", parada.'),
 (14,'NOVO','"Reduzir movimento" num lugar só','Vídeo vira foto parada com ▶; revelar, fotos e camadas só com opacidade (150 ms, como o 61). Uma regra que vale para tudo.'),
]
W=2100; H=2200; o=Image.new('RGB',(W,H),'#f4eeec'); d=ImageDraw.Draw(o)
d.text((48,36),'Movimento, vídeo e acessibilidade · inventário do HOJE (site no ar, celular)',fill='#2a1f27',font=ft)
x,y,larg=48,120,960
for it in itens:
    if it[1] is None:
        if y>H-300: x+=larg+60; y=120
        d.text((x,y+8),it[0],fill='#7d6f77',font=fh); y+=56; continue
    n,v,nome,mot=it
    need=36+33*(1+int(d.textlength(nome,font=fb)/(larg-50)))+33*(1+int(d.textlength(mot,font=f)/(larg-50)))
    if y+need>H-60: x+=larg+60; y=120
    marca(d,x+18,y+16,n,v); y=texto(d,x+48,y,f'{v} · {nome}',fb,larg-50,cor=COR[v]); y=texto(d,x+48,y+2,mot,f,larg-50)+18
o=o.crop((0,0,W,min(H,max(y+60,1200)))) if x==48 else o
o.save('inventario-movimento.jpg',quality=88); print(o.size,x,y)
