/* IDEIAS 26a · app: Site › Resumo ganha a linha "Avaliações" (no cartão de cima, junto de Estado e Prévia) e a tela nova Site › Avaliações
   (substitui o bloco de avaliações do painel do site, que sai quando tudo estiver no app). Usa as peças do app: ‹ voltar, título, abas, linhas finas, .sw. Prefixo lxaa-. */
window.LXAA={
 resumo(){const c=[...document.querySelectorAll('#v-site *')].find(e=>/Prévia do site/.test(e.textContent)&&e.children.length>=2&&e.offsetHeight<200&&e.offsetHeight>80);const l=c.lastElementChild;const n=l.cloneNode(true);
  const tx=[...n.querySelectorAll('*')].filter(e=>e.children.length==0&&e.textContent.trim());if(tx[0])tx[0].textContent='Avaliações';if(tx[1])tx[1].textContent='1 nova';c.appendChild(n);return c.outerHTML.length},
 tela(D){const v=document.querySelector('#v-ped');const st=document.createElement('style');st.textContent=`
#v-ped .crumb,#v-ped .pl78,#v-ped .buIn,#v-ped .emp,#v-ped .pdList,#v-ped [class*=vazio]{display:none!important}
.lxaa-n{margin:24px 0 8px;font:600 12px/1 inherit;letter-spacing:.14em;text-transform:uppercase;color:var(--mute,#72656D)}
.lxaa-r{padding:16px 0;border-bottom:1px solid var(--line)}
.lxaa-t{display:flex;justify-content:space-between;align-items:center;font-size:13px;color:var(--mute,#72656D)}.lxaa-t b{letter-spacing:2px;color:var(--fg);font-weight:400}
.lxaa-f{margin-top:8px;font-size:15px;line-height:1.5;color:var(--fg)}
.lxaa-q{margin-top:8px;font-size:13px;color:var(--mute,#72656D)}
.lxaa-d{display:flex;justify-content:space-between;align-items:center;gap:16px;margin-top:16px;min-height:44px}
.lxaa-d span{font-size:15px;color:var(--fg)}.lxaa-d small{display:block;margin-top:4px;font-size:13px;color:#9A6B00}
.lxaa-d.no span{color:var(--mute,#72656D)}`;document.head.appendChild(st);
  v.querySelector('h1').textContent='Avaliações';const tb=v.querySelector('#pdTabs');const bs=tb.querySelectorAll('button');bs[0].textContent='No Início · '+D.filter(x=>x.on).length;bs[1].textContent='Todas · '+D.length;bs[2].remove();bs[0].classList.remove('on');bs[1].classList.add('on');const ln=tb.querySelector('.lfLinha');if(ln){ln.style.left=bs[1].offsetLeft+'px';ln.style.width=bs[1].offsetWidth+'px';ln.style.transform='none'}
  const L=document.createElement('div');L.innerHTML='<div class=lxaa-n>'+D.filter(x=>x.on).length+' de 5 no Início</div>'+D.map(x=>`<div class=lxaa-r><div class=lxaa-t><b>${'★'.repeat(x.nota)}<span style="color:var(--line)">${'★'.repeat(5-x.nota)}</span></b><span>${x.data}</span></div><div class=lxaa-f>“${x.txt}”</div><div class=lxaa-q>${x.nome} · ${x.cidade} · ${x.peca}</div><div class="lxaa-d ${x.por?'no':''}"><span>Destacar no Início${x.por?`<small>${x.por}</small>`:''}</span><label class=sw><input type=checkbox ${x.on?'checked':''} ${x.por?'disabled':''}><i></i></label></div></div>`).join('');
  tb.after(L);return 1}};
