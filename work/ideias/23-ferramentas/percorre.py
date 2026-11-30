# IDEIAS 23 · percorre o "Descubra o seu grau" inteiro no simulador e fotografa cada tela (estudo do HOJE)
import sys,hashlib,json; sys.path.insert(0,'/home/claude/lafouch/work/kit'); import kit
from playwright.sync_api import sync_playwright
VIS="""(()=>{const g=document.querySelector('#gw');if(!g)return null;const bs=[...g.querySelectorAll('[data-gz]')].filter(b=>b.offsetParent&&getComputedStyle(b).visibility!='hidden').map(b=>b.dataset.gz+':'+(b.innerText||b.getAttribute('aria-label')||'').trim().slice(0,30));
 const bal=(g.querySelector('#gzbal')||{}).innerText||'';const c=(g.querySelector('#gzc')||{}).innerText||'';return {bs,bal:bal.trim(),c:c.trim().slice(0,300)}})()"""
log=[]
with sync_playwright() as pw:
  kit.prep_site(); kit.serve(kit.SITE,kit.PS)
  b,c=kit.ctx(pw); c.add_init_script("localStorage.setItem('lf_lang','pt');try{sessionStorage.setItem('lf_ni','1')}catch(e){}")
  pg=c.new_page(); pg.goto('http://localhost:8811/?kit=1'); pg.wait_for_timeout(2500)
  pg.evaluate("document.querySelector('[data-gzopen]').click()"); pg.wait_for_timeout(8000)
  n=0; last=None; nao_=0
  for passo in range(70):
    v=pg.evaluate(VIS)
    if v is None: log.append('fechou'); break
    h=hashlib.md5(json.dumps([v['bs'],v['c'],v['bal']]).encode()).hexdigest()
    if h!=last:
      n+=1; pg.screenshot(path='hoje/%02d.png'%n); log.append({'n':n,**v}); last=h
    bs=[x.split(':')[0] for x in v['bs']]
    alvo=None
    for k in (['camnao','ver'] if n>1 else ['comeca','camnao','ver']):
      if k in bs: alvo=k; break
    if not alvo and 'sim' in bs: alvo='nao' if nao_<2 else 'sim'
    if alvo:
      if alvo=='nao': nao_+=1
      pg.evaluate("k=>{const b=[...document.querySelectorAll('#gw [data-gz=\"'+k+'\"]')].find(b=>b.offsetParent);b&&b.click()}",alvo); log.append('clica '+alvo)
    pg.wait_for_timeout(3500)
    if 'inicio' in bs:
      pg.wait_for_timeout(3000); pg.screenshot(path='hoje/%02d-fim.png'%n); break
  b.close()
json.dump(log,open('hoje/log.json','w'),ensure_ascii=False,indent=1)
for l in log: print(l if isinstance(l,str) else (l['n'],l['bs'],l['bal'][:90],'|',l['c'][:140].replace('\n',' / ')))
