/* IDEIAS 26b · "Avaliar a compra" (site, depois de ENTREGUE): HOJE = o bloco .opd de hoje (lf-site.js opBloco); PROPOSTA = o mesmo passo no padrão aprovado
   (papel claro, linhas finas, estrelas em tinta, botão cheio vinho profundo 2 px) + a linha "Mostrar meu nome e cidade no site" DESLIGADA por padrão. Prefixo lxav-. */
window.LXAV=(modo,peca)=>{const o=document.createElement('div');o.id='pkok';o.style.cssText='justify-content:flex-start;padding-top:96px';
const hoje=`<div class="opd" data-opref="SL2270"><div class="it"><img src="${peca.foto}" alt=""><div><small>${peca.ds}</small><b>SL2270</b></div></div><div class="opq">O que achou?</div><div class="st">${[1,2,3,4,5].map(k=>`<button type=button class=on>★</button>`).join('')}</div><textarea placeholder="Conte como ficou (opcional)"></textarea><button type=button class=go>Enviar opinião</button><div class=ok>Publica depois de uma revisão rápida.</div></div>`;
const st=document.createElement('style');st.textContent=`
#pkok.lxav{background:#F9F6F5!important;align-items:stretch!important;text-align:left!important;padding:96px 16px 32px!important}
.lxav-v{font:400 15px/1 Inter,sans-serif;color:#2A1F27;min-height:44px;display:flex;align-items:center}
.lxav h2{margin:8px 0 24px;font:400 24px/1.25 Fraunces,serif;color:#2A1F27}
.lxav-pc{display:flex;align-items:center;gap:16px;padding:16px 0;border-top:1px solid #D9CDCA;border-bottom:1px solid #D9CDCA}
.lxav-pc i{flex:none;width:72px;height:54px;background:center/contain no-repeat;mix-blend-mode:multiply}
.lxav-pc b{display:block;font:500 18px/1.2 Fraunces,serif;color:#2A1F27}.lxav-pc small{display:block;margin-top:4px;font:400 13px/1 Inter,sans-serif;color:#72656D}
.lxav-q{margin:32px 0 16px;font:400 15px/1 Inter,sans-serif;color:#2A1F27}
.lxav-st{display:flex;gap:16px}.lxav-st span{font:400 28px/1 Inter,sans-serif;color:#2A1F27}.lxav-st span.off{color:#D9CDCA}
.lxav-tx{margin-top:32px;border-bottom:1px solid #D9CDCA;padding:0 0 8px;font:400 15px/1.5 Inter,sans-serif;color:#2A1F27;min-height:0}
.lxav-tx em{font-style:normal;color:#72656D}
.lxav-sw{display:flex;align-items:center;justify-content:space-between;gap:16px;min-height:56px;padding:16px 0;border-bottom:1px solid #D9CDCA}
.lxav-sw b{display:block;font:500 15px/1.3 Inter,sans-serif;color:#2A1F27}.lxav-sw small{display:block;margin-top:4px;font:400 13px/1.4 Inter,sans-serif;color:#72656D}
.lxav-k{flex:none;position:relative;width:52px;height:30px;border-radius:15px;background:#D9CDCA}.lxav-k::after{content:'';position:absolute;left:3px;top:3px;width:24px;height:24px;border-radius:50%;background:#fff}
.lxav-go{margin-top:32px;height:52px;border-radius:2px;background:#5A2443;color:#fff;font:600 13px/52px Inter,sans-serif;letter-spacing:.12em;text-align:center}
.lxav-ok{margin-top:16px;font:400 13px/1.5 Inter,sans-serif;color:#72656D;text-align:center}.lxav-ok u{color:#2A1F27;text-decoration:underline;text-underline-offset:3px}
.lxav-fim{margin-top:64px;text-align:center}.lxav-fim h2{margin:24px 0 8px}.lxav-fim p{margin:0 auto;max-width:300px;font:400 15px/1.55 Inter,sans-serif;color:#72656D}.lxav-fim p.lxav-s{margin-top:16px;font-size:13px}.lxav-l{display:inline-flex;align-items:center;min-height:44px;margin-top:24px;font:400 15px/1 Inter,sans-serif;color:#5A2443}`;document.head.appendChild(st);
const prop=`<a class=lxav-v>‹ Pedido 7</a><h2>Avaliar a compra</h2><div class=lxav-pc><i style="background-image:url(${peca.foto})"></i><span><b>${peca.nome}</b><small>${peca.cor}</small></span></div>
<div class=lxav-q>O que achou?</div><div class=lxav-st>${[1,2,3,4,5].map(k=>`<span class="${k<=5?'':'off'}">★</span>`).join('')}</div>
<div class=lxav-tx><em>Conte como ficou (opcional)</em></div>
<div class=lxav-go>ENVIAR OPINIÃO</div><div class=lxav-ok>Sua opinião aparece com o primeiro nome, a inicial e a cidade (María G. · Asunción), depois de uma revisão rápida. <u>Termos e privacidade</u></div>`;
const obg=`<a class=lxav-v>‹ Pedido 7</a><div class=lxav-fim><svg viewBox="0 0 48 48" width=48 height=48 aria-hidden=true><circle cx=24 cy=24 r=22.5 fill=none stroke=#2A1F27 stroke-width=1.5 /><path d="M15 24.5l6 6 12-13" fill=none stroke=#2A1F27 stroke-width=1.5 /></svg><h2>Obrigado, María.</h2><p>Ficamos felizes que a Odile tenha encontrado você.</p><p class=lxav-s>Sua opinião aparece na página da peça depois de uma revisão rápida.</p><a class=lxav-l>Voltar ao pedido</a></div>`;
if(modo==2){o.className='lxav';o.innerHTML=obg}else if(modo){o.className='lxav';o.innerHTML=prop}else{o.innerHTML='<div class=pkb style="width:100%;max-width:420px">'+hoje+'</div>'}
document.body.appendChild(o)};
