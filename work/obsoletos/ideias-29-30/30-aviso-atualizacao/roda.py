# IDEIAS 30 · aviso "precisa de um APK novo" em Ajustes › Atualização (achado no print do dono 30/11 09:46): HOJE × PROPOSTA, app real (lf-sync/www), escuro e claro
# Aprovados incluídos: Ajustes 46d + 89a (v633) · linha com › = vai a outro lugar (regra 16) · mesmo verbo para a mesma ação (17). → esboco-30a-aviso-atualizacao.jpg
import sys,os; sys.path.insert(0,'/home/claude/lafouch/work/kit'); import kit
from playwright.sync_api import sync_playwright
from PIL import Image,ImageDraw,ImageFont
AQ=os.path.dirname(os.path.abspath(__file__))
HOJE='Há uma versão nova, mas ela precisa de um APK novo (pedir ao Claude para gerar).'
JS=r"""([modo,hoje])=>{const L=window.__LF,S=L.S;S.ajAberta='upd';S._ajForce=true;L.setView('ajustes');L.render();
return new Promise(r=>setTimeout(()=>{const g=document.querySelector('#ajGrp .ajS[data-k=upd]')||document.querySelector('#ajGrp');
 const alvo=[...g.querySelectorAll('*')].filter(e=>e.getClientRects().length&&e.children.length==0&&/versão mais nova|guarda atualizações|Sem internet|Buscando|APK/.test(e.textContent)).pop();
 const btn=[...g.querySelectorAll('button')].find(b=>/Buscar atualização/.test(b.textContent));
 const box=document.createElement('div');
 if(modo==0){box.innerHTML='<div style="display:flex;gap:12px;align-items:flex-start;margin:16px 0 0;font-size:15px;line-height:1.5;color:var(--fg)"><i style="flex:none;width:8px;height:8px;border-radius:50%;background:var(--accent);margin-top:8px"></i><span>'+hoje+'</span></div>'}
 else{box.innerHTML='<div style="margin:16px 0 0;font-size:15px;line-height:1.5;color:var(--fg)">Há uma versão nova do app, e esta precisa ser instalada de novo para recebê-la.</div><div style="display:flex;justify-content:space-between;align-items:center;min-height:56px;margin-top:8px;border-top:1px solid var(--line2);border-bottom:1px solid var(--line2);font-size:16px;color:var(--fg)"><span>Baixar o app novo<small style="display:block;font-size:13px;color:var(--mute);margin-top:2px">instala por cima · nada se perde</small></span><span style="color:var(--mute);font-size:20px">›</span></div>'}
 if(alvo)alvo.replaceWith(box);else if(btn)btn.after(box);
 r(!!alvo||!!btn)},700))}"""
kit.serve('/home/claude/lf-sync/www',8822)
def shot(pw,esc,modo,out):
  b,c=kit.ctx(pw,scheme='dark' if esc else 'light'); c.add_init_script("try{sessionStorage.setItem('lf_ni','1')}catch(e){}")
  pg=c.new_page(); pg.set_viewport_size({'width':390,'height':1120}); pg.goto('http://localhost:8822/index.html#test'); pg.wait_for_function('window.__LF',timeout=15000); pg.wait_for_timeout(1500)
  print(pg.evaluate(JS,[modo,HOJE])); pg.wait_for_timeout(400)
  pg.screenshot(path=out); b.close()
with sync_playwright() as pw:
  for esc in (1,0):
    for m in (0,1): shot(pw,esc,m,f'/tmp/up{esc}{m}.png')
Fo='/usr/share/fonts/opentype/inter/'; ft=ImageFont.truetype(Fo+'Inter-SemiBold.otf',30); fh=ImageFont.truetype(Fo+'Inter-SemiBold.otf',22); f=ImageFont.truetype(Fo+'Inter-Regular.otf',21)
ims=[Image.open(f'/tmp/up{e}{m}.png').convert('RGB') for e in (1,0) for m in (0,1)]; ims=[i.resize((i.width//2,i.height//2)) for i in ims]
rot=['HOJE · escuro','PROPOSTA · escuro','HOJE · claro','PROPOSTA · claro']
T=['O aviso de hoje fala com quem fez o app ("APK", "pedir ao Claude para gerar"), não com quem usa. Proposta: a frase diz o que acontece em palavras de todos os dias, e embaixo vem a linha "Baixar o app novo ›" (linha com › = vai a outro lugar, regra 16), que abre o download do app mais novo; a explicação curta tira o medo ("instala por cima · nada se perde").',
 'Jeito natural: a frase mora no mesmo lugar das outras respostas da busca (src/97-atualiza.js, fim(...)) e a linha leva ao endereço do app mais novo que o build já publica. Sem ponto rosa solto: o estado é dito pela frase.']
G=32; w=ims[0].width; W=G+4*(w+G); dm=ImageDraw.Draw(Image.new('RGB',(1,1))); ls=[]
for t in T:
  l=''
  for x in t.split():
    if dm.textlength(l+' '+x,font=f)>W-2*G: ls.append(l); l=x
    else: l=(l+' '+x).strip()
  ls+=[l,'']
o=Image.new('RGB',(W,116+ims[0].height+32+len(ls)*28),'white'); d=ImageDraw.Draw(o); d.text((G,24),'App · Ajustes › Atualização: aviso de app novo',fill='#2A1F27',font=ft)
for k,(im,r) in enumerate(zip(ims,rot)):
  x=G+k*(w+G); d.text((x,78),r,fill='#72656D' if r.startswith('HOJE') else '#5A2443',font=fh); o.paste(im,(x,116)); d.rectangle((x,116,x+im.width-1,116+im.height-1),outline='#D9CDCA')
y=116+ims[0].height+24
for l in ls: d.text((G,y),l,fill='#2A1F27',font=f); y+=28
o.save(AQ+'/esboco-30a-aviso-atualizacao.jpg',quality=88); print(o.size)
