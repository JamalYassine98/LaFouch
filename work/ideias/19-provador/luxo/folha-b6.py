# Folha da B1 v6 (refeita, Lucien SL2290): Hoje (site aprovado) × Proposta + galeria 2ª foto + comparador com fundamentos
from PIL import Image, ImageDraw, ImageFont
F='/usr/share/fonts/opentype/inter/'
f=ImageFont.truetype(F+'Inter-Regular.otf',26); fb=ImageFont.truetype(F+'Inter-SemiBold.otf',30); ft=ImageFont.truetype(F+'Inter-SemiBold.otf',42)
k=0.5; H=Image.open('/tmp/inv/b6-hoje.png'); P=Image.open('/tmp/inv/b6-prop.png'); G=Image.open('/tmp/inv/b6-gal2.png')
H=H.resize((int(H.width*k),int(H.height*k))); P=P.resize((int(P.width*k),int(P.height*k))); G=G.resize((int(G.width*k*1),int(G.height*k*1)))
comp=[('Princípio','refeito do zero com 4 regras: nada em cima da foto · UM botão cheio · as outras ações num grupo só · detalhes em linhas que abrem no lugar'),
('Foto','galeria que desliza: peça de estúdio + peça no rosto (fotos do Semp); o marcador fica embaixo, fora da foto — por quê: NN/g (mostrar a peça usada); o coração, o compartilhar e o aviso não cobrem mais a peça (dono 10:19)'),
('Nome','Lucien + frase + "Âmbar · R$ 95" — a mesma linha dos cartões aprovados do início (um lugar só); ordem foto → nome → preço das 4 casas (§42)'),
('Cor','só aparece com 2 cores ou mais (regra aprovada no início); o Lucien tem uma'),
('Comprar','o único botão cheio, com o degradê da identidade — por quê: um só botão principal por tela (Visa, SAP, Meta: dois principais disputam e confundem)'),
('3 ações','Provador virtual · Guardar · Compartilhar: iguais, ícone fino em cima e nome embaixo, sem caixa — por quê: ações de apoio ficam abaixo do principal, sem peso (botões "fantasma"); antes eram 3 desenhos diferentes brigando (contorno, ícone na foto, ícone na linha)'),
('Linhas','Detalhes e medidas (52 · 20 · 145 mm) ⌄ · Embalagem ⌄ · Retirada e troca ⌄ · Falar com a atendente (a esfera aprovada) — por quê: JMM, Oliver Peoples, Moscot (§42); regra 16'),
('Sai','"Toque para ampliar", marca d\'água, código SL2290, etiquetas, descrição automática, quantidade, trilha (inventário A)'),
('Dados reais','preço, medidas e material do site (SL2290). Achado: o início aprovado mostra "R$ 125" para o Lucien e o site R$ 95 — conferir'),
('Fontes','ESTUDO.md §42 e §43')]
W=48+H.width+40+P.width+40+G.width+60+980; HH=max(H.height,P.height)+240
o=Image.new('RGB',(W,HH),'#f4eeec'); d=ImageDraw.Draw(o)
d.text((48,36),'Parte B1 v6 · página da peça REFEITA, limpa · Lucien (SL2290) · celular',fill='#2a1f27',font=ft)
x=48; d.text((x,110),'HOJE (aprovado)',fill='#2a1f27',font=fb); o.paste(H,(x,160)); x+=H.width+40
d.text((x,110),'PROPOSTA',fill='#943d6f',font=fb); o.paste(P,(x,160)); x+=P.width+40
d.text((x,110),'deslizando: 2ª foto',fill='#943d6f',font=fb); o.paste(G,(x,160)); x+=G.width+60
y=160; d.text((x,y),'O que muda, por quê e de onde',fill='#2a1f27',font=fb); y+=60
def wrap(t,w):
    L=[];l=''
    for p in t.split():
        if l and d.textlength(l+' '+p,font=f)>w: L.append(l); l=p
        else: l=(l+' '+p).strip()
    return L+[l]
for a,t in comp:
    d.text((x,y),a,fill='#943d6f',font=fb)
    for l in wrap(t,980-200): d.text((x+200,y+2),l,fill='#2a1f27',font=f); y+=36
    y+=16
o.save('/home/claude/lafouch/work/ideias/19-provador/luxo/esboco-B1v6-lucien.jpg',quality=88); print(o.size)
