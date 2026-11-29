# ESBOCO 29/11 — esboços Hoje × Proposta pelo motor do Argus (esboço = mudança no src/ numa cópia montada pelo build.js)
import sys,os,json;ARGS=sys.argv[1:]
sys.argv=['x'];sys.path.insert(0,'/home/claude/lafouch/work/kit');sys.path.insert(0,'/home/claude/lafouch/work/argus/motor');import kit,esboco
from playwright.sync_api import sync_playwright
NUV="()=>{const S=__LF.S;S.nuvem=Object.assign({},S.nuvem||{},{rt:'teste',u:'dono@lafouch.com',ok:1});}"
ABA="(t)=>{const e=[...document.querySelectorAll('nav button,nav a,.tabbar button,[data-tab]')].find(e=>e.textContent.trim()==t);e&&e.click()}"
TOCA="""(t)=>{const els=[...document.querySelectorAll('button,[data-act],a')].filter(e=>{const r=e.getBoundingClientRect();return r.height>0&&r.bottom>0});const n=s=>s.textContent.trim().replace(/\\s+/g,' ');const e=els.filter(e=>n(e).startsWith(t)).sort((a,b)=>n(a).length-n(b).length)[0];if(!e)return 0;e.click();return 1}"""
COLETA="""()=>{const raiz=[...document.querySelectorAll('.sheet,.bsheet,[role=dialog]')].filter(e=>e.getBoundingClientRect().height>60&&getComputedStyle(e).visibility!='hidden').pop()||[...document.querySelectorAll('.view:not([hidden])')].pop();
 return [...raiz.querySelectorAll('h1,h2,b,small,button,.lbl,.crumb,.hint,.note')].filter(e=>{const r=e.getBoundingClientRect();return r.height>0&&e.children.length<4}).map(e=>{const r=e.getBoundingClientRect(),c=getComputedStyle(e);return [e.tagName+'.'+(e.className||'').toString().split(' ')[0],e.textContent.trim().replace(/\\s+/g,' ').slice(0,60),Math.round(r.height),c.fontSize+'/'+c.fontWeight]})}"""
CAM={'mesa-titan':[('t','Stella ·'),('seat','titan')],'mesa-elia':[('t','Stella ·'),('seat','elia')],'mesa-argus':[('t','Stella ·'),('seat','argus')],'mesa-inicio':[],'mesa-stella':[('t','Titan ·'),('t','Stella ·')],'mesa-notif':[('sino',0)],'gerenciar-grupo':[('aba','Peças')],'pendencias':[('t','Titan ·')],'backup-janela':[('aba','Ajustes'),('t','Cópias e nuvem'),('t','Arquivo de backup')]}
def abre(pw,porta,esc,passos):
  b=kit.sim.navegador(pw);c=kit.sim.contexto(b,407,832,toque=True,dpr=2,lingua='pt-BR',escuro=esc,sem_trabalhador=True)
  c.route('**/*',lambda r: r.continue_() if r.request.url.startswith(('http://localhost','http://127.')) else r.abort())
  c.add_init_script("try{sessionStorage.setItem('lf_ni','1')}catch(e){}")
  pg=c.new_page();E=[];pg.on('pageerror',lambda e:E.append(str(e)))
  pg.goto('http://localhost:%d/index.html#test'%porta);pg.wait_for_function('window.__LF',timeout=20000);pg.wait_for_timeout(1200);pg.evaluate(NUV);pg.wait_for_timeout(300)
  for k,a in passos:
    if k=='seat': pg.evaluate("(k)=>{const g=document.querySelector('.msC[data-id='+k+']');g&&g.dispatchEvent(new MouseEvent('click',{bubbles:true}))}",a)
    elif k=='sino': pg.evaluate("()=>{const s=document.getElementById('sino');s&&s.click()}")
    elif k=='titan': pg.evaluate(TOCA,a)
    else: pg.evaluate(ABA if k=='aba' else TOCA,a)
    pg.wait_for_timeout(1000)
  return b,pg,E
with sync_playwright() as pw:
  hoje=esboco.hoje();esboco.serve(hoje,8801)
  for id_ in ARGS:
    w=esboco.prepara(id_);esboco.serve(w,8802);out={}
    for esc in (True,False):
      for nome,porta in (('hoje',8801),('proposta',8802)):
        b,pg,E=abre(pw,porta,esc,CAM[id_]);t='escuro' if esc else 'claro'
        pg.add_style_tag(content='#mainnav,.tabbar,nav{visibility:hidden}');pg.screenshot(path='/tmp/eb/%s_%s_%s.png'%(id_,nome,t),full_page=True)
        out[nome+'_'+t]=pg.evaluate(COLETA);out[nome+'_'+t+'_erros']=E;b.close()
    json.dump(out,open('/tmp/eb/%s.json'%id_,'w'),ensure_ascii=False,indent=0);print(id_,'ok',[len(v) for k,v in out.items() if not k.endswith('erros')],[out[k] for k in out if k.endswith('erros')])
