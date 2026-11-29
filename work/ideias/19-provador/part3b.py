import os
AQ=os.path.dirname(os.path.abspath(__file__))
ICP='<svg viewBox="0 0 28 20" width="22" height="16" fill="none" stroke="currentColor" stroke-width=".6" stroke-linecap="butt" stroke-linejoin="miter"><path d="M1 5V1h4.5M23 1h4v4M27 15v4h-4.5M5.5 19H1v-4"/><circle cx="9.7" cy="10.6" r="3.5"/><circle cx="18.3" cy="10.6" r="3.5"/><path d="M13.2 10.2q.8-1.1 1.6 0M4.6 10.2h1.6M21.8 10.2h1.6"/></svg>'
JS=r"""((neg)=>{const chip=document.querySelector('.big .zh');
const big=document.querySelector('.big');
const comp=[...document.querySelectorAll('button,a')].find(e=>e.offsetParent&&/Comprar/.test(e.textContent));
const cr=comp.getBoundingClientRect();
const c=document.createElement('button');c.className='pv-ent';c.innerHTML='__ICP__<span>Provador virtual</span>';
c.style.cssText='display:flex;align-items:center;justify-content:center;gap:10px;box-sizing:border-box;width:100%;height:'+cr.height+'px;margin:16px 0 0;border:1px solid #943d6f;border-radius:'+cr.height/2+'px;background:transparent;color:#943d6f;font:500 15px Inter;letter-spacing:.01em;cursor:pointer';
big.after(c);
const cmp=[...document.querySelectorAll('button')].find(e=>e.getAttribute('aria-label')==='Comparar');if(cmp)cmp.style.display='none';
if(neg){const g=chip.closest('div[class]');const card=document.querySelector('.big');
 const av=document.createElement('div');av.style.cssText='margin:8px 0 0;text-align:center;font:400 13px/1.4 Inter;color:#6b5a66';
 av.textContent='Para provar no rosto, é preciso permitir a câmera.';c.after(av)}
return 'ok'})"""
open(os.path.join(AQ,'part3b.js'),'w').write(JS.replace('__ICP__',ICP))
