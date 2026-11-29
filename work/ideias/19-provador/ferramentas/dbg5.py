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
    pg.evaluate(open(P+'luxo/peca-luxo.js').read())
    print(pg.evaluate("(()=>{const b=document.querySelector('.buy');const out=[];for(const sh of document.styleSheets){let r;try{r=sh.cssRules}catch(e){continue}for(const x of r){if(x.selectorText&&b.matches(x.selectorText)&&/margin/.test(x.cssText))out.push(x.cssText.slice(0,160))}}return out.concat([b.getAttribute('style')||''])})()"))
    print(pg.evaluate("(()=>{const b=document.querySelector('.buy'),g=document.querySelector('.dgr');const c=getComputedStyle(b);return {mt:c.marginTop,pos:c.position,disp:c.display,bt:b.getBoundingClientRect().top,gb:g.getBoundingClientRect().bottom,parent:b.parentElement.className,prev:b.previousElementSibling.className,gmb:getComputedStyle(g).marginBottom}})()"))
    b.close()
