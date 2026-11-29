import sys;ARGS=sys.argv[1:];from playwright.sync_api import sync_playwright;import ap2
VIS="()=>[...document.querySelectorAll('.view:not([hidden]) button,.view:not([hidden]) [data-act],.sheet button,[class*=janela] button')].filter(b=>b.getBoundingClientRect().height).map(b=>b.textContent.trim().replace(/\\s+/g,' ').slice(0,34)).filter(Boolean).slice(0,40)"
with sync_playwright() as pw:
  for passos in [a.split(">") for a in ARGS]:
    b,pg,e=ap2.abre(pw);log=[]
    for p in passos:
      if p.startswith('ABA:'):
        r=pg.evaluate("(t)=>{const e=[...document.querySelectorAll('nav button,nav a,.tabbar button,[data-tab]')].find(e=>e.textContent.trim()==t);if(!e)return 0;e.click();return 1}",p[4:]);pg.wait_for_timeout(900)
      elif p.startswith('GO:'):r=pg.evaluate("v=>{__LF.setView(v);return 1}",p[3:]);pg.wait_for_timeout(900)
      else:r=ap2.toca(pg,p)
      log.append((p,r))
    nome='_'.join(x.replace(':','').replace(' ','')[:10] for x in passos)
    pg.screenshot(path='/tmp/ex_%s.png'%nome,full_page=False)
    print('==',log,e[:2]);print(pg.evaluate(VIS))
    b.close()
