# IDEIAS 28 · Provador SEM câmera (dono 30/11 08:43): câmera se houver (celular, webcam, notebook) → se não houver ou não liberar, UMA foto da galeria
# → se não quiser, não usa. Base: Provador B2 APROVADO (30/11 01:01: b2-prop.js sobre provador.js) — cópia em dia (lf-sync). → esboco-28a-provador-sem-camera.jpg
import sys,os,base64; W0='/home/claude/lf-sync/work/ideias'; sys.path.insert(0,W0+'/18-inicio-inteiro'); import roda
AQ=os.path.dirname(os.path.abspath(__file__))
src=open(W0+'/19-provador/luxo/b2.py').read(); src=src[src.index("P='"):src.index("EST=[")].replace("/home/claude/lafouch/work/ideias",W0)
exec(src)
from playwright.sync_api import sync_playwright
from PIL import Image,ImageDraw,ImageFont
SEM=r"""(m)=>{const p=document.querySelector('#prv');const st=document.createElement('style');st.textContent=`
.lxs{position:absolute;left:0;right:0;bottom:0;top:0!important;display:flex;flex-direction:column;justify-content:center;background:#F9F6F5;z-index:50;padding:48px 24px 32px;text-align:center}
.lxs svg{display:block;margin:0 auto}.lxs h2{margin:24px 0 8px;font:400 24px/1.25 Fraunces,serif;color:#2A1F27}
.lxs p{margin:0 auto;max-width:300px;font:400 15px/1.55 Inter,sans-serif;color:#72656D}
.lxs .go{margin:32px 0 0;height:52px;border-radius:2px;background:#5A2443;color:#fff;font:600 13px/52px Inter,sans-serif;letter-spacing:.12em}
.lxs .no{display:flex;justify-content:center;align-self:center;align-items:center;min-height:44px;margin-top:16px;font:400 15px Inter,sans-serif;color:#2A1F27}
.lxs .lk{margin-top:24px;font:400 13px/1.4 Inter,sans-serif;color:#72656D}
.lxs .vt{position:absolute;left:16px;top:16px;display:flex;align-items:center;min-height:44px;font:400 15px Inter,sans-serif;color:#2A1F27}
.lxs-tf{position:absolute;right:16px;top:16px;z-index:40;min-height:32px;padding:0 12px;border-radius:16px;background:#2A1F2799;color:#fff;font:400 13px/32px Inter,sans-serif}`;document.head.appendChild(st);
if(m==1){const r=p.getBoundingClientRect();const o=document.createElement('div');o.className='lxs';o.style.top='0';
 o.innerHTML='<a class=vt>‹ Início</a><svg width="56" height="56" viewBox="0 0 48 48" fill="none" stroke="#2A1F27" stroke-width="1.5"><rect x="6" y="10" width="36" height="28" rx="3"/><circle cx="17" cy="20" r="3.5"/><path d="M6 33l10-9 8 7 6-5 12 9"/></svg><h2>Prove com uma foto sua</h2><p>Este aparelho não tem câmera, ou ela não foi liberada. Escolha uma foto de frente, com boa luz, e as armações entram nela.</p><div class=go>ESCOLHER UMA FOTO</div><a class=no>Agora não</a><div class=lk>A foto fica só no seu aparelho. Nada é enviado.</div>';
 p.appendChild(o)}
if(m==2){const t=document.createElement('div');t.className='lxs-tf';t.textContent='Sua foto · Trocar';p.appendChild(t)}
return 1}"""
def foto(pw,modo,out):
  b,pg=roda.abre(pw); pg.evaluate(roda.FORCA)
  pg.evaluate("f=>{const s=document.createElement('style');s.textContent='@font-face{font-family:Fraunces;font-weight:100 400;src:url(data:font/woff2;base64,'+f+')}';document.head.appendChild(s)}",F3)
  pg.evaluate(open(P+'provador.js').read())
  pg.evaluate('([x,y])=>{window.__CMPX=x;window.__FIL=y[0];window.__FILP=y[1]}',[CMPX,[FIL,FILP]]); pg.evaluate(open(L+'b2-prop.js').read())
  pg.evaluate("__estado('provando',0)"); pg.evaluate("__prop('provando')")
  if modo: pg.evaluate(SEM,modo)
  pg.wait_for_timeout(700); pg.screenshot(path=out); b.close()
with sync_playwright() as pw:
  foto(pw,0,'/tmp/sc0.png'); foto(pw,1,'/tmp/sc1.png'); foto(pw,2,'/tmp/sc2.png')
Fo='/usr/share/fonts/opentype/inter/'; ft=ImageFont.truetype(Fo+'Inter-SemiBold.otf',30); fh=ImageFont.truetype(Fo+'Inter-SemiBold.otf',22); f=ImageFont.truetype(Fo+'Inter-Regular.otf',21)
ims=[Image.open(p).convert('RGB') for p in ('/tmp/sc0.png','/tmp/sc1.png','/tmp/sc2.png')]; ims=[i.resize((i.width//2,i.height//2)) for i in ims]
rot=['HOJE · com câmera (B2 aprovado)','1 · sem câmera ou não liberou','2 · provando na foto dela']
T=['Aprovados incluídos: Provador B2 (30/11 01:01) · papel claro nas ferramentas · botão principal 2 px vinho profundo · regra do dono 08:43.',
 'A ordem é automática: tem câmera (celular, webcam do PC ou do notebook) → abre a câmera como hoje (instantâneo). Não tem, ou a cliente não liberou → a mesma tela do Provador mostra "Prove com uma foto sua": ESCOLHER UMA FOTO abre a galeria; "Agora não" volta à peça (a ferramenta não abre, sem insistir). A frase do cadeado é a mesma de hoje.',
 'Com a foto: o Provador é o MESMO (fileira, Comparar, tamanho ideal), só que a armação entra na foto parada; em cima, "Sua foto · Trocar" escolhe outra. A foto não sai do aparelho.']
G=32; w=ims[0].width; W=G+3*(w+G); dm=ImageDraw.Draw(Image.new('RGB',(1,1))); ls=[]
for t in T:
  l=''
  for x in t.split():
    if dm.textlength(l+' '+x,font=f)>W-2*G: ls.append(l); l=x
    else: l=(l+' '+x).strip()
  ls+=[l,'']
o=Image.new('RGB',(W,116+max(i.height for i in ims)+32+len(ls)*28),'white'); d=ImageDraw.Draw(o); d.text((G,24),'Provador virtual sem câmera (celular)',fill='#2A1F27',font=ft)
for k,(im,r) in enumerate(zip(ims,rot)):
  x=G+k*(w+G); d.text((x,78),r,fill='#72656D' if k==0 else '#5A2443',font=fh); o.paste(im,(x,116)); d.rectangle((x,116,x+im.width-1,116+im.height-1),outline='#D9CDCA')
y=116+max(i.height for i in ims)+24
for l in ls: d.text((G,y),l,fill='#2A1F27',font=f); y+=28
o.save(AQ+'/esboco-28a-provador-sem-camera.jpg',quality=88); print(o.size)
