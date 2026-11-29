import sys
A='/home/claude/lafouch/work/ideias/18-inicio-inteiro'; sys.path.insert(0,A)
import roda
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
    b,pg=roda.abre(pw); pg.evaluate(roda.FORCA)
    for y in range(0,4000,400): pg.evaluate(f'scrollTo(0,{y})'); pg.wait_for_timeout(40)
    out={}
    for ref in ['GR3340','GR3345','BR44145','AC1050']:
        ok=pg.evaluate(f"(()=>{{const c=[...document.querySelectorAll('#home .hc')].find(e=>e.textContent.includes('{ref}'));if(!c)return 0;c.click();return 1}})()")
        pg.wait_for_timeout(1800)
        t=pg.evaluate("(()=>{const m=[...document.querySelectorAll('*')].find(e=>/Medidas:/.test(e.textContent)&&e.children.length==0&&e.offsetParent);return m?m.textContent:''})()")
        out[ref]=(ok,t[-20:])
        pg.go_back(); pg.wait_for_timeout(1500)
    print(out); b.close()
