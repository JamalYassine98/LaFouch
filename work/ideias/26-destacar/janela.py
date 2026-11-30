# IDEIAS 26c · Avaliar a compra como TAREFA na janela de baixo (regra 16), por cima de Minha conta › Pedidos APROVADO (22c):
# 1 a janela aberta · 2 o obrigado na própria janela (sem voltar sozinho) · 3 fechada: o pedido mostra "Opinião enviada" → esboco-26c-avaliar-janela.jpg
import sys,os
G22='/home/claude/lf-sync/work/ideias/22-padrao-telas'; src=open(G22+'/roda-conta.py').read()
exec(src[:src.index("def grava(prop,pre):")])
AQ=os.path.dirname(os.path.abspath('/home/claude/lf-sync/work/ideias/26-destacar/janela.py')); AQ26=AQ
JS=r"""(modo)=>{const st=document.createElement('style');st.textContent=`
.lxj-ped{border-bottom:1px solid #D9CDCA;padding:16px 0}.lxj-ped .a{display:flex;justify-content:space-between;align-items:baseline;font:500 17px/1.3 Fraunces,serif;color:#2A1F27}.lxj-ped .a span{font:400 13px Inter,sans-serif;color:#72656D}
.lxj-ped .b{display:flex;align-items:center;gap:16px;margin-top:12px}.lxj-ped .b i{flex:none;width:64px;height:48px;background:url(/media/i/2c4d351d1f1c.jpg) center/contain no-repeat;mix-blend-mode:multiply}
.lxj-ped .b b{display:block;font:500 18px/1.2 Fraunces,serif;color:#2A1F27}.lxj-ped .b small{display:block;margin-top:4px;font:400 13px Inter,sans-serif;color:#72656D}
.lxj-ped .c{display:flex;justify-content:space-between;align-items:center;min-height:44px;margin-top:8px;font:400 15px Inter,sans-serif;color:#5A2443}.lxj-ped .c.ok{color:#72656D}
.lxj-sc{position:fixed;inset:0;background:#2A1F2766;z-index:2147483600}
.lxj-sh{position:fixed;left:0;right:0;bottom:0;background:#F9F6F5;border-radius:16px 16px 0 0;padding:8px 16px 32px;z-index:2147483601;box-shadow:0 -1px 0 #D9CDCA}
.lxj-sh .pu{width:40px;height:4px;border-radius:2px;background:#D9CDCA;margin:0 auto 16px}
.lxj-sh h2{margin:0 0 24px;font:400 24px/1.25 Fraunces,serif;color:#2A1F27}
.lxj-pc{display:flex;align-items:center;gap:16px;padding:16px 0;border-top:1px solid #D9CDCA;border-bottom:1px solid #D9CDCA}.lxj-pc i{flex:none;width:72px;height:54px;background:url(/media/i/2c4d351d1f1c.jpg) center/contain no-repeat;mix-blend-mode:multiply}
.lxj-pc b{display:block;font:500 18px/1.2 Fraunces,serif;color:#2A1F27}.lxj-pc small{display:block;margin-top:4px;font:400 13px Inter,sans-serif;color:#72656D}
.lxj-q{margin:24px 0 16px;font:400 15px Inter,sans-serif;color:#2A1F27}.lxj-st{display:flex;gap:16px;font:400 28px/1 Inter,sans-serif;color:#2A1F27}
.lxj-tx{margin-top:32px;border-bottom:1px solid #D9CDCA;padding-bottom:8px;font:400 15px/1.5 Inter,sans-serif;color:#72656D}
.lxj-go{margin-top:32px;height:52px;border-radius:2px;background:#5A2443;color:#fff;font:600 13px/52px Inter,sans-serif;letter-spacing:.12em;text-align:center}
.lxj-no{margin-top:16px;font:400 13px/1.5 Inter,sans-serif;color:#72656D;text-align:center}.lxj-no u{color:#2A1F27;text-underline-offset:3px}
.lxj-fim{text-align:center;padding:24px 0 16px}.lxj-fim h2{margin:24px 0 8px}.lxj-fim p{margin:0 auto;max-width:300px;font:400 15px/1.55 Inter,sans-serif;color:#72656D}.lxj-fim p.s{margin-top:16px;font-size:13px}`;document.head.appendChild(st);
/* o pedido entregue dentro da aba Pedidos aprovada */
const alvo=[...document.querySelectorAll('.scrim *')].filter(e=>e.getClientRects().length&&/Pedidos/.test(e.textContent)&&e.children.length>2).pop()||document.querySelector('.scrim');
const box=[...document.querySelectorAll('.scrim .mcb,.scrim [class*=mcp],.scrim .lxa-pd')].find(e=>e.offsetParent)||null;
const ped=document.createElement('div');ped.className='lxj-ped';ped.innerHTML='<div class=a>Pedido 7 <span>Entregue · 24/11</span></div><div class=b><i></i><span><b>Odile</b><small>Jade · R$ 125</small></span></div>'+(modo==3?'<div class="c ok">Opinião enviada ✓ <span></span></div>':'<div class=c>Avaliar a compra <span>›</span></div>');
const cand=[...document.querySelectorAll('body *')].filter(e=>e.getClientRects().length&&/ainda não fez nenhum pedido/i.test(e.textContent)&&/Ver catálogo/.test(e.textContent)).sort((a,b)=>a.textContent.length-b.textContent.length||b.getBoundingClientRect().width-a.getBoundingClientRect().width);const lista=cand[0];
if(lista){lista.replaceWith(ped)}else{(box||alvo).appendChild(ped)}
if(modo==3)return 'ok';
const sc=document.createElement('div');sc.className='lxj-sc';document.body.appendChild(sc);const sh=document.createElement('div');sh.className='lxj-sh';
sh.innerHTML='<div class=pu></div>'+(modo==1?'<h2>Avaliar a compra</h2><div class=lxj-pc><i></i><span><b>Odile</b><small>Jade</small></span></div><div class=lxj-q>O que achou?</div><div class=lxj-st>★ ★ ★ ★ ★</div><div class=lxj-tx>Conte como ficou (opcional)</div><div class=lxj-go>ENVIAR OPINIÃO</div><div class=lxj-no>Sua opinião aparece com o primeiro nome, a inicial e a cidade (María G. · Asunción), depois de uma revisão rápida. <u>Termos e privacidade</u></div>'
 :'<div class=lxj-fim><svg viewBox="0 0 48 48" width=48 height=48 aria-hidden=true><circle cx=24 cy=24 r=22.5 fill=none stroke=#2A1F27 stroke-width=1.5 /><path d="M15 24.5l6 6 12-13" fill=none stroke=#2A1F27 stroke-width=1.5 /></svg><h2>Obrigado, María.</h2><p>Ficamos felizes que a Odile tenha encontrado você.</p><p class=s>Sua opinião aparece na página da peça depois de uma revisão rápida.</p></div>');
document.body.appendChild(sh);return 'ok'}"""
def grava(modo,out):
  with sync_playwright() as pw:
    kit.prep_site(); kit.serve(kit.SITE,kit.PS)
    b,c=kit.ctx(pw); c.add_init_script("localStorage.setItem('lf_lang','pt');localStorage.setItem('lf_conta',%r);localStorage.setItem('lf_auth',%r);try{sessionStorage.setItem('lf_ni','1')}catch(e){}"%(kit.CONTA,kit.AUTH))
    pg=c.new_page(); pg.goto('http://localhost:8811/?kit=1'); pg.wait_for_timeout(2500)
    pg.evaluate("([f,g])=>{const s=document.createElement('style');s.textContent='@font-face{font-family:Fraunces;font-weight:500 700;src:url(data:font/woff2;base64,'+f+')}@font-face{font-family:Fraunces;font-weight:100 400;src:url(data:font/woff2;base64,'+g+')}';document.head.appendChild(s)}",[FR,F3])
    pg.evaluate(TOPO); pg.evaluate("(()=>{const s=document.createElement('style');s.textContent='.top{background:#F9F6F5!important}html:has(.scrim.acc) a.wa,html:has(.scrim.acc) .lfat{display:none!important}';document.head.appendChild(s)})()")
    pg.evaluate('window.__lxaSemCartao=1'); pg.evaluate(open(G22+'/conta.js').read())
    pg.evaluate(roda.FORCA); pg.click('#contabtn'); pg.wait_for_timeout(900)
    pg.evaluate("t=>{const b=[...document.querySelectorAll('.mct>button,button,a')].find(b=>b.offsetParent&&b.innerText.trim()===t);b&&b.click()}",'Pedidos'); pg.wait_for_timeout(900)
    pg.screenshot(path='/tmp/jbase.png') if modo==1 else None
    print(pg.evaluate(JS,modo)); pg.wait_for_timeout(600); pg.screenshot(path=out); b.close()
for m in (0,1,2,3):
  if m==0:
    with sync_playwright() as pw: pass
grava(1,'/tmp/j1.png')
if 'base' in sys.argv: sys.exit()
grava(2,'/tmp/j2.png'); grava(3,'/tmp/j3.png')
from PIL import Image,ImageDraw,ImageFont
Fo='/usr/share/fonts/opentype/inter/'; ft=ImageFont.truetype(Fo+'Inter-SemiBold.otf',30); fh=ImageFont.truetype(Fo+'Inter-SemiBold.otf',22); f=ImageFont.truetype(Fo+'Inter-Regular.otf',21)
ims=[Image.open(p).convert('RGB') for p in ('/tmp/s0.png','/tmp/j1.png','/tmp/j2.png','/tmp/j3.png')]; ims=[i.resize((i.width//2,i.height//2)) for i in ims]
rot=['HOJE','1 · a janela abre','2 · obrigado na janela','3 · fechou: volta ao pedido']
T=['Aprovados incluídos: Minha conta 22c (29/11: pedidos em linhas finas, número em Fraunces 17, situação em texto pequeno, "Avaliar a compra ›" no entregue) · regras 15 e 16. Avaliar a compra é uma TAREFA (regra 16): abre na janela de baixo por cima do pedido. Fecha arrastando ou tocando fora e volta ao mesmo ponto.',
 'Depois de enviar, o obrigado aparece NA PRÓPRIA janela: ✓ fino, "Obrigado, María." e "Ficamos felizes que a Odile tenha encontrado você."; nada some nem leva a cliente embora sozinho (quem lê devagar lê até o fim). Ao fechar, o pedido mostra "Opinião enviada ✓" no lugar de "Avaliar a compra ›".',
 'Sem chave de permissão: a linha embaixo do botão diz como a opinião aparece e leva aos Termos e privacidade. Nome e texto de EXEMPLO.']
G=32; w=ims[0].width; W=G+4*(w+G); dm=ImageDraw.Draw(Image.new('RGB',(1,1))); ls=[]
for t in T:
  l=''
  for x in t.split():
    if dm.textlength(l+' '+x,font=f)>W-2*G: ls.append(l); l=x
    else: l=(l+' '+x).strip()
  ls+=[l,'']
o=Image.new('RGB',(W,116+max(i.height for i in ims)+32+len(ls)*28),'white'); d=ImageDraw.Draw(o); d.text((G,24),'Site · Avaliar a compra na janela de baixo (celular)',fill='#2A1F27',font=ft)
for k,(im,r) in enumerate(zip(ims,rot)):
  x=G+k*(w+G); d.text((x,78),r,fill='#72656D' if k==0 else '#5A2443',font=fh); o.paste(im,(x,116)); d.rectangle((x,116,x+im.width-1,116+im.height-1),outline='#D9CDCA')
y=116+max(i.height for i in ims)+24
for l in ls: d.text((G,y),l,fill='#2A1F27',font=f); y+=28
o.save(AQ26+'/esboco-26c-avaliar-janela.jpg',quality=88); print(o.size)
