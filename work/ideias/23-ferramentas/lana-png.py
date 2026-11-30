import sys; sys.path.insert(0,'/home/claude/lafouch/work/kit'); import kit
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
  kit.prep_site(); kit.serve(kit.SITE,kit.PS)
  b,c=kit.ctx(pw); c.add_init_script("localStorage.setItem('lf_lang','pt');try{sessionStorage.setItem('lf_ni','1')}catch(e){}")
  pg=c.new_page(); pg.goto('http://localhost:8811/?kit=1'); pg.wait_for_timeout(2500)
  pg.evaluate("document.querySelector('[data-gzopen]').click()"); pg.wait_for_timeout(2600)
  pg.evaluate("document.querySelectorAll('#gw > *:not(.mochi)').forEach(e=>e.style.visibility='hidden');document.querySelector('#gw').style.background='transparent';document.documentElement.style.background='transparent';document.body.style.background='transparent'")
  el=pg.query_selector('#gw .mochi'); print(el.bounding_box())
  el.screenshot(path='lana.png',omit_background=True)
  b.close()
