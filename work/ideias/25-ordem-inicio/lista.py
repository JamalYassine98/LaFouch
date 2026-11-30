# IDEIAS 25 · ordem dos blocos do Início aprovado (+ Quem já usa 20c): lista cada bloco com título, altura e o que mostra
import sys,os,base64,json; I='/home/claude/lafouch/work/ideias/18-inicio-inteiro'; M='/home/claude/lafouch/work/ideias/21-movimento'; sys.path.insert(0,I); import roda
AQ=os.path.dirname(os.path.abspath(__file__))
h=open(M+'/video.py').read(); AQ0=AQ; AQ=M; exec(h[h.index('FR=base64'):h.index('def grava')]); exec(h[h.index('PRE='):h.index('\n',h.index('PRE='))]); AQ=AQ0
sys.path.insert(0,'/home/claude/lf-sync/work/ideias/20-avaliacoes/inicio')
from playwright.sync_api import sync_playwright
R=open('/home/claude/lf-sync/work/ideias/20-avaliacoes/inicio/roda.py').read(); exec(R[R.index('def u('):R.index('def abre')])
with sync_playwright() as pw:
  b,pg=roda.abre(pw); pg.evaluate(PRE); AT=open(I+'/atendente.js').read(); i=AT.find("\n(()=>{const st=document.createElement('style')"); pg.evaluate("s=>{try{eval(s)}catch(e){}}",AT[:i]); pg.evaluate("s=>{try{eval(s)}catch(e){}}",AT[i:]); pg.wait_for_timeout(800)
  pg.evaluate("([f,g])=>{const s=document.createElement('style');s.textContent='@font-face{font-family:Fraunces;font-weight:500 700;src:url(data:font/woff2;base64,'+f+')}@font-face{font-family:Fraunces;font-weight:100 400;src:url(data:font/woff2;base64,'+g+')}';document.head.appendChild(s)}",[FR,F3])
  pg.evaluate(TOPO); pg.evaluate(roda.FORCA)
  pg.evaluate("(()=>{const t=document.querySelectorAll('#home .hsh.hsh1');if(t[1]){const h=t[1].querySelector('h2,.h2');if(h)h.textContent='Os mais pedidos'}})()")
  for y in range(0,6000,500): pg.evaluate(f'scrollTo(0,{y})'); pg.wait_for_timeout(50)
  pg.evaluate("X=>("+open('/home/claude/lf-sync/work/ideias/20-avaliacoes/inicio/aval-inicio.js').read().split('*/',1)[1].strip()+")(X)",X)
  L=pg.evaluate("""(()=>{const home=document.querySelector('#home')||document.querySelector('main');return [...home.children].filter(e=>e.getClientRects().length&&e.offsetHeight>20).map(e=>{const r=e.getBoundingClientRect();const h=e.querySelector('h1,h2,.h2');return {c:(e.className||'').toString().slice(0,40),t:Math.round(r.top+scrollY),h:Math.round(r.height),tit:h?h.textContent.trim().slice(0,50):'',txt:e.innerText.replace(/\\s+/g,' ').slice(0,90)}})})()""")
  for k,x in enumerate(L,1): print(k,x)
  json.dump(L,open(AQ+'/blocos.json','w'),ensure_ascii=False)
  H=pg.evaluate("document.scrollingElement.scrollHeight"); print('altura',H)
  pg.evaluate('scrollTo(0,0)'); pg.wait_for_timeout(300)
  F=pg.evaluate("(()=>{const e=[...document.querySelectorAll('*')].filter(e=>/Provador virtual/.test(e.textContent)&&e.offsetHeight>150&&e.offsetHeight<500);const x=e[e.length-1];const r=x.getBoundingClientRect();return [Math.round(r.top+scrollY),Math.round(r.height)]})()"); print('faixa',F); json.dump(F,open(AQ+'/faixa.json','w'))
  pg.set_viewport_size({'width':390,'height':844})
  pg.screenshot(path='/tmp/b00.png'); pg.evaluate(f'scrollTo(0,{F[0]-60})'); pg.wait_for_timeout(400); pg.screenshot(path='/tmp/b0f.png')
  for k,x in enumerate(L,1):
    pg.evaluate(f'scrollTo(0,{max(0,x["t"]-60)})'); pg.wait_for_timeout(400); pg.screenshot(path=f'/tmp/b{k:02d}.png')
  b.close()
