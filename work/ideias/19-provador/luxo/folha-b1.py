# Folha da parte B1 (página da peça): Hoje (site aprovado + Provador + Grau junto da Cor) × Proposta (peca-luxo.js)
from PIL import Image, ImageDraw, ImageFont
F='/usr/share/fonts/opentype/inter/'
f=ImageFont.truetype(F+'Inter-Regular.otf',26); fb=ImageFont.truetype(F+'Inter-SemiBold.otf',30); ft=ImageFont.truetype(F+'Inter-SemiBold.otf',42)
k=0.46; H=Image.open('/tmp/inv/b1-hoje.png'); P=Image.open('/tmp/inv/b1-prop.png')
H=H.resize((int(H.width*k),int(H.height*k))); P=P.resize((int(P.width*k),int(P.height*k)))
comp=[('Fica','topo, ‹ Início, botão Provador virtual, rodapé, atendente; degradê do Comprar — por quê: identidade; reprovado o liso (dono 13/11)'),
('—','sai: "Toque para ampliar", marca d\'água, etiquetas, descrição automática, quantidade, trilha (inventário A aprovado)'),
('Botões e rótulos','COMPRAR, PROVADOR VIRTUAL, COR, GRAU, MEDIDAS: caixa alta 13 px espaçada 0,12 em, UMA medida — por quê: caixa alta parece mais premium (Yu et al. 2022, J. of Retailing); Cartier 13 px/1,5 px; Madë usa assim'),
('Cor','miniatura da peça na cor, sem caixa, traço fino na escolhida — por quê: bolinha não mostra tartaruga nem lente (guia de variantes 2026; Baymard óculos; GoodUI 95); padrão do site'),
('Alinhamento','miniatura na margem 15 — causa achada: folga de 6 px da caixa antiga (inset 6); sem caixa, sem folga'),
('Coração','coração e compartilhar juntos ao lado do nome, centrados nele — por quê: proximidade (Gestalt) e L2; na foto ficava longe da armação'),
('Foto','solta no papel, largura toda, 256 px — por quê: o nome e o preço cabem na 1ª tela; a peça é a estrela (§19)'),
('Grau','linha fina com os 6 valores inteiros — por quê: L4 (nada cortado); mesma marca de escolhido da cor'),
('Nome e preço','Fraunces 32 manda, preço Inter 17 normal — por quê: preço grosso grita oferta; luxo não grita (§1, §24)'),
('Frase','"Leve como um céu de manhã." (provisória; método do Semp §18)'),
('Letra','Inter 13 / 15 / 17 + Fraunces 32 e 20: 5 combinações (antes 14) — só letras que o site já carrega'),
('Fontes','ESTUDO.md §40 (com as referências)')]
W=48+H.width+40+P.width+60+1040; HH=max(H.height,P.height)+220
o=Image.new('RGB',(W,HH),'#f4eeec'); d=ImageDraw.Draw(o)
d.text((48,36),'Parte B1 v3 · página da peça · celular · Hoje × Proposta, com o porquê e a fonte',fill='#2a1f27',font=ft)
d.text((48,110),'HOJE (aprovado)',fill='#2a1f27',font=fb); d.text((48+H.width+40,110),'PROPOSTA',fill='#943d6f',font=fb)
o.paste(H,(48,160)); o.paste(P,(48+H.width+40,160))
x=48+H.width+40+P.width+60; y=160; d.text((x,y),'Comparador · o que muda, por quê e de onde',fill='#2a1f27',font=fb); y+=60
def wrap(t,w):
    L=[];l=''
    for p in t.split():
        if l and d.textlength(l+' '+p,font=f)>w: L.append(l); l=p
        else: l=(l+' '+p).strip()
    return L+[l]
for a,t in comp:
    d.text((x,y),a,fill='#943d6f',font=fb)
    for l in wrap(t,1040-300): d.text((x+300,y+2),l,fill='#2a1f27',font=f); y+=36
    y+=16
y+=20
for l in wrap('Nota: no simulador o Fraunces é o arquivo 600 (o único guardado no projeto); no site sai o 500. O nome "Céleste" e a frase são provisórios (Semp).',1040): d.text((x,y),l,fill='#7d6f77',font=f); y+=36
o.save('/home/claude/lafouch/work/ideias/19-provador/luxo/esboco-B1-peca.jpg',quality=88); print(o.size)
