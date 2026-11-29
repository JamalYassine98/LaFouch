import sys,json
A='/home/claude/lafouch/work/ideias/18-inicio-inteiro'; sys.path.insert(0,A)
import roda
from playwright.sync_api import sync_playwright
P='/home/claude/lafouch/work/ideias/19-provador/'
with sync_playwright() as pw:
    b,pg=roda.abre(pw); pg.goto('http://localhost:8811/?kit=1&ref=SL2290'); pg.wait_for_timeout(3000); pg.evaluate(roda.FORCA); ok=1
    print('click',ok); pg.wait_for_timeout(2500)
    print(pg.evaluate("""(()=>{const q=s=>document.querySelector(s);return {h2:q('.dh h2')?.textContent,ref:[...document.querySelectorAll('.dm .ref')].map(e=>e.textContent),pr:q('.pr')?.textContent,cores:[...document.querySelectorAll('.cth button')].map(b=>b.getAttribute('aria-label')),img:q('.big img.pf')?.src,cim:[...document.querySelectorAll('.cth .cim')].map(e=>e.style.backgroundImage),meds:[...document.querySelectorAll('.med')].map(e=>e.innerText.replace(/\\n/g,' ')),desc:q('.pdesc p')?.textContent,chips:[...document.querySelectorAll('.chips .bd')].map(e=>e.textContent),grau:!!q('.dgr')}})()"""))
    b.close()
