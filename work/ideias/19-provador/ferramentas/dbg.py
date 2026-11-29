import sys
A='/home/claude/lafouch/work/ideias/18-inicio-inteiro'; sys.path.insert(0,A)
import roda
from playwright.sync_api import sync_playwright
P='/home/claude/lafouch/work/ideias/19-provador/'
with sync_playwright() as pw:
    b,pg=roda.abre(pw); pg.evaluate(open(A+'/atendente.js').read()); pg.evaluate(roda.FORCA)
    pg.evaluate("([...document.querySelectorAll('#home .hc')].find(e=>/Céleste|AC1055/.test(e.textContent))||document.querySelector('#home .hc')).click()"); pg.wait_for_timeout(2500); pg.evaluate(roda.FORCA)
    pg.evaluate(open(P+'aprov-peca.js').read()); pg.evaluate(open(P+'part3b.js').read()+'(0)')
    pg.evaluate("window.__grauPerto=1"); pg.evaluate(open(P+'grau-peca.js').read()); pg.evaluate(open(P+'luxo/peca-luxo.js').read())
    print(pg.evaluate("""(()=>{const c=document.querySelector('.cth');const b=c.querySelector('button');const i=b.querySelector('.lux-bola');
     const g=e=>{const s=getComputedStyle(e),r=e.getBoundingClientRect();return [e.className,s.display,s.width,s.height,s.overflow,s.opacity,s.visibility,Math.round(r.width),Math.round(r.height)]};
     return {cth:g(c),btn:g(b),i:i&&g(i),html:c.outerHTML.slice(0,400),fonts:[...document.fonts].filter(f=>/Fraunces/.test(f.family)).map(f=>f.weight+' '+f.style+' '+f.status)}})()"""))
    b.close()
