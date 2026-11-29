import sys
A='/home/claude/lafouch/work/ideias/18-inicio-inteiro'; sys.path.insert(0,A)
import roda
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
    b,pg=roda.abre(pw); pg.evaluate(roda.FORCA)
    pg.evaluate("[...document.querySelectorAll('button,a')].find(e=>/Descubra o seu formato/.test(e.textContent)).click()"); pg.wait_for_timeout(1800)
    pg.screenshot(path='/tmp/prov/h1-rosto.png')
    bt=pg.evaluate("[...document.querySelectorAll('button,a')].filter(e=>e.offsetParent).map(e=>e.textContent.trim().slice(0,40)).filter(t=>t)")
    print(bt[:40])
    try:
        pg.evaluate("[...document.querySelectorAll('button,a')].find(e=>e.offsetParent&&/Abrir a câmera|câmera/i.test(e.textContent)).click()"); pg.wait_for_timeout(2500)
        pg.screenshot(path='/tmp/prov/h2-camera.png')
    except Exception as e: print('cam',e)
    b.close()
