import sys
A='/home/claude/lafouch/work/ideias/18-inicio-inteiro'; sys.path.insert(0,A)
import roda
from playwright.sync_api import sync_playwright
P='/home/claude/lafouch/work/ideias/19-provador/'
with sync_playwright() as pw:
    for neg,nome in [(0,'s1-peca'),(1,'s2-negada')]:
        b,pg=roda.abre(pw); pg.evaluate(open(A+'/atendente.js').read()); pg.evaluate(roda.FORCA)
        for y in range(0,4000,400): pg.evaluate(f'scrollTo(0,{y})'); pg.wait_for_timeout(40)
        pg.evaluate("([...document.querySelectorAll('#home .hc')].find(e=>/AC1055|Céleste/.test(e.textContent))||document.querySelector('#home .hc')).click()"); pg.wait_for_timeout(2500); pg.evaluate(roda.FORCA)
        pg.evaluate(open(P+'part3b.js').read()+f'({neg})'); pg.wait_for_timeout(400); pg.screenshot(path=f'/tmp/prov/{nome}.png'); b.close()
    b,pg=roda.abre(pw); pg.evaluate(roda.FORCA); pg.evaluate(open(P+'provador.js').read())
    pg.evaluate("__estado('peca',0)"); pg.wait_for_timeout(300); pg.screenshot(path='/tmp/prov/s3-provpeca.png')
    pg.evaluate("__estado('comparar')"); pg.wait_for_timeout(300); pg.screenshot(path='/tmp/prov/s4-comparar.png')
    b.close()
