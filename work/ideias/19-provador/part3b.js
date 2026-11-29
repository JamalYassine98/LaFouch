((neg)=>{const chip=document.querySelector('.big .zh');
const r=chip.getBoundingClientRect(),pr=chip.parentElement.getBoundingClientRect();
const c=document.createElement('div');c.innerHTML='<svg viewBox="0 0 28 20" width="20" height="14" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round"><path d="M2 5V2h3M23 2h3v3M26 15v3h-3M5 18H2v-3"/><circle cx="10" cy="10" r="3.4"/><circle cx="18" cy="10" r="3.4"/><path d="M13.4 10h1.2"/></svg><span>Provar no rosto</span>';
c.style.cssText='position:absolute;box-sizing:border-box;left:'+(r.right-pr.left+8)+'px;top:'+(r.top-pr.top)+'px;height:'+r.height+'px;display:inline-flex;align-items:center;gap:6px;padding:0 14px;border-radius:'+(r.height/2)+'px;background:#943d6f;color:#fff;font:500 13px Inter;white-space:nowrap;z-index:2';
chip.parentElement.appendChild(c);c.style.left=(chip.offsetLeft+chip.offsetWidth+8)+'px';c.style.top=chip.offsetTop+'px';
const cmp=[...document.querySelectorAll('button')].find(e=>e.getAttribute('aria-label')==='Comparar');if(cmp)cmp.style.display='none';
if(neg){const g=chip.closest('div[class]');const card=document.querySelector('.big');
 const av=document.createElement('div');av.style.cssText='margin:12px 0 0;padding:12px 16px;border-radius:12px;background:#e9dfdc;font:400 14px/1.4 Inter;color:#2a1f27;display:flex;gap:8px;align-items:center';
 av.innerHTML='<svg viewBox="0 0 28 20" width="20" height="14" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round"><path d="M2 5V2h3M23 2h3v3M26 15v3h-3M5 18H2v-3"/><circle cx="10" cy="10" r="3.4"/><circle cx="18" cy="10" r="3.4"/><path d="M13.4 10h1.2"/></svg><span>Para provar no rosto, é preciso permitir a câmera.</span>';card.after(av)}
return 'ok'})