import sys,os; sys.path.insert(0,'/home/claude/lafouch/work/kit'); import kit
from playwright.sync_api import sync_playwright
kit.serve('/home/claude/lf-sync/www',8822)
D="""(()=>{const v=[...document.querySelectorAll('[id^=v-]')].find(e=>e.offsetHeight>200&&getComputedStyle(e).display!='none');const out=[];const w=(e,d)=>{if(d>6)return;const t=[...e.childNodes].filter(n=>n.nodeType==3).map(n=>n.textContent.trim()).join(' ').slice(0,40);out.push('  '.repeat(d)+e.tagName.toLowerCase()+(e.id?'#'+e.id:'')+(e.className&&typeof e.className=='string'?'.'+e.className.trim().split(/\\s+/).join('.'):'')+' '+Math.round(e.getBoundingClientRect().height)+(t?' «'+t+'»':''));[...e.children].slice(0,4).forEach(c=>w(c,d+1))};w(v,0);return out.slice(0,90).join('\\n')})()"""
with sync_playwright() as pw:
  b,c=kit.ctx(pw); c.add_init_script("try{sessionStorage.setItem('lf_ni','1')}catch(e){}")
  pg=c.new_page(); pg.goto('http://localhost:8822/index.html#test'); pg.wait_for_function('window.__LF',timeout=15000); pg.wait_for_timeout(1500)
  for t in sys.argv[1:]:
    pg.evaluate("t=>window.__LF.setView(t)",t); pg.wait_for_timeout(1200); pg.screenshot(path=f'/tmp/ap-{t}.png'); print('==',t); print(pg.evaluate(D) if pg.evaluate("!!document.querySelector(\"[id^=v-]\")") else "")
  b.close()
