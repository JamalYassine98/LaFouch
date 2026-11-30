# IDEIAS 26 · "Destacar" + permissão da cliente: 26a app (HOJE Resumo × PROPOSTA Resumo × PROPOSTA Avaliações) · 26b site (HOJE opinião × PROPOSTA)
import sys,os,json; sys.path.insert(0,'/home/claude/lafouch/work/kit'); import kit
I='/home/claude/lafouch/work/ideias/18-inicio-inteiro'; sys.path.insert(0,I); import roda as R18; import base64
M='/home/claude/lafouch/work/ideias/21-movimento'; h=open(M+'/video.py').read(); AQ1=os.path.dirname(os.path.abspath(__file__)); AQ=M; exec(h[h.index('FR=base64'):h.index('def grava')]); AQ=AQ1
AQ=os.path.dirname(os.path.abspath(__file__))
from playwright.sync_api import sync_playwright
from PIL import Image,ImageDraw,ImageFont
P=json.load(open(AQ+'/../25-ordem-inicio/P.json'))
D0=[dict(on=1,nota=5,data='24/11',txt='Procurava um óculos de sol que não pesasse no rosto e achei. Uso todos os dias para dirigir.',nome='María G.',cidade='Asunción',peca='Odile'),
 dict(on=1,nota=5,data='19/11',txt='Chegou no mesmo dia, bem embalado, e a cor é ainda mais bonita pessoalmente.',nome='Lucía B.',cidade='Ciudad del Este',peca='Maxime'),
 dict(on=0,nota=5,data='18/11',txt='Linda.',nome='Ana P.',cidade='Encarnación',peca='Céleste',por='Frase curta para o Início (6 letras; precisa de 40)'),
 dict(on=0,nota=4,data='12/11',txt='Muito confortável, uso no trabalho o dia inteiro sem incomodar o nariz.',nome='Rosa V.',cidade='Luque',peca='Bastien',por='A peça não está à venda agora'),
 dict(on=0,nota=3,data='08/11',txt='Bonito, mas demorou um pouco mais do que eu esperava para chegar.',nome='Jorge M.',cidade='San Lorenzo',peca='Sabine',por='Nota 3: o Início só mostra 4 e 5')]
D=[D0[0],D0[2],D0[1],D0[3],D0[4]]
kit.serve('/home/claude/lf-sync/www',8822)
def app(pw,tela,prop,out):
  b,c=kit.ctx(pw); c.add_init_script("try{sessionStorage.setItem('lf_ni','1')}catch(e){}")
  pg=c.new_page(); pg.goto('http://localhost:8822/index.html#test'); pg.wait_for_function('window.__LF',timeout=15000); pg.wait_for_timeout(1500)
  if tela=='ped': pg.set_viewport_size({'width':390,'height':1240})
  pg.evaluate("t=>window.__LF.setView(t)",tela); pg.wait_for_timeout(1200)
  if prop: pg.add_script_tag(content=open(AQ+'/app-aval.js').read()); print(pg.evaluate("D=>LXAA.resumo()",D) if tela=='site' else pg.evaluate("D=>LXAA.tela(D)",D)); pg.wait_for_timeout(400)
  pg.screenshot(path=out); b.close()
def site(pw,prop,out):
  b,pg=R18.abre(pw); pg.wait_for_timeout(800)
  pg.evaluate("([f,g])=>{const s=document.createElement('style');s.textContent='@font-face{font-family:Fraunces;font-weight:500 700;src:url(data:font/woff2;base64,'+f+')}@font-face{font-family:Fraunces;font-weight:100 400;src:url(data:font/woff2;base64,'+g+')}html body a.wa{display:none!important}';document.head.appendChild(s)}",[FR,F3]); pg.evaluate(TOPO); pg.evaluate(R18.FORCA)
  pg.add_script_tag(content=open(AQ+'/avaliar.js').read())
  pk=dict(foto='/media/i/2c4d351d1f1c.jpg',ds='Solar hexagonal verde',nome='Odile',cor='Jade')
  pg.evaluate("a=>LXAV(a[0],a[1])",[prop,pk]); pg.wait_for_timeout(1500); print(pg.evaluate("(()=>{const e=document.querySelector('#pkok .opd, #pkok h2');return e?[e.getBoundingClientRect().top,getComputedStyle(e).opacity,getComputedStyle(document.querySelector('#pkok')).zIndex]:'nada'})()")); pg.screenshot(path=out); b.close()
with sync_playwright() as pw:
  app(pw,'site',0,'/tmp/a0.png'); app(pw,'site',1,'/tmp/a1.png'); app(pw,'ped',1,'/tmp/a2.png')
  site(pw,0,'/tmp/s0.png'); site(pw,1,'/tmp/s1.png'); site(pw,2,'/tmp/s2.png')
Fo='/usr/share/fonts/opentype/inter/'; ft=ImageFont.truetype(Fo+'Inter-SemiBold.otf',30); fh=ImageFont.truetype(Fo+'Inter-SemiBold.otf',24); f=ImageFont.truetype(Fo+'Inter-Regular.otf',21)
def monta(arqs,rot,tit,T,nome):
  ims=[Image.open(a).convert('RGB') for a in arqs]; ims=[i.resize((i.width//2,i.height//2)) for i in ims]
  G=32; W=G+len(ims)*(ims[0].width+G); dm=ImageDraw.Draw(Image.new('RGB',(1,1))); ls=[]
  for t in T:
    l=''
    for w in t.split():
      if dm.textlength(l+' '+w,font=f)>W-2*G: ls.append(l); l=w
      else: l=(l+' '+w).strip()
    ls.append(l); ls.append('')
  Hm=max(i.height for i in ims); o=Image.new('RGB',(W,116+Hm+40+len(ls)*28),'white'); d=ImageDraw.Draw(o); d.text((G,24),tit,fill='#2A1F27',font=ft)
  for k,(im,r) in enumerate(zip(ims,rot)):
    x=G+k*(im.width+G); d.text((x,78),r,fill='#72656D' if r.startswith('HOJE') else '#5A2443',font=fh); o.paste(im,(x,116)); d.rectangle((x,116,x+im.width-1,116+im.height-1),outline='#D9CDCA')
  y=116+Hm+24
  for l in ls: d.text((G,y),l,fill='#2A1F27',font=f); y+=28
  o.save(os.path.join(AQ,nome),quality=88); print(nome,o.size)
monta(['/tmp/a0.png','/tmp/a1.png','/tmp/a2.png'],['HOJE · Site › Resumo','PROPOSTA · Resumo','PROPOSTA · Avaliações'],'App · Site › Avaliações com "Destacar no Início" (celular, claro)',
 ['Resumo: o cartão de cima ganha a linha "Avaliações · 1 nova ›" (mesma linha de Estado e Prévia). Ela abre a tela nova Site › Avaliações, que SUBSTITUI o bloco de avaliações do painel do site (o painel sai quando tudo estiver no app).',
  'Avaliações: abas "No Início · N" e "Todas · N" · cada avaliação: estrelas e data → a frase (nunca editável) → nome · cidade · peça → "Destacar no Início" com a chave do app. A chave só liga se: nota 4 ou 5, frase de 40 a 160 letras, peça à venda; senão fica apagada e diz o MOTIVO em amarelo. No máximo 5 no Início (a ordem no Início = a ordem em que foram destacadas, a mais nova primeiro); ao ligar a 6ª, o app pergunta qual sai. Peça repetida = aviso. "Ocultar do site" continua como hoje (na linha, ao tocar e segurar).',
  'Nomes, notas e textos de EXEMPLO. Nuvem: o campo "destaque" só o dono muda.'],'esboco-26a-app-avaliacoes.jpg')
monta(['/tmp/s0.png','/tmp/s1.png','/tmp/s2.png'],['HOJE · opinião no pedido','PROPOSTA','PROPOSTA · depois de enviar'],'Site · Avaliar a compra (celular)',
 ['Aparece só depois que a loja marca ENTREGUE (como hoje). No padrão aprovado (Minha conta 22c): papel claro, "‹ Pedido 7", título Fraunces 24, a peça com nome do Semp e cor, estrelas em tinta, botão cheio vinho 2 px · "Conte como ficou" é um campo de linha fina: o texto senta NA linha (dono 08:55).',
  'SEM chave de permissão (dono 08:55): quem envia aceita os termos — a linha embaixo do botão diz como a opinião aparece (primeiro nome, inicial e cidade: só o necessário) e leva aos Termos e privacidade. Em Minha conta a cliente pode apagar a opinião quando quiser.',
  'Depois de enviar: a tela vira o AGRADECIMENTO — o mesmo traço do ✓ das telas de sucesso, "Obrigado, María." (Fraunces 24), por que importa (ajuda outras clientes) e quando aparece; "Voltar ao pedido". Sem cupom em troca da opinião.'],'esboco-26b-site-avaliar.jpg')
