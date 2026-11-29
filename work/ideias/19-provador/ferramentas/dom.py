import sys
A='/home/claude/lafouch/work/ideias/18-inicio-inteiro'; sys.path.insert(0,A)
import roda
from playwright.sync_api import sync_playwright
P='/home/claude/lafouch/work/ideias/19-provador/'
with sync_playwright() as pw:
    b,pg=roda.abre(pw); pg.evaluate(open(A+'/atendente.js').read()); pg.evaluate(roda.FORCA)
    for y in range(0,4000,400): pg.evaluate(f'scrollTo(0,{y})'); pg.wait_for_timeout(40)
    pg.evaluate("([...document.querySelectorAll('#home .hc')].find(e=>/Céleste|AC1055/.test(e.textContent))||document.querySelector('#home .hc')).click()"); pg.wait_for_timeout(2500); pg.evaluate(roda.FORCA)
    pg.evaluate(open(P+'aprov-peca.js').read()); pg.evaluate(open(P+'part3b.js').read()+'(0)')
    pg.evaluate("window.__grauPerto=1"); pg.evaluate(open(P+'grau-peca.js').read())
    print(pg.evaluate("""(()=>{const o=[];const w=(e,d)=>{if(d>7)return;const c=getComputedStyle(e);if(c.display=='none')return;
      const t=[...e.childNodes].filter(n=>n.nodeType==3).map(n=>n.textContent.trim()).join(' ').slice(0,40);
      o.push(' '.repeat(d)+e.tagName.toLowerCase()+(e.id?'#'+e.id:'')+(typeof e.className=='string'&&e.className?'.'+e.className.trim().replace(/\\s+/g,'.'):'')+(t?'  «'+t+'»':''));
      if(e.tagName!='svg')[...e.children].forEach(x=>w(x,d+1))};w(document.querySelector('.scrim.pg'),0);return o.join('\\n')})()"""))
    b.close()
