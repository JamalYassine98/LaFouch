# IDEIAS 28 · Provador SEM câmera (dono 30/11 08:43): câmera se houver (celular, webcam, notebook) → se não houver ou não liberar, UMA foto da galeria
# → se não quiser, não usa. Base: Provador B2 APROVADO (30/11 01:01: b2-prop.js sobre provador.js) — cópia em dia (lf-sync). → esboco-28b-camera-bloqueada.jpg
import sys,os,base64; W0='/home/claude/lf-sync/work/ideias'; sys.path.insert(0,W0+'/18-inicio-inteiro'); import roda
AQ=os.path.dirname(os.path.abspath(__file__))
src=open(W0+'/19-provador/luxo/b2.py').read(); src=src[src.index("P='"):src.index("EST=[")].replace("/home/claude/lafouch/work/ideias",W0)
exec(src)
from playwright.sync_api import sync_playwright
from PIL import Image,ImageDraw,ImageFont
SEM=r"""(m)=>{const p=document.querySelector('#prv');const st=document.createElement('style');st.textContent=`
.lxs{position:absolute;inset:0;background:#F9F6F5;z-index:50;padding:72px 24px 32px;display:flex;flex-direction:column}
.lxs .vt{position:absolute;left:16px;top:16px;display:flex;align-items:center;min-height:44px;font:400 15px Inter,sans-serif;color:#2A1F27}
.lxs h2{margin:24px 0 8px;font:400 24px/1.25 Fraunces,serif;color:#2A1F27;text-align:center}
.lxs p{margin:0 auto;max-width:310px;font:400 15px/1.55 Inter,sans-serif;color:#72656D;text-align:center}
.lxs-g{margin:32px 0 0;padding:16px;border:1px solid #D9CDCA;border-radius:16px;background:#fff}
.lxs-bar{display:flex;align-items:center;gap:16px;height:40px;padding:0 12px;border-radius:20px;background:#F1EDEC;font:400 14px Inter,sans-serif;color:#2A1F27}
.lxs-bar .ic{position:relative;flex:none;width:24px;height:24px;margin-left:4px;display:flex;align-items:center;justify-content:center}
.lxs-bar .ic::after{content:'';position:absolute;inset:-6px;border-radius:50%;box-shadow:0 0 0 2px #5A2443}
.lxs-bar .aa{font:600 14px Inter,sans-serif;position:relative;padding:0 2px}.lxs-bar .aa::after{content:'';position:absolute;inset:-8px -6px;border-radius:14px;box-shadow:0 0 0 2px #5A2443}
.lxs-mn{margin:16px 0 0 24px;width:230px;border-radius:12px;background:#fff;box-shadow:0 4px 16px #2A1F2726;padding:4px 0;font:400 14px Inter,sans-serif;color:#2A1F27}
.lxs-mn div{display:flex;justify-content:space-between;align-items:center;min-height:40px;padding:0 14px}.lxs-mn div+div{border-top:1px solid #EFE9E7}
.lxs-mn .on{box-shadow:inset 0 0 0 2px #5A2443;border-radius:8px;margin:2px 4px}
.lxs-k{position:relative;width:36px;height:22px;border-radius:11px;background:#5A2443}.lxs-k::after{content:'';position:absolute;right:3px;top:3px;width:16px;height:16px;border-radius:50%;background:#fff}
.lxs-ps{display:flex;gap:8px;margin:16px 0 0;font:400 13px/1.4 Inter,sans-serif;color:#2A1F27}.lxs-ps b{flex:none;width:20px;height:20px;border-radius:50%;background:#2A1F27;color:#fff;font:600 11px/20px Inter,sans-serif;text-align:center}
.lxs .go{margin-top:auto;height:52px;border-radius:2px;background:#5A2443;color:#fff;font:600 13px/52px Inter,sans-serif;letter-spacing:.12em;text-align:center}
.lxs .no{display:flex;justify-content:center;align-items:center;min-height:44px;margin-top:8px;font:400 15px Inter,sans-serif;color:#2A1F27}`;document.head.appendChild(st);
const CAD='<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="#2A1F27" stroke-width="2"><path d="M4 7h10M18 7h2M4 17h4M12 17h8"/><circle cx="16" cy="7" r="2"/><circle cx="10" cy="17" r="2"/></svg>';
const and=m==1;const o=document.createElement('div');o.className='lxs';
o.innerHTML='<a class=vt>‹ Início</a><h2>Libere a câmera para provar</h2><p>A câmera ficou bloqueada neste aparelho. Veja onde tocar:</p>'+
 '<div class=lxs-g>'+(and?'<div class=lxs-bar><span class=ic>'+CAD+'</span>lafouch.com</div><div class=lxs-mn><div>Configurações do site</div><div class=on>Câmera <span style="color:#5A2443">Permitir</span></div></div>'
   :'<div class=lxs-bar><span class=aa>aA</span><span style="flex:1;text-align:center">lafouch.com</span></div><div class=lxs-mn><div>Ajustes do site</div><div class=on>Câmera <span style="color:#5A2443">Permitir</span></div></div>')+
 '<div class=lxs-ps><b>1</b>'+'Toque no ícone ao lado do endereço'+'</div><div class=lxs-ps><b>2</b>'+(and?'Toque em Configurações do site':'Toque em Ajustes do site')+'</div><div class=lxs-ps><b>3</b>'+'Em Câmera, escolha Permitir'+'</div></div>'+
 '<div class=go>JÁ LIBEREI</div><a class=no>Agora não</a>';
p.appendChild(o);return 1}"""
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
rot=['HOJE · câmera liberada (B2)','1 · bloqueada · Android','2 · bloqueada · iPhone']
T=['Aprovados incluídos: Provador B2 (30/11 01:01) · papel claro nas ferramentas · botão principal 2 px vinho profundo · decisões do dono 10:58–11:04 (sem câmera = sem o botão do Provador; sem galeria).',
 'Sem câmera (PC sem webcam): o botão do Provador nem aparece. Primeira vez: abre direto e o navegador pergunta (como hoje). Se ela já tinha BLOQUEADO: em vez de nada acontecer, o Provador mostra "Libere a câmera para provar" com o desenho do PRÓPRIO navegador dela (Chrome no Android ou Safari no iPhone) e os 3 toques marcados no vinho — mostrado, não explicado. "JÁ LIBEREI" tenta de novo; "Agora não" volta à peça.',
 'Conferido nas ajudas do Chrome e do Safari (30/11): Android = ícone ao lado do endereço › Configurações do site › Câmera › Permitir; iPhone = ícone ao lado do endereço ("aA" até o iOS 18; no iOS 26 o ícone mudou) › Ajustes do site › Câmera › Permitir. Por isso o passo 1 diz "o ícone ao lado do endereço" nos dois, e o desenho do iPhone acompanha a versão do aparelho. A SITE confere num Android e num iPhone de verdade antes de publicar. A atendente (Lana) explica o mesmo se a cliente perguntar.']
G=32; w=ims[0].width; W=G+3*(w+G); dm=ImageDraw.Draw(Image.new('RGB',(1,1))); ls=[]
for t in T:
  l=''
  for x in t.split():
    if dm.textlength(l+' '+x,font=f)>W-2*G: ls.append(l); l=x
    else: l=(l+' '+x).strip()
  ls+=[l,'']
o=Image.new('RGB',(W,116+max(i.height for i in ims)+32+len(ls)*28),'white'); d=ImageDraw.Draw(o); d.text((G,24),'Provador · câmera bloqueada (celular)',fill='#2A1F27',font=ft)
for k,(im,r) in enumerate(zip(ims,rot)):
  x=G+k*(w+G); d.text((x,78),r,fill='#72656D' if k==0 else '#5A2443',font=fh); o.paste(im,(x,116)); d.rectangle((x,116,x+im.width-1,116+im.height-1),outline='#D9CDCA')
y=116+max(i.height for i in ims)+24
for l in ls: d.text((G,y),l,fill='#2A1F27',font=f); y+=28
o.save(AQ+'/esboco-28b-camera-bloqueada.jpg',quality=88); print(o.size)
