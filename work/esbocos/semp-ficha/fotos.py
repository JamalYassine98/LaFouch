# ESBOCO 29/11 — esboço da tela do Semp (lições, caderno, aulas): Hoje (Pendências) × Proposta (tela do Semp, Lições aberta, janela da lição)
import sys;sys.argv=['x'];sys.path.insert(0,'/home/claude/lafouch/work/kit');sys.path.insert(0,'/home/claude/lafouch/work/stella/robos/argus/motor');import kit,esboco
from playwright.sync_api import sync_playwright
NUV="()=>{const S=__LF.S;S.nuvem=Object.assign({},S.nuvem||{},{rt:'teste',u:'dono@lafouch.com',ok:1});}"
TOCA="""(t)=>{const els=[...document.querySelectorAll('button,[data-act],a')].filter(e=>{const r=e.getBoundingClientRect();return r.height>0&&r.bottom>0});const n=s=>s.textContent.trim().replace(/\\s+/g,' ');const e=els.filter(e=>n(e).startsWith(t)).sort((a,b)=>n(a).length-n(b).length)[0];if(!e)return 0;e.click();return 1}"""
def abre(pw,porta,esc,passos):
  b=kit.sim.navegador(pw);c=kit.sim.contexto(b,407,832,toque=True,dpr=2,lingua='pt-BR',escuro=esc,sem_trabalhador=True)
  c.route('**/*',lambda r: r.continue_() if r.request.url.startswith(('http://localhost','http://127.','data:')) else r.abort())
  c.add_init_script("try{sessionStorage.setItem('lf_ni','1')}catch(e){}")
  pg=c.new_page();E=[];pg.on('pageerror',lambda e:E.append(str(e)))
  pg.goto('http://localhost:%d/index.html#test'%porta);pg.wait_for_function('window.__LF',timeout=20000);pg.wait_for_timeout(1200);pg.evaluate(NUV);pg.wait_for_timeout(300)
  for k,a in passos:
    if k=='seat': pg.evaluate("(k)=>{const g=document.querySelector('.msC[data-id='+k+']');g&&g.dispatchEvent(new MouseEvent('click',{bubbles:true}))}",a)
    elif k=='js': pg.evaluate(a)
    else: pg.evaluate(TOCA,a)
    pg.wait_for_timeout(1000)
  return b,pg,E
CEN={'1_tela':[('t','Stella ·'),('seat','semp')],
     '2_licoes':[('t','Stella ·'),('seat','semp'),('js',"()=>{const d=[...document.querySelectorAll('#v-robo details')][1];d.open=true}")],
     '3_licao':[('t','Stella ·'),('seat','semp'),('js',"()=>{const d=[...document.querySelectorAll('#v-robo details')][1];d.open=true}"),('js',"()=>{document.querySelector('#v-robo [data-act=rbLicao]').click()}")]}
with sync_playwright() as pw:
  hoje=esboco.hoje();esboco.serve(hoje,8801);w=esboco.prepara('semp-ficha');esboco.serve(w,8802)
  for esc in (True,False):
    t='escuro' if esc else 'claro'
    b,pg,E=abre(pw,8801,esc,[('t','Titan ·')]);pg.add_style_tag(content='#mainnav,.tabbar,nav{visibility:hidden}');pg.screenshot(path='/tmp/eb/sf_hoje_%s.png'%t);print('hoje',t,E);b.close()
    for k,p in CEN.items():
      b,pg,E=abre(pw,8802,esc,p);pg.add_style_tag(content='#mainnav,.tabbar,nav{visibility:hidden}');pg.screenshot(path='/tmp/eb/sf_%s_%s.png'%(k,t));print(k,t,E,pg.evaluate("S=>__LF.S.view"));b.close()
