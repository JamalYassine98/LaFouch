import sys
A='/home/claude/lafouch/work/ideias/18-inicio-inteiro'; sys.path.insert(0,A)
import roda
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
    b,pg=roda.abre(pw); pg.evaluate(roda.FORCA)
    for y in range(0,4000,400): pg.evaluate(f'scrollTo(0,{y})'); pg.wait_for_timeout(50)
    pg.evaluate("document.querySelector('#home .hc').click()"); pg.wait_for_timeout(2500); pg.evaluate(roda.FORCA)
    t=pg.evaluate("(()=>{const m=[...document.querySelectorAll('*')].find(e=>/Medidas:/.test(e.textContent)&&e.children.length==0);return m?m.textContent:''})()"); print(t)
    pg.evaluate("""(()=>{const m=[...document.querySelectorAll('*')].find(e=>/Medidas:/.test(e.textContent)&&e.children.length==0);m.scrollIntoView({block:'center'})})()"""); pg.wait_for_timeout(800)
    pg.screenshot(path='/tmp/prov/h4-peca2.png')
    pg.mouse.wheel(0,500); pg.wait_for_timeout(600); pg.screenshot(path='/tmp/prov/h4-peca3.png')
    b.close()
