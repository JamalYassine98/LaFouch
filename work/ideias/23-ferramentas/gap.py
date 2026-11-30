import sys; sys.path.insert(0,'/home/claude/lafouch/work/kit'); import kit
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
  kit.prep_site(); kit.serve(kit.SITE,kit.PS)
  b,c=kit.ctx(pw); c.add_init_script("localStorage.setItem('lf_lang','pt');try{sessionStorage.setItem('lf_ni','1')}catch(e){}")
  pg=c.new_page(); pg.goto('http://localhost:8811/?kit=1'); pg.wait_for_timeout(2500)
  pg.evaluate("document.querySelector('[data-gzopen]').click()"); pg.wait_for_timeout(8000)
  print(pg.evaluate("""(()=>{const r=s=>{const e=document.querySelector(s);if(!e)return s+' -';const b=e.getBoundingClientRect(),c=getComputedStyle(e);return s+' top='+b.top.toFixed(0)+' h='+b.height.toFixed(0)+' mt='+c.marginTop+' pt='+c.paddingTop+' style='+(e.getAttribute('style')||'')};
  return ['#gw','.gzhd','#gzbal','#gzc','#gzc .gzeb','#gzc h2'].map(r).join('\\n')})()"""))
  b.close()
