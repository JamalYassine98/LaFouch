import sys
A='/home/claude/lafouch/work/ideias/18-inicio-inteiro'; sys.path.insert(0,A)
import roda
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
    b,pg=roda.abre(pw); pg.evaluate(roda.FORCA); pg.wait_for_timeout(800)
    pg.evaluate("document.querySelector('.hdots').scrollIntoView({block:'center'})"); pg.wait_for_timeout(500)
    pg.screenshot(path='/tmp/inv/vivo-destaque.png'); b.close()
