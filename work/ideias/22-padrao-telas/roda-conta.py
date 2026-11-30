# IDEIAS 22 · Minha conta: fotos HOJE e PROPOSTA (conta.js) → esboco-22c-minha-conta-celular.jpg
import sys,os,base64; AQ='/home/claude/lafouch/work/ideias/22-padrao-telas'; M='/home/claude/lafouch/work/ideias/21-movimento'; I='/home/claude/lafouch/work/ideias/18-inicio-inteiro'
sys.path.insert(0,'/home/claude/lafouch/work/kit'); import kit; sys.path.insert(0,I); import roda
h=open(M+'/video.py').read(); h=h[h.index('FR=base64'):h.index('def grava')]; RM=False; AQ0=AQ; AQ=M; exec(h); AQ=AQ0
AT=open(I+'/atendente.js').read(); AT=AT[AT.find("\n(()=>{const st=document.createElement('style')"):]
from playwright.sync_api import sync_playwright
ROL="(()=>{let m=null,d=0;for(const e of document.querySelectorAll('#layer *, .scrim, .scrim *')){const k=getComputedStyle(e).overflowY;if(!/auto|scroll/.test(k))continue;const x=e.scrollHeight;if(e.offsetParent&&x>d){d=x;m=e}}return d})()"
def clica(pg,rx): return pg.evaluate("rx=>{const b=[...document.querySelectorAll('button,a')].filter(b=>b.offsetParent&&new RegExp(rx,'i').test(b.innerText||''));if(!b.length)return 'nao';b[b.length-1].click();return 'ok'}",rx)
def shot(pg,nome,toda=False):
  pg.wait_for_timeout(900)
  if toda:
    h=pg.evaluate(ROL); pg.set_viewport_size({'width':390,'height':max(844,min(int(h)+90,3200))}); pg.wait_for_timeout(500)
  pg.screenshot(path=nome); pg.set_viewport_size({'width':390,'height':844}); pg.wait_for_timeout(300)
def grava(prop,pre):
  with sync_playwright() as pw:
    kit.prep_site(); kit.serve(kit.SITE,kit.PS)
    b,c=kit.ctx(pw); c.add_init_script("localStorage.setItem('lf_lang','pt');localStorage.setItem('lf_conta',%r);localStorage.setItem('lf_auth',%r);try{sessionStorage.setItem('lf_ni','1')}catch(e){}"%(kit.CONTA,kit.AUTH))
    pg=c.new_page(); pg.goto('http://localhost:8811/?kit=1'); pg.wait_for_timeout(2500)
    if prop:
      pg.evaluate("([f,g])=>{const s=document.createElement('style');s.textContent='@font-face{font-family:Fraunces;font-weight:500 700;src:url(data:font/woff2;base64,'+f+')}@font-face{font-family:Fraunces;font-weight:100 400;src:url(data:font/woff2;base64,'+g+')}';document.head.appendChild(s)}",[FR,F3])
      pg.evaluate(TOPO); pg.evaluate("(()=>{const s=document.createElement('style');s.textContent='.top{background:#F9F6F5!important}html:has(.scrim.acc) a.wa,html:has(.scrim.acc) .lfat{display:none!important}';document.head.appendChild(s)})()")
      pg.evaluate('window.__lxaSemCartao=1'); pg.evaluate(open(AQ+'/conta.js').read()); pg.evaluate("(()=>{const bd=document.querySelector('#bagbtn .badge');document.querySelectorAll('#bagbtn .badge,#bagbtn [class*=badge],#bagbtn b,#bagbtn span').forEach(e=>{if(/^\\d+$/.test(e.textContent.trim()))e.style.display='none'})})()")
    pg.evaluate(roda.FORCA); pg.click('#contabtn'); shot(pg,pre+'-1.png',True)
    for k,t in enumerate(['Endereços','Pedidos','Cartões']):
      pg.evaluate("t=>{const b=[...document.querySelectorAll('.mct>button,button,a')].find(b=>b.offsetParent&&b.innerText.trim()===t);b&&b.click()}",t); shot(pg,pre+'-%d.png'%(k+2))
    b.close()
if 'so-monta' not in sys.argv:
  if 'so-prop' not in sys.argv: grava(False,'/tmp/inv/cH')
  grava(True,'/tmp/inv/cP')
from PIL import Image, ImageDraw, ImageFont
F='/usr/share/fonts/opentype/inter/'; fb=ImageFont.truetype(F+'Inter-SemiBold.otf',28); ft=ImageFont.truetype(F+'Inter-SemiBold.otf',36); f=ImageFont.truetype(F+'Inter-Regular.otf',23)
tit=['Perfil','Endereços','Pedidos','Cartões']
k=0.5; cols=[]
for i in range(4):
  a=Image.open(f'/tmp/inv/cH-{i+1}.png'); p=Image.open(f'/tmp/inv/cP-{i+1}.png'); cols.append((a.resize((int(a.width*k),int(a.height*k))),p.resize((int(p.width*k),int(p.height*k)))))
W=48+sum(a.width+p.width+16+40 for a,p in cols); Hh=max(max(a.height,p.height) for a,p in cols)
o=Image.new('RGB',(W,Hh+400),'white'); d=ImageDraw.Draw(o); d.text((48,26),'Minha conta · celular · em cada aba: HOJE (esquerda) × PROPOSTA (direita)',fill='#2a1f27',font=ft)
x=48
for t,(a,p) in zip(tit,cols):
  d.text((x,84),t,fill='#2a1f27',font=fb); d.text((x,118),'HOJE',fill='#72656D',font=f); d.text((x+a.width+16,118),'PROPOSTA',fill='#5A2443',font=f)
  o.paste(a,(x,150)); o.paste(p,(x+a.width+16,150)); d.rectangle((x,150,x+a.width-1,150+a.height-1),outline='#e0d5d2'); d.rectangle((x+a.width+16,150,x+a.width+16+p.width-1,150+p.height-1),outline='#e0d5d2'); x+=a.width+p.width+16+40
T='Aplicado: topo aprovado · papel claro (de usar) · sem caixa por fora · "Minha conta" em Fraunces 28 · abas da vitrine com o traço vinho (sai a pílula) · campos em linhas finas · aviso do documento em texto · "SALVAR" no vinho profundo, mais baixo (44 px) · Conta do Google e "Sair da conta" num bloco só, alinhados ao texto do Google · "Excluir minha conta" em vermelho (perigo) · endereço em linha com Editar/Remover em texto · "+ Adicionar endereço" em texto · Pedidos vazio = ícone + frase + explicação + "Ver catálogo ›" · Cartões sem cartão = ícone + "Você ainda não tem cartão de desconto" + explicação (o "Carregando…" fica sem caixa) · sem o WhatsApp por cima. No site, a conta abre como camada que desce do topo (aprovado).'
y=150+Hh+24; l=''
for w in T.split():
  if d.textlength(l+' '+w,font=f)>W-96: d.text((48,y),l,fill='#2a1f27',font=f); y+=32; l=w
  else: l=(l+' '+w).strip()
d.text((48,y),l,fill='#2a1f27',font=f); o=o.crop((0,0,W,y+48))
o.save(AQ+'/esboco-22c-minha-conta-celular.jpg',quality=90); print(o.size)
