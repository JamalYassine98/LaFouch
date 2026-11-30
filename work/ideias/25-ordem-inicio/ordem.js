/* IDEIAS 25 · PROPOSTA da ordem do Início + os 4 achados, sobre o Início aprovado (atendente.js) com o "Quem já usa" 20c. Prefixo lxo-.
   1 ordem: capa · faixa · PARA CADA USO · Novidades · Lucien · FEMININO|MASCULINO · Os mais pedidos · Como fica no rosto · Quem já usa · lojistas · avisos · rodapé
   2 Para cada uso compacto: 3 fotos lado a lado, a MESMA família do Feminino|Masculino (foto, véu, nome Fraunces com ›), de 735 px para ~210 px
   3 uma peça aparece UMA vez: "Os mais pedidos" pula o que já está acima e completa com os próximos mais pedidos (regra dono 28/11 17:17, agora como lógica)
   4 "Como fica no rosto": nome do Semp + "Cor · preço", como todo cartão de peça
   5 avisos: título "Antes de todo mundo" (não repete "Novidades") */
window.LXO=(D)=>{const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)];const home=$('#home');
const st=document.createElement('style');st.textContent=`
#home .lfx-rev.lxo-uso{display:grid!important;gap:8px!important;height:auto!important;grid-auto-flow:row!important}
#home .lfx-rev.lxo-uso>a.lfx-ft{width:auto!important;height:auto!important;min-height:0!important;max-height:none!important;margin:0!important;aspect-ratio:auto!important;grid-column:auto!important;grid-row:auto!important;position:relative!important}
#home .lfx-rev.lxo-uso>a.lfx-ft img{position:absolute!important;inset:0!important;width:100%!important;height:100%!important;object-fit:cover!important}
#home .lfx-rev.lxo-uso>a.lfx-ft b{white-space:nowrap}
#home .lfx-rev.lxo-A{grid-template-columns:2fr 1fr!important;grid-template-rows:160px 160px!important}
#home .lfx-rev.lxo-A>a.lfx-ft:first-child{grid-column:1!important;grid-row:1/3!important}
#home .lfx-rev.lxo-A>a.lfx-ft:nth-child(2){grid-column:2!important;grid-row:1!important}
#home .lfx-rev.lxo-A>a.lfx-ft:nth-child(3){grid-column:2!important;grid-row:2!important}
#home .lfx-rev.lxo-B{grid-template-columns:1fr 1fr!important}
#home .lfx-rev.lxo-B>a.lfx-ft:first-child{grid-column:1/3!important;aspect-ratio:16/10!important}
#home .lfx-rev.lxo-B>a.lfx-ft:not(:first-child){aspect-ratio:1/1!important}
#home .lfx-rev.lxo-uso>a.lfx-ft:first-child b{font-size:28px!important}
#home .lfx-rev.lxo-uso>a.lfx-ft:not(:first-child) b{font-size:18px!important;left:12px!important;bottom:12px!important}
`;document.head.appendChild(st);
const bl=re=>[...home.children].find(e=>re.test((e.innerText||'').slice(0,40)));
const gen=$('#home .lfx-gen'), uso=bl(/^Para cada uso/), visto=$('#home .lfx-visto');
const [sNov,sMv]=$$('#home .hsh.hsh1'),[gNov,gMv]=$$('#home .hg');
/* 1 ordem */ gen.before(uso); visto.after(gen);
/* 2b sem flecha no Feminino|Masculino (dono 08:33) */ gen.querySelectorAll('b').forEach(b=>b.textContent=b.textContent.replace(/\s*›\s*$/,''));
/* 2 compacto */ const rv=uso.querySelector('.lfx-rev'); rv.classList.add('lxo-uso','lxo-'+(D.uso||'A'));
/* 3 sem repetir: o que já aparece acima (Novidades, Lucien, Quem já usa) não entra em Os mais pedidos */
const usadas=new Set([...gNov.querySelectorAll('.hc[data-open]')].map(c=>c.dataset.open).concat(D.acima));
const base=gNov.children[0];const cart=r=>{const c=base.cloneNode(true),p=D.P[r],n=D.SEMP[r];c.dataset.open=r;c.querySelector('.hci img').src=p.foto;c.querySelector('.lfx-cod').textContent=n[0];c.querySelector('.hp').textContent=n[1]+' · R$ '+Math.round(p.n/1050/5)*5;c.querySelectorAll('.ulin').forEach(u=>u.remove());return c};
gMv.innerHTML='';D.mais.filter(r=>!usadas.has(r)).slice(0,4).forEach(r=>gMv.appendChild(cart(r)));
/* 4 nome do Semp no vídeo */ const mov=$('#home .lfx-mov');[...mov.children].forEach(d=>{const p=d.querySelector('p'),b=p&&p.querySelector('b');if(!b)return;const r=b.textContent.trim(),n=D.SEMP[r];if(!n)return;const pr=(p.textContent.match(/R\$\s?[\d.,]+/)||[''])[0];p.innerHTML='<b>'+n[0]+'</b>'+n[1]+' · '+pr});
/* 5 avisos */ const nw=$('#home .hnews h2'); if(nw) nw.textContent='Antes de todo mundo';
return [...home.children].filter(e=>e.offsetHeight>20).map(e=>(e.querySelector('h2,h1')||{textContent:e.className}).textContent.trim().slice(0,30))};
