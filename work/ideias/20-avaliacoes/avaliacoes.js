/* IDEIAS 20 v5 (dono 29/11 14:36: "recomendo o contrário") → o vídeo da peça vem ANTES das avaliações: linhas → vídeo → Avaliações → Você também pode gostar (as avaliações fecham o que é desta peça, logo antes da saída para as outras; sem vídeo, ficam logo depois das linhas).
   IDEIAS 20 v4 (dono 29/11 14:32 "Sim"): SEM o selo "✓ Compra verificada · retirou na loja/delivery" em cada avaliação — só quem comprou consegue avaliar, então o selo em todas não distingue nenhuma; o resumo "N avaliações de quem comprou" diz isso uma vez. Sai também o jeito de entrega (não ajuda a decidir e expõe a cliente).
   IDEIAS 20 v3 (dono 29/11 14:28 "Sim"): SEM as barras 5★…1★ e sem o filtro — com poucas avaliações por peça (os modelos mudam o tempo todo) elas ocupam meia tela para dizer o mesmo que o 4,8; as casas de luxo estudadas mostram só a nota e o número. As notas baixas continuam na lista (mais recentes, qualquer nota).
   IDEIAS 20 v2 (dono 29/11 14:23: "avaliações não tem que ser algo retrátil") → seção SEMPRE à vista, logo depois das linhas da peça,
   com título no estilo dos títulos da página (Fraunces 500 20 px, como "Você também pode gostar"); sem linha ⌄. Avaliação é prova de confiança, não detalhe:
   escondida numa linha, quase ninguém abre. v1 (linha ⌄) superada.
   IDEIAS 20 · Avaliações na página da peça (dono 29/11 14:03 "vamos continuar com as avaliações"; inventário aprovado 14:13 sem a foto da cliente).
   Base: B1 v21 aprovada (luxo/peca-v6.js) — mesmas linhas, mesmas medidas (--rot, 56 px, linha fina), mesmas cores (tinta/cinza/linha, ação #5A2443).
   Fundamentos: seção à vista (dono 14:23) · notas baixas visíveis na lista · nota só com 5+ (Baymard: poucas avaliações com nota alta = desconfiança)
   · lista longa = tela própria com "‹ Lucien" (regra 16) · números de mesma largura (regra 14) · espaços 8/16/24 (L3) · sem dourado (regra 17).
   Avaliações = EXEMPLO (o site não tem nenhuma de verdade). Classes com o prefixo da família: lx-av-. */
(F,E)=>{
const $=(s,r=document)=>r.querySelector(s), $$=(s,r=document)=>[...r.querySelectorAll(s)];
const lx=$('.lx6'); if(!lx||$('.lx-av-sec'))return;
const pouca=F.estado=='poucas'; const n=pouca?3:E.n, itens=pouca?E.itens.slice(0,3):E.itens;
const dist=pouca?[2,1,0,0,0]:E.dist; const media=pouca?null:E.media;
const st=k=>'<span class=lx-est aria-label="'+k+' de 5">'+'★'.repeat(k)+'<em>'+'★'.repeat(5-k)+'</em></span>';
const item=a=>`<div class=lx-av-it><div class=lx-av-top>${st(a.nota)}<time>${a.data}</time></div><div class=lx-av-quem><b>${a.nome}</b> · ${a.cidade}</div>${a.txt?`<p>${a.txt}</p>`:''}</div>`;
const filtro=0;
const barras=()=>media==null?'':`<div class=lx-av-res><b>${String(media).replace('.',',')}</b>${st(Math.round(media))}<span>${n} avaliações de quem comprou</span></div>`;
const lista=(q)=>{let l=itens; if(filtro) l=l.filter(a=>a.nota==filtro); return l.slice(0,q).map(item).join('')};
const css=document.createElement('style'); css.textContent=`
.lx6 .lx-lin small .lx-av-e{color:var(--tinta);margin-right:4px}
.lx6 .lx-lin i.lx-gira{display:inline-block;transform:rotate(180deg)}
.lx-av{padding:0 0 8px;border-bottom:1px solid var(--linha)}
.lx-av-res{display:grid;grid-template-columns:auto 1fr;align-items:baseline;column-gap:8px;row-gap:8px;padding:0 0 16px}
.lx-av-res b{font:500 28px/1 Fraunces,serif;color:var(--tinta);font-variant-numeric:tabular-nums}
.lx-av-res>span:last-child{grid-column:1/-1;font:400 13px/1 Inter,sans-serif;color:var(--cinza)}
.lx-est{font:400 13px/1 Inter,sans-serif;letter-spacing:2px;color:var(--tinta);white-space:nowrap}
.lx-est em{font-style:normal;color:var(--linha)}
.lx-av-it{padding:16px 0;border-top:1px solid var(--linha);display:grid;gap:8px}
.lx-av-top{display:flex;justify-content:space-between;align-items:center}
.lx-av-top time{font:400 13px/1 Inter,sans-serif;color:var(--cinza);font-variant-numeric:tabular-nums}
.lx-av-quem{font:400 13px/1.3 Inter,sans-serif;color:var(--cinza)}
.lx-av-quem b{font-weight:500;color:var(--tinta)}
.lx-av-it p{margin:0;font:400 15px/1.5 Inter,sans-serif;color:var(--tinta)}
.lx-av-sec{margin:48px 0 0;border-bottom:1px solid var(--linha)}
.lx-av-sec h2{font:500 20px/1.2 Fraunces,serif;color:var(--tinta);margin:0 0 16px}
.lx-av-cnt{margin:0 0 16px;font:400 13px/1 Inter,sans-serif;color:var(--cinza)}
.lx6 .lx-av-sec .lx-lin{border-top:1px solid var(--linha);border-bottom:0}
.lx-av-tela{padding:0 0 48px}
.lx-av-tela h1{font:500 28px/1.2 Fraunces,serif;color:var(--tinta);margin:24px 0 16px}
`; document.head.appendChild(css);
const sec=document.createElement('section'); sec.className='lx-av-sec';
sec.innerHTML=`<h2>Avaliações</h2>`+(media==null?`<p class=lx-av-cnt>${n} avaliações de quem comprou</p>`:barras())+lista(3)+(n>3?`<div class=lx-lin>Ver todas as ${n}<i>›</i></div>`:'');
($('.lx-video',lx)||$('.lx-linhas',lx)).after(sec);
if(F.estado=='todas'){
  /* tela própria: o mesmo lugar da página, com "‹ Lucien" e um título (regra 16) */
  const pgm=$('.scrim.pg .pgm'); [...pgm.children].forEach(c=>{if(!c.classList.contains('pgbar')&&!c.matches('header,.hdr'))c.style.display='none'});
  $$('.lx-barra').forEach(e=>e.style.display='none');
  const bk=$('.scrim.pg .pgback'); if(bk){const w=document.createTreeWalker(bk,NodeFilter.SHOW_TEXT);let t,k=0;while(t=w.nextNode()){if(t.parentNode.closest('svg'))continue;if(t.textContent.trim()){t.textContent=k++?'':' '+F.nome}}}
  const tl=document.createElement('div'); tl.className='lx6 lx-av-tela'; tl.innerHTML=`<h1>Avaliações</h1>${barras()}${itens.map(item).join('')}`;
  pgm.appendChild(tl); pgm.scrollTop=0}
// medidas para o comparador: altura das linhas tocáveis
window.__avMedidas={toques:$$('.lx-av-sec .lx-lin').map(e=>Math.round(e.getBoundingClientRect().height))};
}
