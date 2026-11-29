/* B1 v21 (dono 29/11 12:56: as fotos das sugestões "puxam para fora" e não alinham com os nomes — causa: cada foto tem margem branca e enquadramento diferentes, e a imagem ficava centrada) → a foto é recortada pelo contorno da armação (o que é branco sai) e encosta na margem do nome; no site, isso é feito UMA vez, ao subir a foto */
/* B1 v20 (dono 29/11 12:53: sugestões sem sinal de que dá para arrastar) → as mesmas bolinhas discretas da galeria, uma por bloco de duas armações */
/* B1 v19 (dono 29/11 12:50: vídeo só o que o Semp recomendar preparar; tirar o "Ver todas" das sugestões — arrastar ali mesmo) */
/* B1 v18 (dono 29/11 12:46: "‹ Solar" desalinhado — o alinhamento já combinado no esboço 122: ☰ e a seta do voltar na mesma linha vertical) → a seta do voltar fica sob o ☰ (a mesma grade dos ícones da direita) */
/* B1 v17 (dono 29/11 12:32–12:41) → coração e compartilhar na MESMA coluna dos ícones de cima (coração sob a busca, compartilhar sob a sacola): os quatro formam uma grade; o toque no coração usa a resposta que o site já tem ("Salvo nos favoritos") */
/* B1 v16 (dono 29/11 12:29: Guardar/Compartilhar ainda amontoados) → os dois sobem para a barra da página, à direita do "‹ voltar" (Apple: voltar na ponta de início da barra, Compartilhar na ponta final; ações da página inteira ficam ali). Na peça de grau, Teste de leitura vem primeiro (descobrir o grau → depois provar) */
/* B1 v15 (dono 29/11 12:22: o botão do teste briga com o Adicionar; o provador também é ferramenta; carrinho → sacola; a bolinha do número maior que o ícone) → as FERRAMENTAS juntas (Provador virtual · Teste de leitura), em placas de contorno fino, como a faixa de ferramentas aprovada do início; Guardar e Compartilhar numa linha pequena embaixo; ícone de sacola; número da sacola pequeno e só quando há peça */
/* B1 v14 (dono 29/11 12:17–12:18: o link do teste era miúdo para quem já tem dificuldade de ler; versão escura do logo APROVADA) → Teste de leitura vira botão de contorno na largura toda, 56 px, letra normal 17 px em tinta */
/* B1 v13 (dono 29/11 12:10: bolinhas discretas como na capa; logo claro demais perto do botão; outro nome no lugar de "Combina com"; armações alinhadas, arrastar por blocos; peça de grau sem o Teste de leitura) */
/* B1 v12 (dono 29/11 12:06: bolinhas fora da foto; o logo brigava com os botões tinta) → bolinhas DENTRO da foto, no pé (como as bolinhas dos cartões do site, .dots); o que se toca em VINHO PROFUNDO #5A2443 = o mesmo matiz do logo (326°), só mais escuro: logo e botões da mesma família de cor */
/* B1 v11 (dono 29/11 12:01: sem a legenda; o rosto estava cortado; por que 1/3 e não as bolinhas das outras páginas?) → as MESMAS bolinhas do site (.hdots: 8 px, a aberta vira traço de 22 px — família, regra 13), na cor tinta; galeria quadrada (390 px) para o rosto caber */
/* B1 v10 (dono 29/11 11:57: seletores demais; o botão tinta briga com o vinho do resto) → a galeria só diz "1 / 3" (sem seletor); o vinho fica SÓ no logo (Hermès: a cor da marca vive na peça e no logo, não nos botões); tudo que se toca em tinta */
/* B1 v9 (dono 29/11 11:53: a beirada ficou feia; como volta do 360°?) → sem beirada; embaixo da foto, os nomes das fotos (Peça · No rosto · 360°): mostram que tem mais, onde está e voltam com um toque */
/* classes com o prefixo da família (lx-): o site já usa .leg, .cores etc. e uma regra dele empurrava a legenda 76 px */
/* B1 v8 (dono 29/11 10:49: só o seletor de cores, deslizar a foto com a beirada da próxima, 360° como 3ª foto, botão tinta quase reto) · v7 (dono 29/11 10:42 "Sim": sacola, miniaturas da galeria com legenda, "A peça", 4 linhas, vinho sólido) — página da peça limpa (dono 29/11 10:19: "os botões parecem conflitantes… está poluído… refazer; usar o Lucien").
   Peça de teste: SL2290 (Lucien), dados reais do site (preço, cores, medidas, material); fotos do Semp.
   Princípios (ESTUDO §43): nada em cima da foto · UM botão cheio (COMPRAR) · as outras ações num grupo só, sem caixa ·
   ordem das casas de óculos (foto → nome → preço → cor → comprar) · detalhes em linhas que abrem no lugar · 8/16/24/32/48. */
(F=>{
const $=(s,r=document)=>r.querySelector(s), $$=(s,r=document)=>[...r.querySelectorAll(s)];
const pgm=$('.scrim.pg .pgm'); if(!pgm||$('.lx6'))return;
/* dados reais da página antes de esconder */
const pr=($('.dp .pr')||$('.pr')||{}).textContent||'';
const fotoSite=($('.big img.pf')||{}).src||'';
if(!F.estudio) F.estudio=fotoSite;
const meds=$$('.med').map(m=>[(m.querySelector('span')||{}).textContent,(m.querySelector('b')||{}).firstChild?.textContent]);
const cores=F.cores||$$('.cth button').filter(b=>b.offsetParent).map(b=>({n:b.getAttribute('aria-label'),f:(b.querySelector('.cim')||{}).style?.backgroundImage||''}));
const mat=$$('.chips .bd').map(e=>e.textContent.trim()).filter(t=>!/unissex|feminino|masculino/i.test(t)).join(' · ');
const ICP='<svg viewBox="0 0 28 20" fill="none" stroke="currentColor" stroke-width=".6"><path d="M1 5V1h4.5M23 1h4v4M27 15v4h-4.5M5.5 19H1v-4"/><circle cx="9.7" cy="10.6" r="3.5"/><circle cx="18.3" cy="10.6" r="3.5"/><path d="M13.2 10.2q.8-1.1 1.6 0M4.6 10.2h1.6M21.8 10.2h1.6"/></svg>';
const ICL='<svg viewBox="0 0 28 20" fill="none" stroke="currentColor" stroke-width=".6"><circle cx="9.7" cy="5" r="3.5"/><circle cx="18.3" cy="5" r="3.5"/><path d="M13.2 4.6q.8-1.1 1.6 0M4.6 4.6h1.6M21.8 4.6h1.6M5 12h18M8 15.5h12M11 19h6"/></svg>';
const COR='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor"><path d="M12 19s-7-4.2-7-9.6a3.9 3.9 0 0 1 7-2.4 3.9 3.9 0 0 1 7 2.4c0 5.4-7 9.6-7 9.6z"/></svg>';
const ENV='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor"><circle cx="18" cy="5" r="2.5"/><circle cx="6" cy="12" r="2.5"/><circle cx="18" cy="19" r="2.5"/><path d="M8.2 10.8l7.6-4.4M8.2 13.2l7.6 4.4"/></svg>';
const st=document.createElement('style'); st.textContent=`
.scrim.pg .pgl,.scrim.pg .det,.scrim.pg nav.lfcam{display:none!important}
.lx6{--tinta:#2A1F27;--cinza:#7d6f77;--linha:#e0d5d2;--vinho:#943D6F;--papel:#F4EEEC;--pedra:#E9DFDC;--acao:#5A2443;--rot:500 13px/1 Inter,sans-serif;--tr:.12em;font-family:Inter,sans-serif;color:var(--tinta)}
.lx6 svg *{vector-effect:non-scaling-stroke;stroke-width:1.2px}
/* galeria: nada por cima; desliza; o marcador fica FORA da foto */
.lx6 .lx-gal{display:flex;overflow-x:auto;scroll-snap-type:x mandatory;margin:0 -15px;scrollbar-width:none}
.lx6 .lx-gal::-webkit-scrollbar{display:none}
.lx6 .lx-gal figure{flex:0 0 100%;margin:0;scroll-snap-align:start;height:390px;display:grid;place-items:center;padding:0 24px;box-sizing:border-box}
.lx6 .lx-gal figure.lx-giro{background:var(--pedra);color:var(--cinza);font:400 13px/1.5 Inter,sans-serif;text-align:center}
.lx6 .lx-gal figure.lx-giro b{display:block;font:500 28px/1 Fraunces,serif;color:var(--tinta);margin-bottom:8px}
.lx6 .lx-gal img{width:100%;height:100%;object-fit:contain;mix-blend-mode:multiply}
.lx6 .lx-gal figure.lx-rosto{padding:0}
.lx6 .lx-gal figure.lx-rosto img{object-fit:cover;object-position:50% 30%;mix-blend-mode:normal}
/* as bolinhas do site (as mesmas do destaque do início), centradas embaixo da foto, fora dela */
.lx6 .lx-galw{position:relative}
.lx6 .lx-dots{position:absolute;left:0;right:0;bottom:16px;display:flex;gap:16px;justify-content:center;height:8px;pointer-events:none}
/* a mesma medida das bolinhas da capa aprovada (8 px, 16 entre elas, a aberta 24): discretas, só translúcidas — na foto clara, tinta clarinha; na capa, branco */
.lx6 .lx-dots i{width:8px;height:8px;border-radius:8px;background:rgba(42,31,39,.18)}
.lx6 .lx-dots i.on{width:24px;background:rgba(42,31,39,.5)}
/* nome · frase · preço (com seletor de cor, o nome da cor fica só no rótulo COR; sem seletor, "Cor · preço" como nos cartões aprovados) */
.lx6 h1{font:500 32px/1.1 Fraunces,serif;margin:24px 0 0;letter-spacing:-.01em}
.lx6 .lx-frase{font:400 15px/1.45 Inter,sans-serif;color:var(--cinza);margin:8px 0 0}
.lx6 .lx-cp{font:400 17px/1.3 Inter,sans-serif;margin:16px 0 0;font-variant-numeric:tabular-nums}
/* cor (só quando há 2 ou mais) */
.lx6 .lx-rot{font:var(--rot);letter-spacing:var(--tr);text-transform:uppercase;color:var(--cinza);margin:32px 0 8px}
.lx6 .lx-rot b{font:400 15px/1 Inter,sans-serif;letter-spacing:0;text-transform:none;color:var(--tinta);margin-left:8px}
.lx6 .lx-cores{display:flex;gap:16px}
.lx6 .lx-cores button{width:72px;height:44px;border:0;background:transparent;padding:0;position:relative}
.lx6 .lx-cores span{position:absolute;inset:4px 0;background-size:contain;background-position:center;background-repeat:no-repeat;mix-blend-mode:multiply}
.lx6 .lx-cores button.on::after{content:"";position:absolute;left:0;right:0;bottom:0;height:1px;background:var(--tinta)}
/* grau = linha fina de valores (B1 aprovado) + o Teste de leitura logo abaixo, onde a dúvida nasce (o teste diz o grau) */
.lx6 .lx-graus{display:flex;justify-content:space-between;border-bottom:1px solid var(--linha)}
.lx6 .lx-graus button{height:44px;border:0;background:transparent;padding:0 4px;font:400 15px/1 Inter,sans-serif;color:var(--cinza);position:relative;font-variant-numeric:tabular-nums}
.lx6 .lx-graus button.on{color:var(--tinta);font-weight:500}
.lx6 .lx-graus button.on::after{content:"";position:absolute;left:4px;right:4px;bottom:-1px;height:1px;background:var(--tinta)}
/* UM botão cheio */
/* convenção do luxo: tinta sólida, cantos quase retos (Cartier 0 px, Farfetch preto); o vinho fica no logo e nos detalhes (§36: 10%) */
.lx6 .lx-comprar{display:block;width:100%;height:52px;margin:32px 0 0;border:0;border-radius:2px;color:#fff;background:var(--acao);font:var(--rot);letter-spacing:var(--tr);text-transform:uppercase}
.lx6 .lx-comprar:active{background:#4A1D37}
/* FERRAMENTAS (provar e medir): placas de contorno fino, a mesma família da faixa de ferramentas aprovada do início (ícone de traço + nome); contorno na cor da linha, para não disputar com o botão cheio. Nome em 15 px. */
.lx6 .lx-ferr{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin:16px 0 0}
.lx6 .lx-ferr.um{grid-template-columns:1fr}
.lx6 .lx-ferr button{display:flex;align-items:center;justify-content:center;gap:12px;height:64px;border:1px solid var(--linha);border-radius:2px;background:transparent;padding:0 12px;font:400 15px/1.2 Inter,sans-serif;color:var(--tinta)}
.lx6 .lx-ferr svg{width:28px;height:20px;flex:none;display:block;color:var(--acao)}
/* guardar e compartilhar = ações da PÁGINA: na barra, à direita do voltar, ícones de traço fino com área de toque de 44 px */
.scrim.pg .pgbar{display:flex!important;align-items:center!important}
.lx-barra{margin-left:auto;display:flex;gap:4px;margin-right:-11px}
.lx-barra button{width:44px;height:44px;border:0;background:transparent;display:grid;place-items:center;color:#2A1F27;padding:0}
.lx-barra svg{width:22px;height:22px;display:block}
.lx-barra svg *{stroke-width:1.2px;vector-effect:non-scaling-stroke}
/* as outras ações: um grupo só, iguais, sem caixa (ícone em cima, nome embaixo) */
.lx6 .lx-acoes{display:grid;grid-template-columns:repeat(3,1fr);margin:24px 0 0}
.lx6 .lx-acoes button{height:64px;border:0;background:transparent;display:grid;justify-items:center;align-content:center;gap:8px;color:var(--tinta);font:400 13px/1 Inter,sans-serif;padding:0}
.lx6 .lx-acoes svg{width:24px;height:22px}
/* detalhes em linhas finas que abrem no lugar */
.lx6 .lx-linhas{margin:48px 0 0;border-top:1px solid var(--linha)}
.lx6 .lx-lin{display:flex;align-items:center;justify-content:space-between;height:56px;border-bottom:1px solid var(--linha);font:400 15px/1 Inter,sans-serif}
.lx6 .lx-lin small{font:400 13px/1 Inter,sans-serif;color:var(--cinza);margin-left:auto;margin-right:16px;font-variant-numeric:tabular-nums}
.lx6 .lx-lin i{font-style:normal;color:var(--cinza)}
.lx6 .lx-lin.lx-aberta{border-bottom:0}
.lx6 .lx-txt{font:400 15px/1.5 Inter,sans-serif;margin:0;padding:0 0 16px;border-bottom:1px solid var(--linha)}
/* bolinhas das sugestões: a mesma regra das da galeria (e da capa), uma por bloco de duas */
.lx-relpts{display:flex;gap:16px;justify-content:center;margin:16px 0 0;height:8px}
.lx-relpts i{width:8px;height:8px;border-radius:8px;background:rgba(42,31,39,.18)}
.lx-relpts i.on{width:24px;background:rgba(42,31,39,.5)}
/* vídeo da peça: só quando o Semp recomendar e preparar; sem som, toca só quando aparece, foto parada antes; no site leve fica só a foto */
.lx6 .lx-video{margin:48px -15px 0;aspect-ratio:4/5;background:var(--pedra);display:grid;place-items:center;text-align:center;font:400 13px/1.5 Inter,sans-serif;color:var(--cinza)}
.lx6 .lx-video b{display:block;font:500 20px/1.2 Fraunces,serif;color:var(--tinta);margin-bottom:8px}
.lx6 .lx-video.tem{position:relative;overflow:hidden;display:block}
.lx6 .lx-video.tem img{width:100%;height:100%;object-fit:cover;display:block}
/* o único sinal sobre o vídeo: o som (desligado), no canto SUPERIOR direito (dono 13:20: embaixo a esfera da atendente cobre; Stories/Reels põem o som em cima); tocar liga o som */
.lx6 .lx-video .lx-som{position:absolute;right:16px;top:16px;width:32px;height:32px;border-radius:50%;background:rgba(42,31,39,.28);display:grid;place-items:center;color:#fff}
.lx6 .lx-video .lx-som svg{width:16px;height:16px}
/* mais armações = cartões aprovados do início */
.scrim.pg .rel{margin-top:48px!important;background:var(--papel)!important}
.scrim.pg .relm{background:var(--papel)!important;-webkit-mask-image:none!important;mask-image:none!important}
.scrim.pg .relm::before,.scrim.pg .relm::after,.scrim.pg .rel::before,.scrim.pg .rel::after{display:none!important}
.scrim.pg .navrh{font:500 20px/1.2 Fraunces,serif!important;color:#2A1F27!important}
.scrim.pg .navrh a{display:none!important} /* sem "Ver todas": arrastar ali mesmo (dono 12:50) */
.scrim.pg .relm{display:flex!important;gap:32px!important;overflow-x:auto!important;scroll-snap-type:x mandatory!important;padding:0!important;margin:16px 0 0!important;scrollbar-width:none}
/* duas armações por vez, alinhadas nas margens; arrastar anda de duas em duas (um bloco); 32 entre elas (dono 13:04: estavam coladas) */
.scrim.pg .ri{flex:0 0 calc((100% - 32px)/2)!important;width:auto!important;min-width:0!important;background:transparent!important;border:0!important;box-shadow:none!important;border-radius:0!important;padding:0!important;text-align:left;scroll-snap-align:none}
.scrim.pg .ri:nth-child(odd){scroll-snap-align:start}
.scrim.pg .ri .rth{display:block!important;height:96px!important;width:100%!important}
.scrim.pg .ri .rth img{width:100%!important;height:100%!important;object-fit:contain!important;object-position:left center!important}
.scrim.pg .ri .lux-n,.scrim.pg .ri .lux-c{white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
/* cores nas sugestões = as do cartão aprovado do início (.hsw): anéis de 12 px, 8 entre eles, só com 2 cores ou mais; a linha fica RESERVADA em todo cartão, para a fileira ficar reta */
.scrim.pg .ri .lux-sw{display:flex;gap:8px;height:12px;margin-top:8px}
.scrim.pg .ri .lux-sw i{width:12px;height:12px;border-radius:50%;box-shadow:0 0 0 1px #fff,0 0 0 2px #d9c6d1}
.scrim.pg .ri .rth{background:transparent!important;border-radius:0!important}
.scrim.pg .ri img.pf{mix-blend-mode:multiply}
.scrim.pg .ri small,.scrim.pg .ri>b{display:none!important}
.scrim.pg .ri .lux-n{display:block;font:400 15px/1.3 Inter,sans-serif;color:#2A1F27;margin-top:8px}
.scrim.pg .ri .lux-c{display:block;font:400 13px/1.4 Inter,sans-serif;color:#7d6f77}
/* topo: a sacola (não o carrinho de supermercado), traço fino como os outros ícones; o número é pequeno (16 px) e só aparece quando há peça */
#bagbtn .badge{min-width:16px!important;width:auto!important;height:16px!important;padding:0 4px!important;font:500 10px/16px Inter,sans-serif!important;top:4px!important;right:2px!important;left:auto!important}
#bagbtn .badge.lx-zero{display:none!important}
header svg *,.lxb svg *{stroke-width:1.2px;vector-effect:non-scaling-stroke}
/* logo no vinho profundo, o mesmo do botão: a marca e a ação numa cor só (o desenho do logo vira máscara) */
.logo{background:#5A2443!important;-webkit-mask:var(--logo) center/contain no-repeat;mask:var(--logo) center/contain no-repeat}
/* ambiente: o vinho só no logo; o que se toca em tinta (voltar, ver todas, número da sacola) */
.scrim.pg .pgback,.scrim.pg .pgback *{color:#5A2443!important}
.lxb .badge{background:#5A2443!important}
.scrim.pg footer a,.scrim.pg [class*=foot] a,.scrim.pg [class*=rod] a{color:#5A2443!important;border-color:#5A2443!important;text-decoration-color:#5A2443!important}
`; document.head.appendChild(st);
const corNome=F.cor||cores[0]?.n||'';
const sel=F.sel||0;
const m=meds.map(x=>x[1]).join(' · ');
const s=document.createElement('section'); s.className='lx6';
s.innerHTML=`
<div class=lx-galw><div class=lx-gal><figure><img src="${(F.cores&&F.cores[sel].g)||F.estudio}" alt="${F.nome}, ${corNome}"></figure>${F.rosto?`<figure class=lx-rosto><img src="${F.rosto}" alt="${F.nome} no rosto"></figure>`:''}<figure class=lx-giro><div><b>360°</b>${F.nome} girando devagar, sozinho<br>(fotos do giro: o Semp faz)</div></figure></div>
<div class=lx-dots>${(F.rosto?[0,1,2]:[0,1]).map(i=>`<i class="${(F.galeria||0)==i?'on':''}"></i>`).join('')}</div></div>
<h1>${F.nome}</h1><p class=lx-frase>${F.frase}</p><p class=lx-cp>${cores.length>1?pr:corNome+' · '+pr}</p>
${cores.length>1?`<div class=lx-rot>Cor<b>${cores[sel].n}</b></div><div class=lx-cores>${cores.map((c,i)=>`<button class="${i==sel?'on':''}" aria-label="${c.n}"><span style='background-image:${c.f}'></span></button>`).join('')}</div>`:''}
${F.graus?`<div class=lx-rot>Grau<b>${F.graus[F.grau||1]}</b></div><div class=lx-graus>${F.graus.map((g,i)=>`<button class="${i==(F.grau||1)?'on':''}">${g}</button>`).join('')}</div>`:''}
<button class=lx-comprar>Adicionar à sacola</button>
<div class="lx-ferr${F.graus?'':' um'}">${F.graus?`<button>${ICL}<span>Teste de leitura</span></button>`:''}<button>${ICP}<span>Provador virtual</span></button></div>
<div class=lx-linhas>
 <div class="lx-lin${F.abre=='peca'?' lx-aberta':''}">A peça<i>${F.abre=='peca'?'⌃':'⌄'}</i></div>${F.abre=='peca'?`<p class=lx-txt>${F.historia}</p>`:''}
 <div class=lx-lin>Detalhes e medidas<small>${m} mm</small><i>⌄</i></div>
 <div class=lx-lin>Embalagem e cuidados<i>⌄</i></div>
 <div class=lx-lin>Retirada e troca<i>⌄</i></div>
</div>${F.video?(typeof F.video=='string'?`<div class="lx-video tem"><img src="${F.video}" alt="Vídeo do ${F.nome}"><span class=lx-som><svg viewBox="0 0 24 24" fill="none" stroke="currentColor"><path d="M4 9h4l5-4v14l-5-4H4z"/><path d="M17 9l4 6M21 9l-4 6"/></svg></span></div>`:`<div class=lx-video><div><b>Vídeo da peça</b>só quando o Semp recomendar e preparar<br>sem som · toca quando aparece na tela</div></div>`):''}`;
pgm.prepend(s);
const pb=$('.scrim.pg .pgbar'); if(pb&&!$('.lx-barra')){const d=document.createElement('div');d.className='lx-barra';d.innerHTML=`<button aria-label="Guardar">${COR}</button><button aria-label="Compartilhar">${ENV}</button>`;pb.appendChild(d);
  /* alinhamento: cada ícone da barra exatamente sob o ícone do topo (o centro da busca e o centro da sacola) — uma grade de duas colunas */
  const cx=e=>{const r=e.getBoundingClientRect();return r.left+r.width/2};
  const busca=[...document.querySelectorAll('header button, .lxb, [class*=hdr] button')].find(b=>/busca|pesquis|search/i.test((b.getAttribute('aria-label')||'')+b.id));
  const sac=$('#bagbtn'), pr=pb.getBoundingClientRect();
  if(busca&&sac){pb.style.position='relative';d.style.cssText='position:absolute;top:50%;transform:translateY(-50%);left:0;right:0;height:44px;margin:0';
    const z=pr.width/pb.offsetWidth||1; /* a página da peça tem zoom próprio: converter da tela para a medida dela */
    /* coluna da esquerda: a seta do "‹ voltar" sob o ☰ (esboço 122) */
    const menu=[...document.querySelectorAll('header button, .lxb, [class*=hdr] button, button')].find(b=>{const r=b.getBoundingClientRect();return r.top<70&&r.left<60&&r.width>20});
    const bk=$('.scrim.pg .pgback'), sv=bk&&bk.querySelector('svg');
    if(menu&&sv){const dx=(cx(menu)-cx(sv))/z; bk.style.setProperty('margin-left',(parseFloat(getComputedStyle(bk).marginLeft)||0)+dx+'px','important')}
    const [h,c]=d.children; h.style.cssText='position:absolute;left:'+((cx(busca)-pr.left)/z-22)+'px'; c.style.cssText='position:absolute;left:'+((cx(sac)-pr.left)/z-22)+'px'}}
const bb=$('#bagbtn'); if(bb){const sv=bb.querySelector('svg'); if(sv) sv.outerHTML='<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" aria-hidden="true"><path d="M5 8h14l-1 12H6L5 8z"/><path d="M9 8V6.5a3 3 0 0 1 6 0V8"/></svg>'; bb.setAttribute('aria-label','Abrir a sacola'); const bd=bb.querySelector('.badge'); if(bd){ if(F.sacola){bd.textContent=F.sacola;bd.classList.remove('lx-zero')} else bd.classList.add('lx-zero') } }
/* ambiente: o que ainda sai na cor do logo dentro da página (links do rodapé) passa para o vinho profundo — o vinho claro fica só no logo */
$$('.scrim.pg a, .scrim.pg button').forEach(e=>{const c=getComputedStyle(e).color;if(c=='rgb(148, 61, 111)'||c=='rgb(141, 58, 105)'){e.style.setProperty('color','#5A2443','important');e.style.setProperty('border-color','#5A2443','important')}});
const nr=$('.navrh'); if(nr&&nr.firstChild&&nr.firstChild.nodeType==3) nr.firstChild.textContent='Você também pode gostar ';
const rm=$('#relm'); if(rm){rm.scrollLeft=0;
  /* recorte pelo contorno: acha a caixa da armação (o que não é fundo claro) e mostra só ela */
  rm.querySelectorAll('.ri img').forEach(im=>{const go=()=>{try{const W=im.naturalWidth,H=im.naturalHeight,c=document.createElement('canvas');c.width=W;c.height=H;const x=c.getContext('2d');x.drawImage(im,0,0);const d=x.getImageData(0,0,W,H).data;let a=W,b=H,e=0,f=0;for(let y=0;y<H;y+=2)for(let X=0;X<W;X+=2){const i=(y*W+X)*4;if(d[i]+d[i+1]+d[i+2]<690){if(X<a)a=X;if(X>e)e=X;if(y<b)b=y;if(y>f)f=y}}if(e>a&&f>b)im.style.objectViewBox=`inset(${b}px ${W-e}px ${H-f}px ${a}px)`}catch(_){}};im.complete?go():im.addEventListener('load',go)});
  /* poucas e escolhidas: 6 armações (3 blocos), sem repetir — o site repete a lista para dar volta */
  const vistos=new Set(); [...rm.querySelectorAll('.ri')].forEach(r=>{const k=r.textContent.trim(); if(vistos.has(k)||vistos.size>=6) r.remove(); else vistos.add(k)}); if(!$('.lx-relpts')){const n=Math.ceil(rm.querySelectorAll('.ri').length/2), q=document.createElement('div'); q.className='lx-relpts'; q.innerHTML=Array.from({length:n},(_,i)=>`<i class="${i?'':'on'}"></i>`).join(''); rm.after(q);
  rm.addEventListener('scroll',()=>{const i=Math.round(rm.scrollLeft/(rm.clientWidth+32));[...q.children].forEach((e,j)=>e.classList.toggle('on',j===i))},{passive:true})}}
const SEMP={AC1055:['Céleste','Rosé'],GR3340:['Bastien','Ônix'],GR3350:['Clémence','Cristal'],SL2250:['Sabine','Ouro'],SL2255:['Marceau','Grafite'],SL2260:['Juliette','Ônix'],AC1050:['Élise','Ametista'],SL2265:['Colette','Pérola'],SL2285:['Rémy','Ônix'],SL2300:['Inès','Conhaque'],SL2290:['Lucien','Âmbar']};
$$('.ri').forEach(r=>{if(r.querySelector('.lux-n'))return;const sm=r.querySelector('small');const code=sm?[...sm.childNodes].filter(n=>n.nodeType==3).map(n=>n.textContent).join('').trim():'';const p=(r.querySelector(':scope>b')||{}).textContent||'';const [n,c]=SEMP[code]||[code,''];
 const a=document.createElement('span');a.className='lux-n';a.textContent=n;const b=document.createElement('span');b.className='lux-c';b.textContent=(c?c+' · ':'')+p;const w=document.createElement('span');w.className='lux-sw';const cs=(F.relCores||{})[code]||[];if(cs.length>1)w.innerHTML=cs.map(x=>`<i style="background:${x}"></i>`).join('');r.append(a,b,w)});
})
