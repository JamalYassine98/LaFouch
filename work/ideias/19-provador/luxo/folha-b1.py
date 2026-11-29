# Folha da parte B1 (página da peça): Hoje (site aprovado + Provador + Grau junto da Cor) × Proposta (peca-luxo.js)
from PIL import Image, ImageDraw, ImageFont
F='/usr/share/fonts/opentype/inter/'
f=ImageFont.truetype(F+'Inter-Regular.otf',26); fb=ImageFont.truetype(F+'Inter-SemiBold.otf',30); ft=ImageFont.truetype(F+'Inter-SemiBold.otf',42)
k=0.46; H=Image.open('/tmp/inv/b1-hoje.png'); P=Image.open('/tmp/inv/b1-prop.png')
H=H.resize((int(H.width*k),int(H.height*k))); P=P.resize((int(P.width*k),int(P.height*k)))
comp=[('Pesquisa','páginas de 4 casas de óculos: Jacques Marie Mage, Oliver Peoples, Moscot e Madë (ESTUDO §42)'),
('Ordem','foto → nome → preço → cor → grau → COMPRAR — por quê: é a ordem das 4 (JMM, Oliver Peoples, Moscot, Madë); antes o nome vinha depois das escolhas'),
('Favoritar','volta para a foto, no canto, colado na armação e na margem — por quê: seu ponto era o espaço até a armação (a foto ficou mais baixa, 256 px); ao lado do COMPRAR não faz sentido (reprovado 10:12)'),
('Compartilhar','junto do coração, no canto da foto — as duas ações sobre a peça num lugar só. Nas 4 casas não há compartilhar: se quiser, ele sai'),
('Atendente','"FALAR COM A ATENDENTE" logo abaixo do COMPRAR — por quê: JMM põe "Contact an advisor" junto do "Add to bag" (atendimento pessoal = luxo, NN/g); usa a atendente aprovada'),
('Peça no rosto','foto grande + legenda "Ela usa Céleste em rosé, tamanho 48" — por quê: Moscot e Oliver Peoples dizem a cor e o tamanho que a modelo usa; NN/g: mostrar a peça usada'),
('Seções','Medidas · Embalagem ⌄ · Retirada e troca ⌄ · Cuidados ⌄ — por quê: JMM (Produto, Detalhes, Embalagem, Cuidados, Feitio) e Oliver Peoples ("Premium packaging", "Shipping, warranties"); regra 16 (ler = ⌄). Sai a lista solta de serviço da v4'),
('Mantido','cor em miniatura, grau em linha, letra dos botões, degradê do Comprar, foto solta'),
('Atenção','a Madë tem "Celeste": o nome provisório precisa mudar')]
W=48+H.width+40+P.width+60+1040; HH=max(H.height,P.height)+220
o=Image.new('RGB',(W,HH),'#f4eeec'); d=ImageDraw.Draw(o)
d.text((48,36),'Parte B1 v5 · página da peça · celular · Hoje × Proposta, com o porquê e a fonte',fill='#2a1f27',font=ft)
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
