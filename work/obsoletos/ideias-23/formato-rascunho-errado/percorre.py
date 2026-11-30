# IDEIAS 23 · percorre o "formato do rosto" de hoje no simulador e fotografa cada tela
import sys,json; sys.path.insert(0,'/home/claude/lafouch/work/kit'); import kit
from playwright.sync_api import sync_playwright
VIS="(()=>{const a=[...document.querySelectorAll('[data-fa],[data-facam],[data-facap],[data-fause],[data-fagen],[data-fanew],[data-fawrong],[data-facem],[data-face],[data-fadica],[data-camz]')].filter(b=>b.offsetParent);return a.map(b=>Object.keys(b.dataset).join('+')+'='+(b.dataset[Object.keys(b.dataset)[0]]||'')+':'+(b.innerText||b.getAttribute('aria-label')||'').trim().replace(/\\s+/g,' ').slice(0,40))})()"
with sync_playwright() as pw:
  kit.prep_site(); kit.serve(kit.SITE,kit.PS)
  b,c=kit.ctx(pw); c.add_init_script("localStorage.setItem('lf_lang','pt');try{sessionStorage.setItem('lf_ni','1')}catch(e){}")
  pg=c.new_page(); pg.goto('http://localhost:8811/?kit=1'); pg.wait_for_timeout(2500)
  pg.evaluate("document.querySelector('#rosto').scrollIntoView({block:'start'})"); pg.wait_for_timeout(900); pg.screenshot(path='h01-secao.png')
  pg.evaluate("window.scrollBy(0,380)"); pg.wait_for_timeout(700); pg.screenshot(path='h02-secao-baixo.png')
  print('1',pg.evaluate(VIS))
  pg.evaluate("document.querySelector('[data-fa]').click()"); pg.wait_for_timeout(2500); pg.screenshot(path='h03-abre.png'); print('3',pg.evaluate(VIS))
  b.close()
