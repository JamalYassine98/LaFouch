import sys
A='/home/claude/lafouch/work/ideias/18-inicio-inteiro'; sys.path.insert(0,A)
import roda
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
    b,pg=roda.abre(pw); pg.evaluate(roda.FORCA)
    for y in range(0,4000,400): pg.evaluate(f'scrollTo(0,{y})'); pg.wait_for_timeout(50)
    pg.evaluate("document.querySelector('#home .hc').click()"); pg.wait_for_timeout(2500); pg.evaluate(roda.FORCA)
    pg.screenshot(path='/tmp/prov/h5-peca.png')
    info=pg.evaluate("""(()=>{const els=[...document.querySelectorAll('button,a')].filter(e=>e.offsetParent);return els.map(e=>[e.getAttribute('aria-label')||'',e.title||'',e.className,(e.textContent||'').trim().slice(0,20)]).filter(x=>/compar/i.test(x.join(' ')))})()"""); print(info)
    pg.evaluate("""(()=>{const e=[...document.querySelectorAll('button,a')].find(e=>e.offsetParent&&/compar/i.test((e.getAttribute('aria-label')||'')+e.title+e.className));e&&e.click()})()"""); pg.wait_for_timeout(2000)
    pg.screenshot(path='/tmp/prov/h6-comparar.png')
    b.close()
