/* IDEIAS 20 · parte C · Avaliações no INÍCIO (ESTUDO §44 proposta 2 + v5 aprovada 29/11 14:46). Um bloco só, depois de "Os mais pedidos":
   só avaliações VERDADEIRAS que o dono marcar "destacar" (app › Site › Avaliações); cada uma ligada à peça; sem estrelas nos cartões;
   sem selo; nada de seção quando não há destaque. Aqui com o texto de EXEMPLO (nunca avaliação inventada no ar). Prefixo lxah-. */
(X=>{const st=document.createElement('style');st.textContent=`
.lxah{padding:48px 0 16px}
.lxah h2{margin:0 16px;font:400 28px/1.2 Fraunces,serif;color:#2A1F27}
.lxah .ah-res{display:flex;align-items:baseline;gap:8px;margin:8px 16px 0}
.lxah .ah-res b{font:500 22px/1 Fraunces,serif;color:#2A1F27;font-variant-numeric:tabular-nums}
.lxah .ah-res span{font:400 13px/1 Inter,sans-serif;color:#72656D}
.lxah .ah-est{font:400 13px/1 Inter,sans-serif;letter-spacing:2px;color:#2A1F27;white-space:nowrap}.lxah .ah-est em{font-style:normal;color:#D9CDCA}
.lxah .ah-tr{display:flex;overflow-x:auto;scroll-snap-type:x mandatory;scrollbar-width:none;margin-top:32px}
.lxah .ah-tr::-webkit-scrollbar{display:none}
.lxah .ah-it{flex:0 0 100%;box-sizing:border-box;padding:0 16px;scroll-snap-align:start;margin:0}
.lxah .ah-top{margin-top:24px;display:flex;justify-content:space-between;align-items:center}
.lxah .ah-top time{font:400 13px/1 Inter,sans-serif;color:#72656D;font-variant-numeric:tabular-nums}
.lxah blockquote{margin:16px 0 0;font:400 15px/1.55 Inter,sans-serif;color:#2A1F27}
.lxah .ah-quem{display:flex;align-items:center;gap:12px;border-top:1px solid #D9CDCA;padding-top:32px}
.lxah .ah-quem i{flex:none;width:40px;height:40px;border-radius:50%;background:#E9DFDC;font:500 15px/40px Fraunces,serif;color:#5A2443;text-align:center;font-style:normal}
.lxah .ah-quem b{display:block;font:500 15px/1.3 Inter,sans-serif;color:#2A1F27}
.lxah .ah-quem small{display:block;font:400 13px/1.3 Inter,sans-serif;color:#72656D}
.lxah .ah-pc{display:flex;align-items:center;gap:12px;margin-top:32px;min-height:56px;border-top:1px solid #D9CDCA;padding:24px 0}
.lxah .ah-pc{text-decoration:none;cursor:pointer}.lxah .ah-pc i{flex:none;width:56px;height:56px;background:transparent center/contain no-repeat}
.lxah .ah-pc span{font:400 15px/1.3 Inter,sans-serif;color:#2A1F27}.lxah .ah-pc span small{display:block;font:400 13px/1.3 Inter,sans-serif;color:#72656D}
.lxah .ah-pc .ah-s{margin-left:auto;font:400 20px/1 Inter,sans-serif;color:#72656D!important}
.lxah .ah-pts{display:flex;justify-content:center;gap:8px;margin-top:16px}
.lxah .ah-pts i{width:8px;height:8px;border-radius:50%;background:#2A1F2733}.lxah .ah-pts i.ah-on{width:16px;border-radius:4px;background:#2A1F2799}
`;document.head.appendChild(st);
const sec=document.createElement('section');sec.className='lxah';
const es=k=>'<span class=ah-est aria-label="'+k+' de 5">'+'★'.repeat(k)+'<em>'+'★'.repeat(5-k)+'</em></span>';
sec.innerHTML='<h2>Quem já usa</h2><div class=ah-tr>'+X.itens.map(x=>`<div class=ah-it><div class=ah-quem><i>${x.nome[0]}</i><span><b>${x.nome}</b><small>${x.cidade}</small></span></div><div class=ah-top>${es(x.nota)}</div><blockquote>“${x.txt}”</blockquote><a class=ah-pc aria-label="Ver ${x.peca}"><i style="background-image:url(${x.foto})"></i><span>${x.peca}<small>${x.cor}</small></span><b class=ah-s>›</b></a></div>`).join('')+'</div><div class=ah-pts>'+X.itens.map((_,i)=>`<i class="${i?'':'ah-on'}"></i>`).join('')+'</div>';
const c=[...document.querySelectorAll('h2')].find(e=>/Como fica no rosto/.test(e.textContent));let r=c;while(r.parentElement&&r.parentElement.id!=='home'&&r.parentElement.tagName!=='MAIN')r=r.parentElement;r.before(sec);return sec.getBoundingClientRect().top+scrollY})
