/* IDEIAS 25 · PROPOSTA da ordem do Início + os 4 achados, sobre o Início aprovado (atendente.js) com o "Quem já usa" 20c. Prefixo lxo-.
   1 ordem: capa · faixa · PARA CADA USO · Novidades · Lucien · FEMININO|MASCULINO · Os mais pedidos · Como fica no rosto · Quem já usa · lojistas · avisos · rodapé
   2 Para cada uso compacto: 3 fotos lado a lado, a MESMA família do Feminino|Masculino (foto, véu, nome Fraunces com ›), de 735 px para ~210 px
   3 uma peça aparece UMA vez: "Os mais pedidos" pula o que já está acima e completa com os próximos mais pedidos (regra dono 28/11 17:17, agora como lógica)
   4 "Como fica no rosto": nome do Semp + "Cor · preço", como todo cartão de peça
   5 avisos: título "Antes de todo mundo" (não repete "Novidades") */
window.LXO=(D)=>{const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)];const home=$('#home');
const st=document.createElement('style');st.textContent=`
#home .lxo-uso{display:grid!important;grid-template-columns:repeat(3,1fr);gap:8px;height:auto!important}
#home .lxo-uso>a.lfx-ft{width:auto!important;height:auto!important;aspect-ratio:3/4;grid-column:auto!important;grid-row:auto!important}
#home .lxo-uso>a.lfx-ft b{font-size:17px!important;left:12px!important;right:8px!important;bottom:12px!important;white-space:nowrap}`;document.head.appendChild(st);
const bl=re=>[...home.children].find(e=>re.test((e.innerText||'').slice(0,40)));
const gen=$('#home .lfx-gen'), uso=bl(/^Para cada uso/), visto=$('#home .lfx-visto');
const [sNov,sMv]=$$('#home .hsh.hsh1'),[gNov,gMv]=$$('#home .hg');
/* 1 ordem */ gen.before(uso); visto.after(gen);
/* 2 compacto */ const rv=uso.querySelector('.lfx-rev'); rv.classList.add('lxo-uso'); rv.querySelectorAll('b').forEach(b=>{if(!/›/.test(b.textContent))b.textContent=b.textContent.trim()+' ›'});
/* 3 sem repetir: o que já aparece acima (Novidades, Lucien, Quem já usa) não entra em Os mais pedidos */
const usadas=new Set([...gNov.querySelectorAll('.hc[data-open]')].map(c=>c.dataset.open).concat(D.acima));
const base=gNov.children[0];const cart=r=>{const c=base.cloneNode(true),p=D.P[r],n=D.SEMP[r];c.dataset.open=r;c.querySelector('.hci img').src=p.foto;c.querySelector('.lfx-cod').textContent=n[0];c.querySelector('.hp').textContent=n[1]+' · R$ '+Math.round(p.n/1050/5)*5;c.querySelectorAll('.ulin').forEach(u=>u.remove());return c};
gMv.innerHTML='';D.mais.filter(r=>!usadas.has(r)).slice(0,4).forEach(r=>gMv.appendChild(cart(r)));
/* 4 nome do Semp no vídeo */ const mov=$('#home .lfx-mov');[...mov.children].forEach(d=>{const p=d.querySelector('p'),b=p&&p.querySelector('b');if(!b)return;const r=b.textContent.trim(),n=D.SEMP[r];if(!n)return;const pr=(p.textContent.match(/R\$\s?[\d.,]+/)||[''])[0];p.innerHTML='<b>'+n[0]+'</b>'+n[1]+' · '+pr});
/* 5 avisos */ const nw=$('#home .hnews h2'); if(nw) nw.textContent='Antes de todo mundo';
return [...home.children].filter(e=>e.offsetHeight>20).map(e=>(e.querySelector('h2,h1')||{textContent:e.className}).textContent.trim().slice(0,30))};
