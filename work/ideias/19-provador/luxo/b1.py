import sys
A='/home/claude/lafouch/work/ideias/18-inicio-inteiro'; sys.path.insert(0,A)
import roda
from playwright.sync_api import sync_playwright
P='/home/claude/lafouch/work/ideias/19-provador/'
with sync_playwright() as pw:
  for nome,lux in [('hoje',0),('prop',1)]:
    b,pg=roda.abre(pw); pg.evaluate(open(A+'/atendente.js').read()); pg.evaluate(roda.FORCA)
    for y in range(0,4000,400): pg.evaluate(f'scrollTo(0,{y})'); pg.wait_for_timeout(40)
    pg.evaluate("([...document.querySelectorAll('#home .hc')].find(e=>/Céleste|AC1055/.test(e.textContent))||document.querySelector('#home .hc')).click()"); pg.wait_for_timeout(2500); pg.evaluate(roda.FORCA)
    pg.evaluate(open(P+'aprov-peca.js').read()); pg.evaluate(open(P+'part3b.js').read()+'(0)')
    pg.evaluate("window.__grauPerto=1"); pg.evaluate(open(P+'grau-peca.js').read())
    import base64; F=base64.b64encode(open('/home/claude/lafouch/work/stella/robos/argus/motor/letras/site/fraunces-latin-600-normal.woff2','rb').read()).decode()
    pg.evaluate("f=>{const s=document.createElement('style');s.textContent='@font-face{font-family:Fraunces;font-weight:500 600;src:url(data:font/woff2;base64,'+f+')}';document.head.appendChild(s)}",F)
    if lux: pg.evaluate(open(P+'luxo/peca-luxo.js').read())
    pg.wait_for_timeout(500)
    h=pg.evaluate("(()=>{const s=[...document.querySelectorAll('.scrim.pg, .scrim.pg *')].find(e=>e.scrollHeight>e.clientHeight+20&&getComputedStyle(e).overflowY!='visible');return s.scrollHeight})()")
    pg.set_viewport_size({'width':390,'height':h}); pg.wait_for_timeout(700)
    pg.screenshot(path=f'/tmp/inv/b1-{nome}.png')
    if lux: print(pg.evaluate(open('/tmp/inv/inv.js').read(),'.scrim.pg .pgl, .scrim.pg') and pg.evaluate("""(()=>{const r=e=>{if(!e)return null;const b=e.getBoundingClientRect();return [Math.round(b.left),Math.round(b.right),Math.round(b.top),Math.round(b.bottom)]};
      return {big:r(document.querySelector('.big')),pv:r(document.querySelector('.pv-ent')),cor:r(document.querySelector('.cthl')),grr:r(document.querySelector('.grr')),h2:r(document.querySelector('.dh h2')),buy:r(document.querySelector('.bb.p')),med:r(document.querySelector('.meds'))}})()"""))
    b.close()
