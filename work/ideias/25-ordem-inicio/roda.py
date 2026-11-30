# IDEIAS 25 · Início inteiro (celular) HOJE × PROPOSTA da ordem + 4 achados → esboco-25a-ordem-inicio.jpg
import sys,os,base64,json; I='/home/claude/lafouch/work/ideias/18-inicio-inteiro'; M='/home/claude/lafouch/work/ideias/21-movimento'; sys.path.insert(0,I); import roda
AQ=os.path.dirname(os.path.abspath(__file__)); A2='/home/claude/lf-sync/work/ideias/20-avaliacoes/inicio'
h=open(M+'/video.py').read(); AQ0=AQ; AQ=M; exec(h[h.index('FR=base64'):h.index('def grava')]); exec(h[h.index('PRE='):h.index('\n',h.index('PRE='))]); AQ=AQ0
from playwright.sync_api import sync_playwright
from PIL import Image,ImageDraw,ImageFont
R=open(A2+'/roda.py').read(); exec(R[R.index('def u('):R.index('def abre')])
X['itens']=[dict(txt='Procurava um óculos de sol que não pesasse no rosto e achei. Uso todos os dias para dirigir.',nome='María G.',cidade='Asunción',peca='Odile',cor='Jade',foto=u(P+'p-SL2270.jpg','image/jpeg')),
 dict(txt='Chegou no mesmo dia, bem embalado, e a cor é ainda mais bonita pessoalmente.',nome='Lucía B.',cidade='Ciudad del Este',peca='Maxime',cor='Safira',foto=u(P+'p-SL2280.jpg','image/jpeg')),
 dict(txt='Comprei para ler à noite e não cansa a vista. O atendimento me ajudou a escolher o grau.',nome='Carlos R.',cidade='Luque',peca='Gaspard',cor='Conhaque',foto=u(P+'p-GR3345.jpg','image/jpeg'))]
SEMP={'AC1055':['Céleste','Rosé'],'GR3340':['Bastien','Ônix'],'GR3350':['Clémence','Cristal'],'SL2250':['Sabine','Ouro'],'SL2255':['Marceau','Grafite'],'SL2260':['Juliette','Ônix'],'AC1050':['Élise','Ametista'],'SL2265':['Colette','Pérola'],'SL2285':['Rémy','Ônix'],'SL2300':['Inès','Conhaque']}
D=dict(P=json.load(open(AQ+'/P.json')),SEMP=SEMP,acima=['SL2290','SL2270','SL2280','GR3345'],mais=['AC1050','SL2265','SL2285','SL2300','SL2260'])
def pagina(pw,prop,out):
  b,pg=roda.abre(pw); pg.evaluate(PRE); AT=open(I+'/atendente.js').read(); i=AT.find("\n(()=>{const st=document.createElement('style')"); pg.evaluate("s=>{try{eval(s)}catch(e){}}",AT[:i]); pg.evaluate("s=>{try{eval(s)}catch(e){}}",AT[i:]); pg.wait_for_timeout(800)
  pg.evaluate("([f,g])=>{const s=document.createElement('style');s.textContent='@font-face{font-family:Fraunces;font-weight:500 700;src:url(data:font/woff2;base64,'+f+')}@font-face{font-family:Fraunces;font-weight:100 400;src:url(data:font/woff2;base64,'+g+')}';document.head.appendChild(s)}",[FR,F3])
  pg.evaluate(TOPO); pg.evaluate(roda.FORCA)
  pg.evaluate("(()=>{const t=document.querySelectorAll('#home .hsh.hsh1');if(t[1]){const h=t[1].querySelector('h2,.h2');if(h)h.textContent='Os mais pedidos'}})()")
  for y in range(0,7000,500): pg.evaluate(f'scrollTo(0,{y})'); pg.wait_for_timeout(50)
  pg.evaluate("X=>("+open(A2+'/aval-inicio.js').read().split('*/',1)[1].strip()+")(X)",X)
  if prop: pg.add_script_tag(content=open(AQ+'/ordem.js').read()); print(pg.evaluate("D=>LXO(D)",D))
  pg.wait_for_timeout(1500)
  for y in range(0,7000,400): pg.evaluate(f'scrollTo(0,{y})'); pg.wait_for_timeout(60)
  H=pg.evaluate("document.scrollingElement.scrollHeight"); V=844
  fx="(on)=>{[...document.querySelectorAll('body *')].filter(e=>{const p=getComputedStyle(e).position;return (p=='fixed'||p=='sticky')&&e.getClientRects().length}).forEach(e=>e.style.visibility=on?'':'hidden')}"
  img=Image.new('RGB',(780,H*2),'white'); y=0; k=0
  while y<H:
    yy=min(y,H-V); pg.evaluate(f'scrollTo(0,{yy})'); pg.wait_for_timeout(500)
    if k==1: pg.evaluate(fx,False)
    pg.screenshot(path='/tmp/fp.png'); s=Image.open('/tmp/fp.png').convert('RGB')
    cut=(y-yy)*2; img.paste(s.crop((0,cut,780,s.height)),(0,y*2)); y=yy+V; k+=1
  img.save(out); b.close(); return H
with sync_playwright() as pw:
  h0=pagina(pw,0,'/tmp/io-hoje.png'); h1=pagina(pw,1,'/tmp/io-prop.png')
print(h0,h1)
