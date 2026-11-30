# IDEIAS 23 · Mochi (abertura): HOJE × PROPOSTA (mochi.js) → esboco-23a-mochi-celular.jpg
import sys,base64; AQ='/home/claude/lafouch/work/ideias/23-ferramentas'; M='/home/claude/lafouch/work/ideias/21-movimento'
sys.path.insert(0,'/home/claude/lafouch/work/kit'); import kit
h=open(M+'/video.py').read(); h=h[h.index('FR=base64'):h.index('def grava')]; RM=False; AQ0=AQ; AQ=M; exec(h); AQ=AQ0
from playwright.sync_api import sync_playwright
if 'so-monta' not in sys.argv:
 with sync_playwright() as pw:
  kit.prep_site(); kit.serve(kit.SITE,kit.PS)
  b,c=kit.ctx(pw); c.add_init_script("localStorage.setItem('lf_lang','pt');try{sessionStorage.setItem('lf_ni','1')}catch(e){}")
  pg=c.new_page(); pg.goto('http://localhost:8811/?kit=1'); pg.wait_for_timeout(2500)
  pg.evaluate("([f,g])=>{const s=document.createElement('style');s.textContent='@font-face{font-family:Fraunces;font-weight:500 700;src:url(data:font/woff2;base64,'+f+')}@font-face{font-family:Fraunces;font-weight:100 400;src:url(data:font/woff2;base64,'+g+')}';document.head.appendChild(s)}",[FR,F3])
  pg.evaluate(TOPO); pg.evaluate("(()=>{const s=document.createElement('style');s.textContent='.top{background:#F9F6F5!important}';document.head.appendChild(s);document.querySelectorAll('#bagbtn .badge,#bagbtn [class*=badge],#bagbtn b,#bagbtn span').forEach(e=>{if(/^\\d+$/.test(e.textContent.trim()))e.style.display='none'})})()")
  pg.evaluate(open(AQ+'/mochi.js').read()); pg.wait_for_timeout(600)
  pg.evaluate("document.querySelector('[data-gzopen]').click()"); pg.wait_for_timeout(9000); pg.screenshot(path=AQ+'/mochi-proposta.png')
  b.close()
from PIL import Image, ImageDraw, ImageFont
F='/usr/share/fonts/opentype/inter/'; fb=ImageFont.truetype(F+'Inter-SemiBold.otf',26); ft=ImageFont.truetype(F+'Inter-SemiBold.otf',34); f=ImageFont.truetype(F+'Inter-Regular.otf',22)
a=Image.open(AQ+'/mochi-hoje.png'); p=Image.open(AQ+'/mochi-proposta.png'); a,p=[i.resize((i.width//2,i.height//2)) for i in (a,p)]
W=48+a.width+24+p.width+48; o=Image.new('RGB',(W,a.height+520),'white'); d=ImageDraw.Draw(o)
d.text((48,26),'Lana · abertura · HOJE × PROPOSTA',fill='#2a1f27',font=ft)
d.text((48,90),'HOJE',fill='#72656D',font=fb); d.text((48+a.width+24,90),'PROPOSTA',fill='#5A2443',font=fb)
o.paste(a,(48,130)); o.paste(p,(48+a.width+24,130))
for x,i in ((48,a),(48+a.width+24,p)): d.rectangle((x,130,x+i.width-1,130+i.height-1),outline='#e0d5d2')
T='Aplicado: topo aprovado · papel claro · "‹ Início" em tinta · som da família, sem círculo · fala como legenda, sem caixa · sai "DESCUBRA O SEU GRAU" · título Fraunces 24 · textos todos em 15 (só o botão em caixa alta 13, como os aprovados) · o quadro do consultório fica: branco, moldura fina em tinta, cantos retos, "Não funciona" em tinta · a fala fica logo acima do título (sem o vão) · "COMEÇAR" vinho profundo 44 px · sem o pulso · sem WhatsApp · a fala diz só "Antes, um aviso importante."'
y=130+a.height+24; l=''
for w in T.split():
  if d.textlength(l+' '+w,font=f)>W-96: d.text((48,y),l,fill='#2a1f27',font=f); y+=32; l=w
  else: l=(l+' '+w).strip()
d.text((48,y),l,fill='#2a1f27',font=f); y+=32
o=o.crop((0,0,W,y+30)); o.save(AQ+'/esboco-23a-mochi-celular.jpg',quality=90); print(o.size)
