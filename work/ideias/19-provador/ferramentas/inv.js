(sel)=>{const root=document.querySelector(sel); if(!root) return [];
const vis=e=>{const r=e.getBoundingClientRect();const c=getComputedStyle(e);return r.width>2&&r.height>2&&c.visibility!='hidden'&&c.display!='none'&&+c.opacity>0.05};
const items=[];const seen=new Set();
const pick=[...root.querySelectorAll('button,a,[role=button],h1,h2,h3,input,label,svg,img,video,canvas,.chip,.pv-chip,b,small,p,span,div')];
for(const e of pick){ if(!vis(e)) continue;
  const c=getComputedStyle(e); const r=e.getBoundingClientRect();
  const own=[...e.childNodes].filter(n=>n.nodeType==3).map(n=>n.textContent.trim()).join(' ').trim();
  const inter=/^(BUTTON|A|INPUT)$/.test(e.tagName)||e.getAttribute('role')=='button'||c.cursor=='pointer';
  const box=(c.borderTopWidth!='0px'&&c.borderTopStyle!='none')||(c.backgroundColor!='rgba(0, 0, 0, 0)'&&r.width<380);
  const media=/^(svg|IMG|VIDEO|CANVAS)$/.test(e.tagName);
  if(!(inter||own||media||(box&&r.height<120))) continue;
  if(e.closest('svg')&&e.tagName!='svg') continue;
  const k=[Math.round(r.left),Math.round(r.top),Math.round(r.width),Math.round(r.height)].join(',');
  if(seen.has(k)) continue; seen.add(k);
  items.push({tag:e.tagName,cls:(e.className&&e.className.baseVal!==undefined?e.className.baseVal:e.className)+'',txt:(own||e.getAttribute('aria-label')||e.innerText||'').slice(0,60).replace(/\s+/g,' '),
   x:Math.round(r.left),y:Math.round(r.top+(window.__sc?0:0)),w:Math.round(r.width),h:Math.round(r.height),inter,
   ff:c.fontFamily.split(',')[0].replace(/"/g,''),fs:c.fontSize,fw:c.fontWeight,ls:c.letterSpacing,tt:c.textTransform,fst:c.fontStyle,
   col:c.color,bg:c.backgroundColor,bd:c.borderTopWidth+' '+c.borderTopStyle+' '+c.borderTopColor,rad:c.borderTopLeftRadius,
   tr:c.transitionDuration!='0s'?c.transitionProperty+' '+c.transitionDuration+' '+c.transitionTimingFunction:'',an:c.animationName!='none'?c.animationName+' '+c.animationDuration+' '+c.animationTimingFunction:'',
   sh:c.boxShadow!='none'?c.boxShadow.slice(0,50):'',sw:e.tagName=='svg'?(e.querySelector('[stroke-width]')||e).getAttribute('stroke-width')||c.strokeWidth:''})}
return items}
