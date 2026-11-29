import sys
A='/home/claude/lafouch/work/ideias/18-inicio-inteiro'; sys.path.insert(0,A)
import roda
from playwright.sync_api import sync_playwright
P='/home/claude/lafouch/work/ideias/19-provador/'
with sync_playwright() as pw:
    b,pg=roda.abre(pw); pg.evaluate(roda.FORCA); pg.evaluate(open(P+'provador.js').read())
    for n,js in [('t0-comparar',"__estado('comparar')"),('t1-gal',"__estado('galeria',0)"),('t2-gal',"__estado('galeria',1)")]:
        pg.evaluate(js); pg.wait_for_timeout(300); pg.screenshot(path=f'/tmp/prov/{n}.png')
    pg.evaluate("__estado('galeria',0)"); pg.evaluate("(()=>{const t=document.querySelector('#prv .pv-tr');t.style.scrollSnapType='none';t.scrollLeft=t.clientWidth*0.45})()"); pg.wait_for_timeout(100); pg.screenshot(path='/tmp/prov/t15-meio.png')
    b.close()
