import sys; sys.path.insert(0,'/home/claude/lafouch/work/kit'); import kit
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
  kit.prep_site(); kit.serve(kit.SITE,kit.PS)
  b,c=kit.ctx(pw); c.add_init_script("localStorage.setItem('lf_lang','pt');try{sessionStorage.setItem('lf_ni','1')}catch(e){}")
  pg=c.new_page(); pg.goto('http://localhost:8811/?kit=1'); pg.wait_for_timeout(2500)
  pg.evaluate("document.querySelector('[data-gzopen]').click()"); pg.wait_for_timeout(9000)
  print(pg.evaluate("""(()=>{const out=[];const r=document.querySelector('#gzstg').closest('[class]').parentElement;
  const w=(e,d)=>{if(d>7)return;const s=getComputedStyle(e);if(e.offsetParent||s.position=='fixed')out.push('  '.repeat(d)+e.tagName.toLowerCase()+(e.id?'#'+e.id:'')+(e.className&&typeof e.className=='string'?'.'+e.className.trim().replace(/\\s+/g,'.'):'')+' bg='+s.backgroundColor+' ff='+s.fontFamily.slice(0,20)+' '+((e.children.length?'':(e.textContent||'').trim().slice(0,40))));for(const k of e.children)w(k,d+1)};
  w(r,0);return out.join('\\n')})()"""))
  b.close()
