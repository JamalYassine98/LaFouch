import sys,base64
A='/home/claude/lafouch/work/ideias/18-inicio-inteiro'; sys.path.insert(0,A)
import roda
from playwright.sync_api import sync_playwright
P='/home/claude/lafouch/work/ideias/19-provador/'
def u(p,m='image/png'): return f'data:{m};base64,'+base64.b64encode(open(p,'rb').read()).decode()
FR=base64.b64encode(open('/home/claude/lafouch/work/stella/robos/argus/motor/letras/site/fraunces-latin-600-normal.woff2','rb').read()).decode()
base={'nome':'Lucien','frase':'Sol no rosto, calma no olhar.','estudio':u(A+'/semp/SL2290-recorte.png'),'rosto':u(A+'/semp/visto-modelo-SL2290-rosto.jpg','image/jpeg'),'esfera':u(A+'/atendente-esfera/botao-final-parado-224.webp','image/webp'),
 'cor':'Âmbar','cores0':[{'n':'Âmbar','f':'url("%s")'%u('/tmp/inv/mini-ambar.png'),'g':u(A+'/semp/SL2290-recorte.png')},{'n':'Ônix','f':'url("%s")'%u('/tmp/inv/mini-onix.png'),'g':u('/tmp/inv/lucien-onix-simulada.png')}]}
with sync_playwright() as pw:
  for sel,gal,abre in [(0,0,"")]:
    F=dict(base,sel=sel,galeria=gal,abre=abre,sacola=2,video=u(A+'/semp/visto-modelo-SL2290.jpg','image/jpeg'),relCores={'SL2300':['#7a3f22','#1f1a1d'],'SL2260':['#1f1a1d','#e4dcd6','#7a3f22']},historia='Lucien vem de <i>lux</i>, luz. Acetato tartaruga e lentes âmbar com proteção UV400. (texto provisório, o Semp escreve)')
    b,pg=roda.abre(pw); pg.goto('http://localhost:8811/?kit=1&ref=SL2290'); pg.wait_for_timeout(3000); pg.evaluate(open(A+'/atendente.js').read()); pg.wait_for_timeout(500); pg.evaluate(roda.FORCA)
    pg.evaluate("f=>{const s=document.createElement('style');s.textContent='@font-face{font-family:Fraunces;font-weight:500 600;src:url(data:font/woff2;base64,'+f+')}';document.head.appendChild(s)}",FR)
    pg.evaluate("F=>("+open(P+'luxo/peca-v6.js').read().split('*/',1)[1].strip()+")(F)",F); pg.wait_for_timeout(600)
    pg.wait_for_timeout(200)
    h=pg.evaluate("(()=>{const s=[...document.querySelectorAll('.scrim.pg, .scrim.pg *')].find(e=>e.scrollHeight>e.clientHeight+20&&getComputedStyle(e).overflowY!='visible');return s.scrollHeight})()")
    pg.set_viewport_size({'width':390,'height':h}); pg.wait_for_timeout(600)
    if gal: pg.evaluate("g=>{const e=document.querySelector('.lx6 .lx-gal');e.style.scrollSnapType='none';e.scrollLeft=e.children[g].offsetLeft-e.children[0].offsetLeft}",gal)
    pg.evaluate("(()=>{const r=document.querySelector('#relm');if(r){r.style.scrollBehavior='auto';r.scrollLeft=0;return [r.scrollLeft,getComputedStyle(r).paddingLeft,r.firstElementChild.getBoundingClientRect().left]}})()")
    print(pg.evaluate("(()=>{const r=document.querySelector('#relm');return [r.scrollLeft,getComputedStyle(r).paddingLeft,r.firstElementChild.getBoundingClientRect().left, r.getBoundingClientRect().left, getComputedStyle(r).transform]})()"))
    pg.wait_for_timeout(300)
    pg.screenshot(path=f'/tmp/inv/b23-{gal}.png')
    pg.evaluate("(()=>{const r=document.querySelector('#relm');r.style.scrollSnapType='none';r.scrollLeft=r.clientWidth+32;const q=document.querySelector('.lx-relpts');[...q.children].forEach((e,j)=>e.classList.toggle('on',j===1))})()")
    pg.wait_for_timeout(300); pg.screenshot(path='/tmp/inv/b23-bloco2.png')
    print(pg.evaluate("[...document.querySelectorAll('.lx6 > *')].map(e=>{const r=e.getBoundingClientRect();return e.className+'@'+Math.round(r.top)+'-'+Math.round(r.bottom)})"))
    b.close()
