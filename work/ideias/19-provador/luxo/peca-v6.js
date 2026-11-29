/* B1 v6 — página da peça REFEITA, limpa (dono 29/11 10:19: "os botões parecem conflitantes… está poluído… refazer; usar o Lucien").
   Peça de teste: SL2290 (Lucien), dados reais do site (preço, cores, medidas, material); fotos do Semp.
   Princípios (ESTUDO §43): nada em cima da foto · UM botão cheio (COMPRAR) · as outras ações num grupo só, sem caixa ·
   ordem das casas de óculos (foto → nome → preço → cor → comprar) · detalhes em linhas que abrem no lugar · 8/16/24/32/48. */
(F=>{
const $=(s,r=document)=>r.querySelector(s), $$=(s,r=document)=>[...r.querySelectorAll(s)];
const pgm=$('.scrim.pg .pgm'); if(!pgm||$('.lx6'))return;
/* dados reais da página antes de esconder */
const pr=($('.pr')||{}).textContent||'';
const meds=$$('.med').map(m=>[(m.querySelector('span')||{}).textContent,(m.querySelector('b')||{}).firstChild?.textContent]);
const cores=$$('.cth button').filter(b=>b.offsetParent).map(b=>({n:b.getAttribute('aria-label'),f:(b.querySelector('.cim')||{}).style?.backgroundImage||''}));
const mat=$$('.chips .bd').map(e=>e.textContent.trim()).filter(t=>!/unissex|feminino|masculino/i.test(t)).join(' · ');
const ICP='<svg viewBox="0 0 28 20" fill="none" stroke="currentColor" stroke-width=".6"><path d="M1 5V1h4.5M23 1h4v4M27 15v4h-4.5M5.5 19H1v-4"/><circle cx="9.7" cy="10.6" r="3.5"/><circle cx="18.3" cy="10.6" r="3.5"/><path d="M13.2 10.2q.8-1.1 1.6 0M4.6 10.2h1.6M21.8 10.2h1.6"/></svg>';
const COR='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor"><path d="M12 20s-7-4.4-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 10c0 5.6-7 10-7 10z"/></svg>';
const ENV='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor"><circle cx="18" cy="5" r="2.5"/><circle cx="6" cy="12" r="2.5"/><circle cx="18" cy="19" r="2.5"/><path d="M8.2 10.8l7.6-4.4M8.2 13.2l7.6 4.4"/></svg>';
const st=document.createElement('style'); st.textContent=`
.scrim.pg .pgl,.scrim.pg .det,.scrim.pg nav.lfcam{display:none!important}
.lx6{--tinta:#2A1F27;--cinza:#7d6f77;--linha:#e0d5d2;--vinho:#943D6F;--papel:#F4EEEC;--pedra:#E9DFDC;--rot:500 13px/1 Inter,sans-serif;--tr:.12em;font-family:Inter,sans-serif;color:var(--tinta)}
.lx6 svg *{vector-effect:non-scaling-stroke;stroke-width:1.2px}
/* galeria: nada por cima; desliza; o marcador fica FORA da foto */
.lx6 .gal{display:flex;overflow-x:auto;scroll-snap-type:x mandatory;margin:0 -15px;scrollbar-width:none}
.lx6 .gal::-webkit-scrollbar{display:none}
.lx6 .gal figure{flex:0 0 100%;margin:0;scroll-snap-align:start;height:300px;display:grid;place-items:center;padding:0 24px;box-sizing:border-box}
.lx6 .gal img{width:100%;height:100%;object-fit:contain;mix-blend-mode:multiply}
.lx6 .gal figure.rosto{padding:0}
.lx6 .gal figure.rosto img{object-fit:cover;mix-blend-mode:normal}
.lx6 .marca{display:flex;gap:8px;justify-content:center;margin-top:16px}
.lx6 .marca i{width:16px;height:1px;background:var(--linha)} .lx6 .marca i.on{background:var(--tinta)}
/* nome · frase · preço (com seletor de cor, o nome da cor fica só no rótulo COR; sem seletor, "Cor · preço" como nos cartões aprovados) */
.lx6 h1{font:500 32px/1.1 Fraunces,serif;margin:32px 0 0;letter-spacing:-.01em}
.lx6 .frase{font:400 15px/1.45 Inter,sans-serif;color:var(--cinza);margin:8px 0 0}
.lx6 .cp{font:400 17px/1.3 Inter,sans-serif;margin:16px 0 0;font-variant-numeric:tabular-nums}
/* cor (só quando há 2 ou mais) */
.lx6 .rot{font:var(--rot);letter-spacing:var(--tr);text-transform:uppercase;color:var(--cinza);margin:32px 0 8px}
.lx6 .rot b{font:400 15px/1 Inter,sans-serif;letter-spacing:0;text-transform:none;color:var(--tinta);margin-left:8px}
.lx6 .cores{display:flex;gap:16px}
.lx6 .cores button{width:72px;height:44px;border:0;background:transparent;padding:0;position:relative}
.lx6 .cores span{position:absolute;inset:0;background-size:100% auto;background-position:center;background-repeat:no-repeat;mix-blend-mode:multiply}
.lx6 .cores button.on::after{content:"";position:absolute;left:0;right:0;bottom:0;height:1px;background:var(--tinta)}
/* UM botão cheio */
.lx6 .comprar{display:block;width:100%;height:50px;margin:32px 0 0;border:0;border-radius:999px;color:#fff;background:linear-gradient(125deg,#6f2250,#b4528a 58%,#dc92bc);box-shadow:0 10px 24px rgba(60,20,45,.18),inset 0 1px 0 rgba(255,255,255,.35);font:var(--rot);letter-spacing:var(--tr);text-transform:uppercase}
/* as outras ações: um grupo só, iguais, sem caixa (ícone em cima, nome embaixo) */
.lx6 .acoes{display:grid;grid-template-columns:repeat(3,1fr);margin:24px 0 0}
.lx6 .acoes button{height:64px;border:0;background:transparent;display:grid;justify-items:center;align-content:center;gap:8px;color:var(--tinta);font:400 13px/1 Inter,sans-serif;padding:0}
.lx6 .acoes svg{width:24px;height:22px}
/* detalhes em linhas finas que abrem no lugar */
.lx6 .linhas{margin:48px 0 0;border-top:1px solid var(--linha)}
.lx6 .lin{display:flex;align-items:center;justify-content:space-between;height:56px;border-bottom:1px solid var(--linha);font:400 15px/1 Inter,sans-serif}
.lx6 .lin small{font:400 13px/1 Inter,sans-serif;color:var(--cinza);margin-left:auto;margin-right:16px;font-variant-numeric:tabular-nums}
.lx6 .lin i{font-style:normal;color:var(--cinza)}
.lx6 .lin img{width:28px;height:28px;border-radius:50%}
/* mais armações = cartões aprovados do início */
.scrim.pg .rel{margin-top:48px!important;background:var(--papel)!important}
.scrim.pg .relm{background:var(--papel)!important;-webkit-mask-image:none!important;mask-image:none!important}
.scrim.pg .navrh{font:500 20px/1.2 Fraunces,serif!important;color:#2A1F27!important}
.scrim.pg .navrh a{font:400 15px/1 Inter,sans-serif!important;color:#943D6F!important}
.scrim.pg .ri{background:transparent!important;border:0!important;box-shadow:none!important;border-radius:0!important;padding:0!important;text-align:left}
.scrim.pg .ri .rth{background:transparent!important;border-radius:0!important}
.scrim.pg .ri img.pf{mix-blend-mode:multiply}
.scrim.pg .ri small,.scrim.pg .ri>b{display:none!important}
.scrim.pg .ri .lux-n{display:block;font:400 15px/1.3 Inter,sans-serif;color:#2A1F27;margin-top:8px}
.scrim.pg .ri .lux-c{display:block;font:400 13px/1.4 Inter,sans-serif;color:#7d6f77}
`; document.head.appendChild(st);
const corNome=F.cor||cores[0]?.n||'';
const m=meds.map(x=>x[1]).join(' · ');
const s=document.createElement('section'); s.className='lx6';
s.innerHTML=`
<div class=gal><figure><img src="${F.estudio}" alt="${F.nome}, ${corNome}"></figure><figure class=rosto><img src="${F.rosto}" alt="${F.nome} no rosto"></figure></div>
<div class=marca><i class=on></i><i></i></div>
<h1>${F.nome}</h1><p class=frase>${F.frase}</p><p class=cp>${cores.length>1?pr:corNome+' · '+pr}</p>
${cores.length>1?`<div class=rot>Cor<b>${corNome}</b></div><div class=cores>${cores.map((c,i)=>`<button class="${i?'':'on'}" aria-label="${c.n}"><span style='background-image:${c.f}'></span></button>`).join('')}</div>`:''}
<button class=comprar>Comprar</button>
<div class=acoes><button>${ICP}Provador virtual</button><button>${COR}Guardar</button><button>${ENV}Compartilhar</button></div>
<div class=linhas>
 <div class=lin>Detalhes e medidas<small>${m} mm</small><i>⌄</i></div>
 <div class=lin>Embalagem<i>⌄</i></div>
 <div class=lin>Retirada e troca<i>⌄</i></div>
 <div class=lin>Falar com a atendente${F.esfera?`<img src="${F.esfera}" alt="">`:''}</div>
</div>`;
pgm.prepend(s);
const SEMP={AC1055:['Céleste','Rosé'],GR3340:['Bastien','Ônix'],GR3350:['Clémence','Cristal'],SL2250:['Sabine','Ouro'],SL2255:['Marceau','Grafite'],SL2260:['Juliette','Ônix'],AC1050:['Élise','Ametista'],SL2265:['Colette','Pérola'],SL2285:['Rémy','Ônix'],SL2300:['Inès','Conhaque'],SL2290:['Lucien','Âmbar']};
$$('.ri').forEach(r=>{if(r.querySelector('.lux-n'))return;const sm=r.querySelector('small');const code=sm?[...sm.childNodes].filter(n=>n.nodeType==3).map(n=>n.textContent).join('').trim():'';const p=(r.querySelector(':scope>b')||{}).textContent||'';const [n,c]=SEMP[code]||[code,''];
 const a=document.createElement('span');a.className='lux-n';a.textContent=n;const b=document.createElement('span');b.className='lux-c';b.textContent=(c?c+' · ':'')+p;r.append(a,b)});
})
