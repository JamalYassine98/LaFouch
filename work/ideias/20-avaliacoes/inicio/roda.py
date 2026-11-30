# IDEIAS 20 · parte C · Avaliações no Início: HOJE (Início aprovado) × PROPOSTA (aval-inicio.js) → ../esboco-20c-avaliacoes-inicio.jpg
import sys,os,base64,json; AQ=os.path.dirname(os.path.abspath(__file__))
I='/home/claude/lafouch/work/ideias/18-inicio-inteiro'; M='/home/claude/lafouch/work/ideias/21-movimento'; sys.path.insert(0,I); import roda
h=open(M+'/video.py').read(); AQ0=AQ; AQ=M; exec(h[h.index('FR=base64'):h.index('def grava')]); exec(h[h.index('PRE='):h.index('\n',h.index('PRE='))]); AQ=AQ0
from playwright.sync_api import sync_playwright
from PIL import Image, ImageDraw, ImageFont
def u(p,m='image/png'): return f'data:{m};base64,'+base64.b64encode(open(p,'rb').read()).decode()
P='/home/claude/lafouch/work/ideias/19-provador/'
X={'itens':[dict(txt='Procurava um óculos de sol que não pesasse no rosto e achei. Uso todos os dias para dirigir.',nome='María G.',cidade='Asunción',peca='Inès',cor='Conhaque',foto=u(P+'p-SL2300.jpg','image/jpeg')),
 dict(txt='Chegou no mesmo dia, bem embalado, e a cor é ainda mais bonita pessoalmente.',nome='Lucía B.',cidade='Ciudad del Este',peca='Odile',cor='Jade',foto=u(P+'p-SL2270.jpg','image/jpeg')),
 dict(txt='Comprei para ler à noite e não cansa a vista. O atendimento me ajudou a escolher o grau.',nome='Carlos R.',cidade='Luque',peca='Gaspard',cor='Conhaque',foto=u(P+'p-GR3345.jpg','image/jpeg'))]}
def abre(pw,prop):
  b,pg=roda.abre(pw); pg.set_viewport_size({'width':390,'height':1150}); pg.evaluate(PRE); AT=open(I+'/atendente.js').read(); i=AT.find("\n(()=>{const st=document.createElement('style')"); pg.evaluate("s=>{try{eval(s)}catch(e){}}",AT[:i]); pg.evaluate("s=>{try{eval(s)}catch(e){}}",AT[i:]); pg.wait_for_timeout(800)
  pg.evaluate("([f,g])=>{const s=document.createElement('style');s.textContent='@font-face{font-family:Fraunces;font-weight:500 700;src:url(data:font/woff2;base64,'+f+')}@font-face{font-family:Fraunces;font-weight:100 400;src:url(data:font/woff2;base64,'+g+')}';document.head.appendChild(s)}",[FR,F3])
  pg.evaluate(TOPO); pg.evaluate(roda.FORCA)
  pg.evaluate("(()=>{const t=document.querySelectorAll('#home .hsh.hsh1');if(t[1]){const h=t[1].querySelector('h2,.h2');if(h)h.textContent='Os mais pedidos'}})()")
  for y in range(0,5000,500): pg.evaluate(f'scrollTo(0,{y})'); pg.wait_for_timeout(50)
  
  y=None
  if prop: y=pg.evaluate("X=>("+open(AQ+'/aval-inicio.js').read().split('*/',1)[1].strip()+")(X)",X)
  ref=pg.evaluate("(()=>{const c=[...document.querySelectorAll('h2')].find(e=>/Como fica no rosto/.test(e.textContent));const m=[...document.querySelectorAll('h2,.h2')].find(e=>/mais pedidos/i.test(e.textContent));return [m?m.getBoundingClientRect().top+scrollY:0, c.getBoundingClientRect().top+scrollY]})()")
  pg.evaluate('y=>scrollTo(0,y)',ref[1]-24); pg.wait_for_timeout(900)
  pg.screenshot(path=f'/tmp/h/ai-{prop}.png'); b.close(); return ref,y
with sync_playwright() as pw:
  r0,_=abre(pw,0); r1,y1=abre(pw,1)
print(r0,r1,y1)
json.dump([r0,r1,y1],open('/tmp/h/ai.json','w'))
F='/usr/share/fonts/opentype/inter/'; ft=ImageFont.truetype(F+'Inter-SemiBold.otf',30); fh=ImageFont.truetype(F+'Inter-SemiBold.otf',24); f=ImageFont.truetype(F+'Inter-Regular.otf',21)
a=Image.open('/tmp/h/ai-0.png'); b=Image.open('/tmp/h/ai-1.png'); a,b=[i.resize((i.width//2,i.height//2)) for i in (a,b)]
G=32; W=G+2*(a.width+G); o=Image.new('RGB',(W,a.height+420),'white'); d=ImageDraw.Draw(o)
d.text((G,24),'Início · avaliações (celular) · HOJE × PROPOSTA',fill='#2a1f27',font=ft)
d.text((G,78),'HOJE (Início aprovado)',fill='#72656D',font=fh); d.text((G+a.width+G,78),'PROPOSTA',fill='#5A2443',font=fh)
o.paste(a,(G,116)); o.paste(b,(G+a.width+G,116))
for x in (G,G+a.width+G): d.rectangle((x,116,x+a.width-1,116+a.height-1),outline='#e0d5d2')
T='Aprovado 06:57 e ajustado: o bloco sai de perto de "Os mais pedidos" e vai para DEPOIS de "Como fica no rosto" (rosto → quem já usa → lojistas) · sem estrelas · carrossel de 3 a 5 blocos inteiros, um por vez (0 = sem bloco; 1 = sem bolinhas) · cada bloco uma peça DIFERENTE, de preferência uma que não aparece nas fileiras de cima (aqui Inès, Odile e Gaspard) · ordem: nome · cidade → a frase (40 a 160 letras, sem editar) → o cartão da peça; tocar = a peça · nome e cidade só com o sim da cliente; a frase na língua em que ela escreveu. Nomes e textos de EXEMPLO.'
y=116+a.height+20; l=''
for w in T.split():
  if d.textlength(l+' '+w,font=f)>W-2*G: d.text((G,y),l,fill='#2a1f27',font=f); y+=30; l=w
  else: l=(l+' '+w).strip()
d.text((G,y),l,fill='#2a1f27',font=f); o=o.crop((0,0,W,y+44)); o.save(os.path.join(AQ,'..','esboco-20c-avaliacoes-inicio.jpg'),quality=90); print(o.size)
