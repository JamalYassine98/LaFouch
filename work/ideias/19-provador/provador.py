"""IDEIAS 19 — provador virtual (site). Esboço sobre os aprovados (faixa das ferramentas, ícone ICP) — CONCEITO em work/esboco/provador/CONCEITO-PROVADOR.md."""
import base64, os, json
AQ=os.path.dirname(os.path.abspath(__file__))
def b64(p): return 'data:image/jpeg;base64,'+base64.b64encode(open(os.path.join(AQ,p),'rb').read()).decode()
P=[('GR3340','R$ 95'),('AC1050','R$ 40'),('AC1055','R$ 100'),('GR3350','R$ 120'),('SL2250','R$ 140'),('GR3345','R$ 90')]
NOME={'AC1055':['Céleste','Rosé'],'GR3340':['Bastien','Ônix'],'GR3350':['Clémence','Cristal'],'SL2250':['Sabine','Ouro'],'SL2255':['Marceau','Grafite'],'SL2260':['Juliette','Ônix'],'AC1050':['Élise','Ametista'],'SL2265':['Colette','Pérola'],'SL2285':['Rémy','Ônix'],'SL2300':['Inès','Conhaque']}
T=[('SL2290','R$ 120'),('GR3350','R$ 120'),('SL2250','R$ 110'),('SL2270','R$ 120'),('SL2300','R$ 120')]
import shutil
for k,f in [('SL2290','SL2290_503348613.jpg'),('GR3350','GR3350_4116154764.jpg'),('SL2250','SL2250_1471049022.jpg'),('SL2300','SL2300_2388903172.jpg')]:
    pass
IM={k:b64(f'p-{k}.jpg') for k,_ in P+T}
for r in ['AC1055','GR3340','AC1050']: IM['C'+r]=b64(f'cmp-{r}.jpg')
for a in [5,25,45,325,345]: IM[f'G{a}']=b64(f'g-BR44140-{a}.jpg')
ROSTO=b64('rosto.jpg')
CSS=r"""
#prv{position:fixed;inset:0;z-index:2147483600;background:#f4eeec;font-family:Inter,system-ui,sans-serif;color:#2a1f27;overflow:hidden}
#prv .cam{position:absolute;left:0;right:0;top:0;height:568px;background:#ddd center/cover no-repeat;overflow:hidden}
#prv .cam::after{content:"";position:absolute;inset:0;background:linear-gradient(#2a1f2766,#2a1f2700 22%,#2a1f2700 70%,#2a1f2740)}
#prv .vol{position:absolute;left:16px;top:16px;z-index:3;color:#fff;font:500 15px/44px Inter;display:flex;gap:6px;align-items:center;text-shadow:0 1px 6px #0006}
#prv .tit{position:absolute;left:0;right:0;top:16px;z-index:3;text-align:center;color:#fff;font:400 17px/44px Fraunces,Georgia,serif;letter-spacing:.01em;text-shadow:0 1px 6px #0006}
#prv .arm{position:absolute;z-index:2;mix-blend-mode:multiply;filter:contrast(1.05)}
#prv .pv-chip{position:absolute;box-sizing:border-box;left:16px;top:484px;z-index:3;display:flex;align-items:center;gap:8px;padding:0 14px;height:36px;border-radius:18px;background:#2a1f2759;-webkit-backdrop-filter:blur(10px);backdrop-filter:blur(10px);color:#fff;font:500 13px Inter}
#prv .pv-chip i{width:6px;height:6px;border-radius:50%;background:#f3dbe6}
#prv .pv-oval{position:absolute;z-index:2;border:1.5px solid #fff9;border-radius:50%}
#prv .barra{position:absolute;left:16px;right:16px;top:528px;height:2px;border-radius:1px;background:#ffffff40;z-index:3;overflow:hidden}
#prv .barra b{display:block;height:100%;width:62%;background:#fff}
#prv .folha{position:absolute;left:0;right:0;top:540px;bottom:0;background:#f4eeec;border-radius:24px 24px 0 0;padding:24px 16px 0}
#prv h2{margin:0;font:400 23px/1.15 Fraunces,Georgia,serif;letter-spacing:-.01em}
#prv .lin{display:flex;align-items:baseline;justify-content:space-between}
#prv .lin small{font:400 13px Inter;color:#6b5a66;font-variant-numeric:tabular-nums}
#prv .fil{display:flex;gap:8px;margin:16px -16px 0;padding:0 16px;overflow-x:auto;scrollbar-width:none}
#prv .fil span{flex:none;width:72px;height:72px;border-radius:16px;background:#e9dfdc;display:flex;align-items:center;justify-content:center;box-shadow:inset 0 0 0 1px transparent}
#prv .fil span img{width:60px;mix-blend-mode:multiply}
#prv .fil span.on{box-shadow:inset 0 0 0 1.5px #943d6f}
#prv .pc{display:flex;align-items:baseline;justify-content:space-between;margin-top:16px;font:400 15px Inter}
#prv .pc b{font-weight:500}
#prv .pc a{color:#943d6f;text-decoration:none;font-weight:500}
#prv .rod{display:flex;align-items:center;gap:6px;margin-top:16px;font:400 12px Inter;color:#6b5a66}
#prv .fil span.tod{width:96px;flex-direction:column;gap:2px;background:transparent;box-shadow:inset 0 0 0 1px #d6c8c4;font:500 13px/1.25 Inter;color:#943d6f;text-align:center}
#prv .fil span .pv-pt{position:absolute;top:8px;right:8px;width:6px;height:6px;border-radius:50%;background:#943d6f}
#prv .fil span{position:relative}
#prv .pv-chip b{font-weight:400;opacity:.85}
#prv .pv-med{margin-top:16px;padding-top:16px;border-top:1px solid #e3d8d5}
#prv .pv-esc{position:relative;height:2px;background:#d9ccc8;border-radius:1px;margin:24px 0 8px}
#prv .pv-esc i{position:absolute;left:33.3%;width:33.4%;top:0;height:2px;background:#943d6f}
#prv .pv-esc b{position:absolute;left:50%;top:-5px;width:12px;height:12px;margin-left:-6px;border-radius:50%;background:#943d6f;box-shadow:0 0 0 3px #f4eeec}
#prv .escl{display:flex;justify-content:space-between;font:400 12px Inter;color:#6b5a66}
#prv .escl span:nth-child(2){color:#943d6f;font-weight:500}
#prv .num{display:flex;gap:24px;margin-top:16px;font:400 13px Inter;color:#6b5a66}
#prv .num b{display:block;font:400 22px/1.1 Fraunces,Georgia,serif;color:#2a1f27;font-variant-numeric:tabular-nums}
#prv .gir{display:flex;justify-content:space-between;align-items:flex-end;margin-top:16px}
#prv .gir span{display:flex;flex-direction:column;align-items:center;gap:6px;font:400 11px Inter;color:#6b5a66;font-variant-numeric:tabular-nums}
#prv .gir span img{width:64px;mix-blend-mode:multiply;opacity:.55}
#prv .gir span.on{color:#943d6f;font-weight:500}#prv .gir span.on img{opacity:1;width:76px}
#prv .cam.neg{background:#e9dfdc!important}#prv .cam.neg::after{display:none}
#prv .neg-p{position:absolute;left:0;right:0;top:140px;display:flex;flex-direction:column;align-items:center;gap:16px}
#prv .neg-p img{width:300px;mix-blend-mode:multiply}
#prv .neg-p small{font:400 12px Inter;color:#6b5a66;display:flex;gap:8px;align-items:center}
#prv .vol.pv-cl,#prv .tit.pv-cl{color:#2a1f27;text-shadow:none}
#prv a.pv-lk{display:inline-block;margin-top:16px;color:#943d6f;font:500 15px Inter;text-decoration:none}
#prv .pvcmp{position:absolute;right:16px;top:484px;z-index:3;display:flex;align-items:center;height:36px;padding:0 14px;border-radius:18px;background:#2a1f2759;-webkit-backdrop-filter:blur(10px);backdrop-filter:blur(10px);color:#fff;font:500 13px Inter;box-sizing:border-box;margin:0;text-decoration:none}
#prv .pc .ac{display:flex;gap:16px}#prv .pc .ac a.g{color:#2a1f27;font-weight:400}
#prv .grd{display:grid;grid-template-columns:1fr 1fr;gap:16px;padding:80px 16px 24px}
#prv .grd figure{margin:0}#prv .grd img{width:100%;aspect-ratio:3/4;object-fit:cover;border-radius:16px;display:block}
#prv .grd figcaption{margin-top:8px;font:400 13px/1.4 Inter;color:#6b5a66}
#prv .grd figcaption b{display:block;font:500 15px Inter;color:#2a1f27}
#prv .grd figcaption a{color:#943d6f;font-weight:500;text-decoration:none}
#prv .topo{position:absolute;left:0;right:0;top:0;height:64px;display:flex;align-items:center;padding:0 16px;border-bottom:1px solid #e3d8d5}
#prv .topo span{font:500 15px Inter;color:#943d6f}
#prv .gal{position:absolute;inset:0;background:#2a1f27}
#prv .gal .pv-tr{display:flex;height:100%;overflow-x:auto;scroll-snap-type:x mandatory;scrollbar-width:none}
#prv .gal .pv-tr img{flex:none;width:100%;height:100%;object-fit:cover;scroll-snap-align:center}
#prv .gal .pv-tp{position:absolute;left:0;right:0;top:0;height:64px;display:flex;align-items:center;justify-content:space-between;padding:0 16px;color:#fff;font:500 15px Inter;background:linear-gradient(#2a1f2780,#2a1f2700)}
#prv .gal .pv-bx{position:absolute;left:0;right:0;bottom:0;padding:24px 16px 32px;background:linear-gradient(#2a1f2700,#2a1f27cc 40%);color:#fff}
#prv .gal .pv-bx b{display:block;font:400 23px Fraunces,Georgia,serif}
#prv .gal .pv-bx small{font:400 13px Inter;opacity:.8;font-variant-numeric:tabular-nums}
#prv .gal .pv-bx .ln{display:flex;justify-content:space-between;align-items:flex-end}
#prv .gal .pv-bx a{color:#fff;font:500 15px Inter}
#prv .gal .pts{display:flex;gap:6px;justify-content:center;margin-top:16px}
#prv .gal .pts i{width:6px;height:6px;border-radius:50%;background:#ffffff55}#prv .gal .pts i.on{background:#fff;width:18px;border-radius:3px}
#prv .gal .mi{display:flex;gap:8px;justify-content:center;margin-top:16px}
#prv .gal .mi img{width:44px;height:58px;object-fit:cover;border-radius:8px;opacity:.5}#prv .gal .mi img.on{opacity:1;box-shadow:0 0 0 1.5px #fff}
#prv .pv-sec{margin-top:16px}
#prv .pv-dl{font:500 12px Inter;letter-spacing:.14em;text-transform:uppercase;color:#6b5a66}#prv .pv-dl b{font:500 14px Inter;letter-spacing:.02em;text-transform:none;color:#2a1f27;margin-left:6px}
#prv .pv-cores{display:flex;gap:12px;margin-top:8px}
#prv .pv-cores i{width:28px;height:28px;border-radius:50%;box-shadow:inset 0 0 0 1px #0000001a}
#prv .pv-cores i.on{box-shadow:0 0 0 2px #f4eeec,0 0 0 3.5px #2a1f27}
#prv .pv-gr{display:flex;gap:8px;margin:8px -16px 0;padding:0 16px;overflow-x:auto;scrollbar-width:none}
#prv .pv-gr span{flex:none;padding:8px 13px;border:1.5px solid #d6c8c4;border-radius:12px;font:500 13.5px Inter;font-variant-numeric:tabular-nums}
#prv .pv-gr span.on{border-color:#2a1f27;font-weight:700}
#prv p.txt{margin:8px 0 0;font:400 15px/1.45 Inter;color:#4a3a45}
"""
JS=r"""(()=>{const IM=__IM__,P=__P__,T=__T__,NM=__NM__,nm=r=>NM[r]?NM[r][0]:r,cr=r=>NM[r]?NM[r][1]:'',R='__R__';
let s=document.getElementById('prv');if(s)s.remove();s=document.createElement('div');s.id='prv';
const st=document.createElement('style');st.textContent=`__CSS__`;s.appendChild(st);document.body.appendChild(s);
const lock='<svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"><rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/></svg>';
const cab=`<div class=cam style="background-image:url(${R})"></div><div class=vol>‹ Início</div>`;
window.__estado=(e,sel=0)=>{
  const imgW=390, imgH=585, camH=568, k=imgW/390, oy=(imgH*k-camH)/2;
  const ex=188, ey=218*k-oy;
  if(e==='lendo'){
    s.innerHTML='';s.appendChild(st);s.insertAdjacentHTML('beforeend',cab+
    `<div class=pv-oval style="left:${ex-104}px;top:${ey-128}px;width:208px;height:268px"></div>
     <div class=pv-chip><i></i>Lendo o seu rosto…</div><div class=barra><b></b></div>
     <div class=folha><h2>Olhe de frente</h2><p class=txt>Em 2 segundos a gente lê o formato e o tamanho do seu rosto e mostra as peças que combinam com você.</p>
     <div class=rod>${lock}A imagem fica só no seu celular. Nada é enviado.</div></div>`)}
  if(e==='todas'){
    const L=P.concat(T), [ref,pr]=L[sel], w=196;
    s.innerHTML='';s.appendChild(st);s.insertAdjacentHTML('beforeend',cab+
    `<img class=arm src="${IM[ref]}" style="left:${ex-w/2}px;top:${ey-w*0.20}px;width:${w}px">
     <div class=pv-chip><i></i>Rosto oval · tamanho ideal</div>
     <div class=folha><div class=lin><h2>Todas as peças</h2><small>17 · <span style="color:#943d6f">●</span> combinam</small></div>
     <div class=fil>${L.map(([r],i)=>`<span class="${i===sel?'on':''}">${i<P.length?'<i class=pv-pt></i>':''}<img src="${IM[r]}"></span>`).join('')}</div>
     <div class=pc><span><b>${nm(ref)}</b> · ${cr(ref)?cr(ref)+' · ':''}${pr}</span><a>Ver a peça ›</a></div>
     <div class=rod>‹ Voltar às que combinam</div></div>`)}
  if(e==='medidas'||e==='giro'){
    const w=200, fr=e==='giro'?(window.__ang||'G5'):'G5';
    s.innerHTML='';s.appendChild(st);s.insertAdjacentHTML('beforeend',cab+
    `<img class=arm src="${IM[fr]}" style="left:${ex-w/2}px;top:${ey-w*0.24}px;width:${w}px">
     <div class=pv-chip><i></i>Rosto oval · tamanho ideal <b>${e==='medidas'?'⌃':'⌄'}</b></div>
     <div class=folha>`+(e==='medidas'?
     `<div class=lin><h2>Tamanho ideal</h2><small>BR44140</small></div>
      <div class=pv-esc><i></i><b></b></div><div class=escl><span>Justa</span><span>Ideal</span><span>Larga</span></div>
      <p class=txt>A frente da armação tem quase a largura do seu rosto: fica firme sem apertar as têmporas.</p>
      <div class=num><span><b>53</b>aro</span><span><b>18</b>ponte</span><span><b>140</b>haste</span><span><b>136</b>frente (mm)</span></div>`
     :
     `<div class=lin><h2>Vire o rosto devagar</h2><small>BR44140</small></div>
      <p class=txt>A armação vira junto: em cada ângulo aparece a foto real dela naquele mesmo ângulo.</p>
      <div class=gir>${[['G325','−35°'],['G345','−15°'],['G5','frente'],['G25','15°'],['G45','35°']].map(([g,t])=>`<span class="${g===fr?'on':''}"><img src="${IM[g]}">${t}</span>`).join('')}</div>`)+
     `</div>`)}
  if(e==='negada'){
    s.innerHTML='';s.appendChild(st);s.insertAdjacentHTML('beforeend',
    `<div class="cam neg"></div><div class="vol pv-cl">‹ Início</div><div class="tit pv-cl">Provador</div>
     <div class=neg-p><img src="${IM['G25']}"><small>‹ arraste para girar ›</small></div>
     <div class=folha><div class=lin><h2>Sem câmera, tudo bem</h2><small>BR44140</small></div>
     <p class=txt>Veja cada peça girando e com as medidas. Para provar no rosto, é só permitir a câmera.</p>
     <div class=fil>${P.map(([r],i)=>`<span><img src="${IM[r]}"></span>`).join('')}<span class=tod>Provar todas<br>(17) ›</span></div>
     <a class=pv-lk>Permitir a câmera ›</a></div>`)}
  if(e==='peca'){
    const L=[['AC1055','R$ 100'],...P.filter(([r])=>r!=='AC1055')], [ref,pr]=L[sel], w=196;
    s.innerHTML='';s.appendChild(st);s.insertAdjacentHTML('beforeend',cab.replace('‹ Início','‹ Céleste')+
    `<img class=arm src="${IM[ref]}" style="left:${ex-w/2}px;top:${ey-w*0.20}px;width:${w}px">
     <div class=pv-chip><i></i>Rosto oval · tamanho ideal</div><div class=pvcmp>Comparar (3) ›</div>
     <div class=folha><div class=lin><h2>Esta e as que combinam</h2><small>6 de 17</small></div>
     <div class=fil>${L.map(([r],i)=>`<span class="${i===sel?'on':''}"><img src="${IM[r]}"></span>`).join('')}<span class=tod>Provar todas<br>(17) ›</span></div>
     <div class=pc><span><b>${nm(ref)}</b> · ${cr(ref)?cr(ref)+' · ':''}${pr}</span><span class=ac><a class=g>Guardada ✓</a><a>Ver a peça ›</a></span></div>
     <div class=rod>${lock}As fotos guardadas ficam só no seu celular e somem ao sair.</div></div>`)}
  if(e==='comparar'){
    const C=[['AC1055','R$ 100','47 · 22 · 145'],['GR3340','R$ 95','54 · 17 · 140'],['AC1050','R$ 40','48 · 21 · 145']];
    s.innerHTML='';s.appendChild(st);s.insertAdjacentHTML('beforeend',
    `<div class=topo><span>‹ Provador</span></div>
     <h2 style="position:absolute;top:80px;left:16px">Comparar</h2>
     <p class=txt style="position:absolute;top:116px;left:16px;font-size:13px;color:#6b5a66">3 guardadas · lente · ponte · haste em mm</p><div class=grd style="padding-top:152px">${C.map(([r,p,m])=>`<figure><img src="${IM['C'+r]}"><figcaption><b>${nm(r)}</b>${cr(r)} · ${p}<br>${m} mm<br><a>Ver a peça ›</a> &nbsp; <span>Tirar</span></figcaption></figure>`).join('')}</div>
     <div class=rod style="position:absolute;left:16px;bottom:24px">${lock}As fotos ficam só no seu celular e somem ao sair.</div>`)}
  if(e==='galeria'){
    const C=[['AC1055','R$ 100','47 · 22 · 145'],['GR3340','R$ 95','54 · 17 · 140'],['AC1050','R$ 40','48 · 21 · 145']], [r,p,m]=C[sel];
    s.innerHTML='';s.appendChild(st);s.insertAdjacentHTML('beforeend',
    `<div class=gal><div class=pv-tr>${C.map(([x])=>`<img src="${IM['C'+x]}">`).join('')}</div>
     <div class=pv-tp><span>‹ Comparar</span><span>${sel+1} de ${C.length}</span></div>
     <div class=pv-bx><div class=ln><span><b>${nm(r)}</b><small>${cr(r)} · ${p} · ${m} mm</small></span><a>Ver a peça ›</a></div>
     <div class=mi>${C.map(([x],i)=>`<img class="${i===sel?'on':''}" src="${IM['C'+x]}">`).join('')}</div></div></div>`);
    const t=s.querySelector('.pv-tr');t.scrollLeft=sel*t.clientWidth}
  if(e==='grau'){
    const w=196, cores=[['Rosa','#e6b7bd'],['Ônix','#2a2627'],['Âmbar','#8a5a33']];
    s.innerHTML='';s.appendChild(st);s.insertAdjacentHTML('beforeend',cab.replace('‹ Início','‹ Céleste')+
    `<img class=arm src="${IM['AC1055']}" style="left:${ex-w/2}px;top:${ey-w*0.20}px;width:${w}px">
     <div class=pv-chip><i></i>Rosto oval · tamanho ideal</div><div class=pvcmp>Comparar (2) ›</div>
     <div class=folha style="top:500px"><div class=lin><h2>Céleste · R$ 100</h2><a style="color:#943d6f;font:500 15px Inter">Ver a peça ›</a></div>
     <div class=pv-sec><div class=pv-dl>Cor<b>Rosé</b></div><div class=pv-cores>${cores.map(([n,c],i)=>`<i class="${i===0?'on':''}" style="background:${c}"></i>`).join('')}</div></div>
     <div class=pv-sec><div class=pv-dl>Grau<b>+1,50</b></div><div class=pv-gr>${['+1,00','+1,50','+2,00','+2,50','+3,00','+3,50'].map((g,i)=>`<span class="${i===1?'on':''}">${g}</span>`).join('')}</div></div>
     <div class=pc style="margin-top:16px"><span class=ac><a class=g>Guardada ✓ · Rosé · +1,50</a></span></div>
     <div class=rod>${lock}As fotos guardadas ficam só no seu celular e somem ao sair.</div></div>`)}
  if(e==='provando'){
    const [ref,pr]=P[sel], w=196;
    s.innerHTML='';s.appendChild(st);s.insertAdjacentHTML('beforeend',cab+
    `<img class=arm src="${IM[ref]}" style="left:${ex-w/2}px;top:${ey-w*0.20}px;width:${w}px">
     <div class=pv-chip><i></i>Rosto oval · tamanho ideal</div>
     <div class=folha><div class=lin><h2>Combinam com você</h2><small>6 de 17</small></div>
     <div class=fil>${P.map(([r],i)=>`<span class="${i===sel?'on':''}"><img src="${IM[r]}"></span>`).join('')}<span class=tod>Provar todas<br>(17) ›</span></div>
     <div class=pc><span><b>${nm(ref)}</b> · ${cr(ref)?cr(ref)+' · ':''}${pr}</span><a>Ver a peça ›</a></div>
     <div class=rod>${lock}A imagem fica só no seu celular. Nada é enviado.</div></div>`)}
  const f=s.querySelector('.fil');if(f&&window.__desl)f.scrollLeft=window.__desl;
};return 'ok'})()"""
out=JS.replace('__IM__',json.dumps(IM)).replace('__P__',json.dumps(P)).replace('__T__',json.dumps(T)).replace('__NM__',json.dumps(NOME)).replace('__R__',ROSTO).replace('__CSS__',CSS)
open(os.path.join(AQ,'provador.js'),'w').write(out); print(len(out)//1024,'KB')
