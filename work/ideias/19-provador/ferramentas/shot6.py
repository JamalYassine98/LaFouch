import sys
A='/home/claude/lafouch/work/ideias/18-inicio-inteiro'; sys.path.insert(0,A)
import roda
from playwright.sync_api import sync_playwright
P='/home/claude/lafouch/work/ideias/19-provador/'
with sync_playwright() as pw:
    b,pg=roda.abre(pw); pg.evaluate(roda.FORCA); pg.evaluate(open(P+'provador.js').read())
    for n,js in [('u1-peca',"__estado('peca',0)"),('u2-grau',"__estado('grau')"),('u3-comparar',"__estado('comparar')")]:
        pg.evaluate(js); pg.wait_for_timeout(300); pg.screenshot(path=f'/tmp/prov/{n}.png')
    b.close()
