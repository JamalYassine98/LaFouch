import sys
A='/home/claude/lafouch/work/ideias/18-inicio-inteiro'; sys.path.insert(0,A)
import roda
from playwright.sync_api import sync_playwright
P='/home/claude/lafouch/work/ideias/19-provador/'
with sync_playwright() as pw:
    b,pg=roda.abre(pw); pg.evaluate(roda.FORCA); pg.wait_for_timeout(500)
    pg.evaluate(open(P+'provador.js').read()); pg.evaluate("__estado('negada')"); pg.wait_for_timeout(300); pg.screenshot(path='/tmp/prov/r1-negada.png')
    b.close()
    b,pg=roda.abre(pw); pg.evaluate(roda.FORCA)
    for y in range(0,4000,400): pg.evaluate(f'scrollTo(0,{y})'); pg.wait_for_timeout(50)
    pg.evaluate("document.querySelector('#home .hc').click()"); pg.wait_for_timeout(2500); pg.evaluate(roda.FORCA)
    pg.evaluate(open(P+'part3.js').read())
    pg.evaluate("""(()=>{const m=[...document.querySelectorAll('*')].find(e=>/Medidas:/.test(e.textContent)&&e.children.length==0);m.scrollIntoView({block:'start'})})()"""); pg.wait_for_timeout(800)
    pg.screenshot(path='/tmp/prov/r2-peca.png')
    pg.evaluate("__comparar()"); pg.wait_for_timeout(400); pg.screenshot(path='/tmp/prov/r3-comparar.png')
    b.close()
