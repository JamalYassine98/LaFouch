# IDEIAS 29 · "Coleção de <data>" (antes 66 "seleção da data", 06f de 22/11) refeita em cima do CATÁLOGO 22a aprovado (29/11) — cópia em dia (lf-sync)
# Aprovados incluídos: 22a catálogo · 06f página da seleção · dono 23/11 14:19 (nome "Coleção de <data>", botão VER A COLEÇÃO) · 12d/12e (a data não tem cor própria; frase
# "Peças escolhidas para presentear") · fundos de 29/11 · topo aprovado · esfera. → esboco-29a-colecao-natal.jpg
import sys,os,base64; W0='/home/claude/lf-sync/work/ideias'; AQ=os.path.dirname(os.path.abspath(__file__))
src=open(W0+'/22-padrao-telas/roda-catalogo.py').read().replace('/home/claude/lafouch/work/ideias',W0)
src=src[:src.index("import os\nif 'so-monta'")]
exec(src)
FOTO='data:image/jpeg;base64,'+base64.b64encode(open(W0+'/18-inicio-inteiro/semp/visto-modelo-odeon-cristal.jpg','rb').read()).decode()
COL=r"""(foto)=>{if(document.querySelector('.lxcol'))return 'ja';const st=document.createElement('style');st.textContent=`
.lxcol{padding:0 0 8px}.lxcol h1{margin:8px 0 0;font:400 28px/1.2 Fraunces,serif;color:#2A1F27}.lxcol h1 em{font-style:italic;color:#5A2443}
.lxcol-s{margin:8px 0 0;font:400 15px/1.5 Inter,sans-serif;color:#72656D}
.lxcol-f{margin:24px 0 0;aspect-ratio:16/9;border-radius:16px;background:center 30%/cover no-repeat}
.lxcol-ab{display:flex;gap:24px;margin:24px 0 16px;border-bottom:1px solid #D9CDCA}.lxcol-ab span{padding:0 0 12px;font:400 15px/1 Inter,sans-serif;color:#72656D}
.lxcol-ab span.on{color:#2A1F27;box-shadow:inset 0 -2px #5A2443}`;document.head.appendChild(st);
const leaf=re=>[...document.querySelectorAll('body *')].filter(e=>e.getClientRects().length&&e.children.length==0&&re.test(e.textContent.trim())).pop();
const h=leaf(/^Catálogo$/),u=leaf(/^Unissex$/),t0=leaf(/^Todos$/);
let ab=t0;while(ab.parentElement&&!ab.contains(u))ab=ab.parentElement;
let tit=h.parentElement;while(tit&&!/Filtros/.test(tit.textContent))tit=tit.parentElement;if(/Início/.test(tit.textContent)){tit=h.parentElement}
const d=document.createElement('div');d.className='lxcol';d.innerHTML='<h1>Coleção de <em>Natal</em></h1><p class=lxcol-s>Peças escolhidas para presentear · 8 peças</p><div class=lxcol-f style="background-image:url('+foto+')"></div><div class=lxcol-ab><span class=on>Todos</span><span>Para ela</span><span>Para ele</span></div>';
tit.after(d);tit.style.setProperty('display','none','important');ab.style.setProperty('display','none','important');
document.querySelectorAll('#grid .card').forEach((c,i)=>{if(i>=8)c.style.display='none'});return 'ok'}"""
def foto2(prop,pre):
  with sync_playwright() as pw:
    b,pg=roda.abre(pw); pg.goto('http://localhost:8811/catalogo.html?kit=1'); pg.wait_for_timeout(3000)
    if prop:
      pg.evaluate("([f,g])=>{const s=document.createElement('style');s.textContent='@font-face{font-family:Fraunces;font-weight:500 700;src:url(data:font/woff2;base64,'+f+')}@font-face{font-family:Fraunces;font-weight:100 400;src:url(data:font/woff2;base64,'+g+')}';document.head.appendChild(s)}",[FR,F3])
      pg.evaluate(TOPO); pg.evaluate(open(M+'/camada-desce.js').read()); pg.evaluate("s=>{try{eval(s)}catch(e){}}",AT); pg.evaluate(open(AQ0+'/catalogo.js').read())
    pg.evaluate(roda.FORCA); pg.wait_for_timeout(1200)
    if prop: print(pg.evaluate(COL,FOTO)); pg.wait_for_timeout(600)
    pg.screenshot(path=pre+'-1.png')
    pg.evaluate("(()=>{const e=document.querySelector('#vscr')||document.scrollingElement;e.scrollTop=760})()"); pg.wait_for_timeout(700); pg.screenshot(path=pre+'-2.png'); b.close()
os.makedirs('/tmp/inv',exist_ok=True); foto2(False,'/tmp/inv/colH'); foto2(True,'/tmp/inv/colP')
from PIL import Image,ImageDraw,ImageFont
Fo='/usr/share/fonts/opentype/inter/'; ft=ImageFont.truetype(Fo+'Inter-SemiBold.otf',30); fh=ImageFont.truetype(Fo+'Inter-SemiBold.otf',22); f=ImageFont.truetype(Fo+'Inter-Regular.otf',21)
ims=[Image.open(p).convert('RGB').resize((390,844)) for p in ['/tmp/inv/colH-1.png','/tmp/inv/colP-1.png','/tmp/inv/colP-2.png']]
rot=['HOJE · catálogo inteiro','PROPOSTA · Coleção de Natal','PROPOSTA · mais abaixo']
T=['Aprovados incluídos: catálogo 22a (29/11) · 06f página da seleção (22/11) · nome "Coleção de <data>" e botão VER A COLEÇÃO (dono 23/11 14:19) · a data sem cor própria e a frase sem "retirada no mesmo dia" (12d/12e) · fundos de 29/11 · topo aprovado · esfera.',
 'A mesma tela do catálogo, em modo coleção: "‹ Início", título "Coleção de Natal" (a palavra da data em itálico no vinho profundo), "Peças escolhidas para presentear · 8 peças", a faixa da campanha (fotos ou filme do Semp se dissolvendo), abas Todos · Para ela · Para ele (o unissex aparece nas duas), só as 8 peças escolhidas e sem "Filtros ›" (a coleção é curta). Foto da faixa = provisória.',
 'Jeito natural: a vitrine ganha o modo "coleção" com a lista de peças, o título, a frase e as fotos vindos do evento no app; as pílulas da campanha abrem a mesma tela já na aba certa.']
G=32; W=G+3*(390+G); dm=ImageDraw.Draw(Image.new('RGB',(1,1))); ls=[]
for t in T:
  l=''
  for x in t.split():
    if dm.textlength(l+' '+x,font=f)>W-2*G: ls.append(l); l=x
    else: l=(l+' '+x).strip()
  ls+=[l,'']
o=Image.new('RGB',(W,116+844+32+len(ls)*28),'white'); d=ImageDraw.Draw(o); d.text((G,24),'Coleção da data (celular) · HOJE × PROPOSTA',fill='#2A1F27',font=ft)
for k,(im,r) in enumerate(zip(ims,rot)):
  x=G+k*(390+G); d.text((x,78),r,fill='#72656D' if k==0 else '#5A2443',font=fh); o.paste(im,(x,116)); d.rectangle((x,116,x+389,116+843),outline='#D9CDCA')
y=116+844+24
for l in ls: d.text((G,y),l,fill='#2A1F27',font=f); y+=28
o.save(os.path.join(os.path.dirname(os.path.abspath('/home/claude/lf-sync/work/ideias/29-colecao-data/roda.py')),'esboco-29a-colecao-natal.jpg'),quality=88); print(o.size)
