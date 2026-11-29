import sys
A='/home/claude/lafouch/work/ideias/18-inicio-inteiro'; sys.path.insert(0,A)
import roda
from playwright.sync_api import sync_playwright
P='/home/claude/lafouch/work/ideias/19-provador/'
def peca(pw,nome,extra=None):
    b,pg=roda.abre(pw); pg.evaluate(open(A+'/atendente.js').read()); pg.evaluate(roda.FORCA)
    for y in range(0,4000,400): pg.evaluate(f'scrollTo(0,{y})'); pg.wait_for_timeout(40)
    pg.evaluate("([...document.querySelectorAll('#home .hc')].find(e=>/Céleste|AC1055/.test(e.textContent))||document.querySelector('#home .hc')).click()"); pg.wait_for_timeout(2500); pg.evaluate(roda.FORCA)
    print(pg.evaluate(open(P+'aprov-peca.js').read()))
    if extra: extra(pg)
    pg.wait_for_timeout(400); pg.screenshot(path=f'/tmp/prov/{nome}.png'); b.close()
with sync_playwright() as pw:
    peca(pw,'a5-hoje')
    def cmp(pg):
        pg.evaluate("""(()=>{const e=[...document.querySelectorAll('button')].find(e=>e.getAttribute('aria-label')==='Comparar');e&&e.click()})()"""); pg.wait_for_timeout(1500)
    peca(pw,'a6-hoje-cmp',cmp)
    peca(pw,'a1-prop',lambda pg:pg.evaluate(open(P+'part3b.js').read()+'(0)'))
    peca(pw,'a2-prop-neg',lambda pg:pg.evaluate(open(P+'part3b.js').read()+'(1)'))
    b,pg=roda.abre(pw); pg.evaluate(roda.FORCA); pg.evaluate(open(P+'provador.js').read())
    for n,js in [('a3-provpeca',"__estado('peca',0)"),('a4-grau',"__estado('grau')"),('a7-comparar',"__estado('comparar')"),('a8-gal',"__estado('galeria',1)")]:
        pg.evaluate(js); pg.wait_for_timeout(300); pg.screenshot(path=f'/tmp/prov/{n}.png')
    b.close()
