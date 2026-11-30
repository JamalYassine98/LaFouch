/* IDEIAS 23 · MOCHI (Descubra o grau), abertura, no padrão (dono 29/11 19:44 "vamos pela sua recomendação"; mapa: inventario-mochi.jpg).
   Base = aprovados: topo, papel claro (usar), botão principal vinho profundo 44 px caixa alta, "‹ voltar" em tinta, ícone de som da família
   (traço fino, sem círculo sobre o papel), sem WhatsApp, cinza #72656D, Fraunces. Classes do site: #gw .gzhd .gzbk .gzmu #gzbal .gzeb h2 #gzav #gzcom. */
(()=>{if(window.__lxm)return;window.__lxm=1;
const st=document.createElement('style');st.textContent=`
#gw{background:#F9F6F5!important}
#gw .gzbk{color:#2A1F27!important;font:400 15px/1 Inter,sans-serif!important}
#gw .gzbk *{color:#2A1F27!important;font-weight:400!important}
#gw .gzbk svg{stroke-width:1.2!important}
#gw .gzmu{background:transparent!important;border:0!important;box-shadow:none!important;color:#2A1F27!important}
#gw .gzmu svg{stroke-width:1.2!important}
#gw .gzbal{background:transparent!important;border:0!important;box-shadow:none!important;border-radius:0!important;padding:4px 0 0!important;margin-left:8px!important;min-height:0!important;font:400 15px/1.5 Inter,sans-serif!important;color:#2A1F27!important}
#gw .gzbal::before,#gw .gzbal::after{display:none!important}
#gw .gzeb{display:none!important}
#gw h2{font:400 24px/1.25 Fraunces,serif!important;color:#2A1F27!important;letter-spacing:0!important}
/* o quadro da Lana = o quadro do consultório (dono 29/11 19:52): fica, no padrão — quadro branco, moldura fina em tinta, cantos retos */
#gw .gzav{background:#fff!important;border:1px solid #2A1F27!important;border-radius:2px!important;box-shadow:none!important;outline:0!important;padding:16px!important;animation:none!important}
#gw .gzav::before,#gw .gzav::after{display:none!important}
#gw .gzav p{background:transparent!important;border-radius:0!important;padding:0!important;margin:0 0 8px!important;font:400 15px/1.5 Inter,sans-serif!important;color:#2A1F27!important}
#gw .gzav p:last-child{margin:0!important}
#gw .gzav b{color:#2A1F27!important;font-weight:500!important}
#gw .gzav p.mu{color:#72656D!important;font-size:15px!important}
#gw .gzgo{background:#5A2443!important;border-radius:2px!important;height:44px!important;padding:0 16px!important;font:500 13px/1 Inter,sans-serif!important;letter-spacing:.12em!important;text-transform:uppercase!important;box-shadow:none!important;margin-top:24px!important}
html:has(#gw) a.wa,html:has(#gw) .lfat{display:none!important}
`;document.head.appendChild(st);
/* sai o pulso do botão: a Mochi apontando já guia */
const an=Element.prototype.animate;Element.prototype.animate=function(k,o){if(this.id==='gzcom'){return an.call(this,[{opacity:1},{opacity:1}],{duration:1})}return an.call(this,k,o)};
/* achado 13 (só no esboço): a fala para em "Antes, um aviso importante." e o aviso diz o resto */
const fala=()=>{const b=document.querySelector('#gzbal'),c=document.querySelector('#gzc');
  /* o espaço da fala acompanha a fala de agora (antes: reservado para 4,6 linhas) */
  if(b&&c){const v=(b.offsetHeight+16)+'px';if(c.style.getPropertyValue('padding-top')!==v)c.style.setProperty('padding-top',v,'important')}
  if(b&&/^Antes, um aviso importante/.test(b.textContent)&&b.textContent!=='Antes, um aviso importante.')b.textContent='Antes, um aviso importante.'};
setInterval(fala,250);
let ag=0;const mo=new MutationObserver(()=>{if(ag)return;ag=requestAnimationFrame(()=>{ag=0;mo.disconnect();try{fala()}finally{mo.observe(document.body,{childList:true,subtree:true,characterData:true})}})});
mo.observe(document.body,{childList:true,subtree:true,characterData:true});
})()
