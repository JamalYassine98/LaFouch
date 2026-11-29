import sys
A='/home/claude/lafouch/work/ideias/18-inicio-inteiro'; sys.path.insert(0,A)
import roda
from playwright.sync_api import sync_playwright
P='/home/claude/lafouch/work/ideias/19-provador/'
with sync_playwright() as pw:
  for nome,prov in [('g-hoje',0),('g-prop',1)]:
    b,pg=roda.abre(pw); pg.evaluate(open(A+'/atendente.js').read()); pg.evaluate(roda.FORCA)
    for y in range(0,4000,400): pg.evaluate(f'scrollTo(0,{y})'); pg.wait_for_timeout(40)
    pg.evaluate("([...document.querySelectorAll('#home .hc')].find(e=>/Céleste|AC1055/.test(e.textContent))||document.querySelector('#home .hc')).click()"); pg.wait_for_timeout(2500); pg.evaluate(roda.FORCA)
    pg.evaluate(open(P+'aprov-peca.js').read())
    if prov: pg.evaluate(open(P+'part3b.js').read()+'(0)')
    pg.evaluate(open(P+'grau-peca.js').read()); pg.evaluate("document.querySelector('.big').scrollIntoView({block:'start'})"); pg.wait_for_timeout(400)
    pg.screenshot(path=f'/tmp/prov/{nome}-1.png')
    pg.evaluate("document.querySelector('.dgr').scrollIntoView({block:'center'})"); pg.wait_for_timeout(500)
    pg.screenshot(path=f'/tmp/prov/{nome}-2.png')
    # alinhamento: bordas
    print(nome,pg.evaluate("""(()=>{const r=e=>{if(!e)return null;const b=e.getBoundingClientRect();return [Math.round(b.left),Math.round(b.right)]};
      return {foto:r(document.querySelector('.big')),prov:r(document.querySelector('.pv-ent')),grau:r(document.querySelector('.dgr')),comprar:r([...document.querySelectorAll('button')].find(e=>/Comprar/.test(e.textContent)))}})()"""))
    b.close()
