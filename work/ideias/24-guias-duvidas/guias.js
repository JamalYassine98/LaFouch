/* IDEIAS 24 · Guias e dúvidas — PROPOSTA sobre as telas reais (mapa de 15 pontos, 30/11). Prefixo lxg-.
   Base: topo aprovado (B1), papel #F4EEEC para ler, "‹ voltar" em tinta 15, títulos Fraunces 24/20, texto Inter 15,
   linhas finas (#D9CDCA), ⌄ = ler no lugar / › = ir a outro lugar (regra 16), uma seta só girada 180° (achado v1 das avaliações). */
window.LXG=(()=>{
const st=document.createElement('style');st.textContent=`
.ajw .ajbk{color:#2A1F27!important;font:400 15px/1 Inter,sans-serif!important;text-decoration:none!important}
.ajw>h2{font:400 24px/1.25 Fraunces,serif!important;color:#2A1F27!important;margin:16px 0 24px!important}
.lxg-q{border-bottom:1px solid #D9CDCA}
.lxg-q button{all:unset;box-sizing:border-box;display:flex;align-items:center;justify-content:space-between;gap:16px;width:100%;min-height:56px;cursor:pointer}
.lxg-q button b{font:500 15px/1.35 Inter,sans-serif;color:#2A1F27}
.lxg-q svg{flex:none;width:16px;height:16px;transition:transform .7s cubic-bezier(.165,.84,.44,1)}
.lxg-q.on svg{transform:rotate(180deg)}
.lxg-q .r{display:none;padding:0 32px 16px 0;font:400 15px/1.5 Inter,sans-serif;color:#72656D}
.lxg-q.on .r{display:block}
.lxg-q .r a{display:inline-block;margin-top:8px;color:#5A2443;font:400 15px/1 Inter,sans-serif;text-decoration:none}
.ajw .hgu.ajg{display:block!important;gap:0!important}
.ajw .hgu.ajg>button{all:unset;box-sizing:border-box;display:grid!important;grid-template-columns:72px minmax(0,1fr) auto!important;align-items:center;column-gap:16px;width:100%;padding:16px 0;border-bottom:1px solid #D9CDCA;background:none!important;box-shadow:none!important;border-radius:0!important;cursor:pointer}
.ajw .hgu.ajg>button:first-child{border-top:1px solid #D9CDCA}
.ajw .hgu.ajg .gi{width:72px!important;height:72px!important;background:#E9DFDC!important;border-radius:0!important;display:flex;align-items:center;justify-content:center;overflow:hidden}
.ajw .hgu.ajg .gi img{width:86%!important;height:auto!important;object-fit:contain!important;background:none!important}
.ajw .hgu.ajg .gt{display:block!important;padding:0!important;margin:0!important;width:auto!important;min-width:0;background:none!important;text-align:left!important}
.ajw .hgu.ajg .gt small{display:none!important}
.ajw .hgu.ajg .gt b{display:block;font:400 18px/1.3 Fraunces,serif!important;color:#2A1F27!important}
.ajw .hgu.ajg .gt em{display:block;margin-top:4px;font:400 13px/1.3 Inter,sans-serif!important;font-style:normal!important;color:#72656D!important}
.ajw .hgu.ajg .gi{grid-column:1;grid-row:1}.ajw .hgu.ajg .gt{grid-column:2;grid-row:1}.ajw .hgu.ajg .lxg-s{grid-column:3;grid-row:1;font:400 20px/1 Inter,sans-serif;color:#2A1F27}
.lxg-pg.scrim{background:#F4EEEC!important;backdrop-filter:none!important;align-items:flex-start!important;justify-content:stretch!important;padding:0!important}
.lxg-pg .modal.guia{width:100%!important;max-width:none!important;max-height:none!important;height:100%!important;border-radius:0!important;box-shadow:none!important;background:#F4EEEC!important;margin:0!important;overflow:auto!important}
.lxg-pg .det{padding:16px 16px 96px!important}
.lxg-pg .x{display:none!important}
.lxg-pg .glb{display:none!important}
.lxg-pg .lxg-v{display:inline-flex;align-items:center;min-height:44px;color:#2A1F27;font:400 15px/1 Inter,sans-serif;text-decoration:none}
.lxg-pg h1{font:400 24px/1.25 Fraunces,serif!important;color:#2A1F27!important;margin:8px 0 16px!important}
.lxg-pg h2{font:400 20px/1.3 Fraunces,serif!important;color:#2A1F27!important;margin:32px 0 8px!important}
.lxg-pg p{font:400 15px/1.55 Inter,sans-serif!important;color:#2A1F27!important;margin:0!important}
.lxg-pg .gbx{background:none!important;border:1px solid #2A1F27!important;border-radius:0!important;padding:24px!important;margin-top:32px!important;box-shadow:none!important}
.lxg-pg .gbx b{display:block;font:400 20px/1.3 Fraunces,serif!important;color:#2A1F27!important;margin-bottom:8px}
.lxg-pg .gbx small{display:block;font:400 15px/1.55 Inter,sans-serif!important;color:#2A1F27!important}
`;document.head.appendChild(st);
const SETA='<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M3 6l5 5 5-5" fill="none" stroke="#72656D" stroke-width="1.5"/></svg>';
const txt=s=>s.replace(/\bno carrinho\b/g,'na sacola').replace(/\bcarrinho\b/g,'sacola').replace(/teste de leitura com o Mochi/gi,'Teste de leitura');
return {
 duvidas(){const w=document.querySelector('[data-ajpg=duvidas] .ajtx');[...w.children].forEach((p,i)=>{const b=p.querySelector('b'),a=p.querySelector('a');const q=b.textContent;b.remove();if(a)a.remove();
   const r=txt(p.textContent.trim());const d=document.createElement('div');d.className='lxg-q'+(i==0?' on':'');
   d.innerHTML='<button aria-expanded="'+(i==0)+'"><b>'+q+'</b>'+SETA+'</button><div class=r>'+r+(a?'<br><a>Fazer o Teste de leitura ›</a>':'')+'</div>';p.replaceWith(d)})},
 dicas(){const g=document.querySelector('[data-ajpg=dicas] .hgu');[...g.children].forEach(bt=>{const s=document.createElement('span');s.className='lxg-s';s.textContent='›';bt.appendChild(s)});
   const r=g.querySelector('[data-gpan=rosto] .gsub');if(r)r.textContent='Prove na câmera do celular';},
 guia(alto){const sc=[...document.querySelectorAll('.scrim')].find(e=>e.querySelector('.modal.guia'));sc.classList.add('lxg-pg');sc.style.top=alto+'px';
   const det=sc.querySelector('.det');const v=document.createElement('a');v.className='lxg-v';v.textContent='‹ Dicas e cuidados';det.prepend(v);
   det.querySelectorAll('p').forEach(p=>p.innerHTML=p.innerHTML.replace(/([+])(\d)\.(\d\d)/g,'$1$2,$3'));}
}})();
