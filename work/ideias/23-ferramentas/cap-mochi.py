# IDEIAS 23 · Mochi (Descubra o grau): fotos de HOJE para o mapa
import sys; sys.path.insert(0,'/home/claude/lafouch/work/kit'); import kit
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
  kit.prep_site(); kit.serve(kit.SITE,kit.PS)
  b,c=kit.ctx(pw); c.add_init_script("localStorage.setItem('lf_lang','pt');try{sessionStorage.setItem('lf_ni','1')}catch(e){}")
  pg=c.new_page(); pg.goto('http://localhost:8811/?kit=1'); pg.wait_for_timeout(2500)
  print(pg.evaluate("(()=>{const a=document.querySelector('[data-gzopen]');if(!a)return 'sem';a.click();return 'ok'})()"))
  for t in (1500,4000,9000):
    pg.wait_for_timeout(t if t==1500 else t-1500); pg.screenshot(path='/tmp/mochi-%d.png'%t)
  print(pg.evaluate("(()=>{const b=document.querySelector('#gzcom');if(!b)return 'sem botao';const s=getComputedStyle(b);return [s.backgroundColor,s.color,s.borderRadius,s.height,s.opacity,s.fontWeight].join(' | ')})()"))
  b.close()
