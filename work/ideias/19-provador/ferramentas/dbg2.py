import sys
A='/home/claude/lafouch/work/ideias/18-inicio-inteiro'; sys.path.insert(0,A)
import roda
from playwright.sync_api import sync_playwright
P='/home/claude/lafouch/work/ideias/19-provador/'
with sync_playwright() as pw:
    b,pg=roda.abre(pw); pg.evaluate(open(A+'/atendente.js').read()); pg.evaluate(roda.FORCA)
    pg.evaluate("([...document.querySelectorAll('#home .hc')].find(e=>/Céleste|AC1055/.test(e.textContent))||document.querySelector('#home .hc')).click()"); pg.wait_for_timeout(2500); pg.evaluate(roda.FORCA)
    pg.evaluate(open(P+'aprov-peca.js').read()); pg.evaluate(open(P+'part3b.js').read()+'(0)')
    pg.evaluate("window.__grauPerto=1"); pg.evaluate(open(P+'grau-peca.js').read()); 
    print(pg.evaluate("[...document.querySelectorAll('.dh button, .dm button, .big button')].map(b=>[b.className,b.getAttribute('aria-label'),getComputedStyle(b).display,b.parentElement.className])"))
    b.close()
