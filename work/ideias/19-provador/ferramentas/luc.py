import sys,json
A='/home/claude/lafouch/work/ideias/18-inicio-inteiro'; sys.path.insert(0,A)
import roda
from playwright.sync_api import sync_playwright
P='/home/claude/lafouch/work/ideias/19-provador/'
with sync_playwright() as pw:
    b,pg=roda.abre(pw); pg.evaluate(open(A+'/atendente.js').read()); pg.evaluate(roda.FORCA)
    for y in range(0,5000,400): pg.evaluate(f'scrollTo(0,{y})'); pg.wait_for_timeout(40)
    ok=pg.evaluate("(()=>{const c=[...document.querySelectorAll('#home .hc')].find(e=>/SL2290|Lucien/.test(e.textContent)&&e.offsetParent);if(c){c.click();return c.className+' | '+c.textContent.slice(0,60)}return null})()")
    print('click',ok); pg.wait_for_timeout(2500)
    print(pg.evaluate("""(()=>{const q=s=>document.querySelector(s);return {h2:q('.dh h2')?.textContent,ref:[...document.querySelectorAll('.dm .ref')].map(e=>e.textContent),pr:q('.pr')?.textContent,cores:[...document.querySelectorAll('.cth button')].map(b=>b.getAttribute('aria-label')),img:q('.big img.pf')?.src,cim:[...document.querySelectorAll('.cth .cim')].map(e=>e.style.backgroundImage),meds:[...document.querySelectorAll('.med')].map(e=>e.innerText.replace(/\\n/g,' ')),desc:q('.pdesc p')?.textContent,chips:[...document.querySelectorAll('.chips .bd')].map(e=>e.textContent),grau:!!q('.dgr')}})()"""))
    b.close()
