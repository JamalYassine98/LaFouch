import os
AQ=os.path.dirname(os.path.abspath(__file__))
ICP='<svg viewBox="0 0 28 20" width="22" height="16" fill="none" stroke="currentColor" stroke-width=".6" stroke-linecap="butt" stroke-linejoin="miter"><path d="M1 5V1h4.5M23 1h4v4M27 15v4h-4.5M5.5 19H1v-4"/><circle cx="9.7" cy="10.6" r="3.5"/><circle cx="18.3" cy="10.6" r="3.5"/><path d="M13.2 10.2q.8-1.1 1.6 0M4.6 10.2h1.6M21.8 10.2h1.6"/></svg>'
JS=r"""((neg)=>{const chip=document.querySelector('.big .zh');
const r=chip.getBoundingClientRect(),pr=chip.parentElement.getBoundingClientRect();
const c=document.createElement('div');c.innerHTML='__ICP__<span>Provador virtual ›</span>';
c.style.cssText='position:absolute;box-sizing:border-box;left:'+(r.right-pr.left+8)+'px;top:'+(r.top-pr.top)+'px;height:'+r.height+'px;display:inline-flex;align-items:center;gap:6px;padding:0 14px;border-radius:'+(r.height/2)+'px;background:'+getComputedStyle(chip).backgroundColor+';color:'+getComputedStyle(chip).color+';font:'+getComputedStyle(chip).font+';white-space:nowrap;z-index:2';
chip.parentElement.appendChild(c);c.style.left=(chip.offsetLeft+chip.offsetWidth+8)+'px';c.style.top=chip.offsetTop+'px';
const cmp=[...document.querySelectorAll('button')].find(e=>e.getAttribute('aria-label')==='Comparar');if(cmp)cmp.style.display='none';
if(neg){const g=chip.closest('div[class]');const card=document.querySelector('.big');
 const av=document.createElement('div');av.style.cssText='margin:12px 0 0;padding:12px 16px;border-radius:12px;background:#e9dfdc;font:400 14px/1.4 Inter;color:#2a1f27;display:flex;gap:8px;align-items:center';
 av.innerHTML='__ICP__<span>Para provar no rosto, é preciso permitir a câmera.</span>';card.after(av)}
return 'ok'})"""
open(os.path.join(AQ,'part3b.js'),'w').write(JS.replace('__ICP__',ICP))
