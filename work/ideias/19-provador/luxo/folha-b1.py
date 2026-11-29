# Folha da parte B1 (página da peça): Hoje (site aprovado + Provador + Grau junto da Cor) × Proposta (peca-luxo.js)
from PIL import Image, ImageDraw, ImageFont
F='/usr/share/fonts/opentype/inter/'
f=ImageFont.truetype(F+'Inter-Regular.otf',26); fb=ImageFont.truetype(F+'Inter-SemiBold.otf',30); ft=ImageFont.truetype(F+'Inter-SemiBold.otf',42)
k=0.46; H=Image.open('/tmp/inv/b1-hoje.png'); P=Image.open('/tmp/inv/b1-prop.png')
H=H.resize((int(H.width*k),int(H.height*k))); P=P.resize((int(P.width*k),int(P.height*k)))
comp=[('Favoritar','vai para o lado do COMPRAR, redondo de contorno (família do Provador virtual) — por quê: NN/g (pesquisa em 49 lojas): o favorito costuma ficar perto do "adicionar"; é a decisão "guardo para depois"'),
('Compartilhar','sai do alto e vai para o fim, numa linha fina — por quê: é secundário; não disputa com o nome (a estrela)'),
('Serviço','3 linhas calmas logo abaixo da compra: estojo/flanela/líquido, retire na loja, troca na retirada — por quê: NN/g (luxo = serviço); Baymard: a área de compra é a mais fraca das páginas. Fatos do projeto (brindes, retirada, termos); TEXTO A CONFIRMAR'),
('A peça no rosto','foto grande de quem usa, com legenda de crédito "Ela usa Céleste, rosé" — por quê: NN/g (mostrar a peça usada; ajuda a julgar o tamanho); nossa linguagem de revista (§21 pose de capa, §28 legenda). Lugar reservado: o Semp faz a foto'),
('Respiro','48 entre os blocos grandes (compra · rosto · medidas · mais armações)'),
('Letra','botões e rótulos em caixa alta 13 px 0,12 em (Yu et al. 2022; Cartier; Madë) — rótulos curtos só: NN/g avisa que texto longo cinza em caixa alta cansa'),
('Mantido da v3','cor em miniatura alinhada, grau em linha, foto solta, nome manda, degradê do Comprar'),
('Atenção','a Madë tem uma peça chamada "Celeste": o nome provisório precisa mudar (inspiração, nunca cópia)'),
('Fontes','ESTUDO.md §40 e §41')]
W=48+H.width+40+P.width+60+1040; HH=max(H.height,P.height)+220
o=Image.new('RGB',(W,HH),'#f4eeec'); d=ImageDraw.Draw(o)
d.text((48,36),'Parte B1 v4 · página da peça · celular · Hoje × Proposta, com o porquê e a fonte',fill='#2a1f27',font=ft)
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
