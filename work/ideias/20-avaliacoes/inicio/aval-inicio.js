/* IDEIAS 20 · parte C · Avaliações no INÍCIO (ESTUDO §44 proposta 2 + v5 aprovada 29/11 14:46). Um bloco só, depois de "Os mais pedidos":
   só avaliações VERDADEIRAS que o dono marcar "destacar" (app › Site › Avaliações); cada uma ligada à peça; sem estrelas nos cartões;
   sem selo; nada de seção quando não há destaque. Aqui com o texto de EXEMPLO (nunca avaliação inventada no ar). Prefixo lxah-. */
(X=>{const st=document.createElement('style');st.textContent=`
.lxah{padding:48px 0 8px}
.lxah h2{margin:0 16px;font:400 28px/1.2 Fraunces,serif;color:#2A1F27}
.lxah .sb{margin:6px 16px 0;font:400 15px/1.4 Inter,sans-serif;color:#72656D}
.lxah .tr{display:flex;overflow-x:auto;scroll-snap-type:x mandatory;scrollbar-width:none;margin-top:24px}
.lxah .tr::-webkit-scrollbar{display:none}
.lxah .it{flex:0 0 100%;box-sizing:border-box;padding:0 16px;scroll-snap-align:start}
.lxah blockquote{margin:0;font:400 22px/1.4 Fraunces,serif;color:#2A1F27}
.lxah .pc{display:flex;align-items:center;gap:12px;margin-top:20px}
.lxah .pc i{flex:none;width:64px;height:64px;background:#E9DFDC center/86% no-repeat}
.lxah .pc b{display:block;font:400 15px/1.4 Inter,sans-serif;color:#2A1F27}
.lxah .pc small{display:block;font:400 13px/1.4 Inter,sans-serif;color:#72656D}
.lxah .pc a{margin-left:auto;font:400 22px Inter,sans-serif;color:#5A2443;text-decoration:none;white-space:nowrap}
.lxah .pts{display:flex;justify-content:center;gap:8px;margin-top:24px}
.lxah .pts i{width:8px;height:8px;border-radius:50%;background:#2A1F2733}.lxah .pts i.on{width:16px;border-radius:4px;background:#2A1F2799}
`;document.head.appendChild(st);
const sec=document.createElement('section');sec.className='lxah';
sec.innerHTML='<h2>Quem já usa</h2><p class=sb>Contado por quem comprou na La Fouch.</p><div class=tr>'+X.itens.map(x=>`<div class=it><blockquote>“${x.txt}”</blockquote><div class=pc><i style="background-image:url(${x.foto})"></i><span><b>${x.nome}</b><small>${x.cidade} · ${x.peca}</small></span><a aria-label="Ver a peça">›</a></div></div>`).join('')+'</div><div class=pts>'+X.itens.map((_,i)=>`<i class="${i?'':'on'}"></i>`).join('')+'</div>';
const c=[...document.querySelectorAll('h2')].find(e=>/Como fica no rosto/.test(e.textContent));let r=c;while(r.parentElement&&r.parentElement.id!=='home'&&r.parentElement.tagName!=='MAIN')r=r.parentElement;r.before(sec);return sec.getBoundingClientRect().top+scrollY})
