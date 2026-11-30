# IDEIAS 19 · B2 · provador parado: HOJE (provador.js aprovado) × PROPOSTA (b2-prop.js) nos 8 estados → esboco-B2-provador.jpg
import sys,base64; A='/home/claude/lafouch/work/ideias/18-inicio-inteiro'; sys.path.insert(0,A); import roda
from playwright.sync_api import sync_playwright
from PIL import Image, ImageDraw, ImageFont
P='/home/claude/lafouch/work/ideias/19-provador/'; L=P+'luxo/'
F3=base64.b64encode(open('/home/claude/lafouch/work/ideias/21-movimento/fraunces-latin-400-normal.woff2','rb').read()).decode()
def _b(p): return 'data:image/jpeg;base64,'+base64.b64encode(open(P+p,'rb').read()).decode()
CMPX=[dict(src=_b('cmp-AC1055.jpg'),n='Céleste',c='Rosé',p='R$ 100'),dict(src=_b('cmp-GR3340.jpg'),n='Bastien',c='Ônix',p='R$ 95'),dict(src=_b('cmp-AC1050.jpg'),n='Élise',c='Ametista',p='R$ 40'),dict(src=_b('cmp-GR3345.jpg'),n='Gaspard',c='Conhaque',p='R$ 90'),dict(src=_b('cmp-BR44145.jpg'),n='Aurèle',c='Ouro',p='R$ 115',prov=1)]
FIL=[dict(src=_b('p-GR3340.jpg'),g='Você viu'),dict(src=_b('p-SL2300.jpg')),dict(src=_b('p-AC1050.jpg'),g='Combinam com você',div=1,ok=1),dict(src=_b('p-AC1055.jpg'),ok=1),dict(src=_b('p-GR3350.jpg'),ok=1),dict(src=_b('p-SL2250.jpg'),ok=1),dict(src=_b('p-GR3345.jpg'),ok=1),dict(src=_b('p-SL2290.jpg'),g='Outras peças',div=1),dict(src=_b('p-SL2270.jpg'))]
FILP=[dict(src=_b('p-AC1055.jpg'),g='Esta peça'),dict(src=_b('p-GR3340.jpg'),g='Você viu',div=1),dict(src=_b('p-SL2300.jpg')),dict(src=_b('p-AC1050.jpg'),g='Combinam com você',div=1,ok=1),dict(src=_b('p-GR3350.jpg'),ok=1),dict(src=_b('p-SL2250.jpg'),ok=1),dict(src=_b('p-GR3345.jpg'),ok=1),dict(src=_b('p-SL2290.jpg'),g='Outras peças',div=1),dict(src=_b('p-SL2270.jpg'))]
EST=['lendo','provando','todas','medidas','giro','peca','comparar','galeria']
SO=[x for x in sys.argv[1:] if x in EST]
TIT=['1 · abrir (instantâneo)','2 · combinam','3 · deslizando até as outras','4 · medidas','5 · giro','6 · a partir da peça','7 · comparar','8 · galeria']
if 'so-monta' not in sys.argv:
 with sync_playwright() as pw:
  for st in (SO or EST):
    for prop in ((1,) if SO else (0,1)):
      b,pg=roda.abre(pw); pg.evaluate(roda.FORCA)
      pg.evaluate("f=>{const s=document.createElement('style');s.textContent='@font-face{font-family:Fraunces;font-weight:100 400;src:url(data:font/woff2;base64,'+f+')}';document.head.appendChild(s)}",F3)
      pg.evaluate(open(P+'provador.js').read())
      if prop: pg.evaluate('([x,y])=>{window.__CMPX=x;window.__FIL=y[0];window.__FILP=y[1]}',[CMPX,[FIL,FILP]]); pg.evaluate(open(L+'b2-prop.js').read())
      if prop and st=='giro': b.close(); continue
      if prop and st=='lendo':  # instantâneo (dono 30/11 00:50): a armação já entra no rosto; a medida acontece por trás
        pg.evaluate("__estado('provando',0)"); pg.evaluate("__prop('provando')")
        pg.evaluate("(()=>{const s=document.querySelector('#prv .lxp-sub span');if(s)s.innerHTML='Medindo o seu rosto…';document.querySelector('#prv').classList.remove('lxp-semrod')})()")
      else:
        pg.evaluate(f"__estado('{st}',0)")
        if prop: pg.evaluate(f"__prop('{st}')")
      pg.wait_for_timeout(600); pg.screenshot(path=f'/tmp/inv/b2-{st}-{prop}.png'); b.close()
F='/usr/share/fonts/opentype/inter/'; ft=ImageFont.truetype(F+'Inter-SemiBold.otf',36); fh=ImageFont.truetype(F+'Inter-SemiBold.otf',26); f=ImageFont.truetype(F+'Inter-Regular.otf',22)
k=0.5; G=28
T='Proposta: a foto fica limpa (sai a pílula, a barra e o Comparar de cima do rosto) · instantâneo: a armação já entra no rosto ao abrir e acompanha a cabeça em qualquer ângulo, a medida acontece por trás ("Medindo o seu rosto…" vira "Rosto oval · tamanho ideal") · sai o "Olhe de frente" e o "Vire o rosto devagar" · "Rosto oval · tamanho ideal ⌄" na folha, embaixo do título · uma fileira só, contínua, com as armações sempre inteiras (4 por vez, para de 4 em 4, bolinhas discretas): as que você viu · as que combinam · outras peças (sem o botão Provar todas) · peças soltas no papel, a escolhida com traço fino · sai "6 de 17" · "Ver a peça ›" e "Comparar ›" em vinho profundo · sem o coração · Comparar automático: você com cada peça que combina + as provadas, sem guardar nada, com "Tirar" para as que não gostou (some na hora e o aviso dá 5 s para DESFAZER) · preço discreto, depois do nome e da cor · números só em "Medidas ⌄" · sem miniaturas do giro · cadeado só na leitura · papel claro · Fraunces 24 em todos os títulos · texto 15 e cinza #72656D · um canto (16) · ícones de traço fino. Rosto provisório (falta foto de frente sem óculos).'
for parte,(ini,fim) in enumerate([(0,4),(4,8)],1):
  ES=EST[ini:fim]; TT=TIT[ini:fim]
  def abre(s,p):
    if p and s=='giro':
      g=Image.new('RGB',(780,1688),'#F9F6F5'); dd=ImageDraw.Draw(g); fb=ImageFont.truetype(F+'Inter-SemiBold.otf',44); fr=ImageFont.truetype(F+'Inter-Regular.otf',34)
      dd.text((60,700),'SAI',fill='#b3261e',font=fb); yy=770
      for ln in ['Sem "vire devagar":','a armação acompanha','o rosto sozinha, na hora,','em qualquer ângulo.']: dd.text((60,yy),ln,fill='#2a1f27',font=fr); yy+=48
      return g
    return Image.open(f'/tmp/inv/b2-{s}-{p}.png')
  im=[[abre(s,p) for s in ES] for p in (0,1)]
  im=[[i.resize((int(i.width*k),int(i.height*k))) for i in r] for r in im]; H=im[0][0].height; Wc=im[0][0].width
  W=G+len(ES)*(2*Wc+16+G)
  o=Image.new('RGB',(W,140+H+300),'white'); d=ImageDraw.Draw(o)
  d.text((G,24),'Provador virtual · parado · celular · parte %d de 2 · em cada estado: HOJE (aprovado) × PROPOSTA'%parte,fill='#2a1f27',font=ft)
  for c,tt in enumerate(TT):
    x=G+c*(2*Wc+16+G); d.text((x,84),tt,fill='#2a1f27',font=fh); d.text((x,118),'HOJE',fill='#72656D',font=f); d.text((x+Wc+16,118),'PROPOSTA',fill='#5A2443',font=f)
    for j,i in enumerate((im[0][c],im[1][c])):
      xx=x+j*(Wc+16); o.paste(i,(xx,150)); d.rectangle((xx,150,xx+Wc-1,150+H-1),outline='#e0d5d2')
  y=150+H+24; l=''
  for w in T.split():
    if d.textlength(l+' '+w,font=f)>W-2*G: d.text((G,y),l,fill='#2a1f27',font=f); y+=32; l=w
    else: l=(l+' '+w).strip()
  d.text((G,y),l,fill='#2a1f27',font=f); o=o.crop((0,0,W,y+48)); o.save(L+'esboco-B2-provador-%d.jpg'%parte,quality=90); print(o.size)
