/* IDEIAS 20 · parte C · Avaliações no INÍCIO (ESTUDO §44 proposta 2 + v5 aprovada 29/11 14:46). Um bloco só, depois de "Os mais pedidos":
   só avaliações VERDADEIRAS que o dono marcar "destacar" (app › Site › Avaliações); cada uma ligada à peça; sem estrelas nos cartões;
   sem selo; nada de seção quando não há destaque. Aqui com o texto de EXEMPLO (nunca avaliação inventada no ar). Prefixo lxah-. */
(X=>{const st=document.createElement('style');st.textContent=`
.lxah{padding:48px 0 16px}
.lxah h2{margin:0 16px;font:400 28px/1.2 Fraunces,serif;color:#2A1F27}
.lxah .ah-tr{display:flex;overflow-x:auto;scroll-snap-type:x mandatory;scrollbar-width:none;margin-top:24px}
.lxah .ah-tr::-webkit-scrollbar{display:none}
.lxah .ah-it{flex:0 0 100%;box-sizing:border-box;padding:0 16px;scroll-snap-align:start;scroll-snap-stop:always;margin:0}
.lxah .ah-cd{margin-top:24px;display:block;position:relative;aspect-ratio:4/3;background:#E9DFDC;border-radius:16px;text-decoration:none;overflow:hidden}
.lxah .ah-cd i{position:absolute;inset:14% 14% 30%;background:center/contain no-repeat;mix-blend-mode:multiply}
.lxah .ah-cd b{position:absolute;left:16px;bottom:34px;font:500 20px/1 Fraunces,serif;color:#2A1F27}
.lxah .ah-cd small{position:absolute;left:16px;bottom:14px;font:400 13px/1 Inter,sans-serif;color:#72656D}
.lxah .ah-quem{margin-top:0;font:500 15px/1.3 Inter,sans-serif;color:#2A1F27}
.lxah .ah-quem small{font:400 13px/1.3 Inter,sans-serif;color:#72656D}
.lxah .ah-est{display:block;margin-top:8px;font:400 13px/1 Inter,sans-serif;letter-spacing:2px;color:#2A1F27}.lxah .ah-est em{font-style:normal;color:#D9CDCA}
.lxah blockquote{margin:16px 0 0;font:400 15px/1.55 Inter,sans-serif;color:#2A1F27}
.lxah .ah-pts{display:flex;justify-content:center;gap:8px;margin-top:32px}
.lxah .ah-pts i{width:8px;height:8px;border-radius:50%;background:#2A1F2733}.lxah .ah-pts i.ah-on{width:16px;border-radius:4px;background:#2A1F2799}
`;document.head.appendChild(st);
const sec=document.createElement('section');sec.className='lxah';
const es=k=>'<span class=ah-est aria-label="'+k+' de 5">'+'★'.repeat(k)+'<em>'+'★'.repeat(5-k)+'</em></span>';
sec.innerHTML='<h2>Quem já usa</h2><div class=ah-tr>'+X.itens.map(x=>`<div class=ah-it><div class=ah-quem>${x.nome} <small>· ${x.cidade}</small></div>${es(x.nota)}<blockquote>“${x.txt}”</blockquote><a class=ah-cd aria-label="Ver ${x.peca}"><i style="background-image:url(${x.foto})"></i><b>${x.peca}</b><small>${x.cor}</small></a></div>`).join('')+'</div><div class=ah-pts>'+X.itens.map((_,i)=>`<i class="${i?'':'ah-on'}"></i>`).join('')+'</div>';
const c=[...document.querySelectorAll('h2')].find(e=>/Como fica no rosto/.test(e.textContent));let r=c;while(r.parentElement&&r.parentElement.id!=='home'&&r.parentElement.tagName!=='MAIN')r=r.parentElement;r.before(sec);return sec.getBoundingClientRect().top+scrollY})
