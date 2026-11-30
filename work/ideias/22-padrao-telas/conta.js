/* IDEIAS 22 · MINHA CONTA no padrão (dono 29/11 18:44 "vamos às suas propostas"; mapa: inventario-conta.jpg).
   Base = aprovados: 08m (sem caixa por fora, "Minha conta" Fraunces 28, abas da vitrine com traço vinho, campos em linhas finas, botão principal no vinho,
   secundário como link, pedidos em linhas), regra 15 (tela vazia = ícone + frase + explicação; confirmação com "Voltar"), regra 16 ("+" em texto),
   regra 17 (vermelho = perigo; estados iguais), fundos (usar = papel claro), cinza #72656D, camadas que descem do topo (no site; no esboço a conta é
   mostrada já aberta). Classes com o prefixo da família: lxa-. */
(()=>{if(window.__lxa)return;window.__lxa=1;
const P='.scrim.acc';
const st=document.createElement('style');st.textContent=`
${P},${P} .panel{background:#F9F6F5!important}
${P} .panel{border:0!important;box-shadow:none!important;border-radius:0!important}
${P} h2{font:400 28px/1.2 Fraunces,serif!important;color:#2A1F27!important}
${P} .mcnm{font:400 15px/1.3 Inter,sans-serif!important;color:#72656D!important}
${P} .mct{background:transparent!important;border:0!important;border-bottom:1px solid #e0d5d2!important;border-radius:0!important;box-shadow:none!important;padding:0!important;gap:24px!important;justify-content:flex-start!important}
${P} .mct .lfP,${P} .mct .lfPt{display:none!important}
${P} .mct>button{background:transparent!important;color:#72656D!important;font:400 15px/1 Inter,sans-serif!important;border-radius:0!important;padding:0 0 12px!important;box-shadow:none!important;flex:0 0 auto!important;width:auto!important}
${P} .mct>button.on{color:#2A1F27!important;box-shadow:inset 0 -1px 0 #5A2443!important}
${P} .cfl{font:400 13px/1 Inter,sans-serif!important;color:#72656D!important;text-transform:none!important;letter-spacing:0!important}
${P} .field{background:transparent!important;border:0!important;border-bottom:1px solid #2A1F27!important;border-radius:0!important;box-shadow:none!important;padding-left:0!important}
${P} .note{background:transparent!important;border:0!important;box-shadow:none!important;padding:8px 0 0!important;font:400 13px/1.4 Inter,sans-serif!important;color:#72656D!important}
${P} .btn.w{background:#5A2443!important;border:0!important;border-radius:2px!important;height:44px!important;font:500 12px/1 Inter,sans-serif!important;letter-spacing:.12em!important;text-transform:uppercase!important;color:#fff!important;box-shadow:none!important}
${P} #gcard{background:transparent!important;border:0!important;border-top:1px solid #e0d5d2!important;border-bottom:0!important;border-radius:0!important;box-shadow:none!important;padding:16px 0 4px!important;margin:32px 0 0!important}
${P} #gcard .gbd{background:transparent!important}
${P} #gcard b{font:400 15px/1.3 Inter,sans-serif!important;color:#2A1F27!important}
${P} #gcard small{font:400 13px/1.3 Inter,sans-serif!important;color:#72656D!important}
${P} .sesv{margin:0!important;padding:0!important;gap:0!important;border:0!important;margin-left:0!important;width:auto!important}
${P} .sesv+*{margin-top:0!important}
${P} .bsair{background:transparent!important;border:0!important;box-shadow:none!important;color:#5A2443!important;font:400 13px/1 Inter,sans-serif!important;height:32px!important;width:auto!important;align-self:flex-start!important;justify-content:flex-start!important;padding:0!important;margin:0 0 16px var(--lxa-g,32px)!important}
${P} .bsair svg{display:none!important}
${P} .zc{border:0!important;border-top:1px solid #e0d5d2!important;margin-left:0!important;margin-right:0!important;padding-left:0!important;padding-right:0!important;width:auto!important}
${P} .zc p{color:#72656D!important;font:400 13px/1.4 Inter,sans-serif!important}
${P} .bexc,${P} .bexc *{color:#b3261e!important;font-weight:400!important}
${P} .mca{background:transparent!important;border:0!important;border-bottom:1px solid #e0d5d2!important;border-radius:0!important;box-shadow:none!important;padding:16px 0!important}
${P} .mca b{font:400 15px/1.3 Inter,sans-serif!important;color:#2A1F27!important}
${P} .mca small{font:400 13px/1.4 Inter,sans-serif!important;color:#72656D!important}
${P} .mca .mci{border:0!important;background:transparent!important;width:auto!important;padding:0 0 0 16px!important}
${P} .mca .mci svg{display:none!important}
${P} .mca .mci::after{font:400 13px/1 Inter,sans-serif;color:#72656D}
${P} .mca .mci:nth-of-type(1)::after{content:"Editar"}
${P} .mca .mci:nth-of-type(2)::after{content:"Remover"}
${P} .mcadd{background:transparent!important;border:0!important;color:#5A2443!important;font:400 15px/1 Inter,sans-serif!important;height:44px!important;justify-content:flex-start!important;text-align:left!important;padding:0!important}
.lxa-vazio{display:grid;justify-items:center;text-align:center;gap:8px;padding:48px 16px}
.lxa-vazio svg{width:32px;height:32px;color:#2A1F27;margin-bottom:8px}
.lxa-vazio b{font:400 20px/1.2 Fraunces,serif;color:#2A1F27}
.lxa-vazio p{margin:0;font:400 15px/1.5 Inter,sans-serif;color:#72656D}
.lxa-vazio a{margin-top:16px;font:400 15px/1 Inter,sans-serif;color:#5A2443;text-decoration:none}
.lxa-carr{padding:48px 0;text-align:center;font:400 13px/1 Inter,sans-serif;color:#72656D}
${P}.lxa-dir .sesv{position:relative!important}
${P}.lxa-dir #gcard{border-bottom:1px solid #e0d5d2!important;padding:16px 64px 16px 0!important}
${P}.lxa-dir .bsair{position:absolute!important;right:0!important;top:var(--lxa-t,0)!important;margin:0!important;height:44px!important;font-size:15px!important}
${P}.lxa-dir .zc{border-top:0!important}
`;document.head.appendChild(st);
const SAC='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.2"><path d="M5 8h14l-1 12H6L5 8z"/><path d="M9 8V6.5a3 3 0 0 1 6 0V8"/></svg>';
const CAR='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.2"><rect x="3" y="6" width="18" height="12" rx="1.5"/><path d="M3 10h18M7 15h4"/></svg>';
const pinta=()=>{const L=document.querySelector(P);if(!L)return;
  L.querySelectorAll(':scope .panel > .note').forEach(n=>{if(/nenhum pedido/.test(n.textContent)&&!n.dataset.lxa){n.dataset.lxa=1;const d=document.createElement('div');d.className='lxa-vazio';d.innerHTML=SAC+'<b>Você ainda não fez nenhum pedido</b><p>Quando você comprar, seus pedidos aparecem aqui.</p><a>Ver catálogo ›</a>';n.replaceWith(d)}});
  L.querySelectorAll('#mtj .note').forEach(n=>{if(/Carregando/.test(n.textContent)&&!n.dataset.lxa){n.dataset.lxa=1;
    if(window.__lxaSemCartao){const d=document.createElement('div');d.className='lxa-vazio';d.innerHTML=CAR+'<b>Você ainda não tem cartão de desconto</b><p>Quando a La Fouch te der um cartão de desconto, ele aparece aqui e o desconto entra sozinho na hora do pagamento.</p>';n.replaceWith(d)}else n.className='lxa-carr'}});
  const G=L.querySelector('#gcard');
  if(G&&window.__lxaGoogle){const sm=G.querySelector('small');if(sm&&sm.textContent!==window.__lxaGoogle)sm.textContent=window.__lxaGoogle}
  const SV=L.querySelector('.sesv'),BS=L.querySelector('.bsair');
  if(G&&SV&&BS&&window.__lxaSair==='direita'){L.classList.add('lxa-dir');const t=[...BS.childNodes].find(n=>n.nodeType===3&&n.textContent.trim());if(t&&t.textContent!=='Sair')t.textContent='Sair';
    const gr=G.getBoundingClientRect(),sr=SV.getBoundingClientRect();L.style.setProperty('--lxa-t',(gr.top+gr.height/2-sr.top-22)+'px')}
  const g=L.querySelector('#gcard'),gt=g&&g.querySelector('b');if(g&&gt){const o=gt.getBoundingClientRect().left-g.getBoundingClientRect().left;if(o>0)L.style.setProperty('--lxa-g',o+'px')}
  L.querySelectorAll('.bsair').forEach(b=>{if(!b.dataset.lxa){b.dataset.lxa=1}})};
let ag=0;const mo=new MutationObserver(()=>{if(ag)return;ag=requestAnimationFrame(()=>{ag=0;mo.disconnect();try{pinta()}finally{mo.observe(document.body,{childList:true,subtree:true})}})});
pinta();mo.observe(document.body,{childList:true,subtree:true});
})()
