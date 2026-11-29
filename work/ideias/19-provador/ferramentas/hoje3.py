import sys
A='/home/claude/lafouch/work/ideias/18-inicio-inteiro'; sys.path.insert(0,A)
import roda
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
    b,pg=roda.abre(pw); pg.evaluate(roda.FORCA)
    pg.evaluate("[...document.querySelectorAll('button,a')].find(e=>/Descubra o seu formato/.test(e.textContent)).click()"); pg.wait_for_timeout(1500)
    pg.evaluate("[...document.querySelectorAll('button,a')].find(e=>e.offsetParent&&/Abrir a câmera/i.test(e.textContent)).click()"); pg.wait_for_timeout(1200)
    pg.evaluate("[...document.querySelectorAll('button,a')].find(e=>e.offsetParent&&/Abrir a câmera/i.test(e.textContent))?.click()"); pg.wait_for_timeout(3000)
    pg.screenshot(path='/tmp/prov/h3-negada.png')
    print(pg.evaluate("document.body.innerText.slice(0,0)"))
    b.close()
    b,pg=roda.abre(pw); pg.evaluate(roda.FORCA)
    for y in range(0,4000,400): pg.evaluate(f'scrollTo(0,{y})'); pg.wait_for_timeout(50)
    pg.evaluate("document.querySelector('#home .hc').click()"); pg.wait_for_timeout(2500); pg.evaluate(roda.FORCA)
    pg.screenshot(path='/tmp/prov/h4-peca.png')
    pg.evaluate("scrollTo(0,700)"); pg.wait_for_timeout(800); pg.screenshot(path='/tmp/prov/h4-peca2.png')
    print(pg.evaluate("location.hash"), pg.evaluate("[...document.querySelectorAll('button')].filter(e=>e.offsetParent).map(e=>e.textContent.trim()).filter(t=>t).slice(0,25)"))
    b.close()
