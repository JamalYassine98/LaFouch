import os
AQ=os.path.dirname(os.path.abspath(__file__))
ICP='<svg viewBox="0 0 28 20" width="22" height="16" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round"><path d="M2 5V2h3M23 2h3v3M26 15v3h-3M5 18H2v-3"/><circle cx="10" cy="10" r="3.4"/><circle cx="18" cy="10" r="3.4"/><path d="M13.4 10h1.2"/></svg>'
REG='<svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="1.3" stroke-linecap="round"><rect x="2" y="8" width="20" height="8" rx="1"/><path d="M6 8v3M10 8v4M14 8v3M18 8v4"/></svg>'
CSS=r"""
.pv-lin{display:flex;align-items:center;gap:12px;min-height:56px;border-top:1px solid #e3d8d5;font:400 15px Inter;color:#2a1f27;cursor:pointer}
.pv-lin:last-child{border-bottom:1px solid #e3d8d5}
.pv-lin svg{color:#943d6f;flex:none}.pv-lin span{flex:1}.pv-lin em{font-style:normal;color:#6b5a66;font-size:18px}
.pv-box{margin:24px 0 0}
#pvj{position:fixed;inset:0;z-index:2147483600;font-family:Inter,system-ui,sans-serif;color:#2a1f27}
#pvj .fd{position:absolute;inset:0;background:#4a2a3a1f;-webkit-backdrop-filter:blur(10px);backdrop-filter:blur(10px)}
#pvj .jn{position:absolute;left:0;right:0;bottom:0;background:#f4eeec;border-radius:24px 24px 0 0;padding:12px 16px 32px}
#pvj .pg{width:36px;height:4px;border-radius:2px;background:#d6c8c4;margin:0 auto 16px}
#pvj h2{margin:0;font:400 23px/1.15 Fraunces,Georgia,serif}
#pvj p{margin:8px 0 0;font:400 14px/1.45 Inter;color:#4a3a45}
#pvj .hs{display:inline-block;margin-top:8px;padding:6px 10px;border-radius:8px;background:#e9dfdc;font:500 13px Inter;letter-spacing:.04em;font-variant-numeric:tabular-nums}
#pvj .cps{display:flex;gap:16px;margin-top:16px}
#pvj .cp{flex:1;border-bottom:1px solid #cdbfbb;padding:6px 0}
#pvj .cp small{display:block;font:400 12px Inter;color:#6b5a66}
#pvj .cp b{font:400 22px Fraunces,Georgia,serif;font-variant-numeric:tabular-nums}
#pvj .cmp{margin-top:16px;display:flex;flex-direction:column;align-items:center;gap:8px}
#pvj .leg{display:flex;gap:16px;font:400 12px Inter;color:#6b5a66}
#pvj .leg i{display:inline-block;width:16px;height:2px;vertical-align:middle;margin-right:6px}
#pvj .pvres{margin-top:16px;font:400 15px/1.45 Inter}
#pvj .pvres b{font-weight:500}
"""
JS=r"""(()=>{const st=document.createElement('style');st.textContent=`__CSS__`;document.head.appendChild(st);
const med=[...document.querySelectorAll('*')].find(e=>e.children.length==0&&/^MEDIDAS$/i.test(e.textContent.trim()));
let bloco=med;for(let k=0;k<3&&bloco&&!(bloco.nextElementSibling);k++)bloco=bloco.parentElement;
const alvo=med.parentElement;const box=document.createElement('div');box.className='pv-box';
box.innerHTML=`<div class=pv-lin>__ICP__<span>Provar no meu rosto</span><em>›</em></div><div class=pv-lin>__REG__<span>Comparar com o meu óculos</span><em>›</em></div>`;
alvo.after(box);
window.__comparar=()=>{const d=document.createElement('div');d.id='pvj';
 const W=300,sx=W/150, lens=(x,w,h,col,sw)=>`<rect x="${x}" y="${50-h/2}" width="${w}" height="${h}" rx="${h*0.45}" fill="none" stroke="${col}" stroke-width="${sw}"/>`;
 const fig=(L,P,col,sw,dash)=>{const tot=2*L+P, x0=(150-tot)/2;return `<g ${dash?'stroke-dasharray="3 3"':''}>${lens(x0,L,L*0.86,col,sw)}${lens(x0+L+P,L,L*0.86,col,sw)}<path d="M${x0+L} 42q${P/2} -6 ${P} 0" fill="none" stroke="${col}" stroke-width="${sw}"/></g>`};
 d.innerHTML=`<div class=fd></div><div class=jn><div class=pg></div><h2>Comparar com o meu óculos</h2>
  <p>Os números ficam na parte de dentro da haste do seu óculos, assim:</p><span class=hs>50 □ 19 140</span>
  <div class=cps><div class=cp><small>Lente</small><b>50</b></div><div class=cp><small>Ponte</small><b>19</b></div><div class=cp><small>Haste</small><b>140</b></div></div>
  <p class=pvres>Frente quase igual à do seu óculos (<b>2 mm mais estreita</b>) e haste 5 mm maior: <b>veste parecido</b>.</p>
  <div class=cmp><svg viewBox="0 0 150 100" width="260" height="150" style="margin:-8px 0">${fig(50,19,'#b3a5ad',1.6,false)}${fig(48,21,'#943d6f',1.4,false)}</svg>
  <div class=leg><span><i style="background:#9a8c95"></i>o seu óculos</span><span><i style="background:#943d6f"></i>AC1055</span></div></div>
</div>`;
 document.body.appendChild(d)};
return 'ok'})()"""
open(os.path.join(AQ,'part3.js'),'w').write(JS.replace('__CSS__',CSS).replace('__ICP__',ICP).replace('__REG__',REG))
