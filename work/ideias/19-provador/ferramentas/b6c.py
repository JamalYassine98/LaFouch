import sys,base64
A='/home/claude/lafouch/work/ideias/18-inicio-inteiro'; sys.path.insert(0,A)
import roda
from playwright.sync_api import sync_playwright
P='/home/claude/lafouch/work/ideias/19-provador/'
def u(p,m='image/png'): return f'data:{m};base64,'+base64.b64encode(open(p,'rb').read()).decode()
FR=base64.b64encode(open('/home/claude/lafouch/work/stella/robos/argus/motor/letras/site/fraunces-latin-600-normal.woff2','rb').read()).decode()
base={'nome':'Lucien','frase':'Sol no rosto, calma no olhar.','estudio':u(A+'/semp/SL2290-recorte.png'),'rosto':u(A+'/semp/visto-modelo-SL2290-rosto.jpg','image/jpeg'),'esfera':u(A+'/atendente-esfera/botao-final-parado-224.webp','image/webp'),
 'cores':[{'n':'Âmbar','f':'url("%s")'%u('/tmp/inv/mini-ambar.png'),'g':u(A+'/semp/SL2290-recorte.png')},{'n':'Ônix','f':'url("%s")'%u('/tmp/inv/mini-onix.png'),'g':u('/tmp/inv/lucien-onix-simulada.png')}]}
with sync_playwright() as pw:
  for sel in (0,1):
    F=dict(base,sel=sel)
    b,pg=roda.abre(pw); pg.goto('http://localhost:8811/?kit=1&ref=SL2290'); pg.wait_for_timeout(3000); pg.evaluate(open(A+'/atendente.js').read()); pg.wait_for_timeout(500); pg.evaluate(roda.FORCA)
    pg.evaluate("f=>{const s=document.createElement('style');s.textContent='@font-face{font-family:Fraunces;font-weight:500 600;src:url(data:font/woff2;base64,'+f+')}';document.head.appendChild(s)}",FR)
    pg.evaluate("F=>("+open(P+'luxo/peca-v6.js').read().split('*/',1)[1].strip()+")(F)",F); pg.wait_for_timeout(600)
    pg.screenshot(path=f'/tmp/inv/b6c-{sel}.png')
    print(pg.evaluate("[...document.querySelectorAll('.lx6 > *')].map(e=>{const r=e.getBoundingClientRect();return e.className+'@'+Math.round(r.top)+'-'+Math.round(r.bottom)})"))
    b.close()
