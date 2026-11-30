# IDEIAS 26a v2 · em cima do APROVADO 58a (Resumo em linhas, ⏻) e 58g (Site › Avaliações: Para revisar · Publicadas) — não do app publicado
import sys,os,re; sys.path.insert(0,'/home/claude/lafouch/work/kit'); import kit
from playwright.sync_api import sync_playwright
from PIL import Image
AQ=os.path.dirname(os.path.abspath(__file__)); S='/home/claude/lf-sync/work/s435/'
s46=open(S+'switch/esboco_46.py').read(); H46=s46[s46.index('H=r"""')+6:s46.index('"""',s46.index('H=r"""')+6)]
s58=open(S+'painelsite/esboco_58.py').read(); RES=s58[s58.index('RES=r"""')+8:s58.index('"""',s58.index('RES=r"""')+8)]
s49=open(S+'selo/esboco_49.py').read(); H49=s49[s49.index('H=r"""')+6:s49.index('"""',s49.index('H=r"""')+6)]
RESP=RES.replace("+ROW('Destaque da semana','escolhido pelo Semp','4 peças');","+ROW('Destaque da semana','escolhido pelo Semp','4 peças')+ROW('Avaliações','1 nova · 2 no Início','5');")
assert RESP!=RES
import json
D=json.load(open(AQ+'/dados.json'))
AV=r"""(D)=>{const STAR='<path d="M12 3l2.6 5.6 6.1.7-4.5 4.2 1.2 6L12 16.6 6.6 19.5l1.2-6L3.3 9.3l6.1-.7z"/>';
const SW=(on,dis)=>'<span class="sw" style="pointer-events:none;flex:none"><input type="checkbox" '+(on?'checked':'')+' '+(dis?'disabled':'')+' tabindex="-1"><i></i></span>';
const AV=x=>'<div style="padding:16px 0;border-bottom:1px solid var(--line2)"><div style="display:flex;justify-content:space-between;font-size:13px;color:var(--mute)"><span style="letter-spacing:2px;color:var(--fg)">'+'★'.repeat(x.nota)+'<span style="color:var(--line2)">'+'★'.repeat(5-x.nota)+'</span></span><span>'+x.data+'</span></div><div style="margin-top:8px;font-size:13px;color:var(--fg)">'+x.nome+' <span style="color:var(--mute)">· '+x.cidade+' · '+x.peca+'</span></div><div style="margin-top:8px;font-size:15px;line-height:1.5">'+x.txt+'</div><div style="display:flex;align-items:center;justify-content:space-between;gap:16px;margin-top:12px;min-height:44px"><span style="font-size:15px;'+(x.por?'color:var(--mute)':'')+'">Destacar no Início'+(x.por?'<small style="display:block;margin-top:4px;font-size:13px;color:var(--warn)">'+x.por+'</small>':'')+'</span>'+SW(x.on,x.por)+'</div></div>';
return '<div class="e49">'+TOP('Site','Avaliações','opiniões dos clientes no site',0)+
 LBL('Para revisar · 0')+'<div style="color:var(--mute);font-size:14px;line-height:1.45;margin:8px 0 0">As que parecem suspeitas esperam você aprovar. As normais publicam sozinhas.</div>'+
 LBL('Publicadas · '+D.length, D.filter(x=>x.on).length+' de 5 no Início')+D.map(AV).join('')+'</div>'}"""
kit.serve('/home/claude/lf-sync/www',8822)
def abre(pw,esc,alto=844):
  b,c=kit.ctx(pw,scheme='dark' if esc else 'light'); c.add_init_script("try{sessionStorage.setItem('lf_ni','1')}catch(e){}")
  pg=c.new_page(); pg.set_viewport_size({'width':390,'height':alto}); pg.goto('http://localhost:8822/index.html#test'); pg.wait_for_function('window.__LF',timeout=15000); pg.wait_for_timeout(1500); return b,pg
def resumo(pw,esc,js,out):
  b,pg=abre(pw,esc); pg.evaluate("t=>window.__LF.setView(t)",'site'); pg.wait_for_timeout(1200); pg.add_style_tag(content='#nvBar{display:none!important}')
  if js: pg.evaluate("()=>{"+H46+js+"}"); pg.wait_for_timeout(500)
  pg.screenshot(path=out); b.close()
def aval(pw,esc,out):
  b,pg=abre(pw,esc,1300); pg.evaluate("t=>window.__LF.setView(t)",'site'); pg.wait_for_timeout(1200); pg.add_style_tag(content='#nvBar{display:none!important}')
  h=pg.evaluate("(D)=>{"+H49+";return ("+AV+")(D)}",D)
  pg.evaluate("h=>{const v=document.getElementById('v-site');const r=v.getBoundingClientRect();const o=document.createElement('div');o.style.cssText='position:absolute;left:0;right:0;top:'+(r.top+scrollY)+'px;min-height:'+(innerHeight)+'px;background:var(--bg);z-index:5;padding:0 24px 120px';o.innerHTML=h;document.body.appendChild(o);v.style.visibility='hidden'}",h); pg.wait_for_timeout(600); pg.screenshot(path=out); b.close()
with sync_playwright() as pw:
  for esc in (1,0):
    k='e' if esc else 'c'
    resumo(pw,esc,RES,f'/tmp/r58{k}.png'); resumo(pw,esc,RESP,f'/tmp/rp{k}.png'); aval(pw,esc,f'/tmp/av{k}.png')
print('ok')
from PIL import ImageDraw,ImageFont
Fo='/usr/share/fonts/opentype/inter/'; ft=ImageFont.truetype(Fo+'Inter-SemiBold.otf',30); fh=ImageFont.truetype(Fo+'Inter-SemiBold.otf',22); f=ImageFont.truetype(Fo+'Inter-Regular.otf',21)
rot=['HOJE · Resumo aprovado (58a)','PROPOSTA · Resumo','PROPOSTA · Avaliações']
L=[]
for k in 'ec':
  ims=[Image.open(p) for p in (f'/tmp/r58{k}.png',f'/tmp/rp{k}.png',f'/tmp/av{k}.png')]; L.append([i.resize((i.width//2,i.height//2)) for i in ims])
T=['Base: o painel do Site APROVADO e ainda não implementado — 58a (Resumo em linhas, botão de ligar) e 58g (Avaliações: Para revisar em cima, Publicadas embaixo). O esboço anterior usava o app publicado: errado.',
 'Resumo: em AGORA entra a linha "Avaliações · 1 nova · 2 no Início · 5 ›" (a mesma linha de Pedidos e Mensagens).',
 'Avaliações: em cada publicada, "Destacar no Início" com a chave do app. Só liga com nota 4 ou 5, frase de 40 a 160 letras e peça à venda; senão fica apagada e diz o motivo em amarelo. "2 de 5 no Início" ao lado de Publicadas; ao ligar a 6ª, o app pergunta qual sai; peça repetida = aviso. Cada avaliação na MESMA ordem da v5 aprovada da página da peça: estrelas e data → nome · cidade (· a peça) → texto. A frase nunca se edita. Nomes e textos de EXEMPLO.']
G=32; w=L[0][0].width; W=G+3*(w+G); dm=ImageDraw.Draw(Image.new('RGB',(1,1))); ls=[]
for t in T:
  l=''
  for x in t.split():
    if dm.textlength(l+' '+x,font=f)>W-2*G: ls.append(l); l=x
    else: l=(l+' '+x).strip()
  ls+= [l,'']
Hs=[max(i.height for i in r) for r in L]
o=Image.new('RGB',(W,90+sum(h+64 for h in Hs)+len(ls)*28+20),'white'); d=ImageDraw.Draw(o)
d.text((G,24),'App · Site › Avaliações com "Destacar no Início" (escuro e claro)',fill='#2A1F27',font=ft)
y=84
for r,h in zip(L,Hs):
  for k,(im,t) in enumerate(zip(r,rot)):
    x=G+k*(w+G); d.text((x,y),t,fill='#72656D' if k==0 else '#5A2443',font=fh); o.paste(im,(x,y+36)); d.rectangle((x,y+36,x+im.width-1,y+36+im.height-1),outline='#D9CDCA')
  y+=h+64
for l in ls: d.text((G,y),l,fill='#2A1F27',font=f); y+=28
o.save(AQ+'/esboco-26a-app-avaliacoes.jpg',quality=86); print(o.size)
