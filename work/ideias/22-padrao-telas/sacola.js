/* IDEIAS 22 · SACOLA → ENTREGA → PAGAMENTO no padrão (dono 29/11 17:00 "vamos às suas propostas"; mapa: inventario-sacola.jpg).
   Base = aprovados: 08m (sacola/conta sem caixa, título Fraunces 28, linha de peça padrão, botão principal no vinho), "carrinho" → "sacola" (B1 29/11),
   regra 15 (campos em linhas finas; 2–3 opções = escolha de dois lados), regra 16 ("‹ etapa anterior"), fundos (usar = papel claro #F9F6F5),
   cinza #72656D, vinho profundo #5A2443, botão cheio B1 (caixa alta 13 / .12em, quase reto, 56 px). PIX: símbolo em PRETO monocromático
   (manual da marca Pix: no e-commerce só verde Pix ou preto, sem mudar a cor nem pôr efeito; mínimo 24 px) — no esboço, o desenho de hoje pintado de preto.
   Classes com o prefixo da família: lxs-. Só pinta; a lógica (preço, passos) é a do site. */
(()=>{if(window.__lxs)return;window.__lxs=1;
const P='.scrim.pg:has(.cartp)';
const st=document.createElement('style');st.textContent=`
${P}{background:#F9F6F5!important}
${P} .panel.cartp{background:transparent!important;box-shadow:none!important}
${P} .cph h2{font:400 28px/1.2 Fraunces,serif!important;color:#2A1F27!important}
${P} .cph .cn{font:400 15px/1 Inter,sans-serif!important;color:#72656D!important}
${P} .cfx,${P} .cfx *{color:#5A2443!important;font:400 15px/1 Inter,sans-serif!important}
${P} .stp{gap:8px!important}
${P} .stp b{display:none!important}
${P} .stp span{font:400 13px/1 Inter,sans-serif!important;color:#72656D!important;background:none!important;border:0!important;padding:0!important}
${P} .stp span.on{color:#2A1F27!important}
${P} .stp i{color:#72656D!important;font-style:normal!important}
${P} .ci{background:transparent!important;border:0!important;border-bottom:1px solid #e0d5d2!important;border-radius:0!important;box-shadow:none!important;padding:16px 0!important}
${P} .cimg,${P} .ci img{background:transparent!important}
${P} .ci img{mix-blend-mode:multiply}
${P} .cit small{display:none!important}
${P} .cit b{font:400 17px/1.2 Fraunces,serif!important;color:#2A1F27!important}
${P} .cit .pu{font:400 13px/1.3 Inter,sans-serif!important;color:#72656D!important}
${P} .cif{border:0!important}
${P} .cia,${P} .cia *{border-color:#e0d5d2!important;background:transparent!important;color:#2A1F27!important;font-weight:400!important}
${P} .cis,${P} .cis *{color:#2A1F27!important;font:400 15px/1.3 Inter,sans-serif!important;letter-spacing:0!important;text-transform:none!important}
${P} .cis small{display:none!important}
${P} .crm{background:transparent!important;width:auto!important}
${P} .crm .crx{font-size:0!important}
${P} .crm .crx::after{content:"Remover";font:400 13px/1 Inter,sans-serif;color:#72656D}
${P} .cs{background:#F9F6F5!important;border:0!important;border-top:1px solid #e0d5d2!important;box-shadow:none!important;border-radius:0!important}
${P} .cs-t span{font:400 15px/1 Inter,sans-serif!important;color:#72656D!important}
${P} .cs-t b{font:400 17px/1 Inter,sans-serif!important;color:#2A1F27!important}
${P} .cs-b{background:#5A2443!important;border:0!important;border-radius:2px!important;height:56px!important;font:500 13px/1 Inter,sans-serif!important;letter-spacing:.12em!important;text-transform:uppercase!important;color:#fff!important;box-shadow:none!important}
${P} .cs-c{color:#5A2443!important;font:400 15px/1 Inter,sans-serif!important}
${P} .note{background:transparent!important;border:0!important;padding:8px 0 16px!important;box-shadow:none!important}
${P} .note b,${P} .cfa h3{font:400 20px/1.2 Fraunces,serif!important;color:#2A1F27!important}
${P} .cfl{font:500 13px/1 Inter,sans-serif!important;letter-spacing:.12em!important;text-transform:uppercase!important;color:#72656D!important;margin-top:24px!important}
${P} .cfo{background:transparent!important;border:0!important;border-bottom:1px solid #e0d5d2!important;border-radius:0!important;box-shadow:none!important;padding:16px 32px 16px 0!important;position:relative}
${P} .cfo.on::after{content:"✓";position:absolute;right:4px;top:50%;transform:translateY(-50%);font:400 17px/1 Inter,sans-serif;color:#2A1F27}
${P} .cfo .cki{background:transparent!important;border:0!important;box-shadow:none!important}
${P} .cfo .cki svg{color:#2A1F27!important}
${P} .cfo.lxs-pix .cki svg,${P} .cfo.lxs-pix .cki svg *{fill:#000!important;color:#000!important;stroke:none}
${P} .cfo b{font:400 15px/1.3 Inter,sans-serif!important;color:#2A1F27!important}
${P} .cfo small,${P} .cfo i{font:400 13px/1.3 Inter,sans-serif!important;color:#72656D!important;font-style:normal!important}
${P} .cfa small{font:500 13px/1 Inter,sans-serif!important;letter-spacing:.12em!important;text-transform:uppercase!important;color:#72656D!important}
${P} .cfe,${P} .cfe *{color:#5A2443!important}
${P} .cfc{background:transparent!important;border:0!important;box-shadow:none!important;padding:0!important}
${P} .field{background:transparent!important;border:0!important;border-bottom:1px solid #2A1F27!important;border-radius:0!important;box-shadow:none!important;padding-left:0!important}
${P} .cfh{color:#72656D!important}
${P} .lxs-seg button.cfo{grid-template-columns:1fr!important;justify-items:center!important;padding:0!important;text-align:center!important;justify-content:center!important}
${P} .lxs-seg button.cfo b{margin:0!important;padding:0!important;width:100%!important;text-align:center!important;justify-self:center!important;grid-column:1/-1!important;grid-row:1!important}
html:has(.cartp) .lfat,html:has(.cartp) a.wa{display:none!important} /* na sacola e no pagamento a esfera sai: foco na compra e o botão principal fica livre (a esfera cobria o botão) */
.lxs-seg{display:grid;grid-template-columns:1fr 1fr;border:1px solid #2A1F27;border-radius:2px;height:48px;margin:0 0 8px}
${P} .lxs-seg button{margin:0!important;width:100%!important;min-height:0!important;box-sizing:border-box;background:transparent!important;border:0!important;border-radius:0!important;padding:0!important;display:grid!important;place-items:center;height:46px;box-shadow:none!important}
${P} .lxs-seg button::after{display:none!important}
${P} .lxs-seg button .cki,${P} .lxs-seg button small{display:none!important}
${P} .lxs-seg button b{font:400 15px/1 Inter,sans-serif!important;color:#2A1F27!important;white-space:nowrap}
${P} .lxs-seg button.on{background:#2A1F27!important}
${P} .lxs-seg button.on b{color:#F9F6F5!important}
.lxs-exp{font:400 13px/1.4 Inter,sans-serif;color:#72656D;margin:0 0 8px}
`;document.head.appendChild(st);
const pinta=()=>{const L=document.querySelector(P);if(!L)return;
  const h=L.querySelector('.cph h2');if(h){const t=[...h.childNodes].find(n=>n.nodeType==3&&/carrinho/i.test(n.textContent));if(t)t.textContent='Sua sacola ';const cn=h.querySelector('.cn');if(cn&&/item/.test(cn.textContent))cn.textContent=cn.textContent.replace(/itens?/,m=>m=='item'?'peça':'peças')}
  L.querySelectorAll('.stp span').forEach(s=>s.childNodes.forEach(n=>{if(n.nodeType==3&&/Carrinho/.test(n.textContent))n.textContent=n.textContent.replace('Carrinho','Sacola')}));
  L.querySelectorAll('.cfx span').forEach(s=>{if(/Voltar ao carrinho/.test(s.textContent))s.textContent='Sacola';else if(/Voltar à entrega/.test(s.textContent))s.textContent='Entrega'});
  L.querySelectorAll('.ci').forEach(c=>{if(c.dataset.lxs)return;c.dataset.lxs=1;const b=c.querySelector('.cit b'),pu=c.querySelector('.cit .pu');if(b&&/quadrado|SL2290/.test(b.textContent+c.textContent)){b.textContent='Lucien';if(pu)pu.textContent='Âmbar · SL2290'}});
  L.querySelectorAll('.cs-b').forEach(b=>{if(/^Forma de pagamento$/.test(b.textContent.trim()))b.textContent='Escolher o pagamento'});
  const cl=L.querySelector('.cl');if(cl&&!cl.querySelector('.lxs-seg')){const ops=[...cl.querySelectorAll(':scope > .cfo')].filter(o=>/Retirar na loja|^\s*Delivery/.test(o.querySelector('b')?.textContent||''));
    if(ops.length==2){const s=document.createElement('div');s.className='lxs-seg';ops[0].before(s);s.append(ops[0],ops[1]);const on=ops.find(o=>o.classList.contains('on'));const e=document.createElement('p');e.className='lxs-exp';e.textContent=on?on.querySelector('small').textContent:'';s.after(e)}}
  L.querySelectorAll('.cfo').forEach(o=>{if(/^PIX/.test(o.querySelector('b')?.textContent||''))o.classList.add('lxs-pix')});
};
let ag=0;const mo=new MutationObserver(()=>{if(ag)return;ag=requestAnimationFrame(()=>{ag=0;mo.disconnect();try{pinta()}finally{mo.observe(document.body,{childList:true,subtree:true})}})});
pinta();mo.observe(document.body,{childList:true,subtree:true}); /* pinta sem se re-disparar (a pintura também muda o DOM) */
})()
