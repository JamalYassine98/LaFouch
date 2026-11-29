import sys
A='/home/claude/lafouch/work/ideias/18-inicio-inteiro'; sys.path.insert(0,A)
import roda
from playwright.sync_api import sync_playwright
P='/home/claude/lafouch/work/ideias/19-provador/'
with sync_playwright() as pw:
    b,pg=roda.abre(pw); pg.evaluate(open(A+'/atendente.js').read()); pg.evaluate(roda.FORCA); pg.wait_for_timeout(800)
    for y in range(0,3000,400): pg.evaluate(f'scrollTo(0,{y})'); pg.wait_for_timeout(60)
    pg.evaluate("scrollTo(0,0)"); pg.wait_for_timeout(500)
    pg.screenshot(path='/tmp/prov/p0-inicio.png')
    pg.evaluate(open(P+'provador.js').read())
    pg.evaluate("__estado('lendo')"); pg.wait_for_timeout(300); pg.screenshot(path='/tmp/prov/p1-lendo.png')
    pg.evaluate("__estado('provando',0)"); pg.wait_for_timeout(300); pg.screenshot(path='/tmp/prov/p2-provando.png')
    pg.evaluate("window.__desl=400;__estado('provando',5)"); pg.wait_for_timeout(300); pg.screenshot(path='/tmp/prov/p3-fim.png'); pg.evaluate("window.__desl=0;__estado('todas',2)"); pg.wait_for_timeout(300); pg.screenshot(path='/tmp/prov/p4-todas.png')
    b.close()
