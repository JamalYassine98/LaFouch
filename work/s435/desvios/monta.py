# ESBOCO 29/11 — monta as imagens Aprovado × Publicado (v641) de cada desvio
from PIL import Image,ImageDraw,ImageFont
F='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf';FB='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
f1=ImageFont.truetype(FB,26);f2=ImageFont.truetype(F,19);f3=ImageFont.truetype(F,22)
E='/home/claude/lafouch/work/s435/'
def col(p,box=None,h=None,W=520):
  im=Image.open(p).convert('RGB')
  if box: im=im.crop(box)
  elif h: im=im.crop((0,0,im.size[0],min(h,im.size[1])))
  return im.resize((W,int(im.size[1]*W/im.size[0])))
def figura(nome,titulo,cols,notas):
  ims=[(r,s,col(*a)) for r,s,a in cols];W=sum(i.size[0] for _,_,i in ims)+24*(len(ims)+1)
  Hc=max(i.size[1] for _,_,i in ims);hn=34*len(notas)+30
  S=Image.new('RGB',(W,90+Hc+70+hn),(246,244,241));d=ImageDraw.Draw(S)
  d.text((24,22),titulo,font=f1,fill=(30,20,26));x=24
  for r,s,i in ims:
    cor=(148,61,111) if r.startswith('APROVADO') else (180,40,40) if r.startswith('PUBLICADO') else (60,60,60)
    d.text((x,62),r,font=f3,fill=cor);d.text((x,88),s,font=f2,fill=(90,90,90));S.paste(i,(x,118));x+=i.size[0]+24
  y=118+Hc+30
  for n in notas: d.text((24,y),n,font=f3,fill=(30,20,26));y+=34
  S.save(nome,quality=88);print(nome,S.size)
P=lambda n:'pub_%s_esc.png'%n
figura('D01_voltar_sem_inicio.jpg','D01 · Telas abertas do Início sem "‹ Início" (regra 16, aprovado 54)',[
 ('APROVADO · 54 (20–22/11)','guardiao/esboco_54_precos_guardiao_escuro.jpg',(E+'guardiao/esboco_54_precos_guardiao_escuro.jpg',(860,115,1645,1300))),
 ('PUBLICADO · v641','Preços — sem "‹ Início"',(P('precos'),None,1400)),
 ('PUBLICADO · v641','Clientes — sem "‹ Início"',(P('clientes'),None,1400)),
 ('PUBLICADO · v641','Atacado — sem "‹ Início"',(P('atacado'),None,1400))],
 ['1. Preços, Clientes, Atacado e Pendências abrem sem "‹ Início" (o 54 mostra "‹ INÍCIO").',
  '2. O voltar (seta, navegador e Android simulado) deu a mesma tela nos 21 caminhos testados no v641 — ver D00 para o celular.'])
figura('D02_frase_sob_o_titulo.jpg','D02 · Frase explicativa embaixo do título (83; dono 24/11 02:28: "sim, saem")',[
 ('APROVADO · 89b + 83','Fornecedores (a frase sai pelo 83)',(E+'pendentes/esboco_89b_fornecedores_escuro.jpg',(840,100,1620,1100))),
 ('PUBLICADO · v641','Fornecedores',(P('fornecedores'),None,1300)),
 ('PUBLICADO · v641','Regras',(P('regras'),None,1300)),
 ('PUBLICADO · v641','Reservas',(P('reservas'),None,1300)),
 ('PUBLICADO · v641','Site',(P('site'),None,1300))],
 ['Ficam no v641: Pendências "O que precisa de você agora." · Regras "O que cada preço precisa cobrir" · Clientes · Atacado · Catálogo',
  '"Escolha a peça e venda." · Fornecedores · Reservas "Caixa, contas e reserva" + o parágrafo · Peças, Site, Resultados (índices).',
  'Fornecedores: a frase SOBRE o título (print do dono) não aparece no v641 simulado — a prova do Argus cobre (nenhum texto em cima de outro).'])
figura('D03_mais_redondo.jpg','D03 · Adicionar = "+" redondo ao lado do título (regra 15, aprovado 86)',[
 ('APROVADO · 86 v2','Despesas',(E+'varredura/titulos/esboco_86_titulos_linhas_escuro.jpg',(2905,90,3320,964),None,420)),
 ('APROVADO · 86 v2','Caixa',(E+'varredura/titulos/esboco_86_titulos_linhas_escuro.jpg',(1245,90,1660,964),None,420)),
 ('PUBLICADO · v641','Despesas "+ Nova"',(P('despesas'),None,1300,420)),
 ('PUBLICADO · v641','Caixa "+ Novo objetivo"',(P('caixa'),None,1300,420)),
 ('PUBLICADO · v641','Atacado "+ Novo acesso"',(P('atacado'),None,1300,420))],
 ['Despesas "+ Nova" (pílula) · Caixa "+ Novo objetivo" (botão largo, dentro do cartão) · Atacado "+ Novo acesso" (pílula).',
  'Aprovado: o "+" redondo ao lado do título, como Inventário, Fornecedores e Clientes já fazem no v641.'])
figura('D04_janelas.jpg','D04 · Janelas: Adicionar e Chegou mercadoria na família velha (regra 15, aprovados 44a e 88)',[
 ('APROVADO · 44a','Adicionar = janela de baixo',(E+'cadastro/esboco_44a_adicionar.jpg',(860,105,1645,1810))),
 ('PUBLICADO · v641','Adicionar = caixa no topo',('pub_adicionar_esc.png',None,1664)),
 ('PUBLICADO · v641','Chegou mercadoria = 2ª janela',('pub_chegou_esc.png',None,1664))],
 ['1. Adicionar abre como caixa no TOPO, sem a alça (.modal velha). Aprovado: janela de baixo, com a alça.',
  '2. Chegou mercadoria abre uma 2ª janela por cima, com "Fechar", a frase "Duas opções." e "Preencher à mão" repetido.',
  '   Aprovado: troca o conteúdo da mesma janela (etapa com "‹ Adicionar"), sem Fechar, sem frase, sem repetir.'])
figura('D05_regras.jpg','D05 · Preços › Regras: linhas fora do 62 (valor colado no título, sem ícones)',[
 ('APROVADO · 62','Regras',(E+'titan/esboco_62_regras_titan.jpg',(1677,110,2457,2125))),
 ('PUBLICADO · v641','Regras',(P('regras'),None,2100)),
 ('PUBLICADO · v641','Taxas da maquininha aberta',(P('regras-taxas'),(0,560,780,1700),None))],
 ['1. "IVA · 10%", "Colchão · 13,0%", "Cotação nos preços · G$ 6.800": o valor vai no título; no 62 ele fica à direita da linha.',
  '2. Só "Contas do mês" tem ícone; no 62 toda linha tem o seu. 3. A frase de ajuda fica embaixo dos campos (sai, 83).'])
figura('D06_copias_e_backup.jpg','D06 · Ajustes › Cópias e nuvem e a janela "Arquivo de backup" (46d, 89a, 86 v2, regra 16)',[
 ('APROVADO · 89a','Ajustes (linhas fechadas)',(E+'pendentes/esboco_89a_aviso_amarelo_escuro.jpg',(840,100,1620,1790))),
 ('PUBLICADO · v641','Cópias e nuvem aberta',(P('copias'),None,1700)),
 ('PUBLICADO · v641','Arquivo de backup',('pub_backup_esc.png',(0,1000,780,2134),None))],
 ['1. (Instagram sem "⌄" fica: decisão do dono 25/11.) 2. Aberta: título grande serifado "Ainda sem cópia" + "sem cópia ainda" (repete a linha).',
  '3. As linhas de dentro começam na margem (nas outras dobras, no eixo do texto). 4. "30/10/2026, 16:30" → "30/10 · 16:30".',
  '5. Janela: "Voltar no tempo" centrado com o "›" solto embaixo (e repete a linha da dobra); Exportar e Importar em botões grandes.',
  '   Esta janela não tem esboço aprovado: a ESBOCO faz o esboço antes (regra 5).'])
figura('D07_pendencias.jpg','D07 · Pendências: botões que quebram, textos longos e repetidos (regras 14 L1/L4 e 17)',[
 ('PUBLICADO · v641','Pendências (topo)',(P('pendencias'),None,1500)),
 ('PUBLICADO · v641','Pendências (fim)',(P('pendencias'),(0,1700,814,3392),None))],
 ['1. "Ver margem" em 2 linhas (L4). 2. O texto encosta na barra colorida da esquerda (L1: falta o espaço de 16).',
  '3. "Caixa de hoje não bate" e "Fechar o dia?" com a mesma frase "Sem vendas há mais de 1 hora" (o mesmo assunto 2×).',
  '4. "12 produto(s)" (plural, ver D08). 5. O histórico em letra serifada de título. Pendências não tem esboço aprovado: esboço antes.'])
figura('D08_quebras_e_plural.jpg','D08 · Linhas que quebram e plural "(s)" (L4 e regra 17)',[
 ('APROVADO · 86 v2','Histórico',(E+'varredura/titulos/esboco_86_titulos_linhas_escuro.jpg',(2075,90,2490,964),None,420)),
 ('PUBLICADO · v641','Histórico',(P('historico'),None,1300,420)),
 ('PUBLICADO · v641','Início',('pub_inicio_esc.png',(0,150,780,1500),None,420)),
 ('PUBLICADO · v641','Despesas',(P('despesas'),(0,1300,814,2600),None,420))],
 ['1. Histórico: "3 vendas · 1 despesa · lucro G$ 82.153" vai a 2 linhas e as linhas do dia ficam com alturas diferentes.',
  '2. Plural: Início "3 venda(s)", Despesas "5 conta(s)" e "1 registrado(s)", Pendências "12 produto(s)".',
  '3. Início: legenda dentro dos quadros (1a) — os quadros ficam de alturas e quebras diferentes.'])
