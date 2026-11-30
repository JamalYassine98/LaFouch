/* IDEIAS 19 · B2 · provador PARADO no padrão (dono 30/11 00:23 "me mostra como ficaria").
   Base: provador.js (parte 1 aprovada 28/11 23:50) + mapa A2 aprovado 29/11 09:45 (os REFAZ) + aprovados de 29/11 à tarde
   (papel claro de usar, vinho profundo #5A2443 nas ações, cinza #72656D, Fraunces, um canto, ícones de traço fino, sem WhatsApp).
   Uso: depois de __estado(e,sel), chamar __prop(e). Classes novas com prefixo lxp-. */
(()=>{
const st=document.createElement('style');st.textContent=`
#prv.lxp,#prv.lxp .folha{background:#F9F6F5}
#prv.lxp .folha{border-radius:16px 16px 0 0;padding:24px 24px 32px;top:auto!important;bottom:0}
#prv.lxp h2{font:400 24px/1.2 Fraunces,serif;letter-spacing:0}
#prv.lxp .lin small{display:none}
#prv.lxp .pv-chip,#prv.lxp .pvcmp,#prv.lxp .barra{display:none}
#prv.lxp .pv-oval{border:0}
#prv.lxp .lxp-sub{display:flex;align-items:center;gap:6px;margin-top:6px;font:400 15px/1.4 Inter;color:#72656D}
#prv.lxp .lxp-sub b{font-weight:400;color:#2A1F27}
#prv.lxp .fil{gap:18px;margin:20px 0 0;padding:0;scroll-snap-type:x mandatory}
#prv.lxp .fil span{scroll-snap-align:start;width:72px;height:56px;border-radius:0;background:transparent;box-shadow:none;border-bottom:1px solid transparent}
#prv.lxp .fil span.on{box-shadow:none;border-bottom:1px solid #2A1F27}
#prv.lxp .fil span .pv-pt{top:4px;right:2px;width:5px;height:5px;background:#5A2443}
#prv.lxp .fil{padding-top:22px!important;margin-top:8px!important}
#prv.lxp .fil span[data-g]::before{content:attr(data-g);position:absolute;left:0;top:-22px;white-space:nowrap;font:400 13px Inter;color:#72656D}
#prv.lxp .fil span.lxp-div{margin-left:0}
#prv.lxp .fil span.lxp-div::after{content:'';position:absolute;left:-9px;top:-18px;bottom:4px;width:1px;background:#e0d5d2}
#prv.lxp .fil span:nth-child(4n+1){scroll-snap-align:start}#prv.lxp .fil span:not(:nth-child(4n+1)){scroll-snap-align:none}
#prv.lxp .lxp-pts{display:flex;justify-content:center;gap:8px;margin-top:20px}#prv.lxp .lxp-pts i{width:8px;height:8px;border-radius:50%;background:#2A1F2733}#prv.lxp .lxp-pts i.on{width:16px;border-radius:4px;background:#2A1F2799}
#prv.lxp .lxp-toast{position:absolute;left:16px;right:16px;bottom:24px;height:52px;border-radius:16px;background:#2A1F27;color:#fff;display:flex;align-items:center;justify-content:space-between;padding:0 16px;font:400 15px Inter;z-index:9}
#prv.lxp .lxp-toast b{font:500 13px Inter;letter-spacing:.12em;text-transform:uppercase;color:#fff}
#prv.lxp .fil span.tod{width:auto;padding:0 4px;background:transparent;box-shadow:none;font:400 15px/1.3 Inter;color:#2A1F27;text-align:left;align-items:flex-start}
#prv.lxp .pc{align-items:baseline;justify-content:space-between;margin-top:16px;font:400 15px Inter;color:#72656D}
#prv.lxp .pc b{font-weight:400;color:#2A1F27}
#prv.lxp .pc a{color:#5A2443;font-weight:400}
#prv.lxp .pc .ac a.g{display:none}
#prv.lxp .rod{font:400 13px Inter;color:#72656D;margin-top:20px}
#prv.lxp .rod svg{stroke-width:1.2}
#prv.lxp.lxp-semrod .rod{display:none}
#prv.lxp p.txt{font:400 15px/1.5 Inter;color:#72656D}
#prv.lxp .pv-esc{background:#e0d5d2;height:1px}#prv.lxp .pv-esc i{background:#2A1F27;height:1px}
#prv.lxp .pv-esc b{background:#2A1F27;box-shadow:0 0 0 3px #F9F6F5;width:9px;height:9px;margin-left:-4.5px;top:-4px}
#prv.lxp .escl{font:400 13px Inter;color:#72656D}#prv.lxp .escl span:nth-child(2){color:#2A1F27;font-weight:400}
#prv.lxp .num{display:none}
#prv.lxp .lxp-med{display:flex;justify-content:space-between;margin-top:20px;padding:16px 0;border-top:1px solid #e0d5d2;border-bottom:1px solid #e0d5d2;font:400 15px Inter;color:#2A1F27}
#prv.lxp .lxp-med span{color:#72656D}
#prv.lxp .gir{display:none}
#prv.lxp .lxp-sub{justify-content:space-between}
#prv.lxp .lxp-pc{display:flex;gap:16px;align-items:center}
#prv.lxp .lxp-pc svg{width:22px;height:22px}
#prv.lxp .lxp-cmp{font:400 15px Inter;color:#5A2443}
#prv.lxp .topo{border-bottom:0;height:56px;padding:0 24px}
#prv.lxp .topo span{color:#2A1F27;font:400 15px Inter}
#prv.lxp .grd{padding-left:24px;padding-right:24px}
#prv.lxp .grd img{border-radius:16px}
#prv.lxp .grd figcaption{font:400 15px/1.45 Inter;color:#72656D}
#prv.lxp .grd figcaption b{font:400 15px Inter;color:#2A1F27}
#prv.lxp .grd figcaption a{color:#5A2443;font-weight:400}
#prv.lxp .gal .pv-bx b{font:400 24px Fraunces,serif}
#prv.lxp .gal .pv-bx a{font-weight:400}
`;document.head.appendChild(st);
const CORA='<svg viewBox="0 0 24 24" fill="#5A2443" stroke="#5A2443" stroke-width="1.2"><path d="M12 20s-7-4.4-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 10c0 5.6-7 10-7 10z"/></svg>';
const ova=(s)=>{const o=s.querySelector('.pv-oval');if(!o)return;const w=parseFloat(o.style.width),h=parseFloat(o.style.height);
  /* o próprio oval vai se fechando enquanto lê (sai a barra de progresso) — aqui parado em ~62% */
  o.insertAdjacentHTML('beforeend',`<svg width="${w}" height="${h}" style="position:absolute;left:0;top:0;overflow:visible"><ellipse cx="${w/2}" cy="${h/2}" rx="${w/2}" ry="${h/2}" fill="none" stroke="#ffffff59" stroke-width="1.2"/><ellipse cx="${w/2}" cy="${h/2}" rx="${w/2}" ry="${h/2}" fill="none" stroke="#fff" stroke-width="1.6" pathLength="100" stroke-dasharray="62 100" transform="rotate(-90 ${w/2} ${h/2})"/></svg>`)};
const fileira=(s,alvo,peca)=>{const f=s.querySelector('.fil');if(!f||!window.__FIL)return;
  /* uma fileira só, contínua (dono 30/11 00:38–00:46): as que ela viu · as que combinam · outras peças — sem botão "Provar todas" */
  const X=peca?window.__FILP:window.__FIL;f.innerHTML=X.map((x,i)=>`<span class="${i===0?'on':''}${x.div?' lxp-div':''}"${x.g?` data-g="${x.g}"`:''}>${x.ok?'<i class=pv-pt></i>':''}<img src="${x.src}"></span>`).join('');
  /* armações sempre inteiras: 4 por vez, o arrasto para de 4 em 4 (como Novidades e Você também pode gostar), bolinhas discretas */
  const blocos=Math.ceil(X.length/4),b=alvo?1:0;(s.querySelector('.folha .pc')||f).insertAdjacentHTML('afterend','<div class=lxp-pts>'+Array.from({length:blocos},(_,i)=>'<i class="'+(i===b?'on':'')+'"></i>').join('')+'</div>');
  f.scrollLeft=b*4*(72+18)};
/* a folha só do tamanho do conteúdo (dono 30/11 01:06: "espaço enorme vazio"); o rosto ganha o resto da tela.
   A foto continua cobrindo a câmera; a armação acompanha a mesma escala. */
const ajustaCam=(s)=>{const c=s.querySelector('.cam'),f=s.querySelector('.folha');if(!c||!f||c.classList.contains('neg'))return;
  const H=innerHeight,camH=H-f.offsetHeight+16,k=Math.max(1,camH/585),ox=(390*k-390)/2;c.style.height=camH+'px';
  s.querySelectorAll('.arm,.pv-oval').forEach(el=>{const L=parseFloat(el.style.left),T=parseFloat(el.style.top),W=parseFloat(el.style.width);
    el.style.left=(L*k-ox)+'px';el.style.top=((T+8.5)*k)+'px';el.style.width=(W*k)+'px';if(el.style.height)el.style.height=(parseFloat(el.style.height)*k)+'px'})};
window.__prop=(e)=>{const s=document.getElementById('prv');if(!s)return;s.classList.add('lxp');
  const h2=s.querySelector('.folha h2'),sub=t=>{const lin=h2&&(h2.closest('.lin')||h2);if(lin)lin.insertAdjacentHTML('afterend','<div class=lxp-sub><span>'+t+'</span></div>')};
  if(e==='lendo'){ova(s);const p=s.querySelector('.folha p.txt');if(p)p.remove()}
  else s.classList.add('lxp-semrod');
  if(e==='provando'||e==='todas'||e==='peca'){
    sub('Rosto <b>oval</b> · tamanho <b>ideal</b> ⌄');
    fileira(s,e==='todas',e==='peca');if(h2)h2.textContent='Deslize para provar';
    if(e==='peca'){h2.textContent='Deslize para provar';const sb=s.querySelector('.lxp-sub');
}
    const sb=s.querySelector('.lxp-sub');if(sb&&!sb.querySelector('.lxp-cmp'))sb.insertAdjacentHTML('beforeend','<span class=lxp-cmp>Comparar ›</span>');}
  if(e==='medidas'){sub('Rosto <b>oval</b> · tamanho <b>ideal</b> ⌃');const n=s.querySelector('.num');if(n)n.insertAdjacentHTML('afterend','<div class=lxp-med>Medidas<span>⌄</span></div>');
    const p=s.querySelector('.folha p.txt');if(p)p.textContent='Fica firme sem apertar as têmporas.'}
  if(e==='giro'){const p=s.querySelector('.folha p.txt');if(p)p.textContent='A armação vira junto com você.'}
  if(e==='comparar'){const p=[...s.querySelectorAll('p.txt')][0];if(p)p.textContent='Você com cada peça que combina e as que provou.';
    /* automático (dono 30/11 00:30): sem guardar nada — entram as que combinam + as provadas em Todas */
    const X=window.__CMPX||[];const g=s.querySelector('.grd');
    g.innerHTML=X.map(x=>`<figure><img src="${x.src}"><figcaption><b>${x.n}</b>${x.c} · ${x.p}${x.prov?' · provada':''}<br><a>Ver a peça ›</a> &nbsp; <span style="color:#72656D">Tirar</span></figcaption></figure>`).join('');
    const r=s.querySelector('.rod');if(r)r.style.display='none';
    /* "Tirar" sem susto (dono 30/11 00:55): some na hora e o aviso dá 5 s para desfazer — sem janela de confirmação */
    const fs=g.querySelectorAll('figure');if(fs.length>4)fs[4].remove();s.insertAdjacentHTML('beforeend','<div class=lxp-toast>Aurèle saiu do Comparar<b>Desfazer</b></div>')}
  setTimeout(()=>ajustaCam(s),0);
  if(e==='galeria'){const sm=s.querySelector('.pv-bx small');if(sm)sm.textContent=sm.textContent.replace(/ · [\d ·]+ mm$/,'');const tp=s.querySelector('.pv-tp span:last-child');if(tp)tp.textContent='1 de 5';
    const X=window.__CMPX||[],mi=s.querySelector('.gal .mi');if(mi)mi.innerHTML=X.map((x,i)=>`<img class="${i?'':'on'}" src="${x.src}">`).join('')}
};
})();
