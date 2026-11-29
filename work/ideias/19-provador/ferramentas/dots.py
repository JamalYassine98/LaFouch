import sys
A='/home/claude/lafouch/work/ideias/18-inicio-inteiro'; sys.path.insert(0,A)
import roda
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
    b,pg=roda.abre(pw); pg.evaluate(roda.FORCA); pg.wait_for_timeout(800)
    for y in range(0,6000,500): pg.evaluate(f'scrollTo(0,{y})'); pg.wait_for_timeout(60)
    print(pg.evaluate("""[...document.querySelectorAll('.hdots,.dots,.pts,[class*=dots]')].map(e=>{const r=e.getBoundingClientRect();return e.className+' n='+e.children.length+' vis='+(r.width>0)+' y='+Math.round(r.top+scrollY)+' in='+(e.parentElement.className||e.parentElement.tagName)})"""))
    b.close()
