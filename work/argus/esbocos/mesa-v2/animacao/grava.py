import sys,time,glob,os,shutil;sys.argv=['x'];sys.path.insert(0,'/home/claude/lafouch/work/kit');sys.path.insert(0,'/home/claude/lafouch/work/argus/motor');import kit,esboco
from playwright.sync_api import sync_playwright
esboco.serve('/tmp/argus_esboco_mesa-v2/www',8803)
CENA=r"""async()=>{const w=ms=>new Promise(r=>setTimeout(r,ms));
await w(1800);const g=document.querySelector('.msC[data-id=semp]');{const r=g.getBoundingClientRect(),d=document.createElement('div');d.style.cssText='position:fixed;z-index:9999;left:'+(r.x+r.width/2-22)+'px;top:'+(r.y+r.height/2-34)+'px;width:44px;height:44px;border-radius:50%;background:rgba(255,255,255,.35);transition:transform .5s,opacity .5s';document.body.appendChild(d);await w(60);d.style.transform='scale(1.6)';d.style.opacity='0';await w(500);d.remove()}g.dispatchEvent(new MouseEvent('click',{bubbles:true}));await w(120);
const v=document.getElementById('v-robo');const img=v.querySelector('.rbFoto');const vid=document.createElement('video');vid.className='rbFoto';vid.muted=true;vid.playsInline=true;vid.loop=true;vid.src='sv/parado.mp4';img.replaceWith(vid);await vid.play();
v.querySelector('.msEx').textContent='EXEMPLO · a boca ainda não acompanha a voz';
const ch=v.querySelector('.msChat');ch.innerHTML='';const cena=s=>{vid.src='sv/'+s+'.mp4';vid.play()};
const mic=v.querySelector('.msMic');const st=document.createElement('style');st.textContent='.msMic.on{background:var(--accent-fg);color:var(--bg);animation:mp 1s ease-in-out infinite}@keyframes mp{50%{transform:scale(1.08)}}.msFl,.msVc{animation:ap .35s ease-out}@keyframes ap{from{opacity:0;transform:translateY(8px)}}.dots{letter-spacing:4px;color:var(--mute)}';document.head.appendChild(st);
const tipo=async(el,t,ms)=>{for(const c of t){el.textContent+=c;await w(ms)}};
await w(1200);mic.classList.add('on');cena('ouvindo');
const u=document.createElement('p');u.className='msVc';ch.appendChild(u);await tipo(u,'Semp, ¿qué posteamos esta semana? Quero algo para o Natal.',55);
await w(500);mic.classList.remove('on');cena('pensando');
const f=document.createElement('div');f.className='msFl';f.innerHTML='<img class="msMini" src="'+v.querySelector('.msMini,img')?.src+'" alt=""><div><small>Semp · pensando</small><p class="msEle dots">•••</p></div>';
f.querySelector('img').src=document.querySelector('.msC[data-id=semp] image').getAttribute('href');const fotos=[...document.querySelectorAll('#v-mesa image')];
ch.appendChild(f);await w(3200);cena('parado');
const sm=f.querySelector('small'),p=f.querySelector('p');sm.textContent='Semp · falando';p.className='msEle';p.textContent='';
await tipo(p,'Con gusto, señor. Propongo tres posts de Navidad con la Margaux y la Lucien, y un reel corto el viernes. ¿Preparo la portada para que la vea?',38);
sm.textContent='Semp';await w(2500);return 1}"""
with sync_playwright() as pw:
  b=kit.sim.navegador(pw)
  c=b.new_context(viewport={'width':407,'height':832},device_scale_factor=1,has_touch=True,is_mobile=True,locale='pt-BR',color_scheme='dark',service_workers='block',record_video_dir='/tmp/rv',record_video_size={'width':407,'height':832})
  c.route('**/*',lambda r: r.continue_() if r.request.url.startswith(('http://localhost','http://127.','data:')) else r.abort())
  c.add_init_script("try{sessionStorage.setItem('lf_ni','1')}catch(e){}")
  pg=c.new_page();E=[];pg.on('pageerror',lambda e:E.append(str(e)))
  pg.goto('http://localhost:8803/index.html#test');pg.wait_for_function('window.__LF',timeout=20000);pg.wait_for_timeout(1000)
  pg.evaluate("()=>{const S=__LF.S;S.nuvem=Object.assign({},S.nuvem||{},{rt:'teste',u:'dono@lafouch.com',ok:1});}")
  pg.add_style_tag(content='#mainnav,.tabbar,nav{visibility:hidden}')
  pg.evaluate("""(t)=>{const els=[...document.querySelectorAll('button,[data-act],a')].filter(e=>{const r=e.getBoundingClientRect();return r.height>0&&r.bottom>0});const n=s=>s.textContent.trim().replace(/\\s+/g,' ');const e=els.filter(e=>n(e).startsWith(t)).sort((a,b)=>n(a).length-n(b).length)[0];e&&e.click()}""",'Stella ·')
  pg.wait_for_timeout(1500);print('view',pg.evaluate('()=>__LF.S.view'),pg.evaluate('()=>document.querySelectorAll(".msC").length'))
  pg.evaluate(CENA);print('erros',E);vp=pg.video.path();c.close();b.close()
  print(vp)
