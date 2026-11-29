import sys
A='/home/claude/lafouch/work/ideias/18-inicio-inteiro'; sys.path.insert(0,A)
import roda
from playwright.sync_api import sync_playwright
P='/home/claude/lafouch/work/ideias/19-provador/'
with sync_playwright() as pw:
    b,pg=roda.abre(pw); pg.evaluate(roda.FORCA); pg.wait_for_timeout(600)
    pg.evaluate(open(P+'provador.js').read())
    for n,js in [('q1-medidas',"__estado('medidas')"),('q2-giro',"window.__ang='G5';__estado('giro')"),('q3-giro35',"window.__ang='G45';__estado('giro')")]:
        pg.evaluate(js); pg.wait_for_timeout(300); pg.screenshot(path=f'/tmp/prov/{n}.png')
    b.close()
