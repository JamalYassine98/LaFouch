# ESBOCO 29/11: abre o app PUBLICADO (www/ do main = v641) no celular, com os dados de teste e a nuvem "ligada"
import sys,os;sys.argv=['x'];sys.path.insert(0,'/home/claude/lafouch/work/kit');import kit
kit.serve(os.path.join(kit.RAIZ,'www'),kit.PA)
NUV="()=>{const S=__LF.S;S.nuvem=Object.assign({},S.nuvem||{},{rt:'teste',u:'dono@lafouch.com',ok:1});}"
def abre(pw,escuro=True,W=407,H=832):
    b=kit.sim.navegador(pw)
    c=kit.sim.contexto(b,W,H,toque=True,dpr=2,lingua='pt-BR',escuro=bool(escuro),sem_trabalhador=True)
    c.route('**/*',lambda r: r.continue_() if r.request.url.startswith(('http://localhost','http://127.')) else r.abort())
    c.add_init_script("try{sessionStorage.setItem('lf_ni','1')}catch(e){}")
    pg=c.new_page();erros=[];pg.on('pageerror',lambda e:erros.append(str(e)))
    pg.goto('http://localhost:%d/index.html#test'%kit.PA);pg.wait_for_function('window.__LF',timeout=15000);pg.wait_for_timeout(1200)
    pg.evaluate(NUV);pg.wait_for_timeout(300)
    return b,pg,erros
def toca(pg,txt,ultimo=True):
    h=pg.evaluate("""([t,u])=>{document.querySelectorAll('[data-esb]').forEach(e=>e.removeAttribute('data-esb'));
      const els=[...document.querySelectorAll('button,[data-act],[role=button],a,summary,.row,li')].filter(e=>{const r=e.getBoundingClientRect();return r.height>0&&r.bottom>0&&getComputedStyle(e).visibility!='hidden'});
      const n=s=>s.textContent.trim().replace(/\\s+/g,' ');
      const L=els.filter(e=>n(e).startsWith(t));const e=(u?L.reverse():L).sort((a,b)=>n(a).length-n(b).length)[0]||els.find(e=>n(e).includes(t));
      if(!e)return 0;e.setAttribute('data-esb','1');return n(e).slice(0,40)}""",[txt,ultimo])
    if h: pg.locator('[data-esb]').first.click()
    pg.wait_for_timeout(900);return h
