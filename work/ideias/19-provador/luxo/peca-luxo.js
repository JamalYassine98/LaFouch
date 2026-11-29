/* Parte B1 do redesenho de luxo — página da peça (dono 29/11 09:45: "vamos a suas ideias").
   Aplica sobre o site aprovado (atendente.js + aprov-peca.js + part3b.js + grau-peca.js) cada FICA/SAI/REFAZ
   do inventário A1. Fundamentos: ESTUDO.md §40. Uma escala só (cor = miniatura da peça na cor, padrão do site; escolhido = traço fino embaixo, em cor e grau): letra 13/15/17 + Fraunces 32 (nome) e 20 (título de seção); só as letras que o site já carrega (Inter 400/500, Fraunces 500);
   espaços 8/16/24/32/48; traço de ícone 1,2 px visível em qualquer tamanho; dois cantos: botão redondo e círculo. */
(()=>{
const $=(s,r=document)=>r.querySelector(s), $$=(s,r=document)=>[...r.querySelectorAll(s)];
const SEMP={AC1055:['Céleste','Rosé'],GR3340:['Bastien','Ônix'],GR3350:['Clémence','Cristal'],SL2250:['Sabine','Ouro'],SL2255:['Marceau','Grafite'],SL2260:['Juliette','Ônix'],AC1050:['Élise','Ametista'],SL2265:['Colette','Pérola'],SL2285:['Rémy','Ônix'],SL2300:['Inès','Conhaque'],GR3345:['Odile','Conhaque'],BR44145:['Lucien','Ouro']};
const st=document.createElement('style'); st.textContent=`
.scrim.pg{--tinta:#2A1F27;--cinza:#7d6f77;--linha:#e0d5d2;--vinho:#943D6F;--papel:#F4EEEC}
.scrim.pg .pgl,.scrim.pg .det,.scrim.pg .rel{font-family:Inter,sans-serif}
/* 3 · foto solta no papel, sem moldura; o fundo branco da foto some no papel */
.scrim.pg .big{background:transparent!important;border:0!important;box-shadow:none!important;border-radius:0!important;margin:0 -15px!important;width:calc(100% + 30px)!important;max-width:none!important}
.scrim.pg .big img.pf{mix-blend-mode:multiply;height:256px!important;width:100%!important;object-fit:cover!important}
.scrim.pg .big{height:auto!important;aspect-ratio:auto!important;min-height:0!important}
.scrim.pg .big::before,.scrim.pg .big::after{display:none!important}
/* 5, 6 · sem aviso de ampliar e sem marca d'água */
.scrim.pg .big .zh{display:none!important}
/* ícones: uma família, traço 1,2 px visível em qualquer tamanho */
.scrim.pg .pgl svg *,.scrim.pg .det svg *{vector-effect:non-scaling-stroke;stroke-width:1.2px!important;stroke-linecap:butt;stroke-linejoin:miter}
.scrim.pg .dmi{display:none!important}
/* favoritar = decisão de compra → ao lado do COMPRAR, botão redondo de contorno (mesma família do Provador virtual) */
.scrim.pg .lux-compra{display:flex;gap:8px;align-items:center}
.scrim.pg .lux-compra .bb.p{flex:1!important;width:auto!important}
.scrim.pg .lux-compra .fav{position:static!important;inset:auto!important;flex:none;width:50px!important;height:50px!important;border-radius:50%!important;border:1px solid var(--vinho)!important;background:transparent!important;box-shadow:none!important;display:grid!important;place-items:center!important;color:var(--vinho)!important;margin:0!important}
.scrim.pg .lux-compra .fav svg{width:22px!important;height:22px!important}
/* serviço da loja, calmo, logo abaixo da compra */
.scrim.pg .lux-serv{margin:24px 0 0;padding:0;list-style:none}
.scrim.pg .lux-serv li{font:400 15px/1.4 Inter,sans-serif;color:var(--tinta);padding:8px 0}
.scrim.pg .lux-serv li span{display:block;font:400 13px/1.4 Inter,sans-serif;color:var(--cinza)}
/* a peça no rosto (pose de capa do Semp, §21) com legenda de crédito (§28) */
.scrim.pg .lux-rosto{margin:48px -15px 0;height:440px;background:#E9DFDC;display:grid;place-items:center;color:var(--cinza);font:400 13px/1.5 Inter,sans-serif;text-align:center}
.scrim.pg .lux-cred{font:400 13px/1.4 Inter,sans-serif;color:var(--cinza);margin:8px 0 0}
.scrim.pg .lux-cred b{font-weight:500;color:var(--tinta)}
/* compartilhar: secundário, fim da página, linha fina */
.scrim.pg .lux-share{display:flex!important;align-items:center;gap:8px;height:48px;border-bottom:1px solid var(--linha);margin-top:0;font:400 15px/1 Inter,sans-serif;color:var(--tinta)}
.scrim.pg .lux-share button{position:static!important;width:44px!important;height:44px!important;margin:0 0 0 -11px!important;background:transparent!important;border:0!important;box-shadow:none!important;color:var(--tinta)!important;display:grid!important;place-items:center!important}
.scrim.pg .lux-share svg{width:22px!important;height:22px!important}
.scrim.pg .pv-ent svg{width:28px;height:20px}
/* 8 · cor = bolinha da cor real */
.scrim.pg{--rotulo:500 13px/1 Inter,sans-serif;--trilha:.12em}
.scrim.pg .cthl{font:var(--rotulo)!important;letter-spacing:var(--trilha)!important;text-transform:uppercase!important;color:var(--cinza)!important;margin:24px 0 8px!important}
.scrim.pg .cthl b,.scrim.pg .dgr .dl b{font:400 15px/1 Inter,sans-serif!important;letter-spacing:0!important;text-transform:none!important;color:var(--tinta)!important;margin-left:8px}
.scrim.pg .cth{gap:16px!important}
.scrim.pg .cth button{width:72px!important;height:44px!important;border:0!important;background:transparent!important;box-shadow:none!important;padding:0!important;border-radius:0!important;position:relative;display:grid;place-items:center}
.scrim.pg .cth button .cim{inset:0!important;width:100%!important;height:100%!important;background-size:100% auto!important;background-position:center!important;background-repeat:no-repeat!important;mix-blend-mode:multiply;border:0!important;border-radius:0!important;box-shadow:none!important}
.scrim.pg .cth button.on::after{content:"";position:absolute;left:0;right:0;bottom:0;height:1px;background:var(--tinta)}
/* 9 · grau = linha fina de valores */
.scrim.pg .dgr{margin:24px 0 0!important;border:0!important;padding:0!important}
.scrim.pg .dgr .dl{font:var(--rotulo)!important;letter-spacing:var(--trilha)!important;text-transform:uppercase!important;color:var(--cinza)!important}
.scrim.pg .dgr .grr{display:flex!important;justify-content:space-between!important;gap:0!important;overflow:visible!important;margin-top:8px!important;border-bottom:1px solid var(--linha)}
.scrim.pg .dgr .gb{border:0!important;background:transparent!important;box-shadow:none!important;border-radius:0!important;min-width:0!important;height:44px!important;padding:0 4px!important;font:400 15px/1 Inter,sans-serif!important;color:var(--cinza)!important;font-variant-numeric:tabular-nums;position:relative}
.scrim.pg .dgr .gb.on{color:var(--tinta)!important;font-weight:500!important}
.scrim.pg .dgr .gb.on::after{content:"";position:absolute;left:4px;right:4px;bottom:-1px;height:1px;background:var(--tinta)}
/* 10–12 · linha da categoria, nome em Fraunces, preço calmo */
.scrim.pg .det{margin-top:32px!important}
.scrim.pg .dm{font-size:13px!important}
.scrim.pg .dm .ref,.scrim.pg .dm i{display:none!important}
.scrim.pg .dm .lux-cat{font:400 13px/1.4 Inter,sans-serif;color:var(--cinza);flex:1}
.scrim.pg .dh h2{font:500 32px/1.1 Fraunces,serif!important;color:var(--tinta)!important;margin:8px 0 0!important;letter-spacing:-.01em!important}
.scrim.pg .dp{margin-top:8px!important}
.scrim.pg .dp .pr{font:400 17px/1.3 Inter,sans-serif!important;color:var(--tinta)!important;font-variant-numeric:tabular-nums}
.scrim.pg .lux-frase{font:400 17px/1.45 Inter,sans-serif;color:var(--tinta);margin:16px 0 0}
/* 13, 14, 16, 19 · saem */
.scrim.pg .chips,.scrim.pg .pdesc,.scrim.pg .mq,.scrim.pg nav.lfcam{display:none!important}
/* 17 · Comprar: o degradê da identidade fica (o liso foi REPROVADO pelo dono em 13/11 e de novo em 29/11); sai o preço repetido e o ícone */
.scrim.pg .buy{margin:32px 0 0!important;padding:0!important;background:transparent!important;box-shadow:none!important;position:static!important}
.scrim.pg .buyrow{display:block!important}
.scrim.pg .bb.p,.scrim.pg .pv-ent{font:var(--rotulo)!important;letter-spacing:var(--trilha)!important;text-transform:uppercase!important}
.scrim.pg .bb.p{width:100%!important;justify-content:center!important;padding:0 22px!important}
.scrim.pg .bb.p small.bt,.scrim.pg .bb.p em{display:none!important}
/* 15 · medidas em linhas finas */
.scrim.pg .det .dsec{margin:48px 0 0!important}
.scrim.pg .dsl{font:var(--rotulo)!important;letter-spacing:var(--trilha)!important;text-transform:uppercase!important;color:var(--cinza)!important;display:block;margin-bottom:8px}
.scrim.pg .meds{display:block!important}
.scrim.pg .med{display:flex!important;flex-direction:row-reverse!important;justify-content:space-between!important;align-items:baseline!important;background:transparent!important;border:0!important;border-bottom:1px solid var(--linha)!important;box-shadow:none!important;border-radius:0!important;padding:0!important;height:48px;align-items:center!important}
.scrim.pg .med span{font:400 15px/1 Inter,sans-serif!important;letter-spacing:0!important;text-transform:none!important;color:var(--tinta)!important}
.scrim.pg .med b{font:500 17px/1 Fraunces,serif!important;color:var(--tinta)!important;font-variant-numeric:tabular-nums}
.scrim.pg .med b i{font:400 13px/1 Inter,sans-serif!important;font-style:normal!important;color:var(--cinza)!important;margin-left:4px}
/* 18 · mais armações = cartões aprovados do início (sem caixa; nome · cor · preço) */
.scrim.pg .rel{margin-top:48px!important}
.scrim.pg .navrh{font:500 20px/1.2 Fraunces,serif!important;color:var(--tinta)!important}
.scrim.pg .navrh a{font:400 15px/1 Inter,sans-serif!important;color:var(--vinho)!important}
.scrim.pg .ri{background:transparent!important;border:0!important;box-shadow:none!important;border-radius:0!important;padding:0!important;text-align:left}
.scrim.pg .ri .rth{background:transparent!important;border-radius:0!important}
.scrim.pg .relm,.scrim.pg .rel{background:var(--papel)!important;-webkit-mask-image:none!important;mask-image:none!important}
.scrim.pg .ri img.pf{mix-blend-mode:multiply}
.scrim.pg .ri small,.scrim.pg .ri>b{display:none!important}
.scrim.pg .ri .lux-n{display:block;font:400 15px/1.3 Inter,sans-serif;color:var(--tinta);margin-top:8px}
.scrim.pg .ri .lux-c{display:block;font:400 13px/1.4 Inter,sans-serif;color:var(--cinza)}
`; document.head.appendChild(st);
/* 8, 9 · rótulo "Cor  Rosé" e "Grau  +1,50" sem o ponto (a bolinha é a cor que o próprio site já guarda na peça) */
$$('.cthl,.dgr .dl').forEach(l=>[...l.childNodes].forEach(n=>{if(n.nodeType==3)n.textContent=''}));
/* 10 · categoria em frase calma (o código sai) */
const dm=$('.dm'); if(dm&&!$('.lux-cat',dm)){const s=document.createElement('span');s.className='lux-cat';s.textContent='Armação redonda · acetato';dm.prepend(s)}
/* 14 · a frase da peça (Semp; provisória) */
const dp=$('.dp'); if(dp&&!$('.lux-frase')){const p=document.createElement('p');p.className='lux-frase';p.textContent='Leve como um céu de manhã.';dp.after(p)}
/* 17 · Comprar logo depois da frase; medidas descem como detalhe */
const buy=$('.buy'), fr=$('.lux-frase'); if(buy&&fr) fr.after(buy);
/* favoritar ao lado do COMPRAR (NN/g: wishlist fica, em geral, perto do "adicionar") */
const bb=$('.bb.p'), fav=$('.big .fav'); if(bb&&fav&&!$('.lux-compra')){const row=document.createElement('div');row.className='lux-compra';bb.before(row);row.append(bb,fav)}
/* serviço da loja (fatos do projeto; texto a confirmar pelo dono) */
if(buy&&!$('.lux-serv')){const u=document.createElement('ul');u.className='lux-serv';
  u.innerHTML='<li>Vai com estojo, flanela e líquido de limpeza</li><li>Retire na loja<span>Galeria Jebai Center · seg. a sáb., 7h30–15h</span></li><li>Troca na loja, na retirada</li>';buy.after(u)}
/* a peça no rosto + legenda de crédito */
const serv=$('.lux-serv'); if(serv&&!$('.lux-rosto')){const f=document.createElement('div');f.className='lux-rosto';f.innerHTML='Foto da peça no rosto<br>(pose de capa, o Semp faz · §21)';const c=document.createElement('p');c.className='lux-cred';c.innerHTML='Ela usa <b>Céleste</b>, rosé';serv.after(f);f.after(c)}
/* compartilhar no fim, numa linha */
const sh=$('.dmi button[aria-label=Compartilhar]'), meds=$('.det .dsec'); if(sh&&meds&&!$('.lux-share')){const l=document.createElement('div');l.className='lux-share';l.append(sh,document.createTextNode('Compartilhar'));meds.after(l)}
/* 18 · cartões com nome do Semp */
$$('.ri').forEach(r=>{ if(r.querySelector('.lux-n'))return; const sm=r.querySelector('small'); const code=sm?[...sm.childNodes].filter(n=>n.nodeType==3).map(n=>n.textContent).join('').trim():''; const pr=(r.querySelector(':scope>b')?.textContent||'').trim(); const [n,c]=SEMP[code]||[code,''];
  const a=document.createElement('span');a.className='lux-n';a.textContent=n; const b=document.createElement('span');b.className='lux-c';b.textContent=(c?c+' · ':'')+pr; r.append(a,b) });
})();
