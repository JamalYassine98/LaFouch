from playwright.sync_api import sync_playwright;import ap2,fotos
with sync_playwright() as pw:
  for esc in (True,False):
    b,pg,e=ap2.abre(pw,esc);fotos.aba(pg,'Peças');ap2.toca(pg,'Inventário')
    # o "+" redondo ao lado do título do Inventário
    ok=pg.evaluate("()=>{const v=document.querySelector('.view:not([hidden])');const b=[...v.querySelectorAll('button')].find(b=>b.textContent.trim()=='+'||b.getAttribute('aria-label')=='Adicionar');if(!b)return 0;b.click();return 1}");pg.wait_for_timeout(900)
    t='esc' if esc else 'cla';pg.screenshot(path='pub_adicionar_%s.png'%t)
    r=ap2.toca(pg,'Chegou mercadoria');pg.screenshot(path='pub_chegou_%s.png'%t)
    print(ok,r,pg.evaluate("()=>{const m=document.getElementById('addModal');const r=m&&m.getBoundingClientRect();return m&&[m.hidden,Math.round(r.top),Math.round(r.height),m.className]}"))
    b.close()
