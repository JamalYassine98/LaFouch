# Folha da parte B1 (página da peça): Hoje (site aprovado + Provador + Grau junto da Cor) × Proposta (peca-luxo.js)
from PIL import Image, ImageDraw, ImageFont
F='/usr/share/fonts/opentype/inter/'
f=ImageFont.truetype(F+'Inter-Regular.otf',26); fb=ImageFont.truetype(F+'Inter-SemiBold.otf',30); ft=ImageFont.truetype(F+'Inter-SemiBold.otf',42)
k=0.46; H=Image.open('/tmp/inv/b1-hoje.png'); P=Image.open('/tmp/inv/b1-prop.png')
H=H.resize((int(H.width*k),int(H.height*k))); P=P.resize((int(P.width*k),int(P.height*k)))
comp=[('Fica','topo, ‹ Início, botão Provador virtual (aprovado), rodapé, atendente'),
('—','sai: aviso "Toque para ampliar", marca d\'água, etiquetas Feminino/Acetato, descrição automática, quantidade − 1 +, trilha Catálogo › … (5, 6, 13, 14, 16, 19)'),
('3','foto solta no papel, largura toda, sem cartão branco nem borda; mais baixa (256 px), para o nome e o preço caberem na 1ª tela'),
('4 · 7 · 10','ícones numa família só: traço de 1,2 px visível em qualquer tamanho; coração e compartilhar juntos ao lado do nome, centrados nele (saem da foto e da linha do código)'),
('8','cor = miniatura da peça na cor (o padrão do site em sol, armação e leitura), sem caixa; a escolhida com traço fino embaixo, igual ao grau; rótulo "Cor  Rosé" sem caixa alta e sem ponto'),
('9','grau = linha fina com os 6 valores inteiros (nada cortado), o escolhido em tinta com traço embaixo'),
('10','"Armação redonda · acetato" no lugar de "AC1055 · ARMAÇÃO · ACETATO"'),
('11 · 12','nome em Fraunces 32 manda; preço em Inter 17, peso normal'),
('14','a frase da peça (3 a 6 palavras, método §18): "Leve como um céu de manhã." — provisória, o Semp escreve'),
('17','Comprar com o degradê da identidade (o liso foi reprovado em 13/11); sai só o preço repetido e o ícone da sacola; sobe para logo depois da frase'),
('15','medidas em linhas finas: Lente 48 mm · Ponte 21 mm · Haste 145 mm, depois do Comprar (detalhe para quem quer)'),
('18','Mais armações: cartões aprovados do início, sem caixa: nome · cor · preço'),
('Letra','de 14 para 5 combinações: Inter 13 / 15 / 17 (400 e 500) + Fraunces 32 e 20 (500) — só letras que o site já carrega'),
('Espaço','só 8 / 16 / 24 / 32 / 48 entre os blocos'),
('Cantos','só o botão redondo; foto e miniaturas sem canto (antes 8 tipos)'),
('Medido','tudo na margem 15–375; grau 15–375 sem corte; linha ≥ 44 px em cor, grau e medidas')]
W=48+H.width+40+P.width+60+1040; HH=max(H.height,P.height)+220
o=Image.new('RGB',(W,HH),'#f4eeec'); d=ImageDraw.Draw(o)
d.text((48,36),'Parte B1 · página da peça · celular · Hoje × Proposta',fill='#2a1f27',font=ft)
d.text((48,110),'HOJE (aprovado)',fill='#2a1f27',font=fb); d.text((48+H.width+40,110),'PROPOSTA',fill='#943d6f',font=fb)
o.paste(H,(48,160)); o.paste(P,(48+H.width+40,160))
x=48+H.width+40+P.width+60; y=160; d.text((x,y),'Comparador Hoje × Proposta (números = inventário A1)',fill='#2a1f27',font=fb); y+=60
def wrap(t,w):
    L=[];l=''
    for p in t.split():
        if l and d.textlength(l+' '+p,font=f)>w: L.append(l); l=p
        else: l=(l+' '+p).strip()
    return L+[l]
for a,t in comp:
    d.text((x,y),a,fill='#943d6f',font=fb)
    for l in wrap(t,1040-170): d.text((x+170,y+2),l,fill='#2a1f27',font=f); y+=36
    y+=16
y+=20
for l in wrap('Nota: no simulador o Fraunces é o arquivo 600 (o único guardado no projeto); no site sai o 500. O nome "Céleste" e a frase são provisórios (Semp).',1040): d.text((x,y),l,fill='#7d6f77',font=f); y+=36
o.save('/home/claude/lafouch/work/ideias/19-provador/luxo/esboco-B1-peca.jpg',quality=88); print(o.size)
