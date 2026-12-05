import sys,base64,json
A='/home/claude/lafouch/work/ideias/18-inicio-inteiro'; sys.path.insert(0,A)
import roda
from playwright.sync_api import sync_playwright
P='/home/claude/lafouch/work/ideias/19-provador/'
def u(p,m='image/jpeg'): return f'data:{m};base64,'+base64.b64encode(open(p,'rb').read()).decode()
F={'nome':'Lucien','frase':'Sol no rosto, calma no olhar.','cor':'Âmbar','estudio':u(A+'/semp/SL2290-recorte.png','image/png'),'rosto':u(A+'/semp/visto-modelo-SL2290-rosto.jpg'),'esfera':u(A+'/atendente-esfera/botao-final-parado-224.webp','image/webp')}
FR=base64.b64encode(open('/home/claude/lafouch/work/stella/robos/argus/motor/letras/site/fraunces-latin-600-normal.woff2','rb').read()).decode()
with sync_playwright() as pw:
  for nome,v6 in [('hoje',0),('prop',1)]:
    b,pg=roda.abre(pw); pg.goto('http://localhost:8811/?kit=1&ref=SL2290'); pg.wait_for_timeout(3000); pg.evaluate(open(A+'/atendente.js').read()); pg.wait_for_timeout(500); pg.evaluate(roda.FORCA)
    pg.evaluate("f=>{const s=document.createElement('style');s.textContent='@font-face{font-family:Fraunces;font-weight:500 600;src:url(data:font/woff2;base64,'+f+')}';document.head.appendChild(s)}",FR)
    if not v6: pg.evaluate(open(P+'part3b.js').read()+'(0)')
    if v6: pg.evaluate("F=>("+open(P+'luxo/peca-v6.js').read().split('*/',1)[1].strip()+")(F)",F)
    pg.wait_for_timeout(600)
    h=pg.evaluate("(()=>{const s=[...document.querySelectorAll('.scrim.pg, .scrim.pg *')].find(e=>e.scrollHeight>e.clientHeight+20&&getComputedStyle(e).overflowY!='visible');return s.scrollHeight})()")
    pg.set_viewport_size({'width':390,'height':h}); pg.wait_for_timeout(700); pg.screenshot(path=f'/tmp/inv/b6-{nome}.png')
    if v6: print(pg.evaluate("[...document.querySelectorAll('.lx6 > *')].map(e=>{const r=e.getBoundingClientRect();return e.className+':'+Math.round(r.left)+'-'+Math.round(r.right)+'@'+Math.round(r.top)})"))
    if v6:
        pg.set_viewport_size({'width':390,'height':844}); pg.wait_for_timeout(300)
        pg.evaluate("document.querySelector('.lx6 .gal').scrollLeft=9999; document.querySelectorAll('.lx6 .marca i').forEach((i,n)=>i.classList.toggle('on',n==1))"); pg.wait_for_timeout(400)
        pg.evaluate("document.querySelector('.lx6').scrollIntoView({block:'start'})"); pg.wait_for_timeout(300)
        pg.screenshot(path='/tmp/inv/b6-gal2.png')
    b.close()
