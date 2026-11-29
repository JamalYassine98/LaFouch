import sys,json;from playwright.sync_api import sync_playwright;import ap2
with sync_playwright() as pw:
  b,pg,e=ap2.abre(pw)
  print(pg.evaluate("()=>[...document.querySelectorAll('.view')].map(v=>v.id||v.dataset.view).join(' ')"))
  print(pg.evaluate("()=>document.querySelector('meta[name=version]')?.content||(window.__LF&&__LF.VER)||''"))
  print(pg.evaluate("()=>Object.keys(__LF).join(' ')"))
  b.close()
