# IDEIAS 24 · PROPOSTA das telas de guias e dúvidas, sobre o site real com o Início e o topo aprovados → esboco-24a/b/c (HOJE × PROPOSTA)
import sys,os,base64; A='/home/claude/lafouch/work/ideias/18-inicio-inteiro'; M='/home/claude/lafouch/work/ideias/21-movimento'; sys.path.insert(0,A); import roda
AQ=os.path.dirname(os.path.abspath(__file__)); AQ0=AQ
h=open(M+'/video.py').read(); AQ=M; exec(h[h.index('FR=base64'):h.index('def grava')]); AQ=AQ0
from playwright.sync_api import sync_playwright
from PIL import Image,ImageDraw,ImageFont
AT=open(A+'/atendente.js').read(); i=AT.find("\n(()=>{const st=document.createElement('style')"); G=open(os.path.join(AQ,'guias.js')).read()
TELAS=[('a','Dúvidas frequentes','hoje-ajuda.png',"document.querySelector('a[data-ajp=\"duvidas\"]').click()","LXG.duvidas()",
  'Mesma linha das Dicas e cuidados (padrão único) · topo aprovado · "‹ Ajuda" em tinta 15 · título Fraunces 24 · cada pergunta numa linha com ⌄ que abre a resposta NO LUGAR (regra 16: ler = ⌄), uma aberta por vez — a lista inteira cabe numa tela; a seta é uma só, girada ao abrir · "sacola" no lugar de "carrinho" · "Teste de leitura" sem o nome do Mochi · "Fazer o Teste de leitura ›" no vinho profundo · a esfera fica.'),
 ('b','Dicas e cuidados','hoje-dicas.png',"document.querySelector('a[data-ajp=\"dicas\"]').click()","LXG.dicas()",
  'PADRÃO ÚNICO com Dúvidas frequentes: a mesma linha fina (56 px, texto Inter 15 em tinta, linha em cima e embaixo) · sem os óculos, sem caixa, sem rótulo e sem a frase de baixo · a única diferença é a seta: aqui "›" porque cada dica abre OUTRA página; lá "⌄" porque a resposta abre no lugar (regra 16) · "Qual óculos combina com o meu rosto?" abre o Provador virtual.'),
 ('c','Guia (artigo)','hoje-guia-tipos.png',"document.querySelector('[data-guia=\"tipos\"]').click()",None,
  'O guia deixa de ser janela no meio da tela com × por cima do Início: vira PÁGINA, com o topo aprovado, "‹ Dicas e cuidados" e a navegação editorial aprovada · sai "ESCOLHA CERTA" · título 24, subtítulos 20, texto 15 em tinta · "IMPORTANTE" vira quadro fino em tinta, sem rosa, título Fraunces 20 · graus com vírgula (+0,25 a +4,00), como os números do site.')]
def cheia(pg,sel):
  h=pg.evaluate("s=>{const e=[...document.querySelectorAll(s)].find(e=>e.getClientRects().length);if(!e)return 844;let m=e.scrollHeight+e.getBoundingClientRect().top;e.querySelectorAll('*').forEach(c=>{if(/auto|scroll/.test(getComputedStyle(c).overflowY))m=Math.max(m,c.scrollHeight+c.getBoundingClientRect().top)});return m}",sel)
  return max(844,min(int(h)+80,3000))
with sync_playwright() as pw:
  for k,nome,hoje,abre,faz,T in TELAS:
    b,pg=roda.abre(pw); pg.evaluate("s=>{try{eval(s)}catch(e){}}",AT[:i]); pg.evaluate("s=>{try{eval(s)}catch(e){}}",AT[i:]); pg.wait_for_timeout(400)
    pg.evaluate("([f,g])=>{const s=document.createElement('style');s.textContent='@font-face{font-family:Fraunces;font-weight:500 700;src:url(data:font/woff2;base64,'+f+')}@font-face{font-family:Fraunces;font-weight:100 400;src:url(data:font/woff2;base64,'+g+')}';document.head.appendChild(s)}",[FR,F3])
    pg.evaluate(TOPO); pg.evaluate(roda.FORCA); pg.evaluate(G); pg.evaluate("(()=>{"+abre+"})()"); pg.wait_for_timeout(1200)
    if faz: pg.evaluate(faz); sel='section.sec.pop'
    else:
      alto=pg.evaluate("(()=>{const e=[...document.querySelectorAll('header,.topo,#topo,nav')].filter(e=>e.getClientRects().length&&getComputedStyle(e).position!='static');return e.length?Math.max(...e.map(x=>x.getBoundingClientRect().bottom)):64})()")
      pg.evaluate(f"LXG.guia({alto})"); sel='.lxg-pg .modal'
      pg.evaluate("(()=>{const m=document.querySelector('.lxg-pg .modal');m.style.height='auto';m.style.overflow='visible';const s=document.querySelector('.lxg-pg');s.style.position='absolute';s.style.bottom='auto';s.style.minHeight='100vh'})()")
    pg.wait_for_timeout(500); H=cheia(pg,sel); pg.set_viewport_size({'width':390,'height':H}); pg.wait_for_timeout(700)
    out=f'/tmp/prop-{k}.png'; pg.screenshot(path=out); b.close()
    a=Image.open(os.path.join(AQ,hoje)).convert('RGB'); p=Image.open(out).convert('RGB')
    s=0.5; a=a.resize((int(a.width*s),int(a.height*s))); p=p.resize((int(p.width*s),int(p.height*s)))
    W=32+a.width+32+p.width+32; f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',20)
    for c in ['/home/claude/lafouch/work/kit/Inter.ttf','/usr/share/fonts/truetype/inter/Inter-Regular.ttf']:
      if os.path.exists(c): f=ImageFont.truetype(c,20)
    fb=ImageFont.truetype(f.path,30) if hasattr(f,'path') else f; fs=ImageFont.truetype(f.path,24) if hasattr(f,'path') else f
    linhas=[];pal=T.split(' ');l=''
    dm=ImageDraw.Draw(Image.new('RGB',(1,1)))
    for w in pal:
      if dm.textlength(l+' '+w,font=f)>W-64: linhas.append(l); l=w
      else: l=(l+' '+w).strip()
    linhas.append(l); Hh=max(a.height,p.height)
    o=Image.new('RGB',(W,140+Hh+40+len(linhas)*30+40),'white'); d=ImageDraw.Draw(o)
    d.text((32,24),f'{nome} (celular) · HOJE × PROPOSTA',fill='#2A1F27',font=fb); d.text((32,76),'HOJE',fill='#72656D',font=fs); d.text((64+a.width,76),'PROPOSTA',fill='#5A2443',font=fs)
    o.paste(a,(32,116)); o.paste(p,(64+a.width,116)); d.rectangle((32,116,32+a.width,116+a.height),outline='#D9CDCA'); d.rectangle((64+a.width,116,64+a.width+p.width,116+p.height),outline='#D9CDCA')
    y=116+Hh+32
    for l in linhas: d.text((32,y),l,fill='#2A1F27',font=f); y+=30
    o.save(os.path.join(AQ,f'esboco-24{k}-{nome.split()[0].lower().replace("ú","u")}.jpg'),quality=90); print(k,o.size)
