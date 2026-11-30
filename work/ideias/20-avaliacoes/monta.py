# IDEIAS 20 · monta os esboços (Hoje × Proposta lado a lado, celular). Fotos de cap-hoje.py e roda-aval.py em /tmp/inv.
from PIL import Image, ImageDraw, ImageFont
F='/usr/share/fonts/opentype/inter/'
f=ImageFont.truetype(F+'Inter-Regular.otf',25); fb=ImageFont.truetype(F+'Inter-SemiBold.otf',25)
ft=ImageFont.truetype(F+'Inter-SemiBold.otf',40); fh=ImageFont.truetype(F+'Inter-SemiBold.otf',30)
TINTA='#2a1f27'; VINHO='#943d6f'
def texto(d,x,y,t,fo,larg,cor=TINTA,lh=33):
    l=''
    for p in t.split():
        if l and d.textlength(l+' '+p,font=fo)>larg: d.text((x,y),l,fill=cor,font=fo); y+=lh; l=p
        else: l=(l+' '+p).strip()
    if l: d.text((x,y),l,fill=cor,font=fo); y+=lh
    return y
def corte(arq,y0,y1,k=0.75):
    im=Image.open(arq).crop((0,int(y0*2),780,int(y1*2))); return im.resize((int(780*k),int(im.height*k)))
def folha(out,titulo,cols,difs,rodape):
    larg_c=max(c[1].width for c in cols); alt=max(c[1].height for c in cols)
    W=48+len(cols)*(larg_c+40)+760; H=max(150+alt+60, 150+60+sum(40+33*(1+len(t)//52) for t in difs)+300)
    o=Image.new('RGB',(W,H),'#f4eeec'); d=ImageDraw.Draw(o); d.text((48,36),titulo,fill=TINTA,font=ft)
    x=48
    for nome,im in cols:
        d.text((x,104),nome,fill=TINTA if nome.startswith('HOJE') else VINHO,font=fh); o.paste(im,(x,150)); d.rectangle((x,150,x+im.width-1,150+im.height-1),outline='#e0d5d2'); x+=larg_c+40
    y=104; d.text((x,y),'Diferenças Hoje × Proposta, com o porquê',fill=VINHO,font=fh); y+=50
    for i,t in enumerate(difs,1): y=texto(d,x,y,f'{i}. {t}',f,700)+10
    y+=10; d.text((x,y),'Aprovados incluídos',fill=VINHO,font=fh); y+=46
    y=texto(d,x,y,rodape,f,700)
    o.save(out,quality=88); print(out,o.size)
I='/tmp/inv/'
folha('esboco-20a-peca-avaliacoes.jpg','Avaliações · página da peça (Lucien) · celular · v5',
 [('HOJE · site no ar',corte(I+'hoje-com.png',1370,2010)),('PROPOSTA v5 · depois do vídeo',corte(I+'av-pagina.png',1020,2200))],
 ['Lugar: a seção solta no fim, depois do caminho "Catálogo › Solares", fica logo depois do vídeo da peça e antes de "Você também pode gostar" (ordem do dono, 14:36): linhas → vídeo → Avaliações → sugestões. As avaliações fecham o que é desta peça, logo antes da saída para as outras. Sem vídeo, vêm logo depois das linhas.',
  'Sempre à vista, sem linha que abre e fecha (dono 14:23): a avaliação é prova de confiança, não detalhe — escondida, quase ninguém abre.',
  'Título "Avaliações" na letra dos títulos da página (Fraunces 20 px, como "Você também pode gostar"), 48 px depois do vídeo (L3); sai o rótulo vinho em caixa alta.',
  'Cor: as estrelas douradas (#C9952B) passam para a tinta da página; a vazia fica no tom da linha (regra 17).',
  'Barras 5★…1★: SAEM (dono 14:28), e o filtro junto. Com poucas avaliações por peça (os modelos mudam o tempo todo) elas ocupavam meia tela para dizer o mesmo que o 4,8; Moscot, JMM e Madë mostram só a nota e o número. As notas baixas continuam na lista, que mostra as mais recentes com qualquer nota.',
  'Cada avaliação: sai a caixa com borda e folga de 14 px; entra linha fina com 16 / 8 px (regra 15; L3). Ordem: estrelas e data → nome · cidade → texto. A data é nova: mostra se é recente.',
  'Selo "✓ Compra verificada · retirou na loja/delivery": SAI de cada avaliação (dono 14:32). Só quem comprou consegue avaliar (a nuvem confere o pedido entregue), então o selo em todas não distingue nenhuma; o resumo "23 avaliações de quem comprou" diz isso uma vez. O jeito de entrega não ajuda a decidir e expõe a cliente.',
  'Lista: em vez de todas empilhadas, as 3 mais recentes e "Ver todas as 23 ›", que abre a tela própria (esboço 20b).'],
 'Página da peça B1 v21 (linhas de 56 px, letra e cores do ambiente B ponte, ação #5A2443, vídeo com o som no canto de cima). Textos das avaliações = EXEMPLO (o site não tem nenhuma de verdade). A v1 (linha ⌄), a v2 (barras) a v3 (selo em cada uma) e a v4 (antes do vídeo) foram superadas.')
folha('esboco-20b-avaliacoes-estados.jpg','Avaliações · os outros estados · celular · v4',
 [('PROPOSTA · só 3 avaliações',corte(I+'av-poucas.png',1500,2100)),('PROPOSTA · Ver todas ›',Image.open(I+'av-todas.png').resize((585,1266)))],
 ['Com 1 a 4 avaliações: embaixo do título, só "3 avaliações de quem comprou", sem nota (Baymard: nota alta com poucas avaliações gera desconfiança). As avaliações aparecem normalmente; sem "Ver todas" (já estão todas ali).',
  'Sem nenhuma avaliação: a seção não aparece (igual hoje). Convidar a avaliar ali não serve: quem vê a página ainda não comprou; o pedido de opinião continua em Minha conta › Pedidos (59g).',
  '"Ver todas" abre uma TELA com título "Avaliações" e "‹ Lucien" sob o botão do menu (lista longa = lugar, regra 16; voltar alinhado como no esboço 122). Mesmo resumo (4,8 e o número), todas as avaliações, das mais recentes para as mais antigas.',
  'Fica de fora, para estudo à parte (dono 14:13): foto da cliente.'],
 'Os mesmos da 20a. Saíram a v1 (linha ⌄), a v2 (barras e filtro) e a v3 (selo em cada avaliação). Bloco de avaliações no Início: próxima parte.')
