/* IDEIAS 26c · motor do vídeo: cada quadro é desenhado por RF(t) — nada depende do relógio da página (quadro exato). */
window.LXV=(()=>{
const bz=(x1,y1,x2,y2)=>x=>{if(x<=0)return 0;if(x>=1)return 1;let lo=0,hi=1,t=.5;for(let i=0;i<40;i++){t=(lo+hi)/2;const xt=3*(1-t)**2*t*x1+3*(1-t)*t*t*x2+t**3;if(xt<x)lo=t;else hi=t}return 3*(1-t)**2*t*y1+3*(1-t)*t*t*y2+t**3};
const E=bz(.165,.84,.44,1),S=bz(.4,0,.2,1),cl=x=>Math.max(0,Math.min(1,x)),seg=(t,a,b)=>cl((t-a)/(b-a));
const TX='Leve, bonita e confortável o dia todo.';
let sh,sc,fm,ob,ped,cA,cB,dedo,stars,txt,go,hF,hO,H;
function monta(){const st=document.createElement('style');st.textContent=`
.lxj-ped{border-bottom:1px solid #D9CDCA;padding:16px 0}.lxj-ped .a{display:flex;justify-content:space-between;align-items:baseline;font:500 17px/1.3 Fraunces,serif;color:#2A1F27}.lxj-ped .a span{font:400 13px Inter,sans-serif;color:#72656D}
.lxj-ped .b{display:flex;align-items:center;gap:16px;margin-top:12px}.lxj-ped .b i{flex:none;width:64px;height:48px;background:url(/media/i/2c4d351d1f1c.jpg) center/contain no-repeat;mix-blend-mode:multiply}
.lxj-ped .b b{display:block;font:500 18px/1.2 Fraunces,serif;color:#2A1F27}.lxj-ped .b small{display:block;margin-top:4px;font:400 13px Inter,sans-serif;color:#72656D}
.lxj-ped .c{position:relative;min-height:44px;margin-top:8px}.lxj-ped .c>div{position:absolute;inset:0;display:flex;justify-content:space-between;align-items:center;font:400 15px Inter,sans-serif}
.lxj-ped .c .ca{color:#5A2443}.lxj-ped .c .cb{color:#72656D}
.lxv-sc{position:fixed;inset:0;background:#2A1F27;opacity:0;z-index:2147483600;pointer-events:none}
.lxv-sh{position:fixed;left:0;right:0;bottom:0;background:#F9F6F5;border-radius:16px 16px 0 0;z-index:2147483601;overflow:hidden;box-shadow:0 -1px 0 #D9CDCA;will-change:transform,height}
.lxv-pu{width:40px;height:4px;border-radius:2px;background:#D9CDCA;margin:8px auto 0}
.lxv-pn{position:absolute;left:0;right:0;top:20px;padding:0 16px 32px}
.lxv-sh h2{margin:0 0 24px;font:400 24px/1.25 Fraunces,serif;color:#2A1F27}
.lxv-pc{display:flex;align-items:center;gap:16px;padding:16px 0;border-top:1px solid #D9CDCA;border-bottom:1px solid #D9CDCA}.lxv-pc i{flex:none;width:72px;height:54px;background:url(/media/i/2c4d351d1f1c.jpg) center/contain no-repeat;mix-blend-mode:multiply}
.lxv-pc b{display:block;font:500 18px/1.2 Fraunces,serif;color:#2A1F27}.lxv-pc small{display:block;margin-top:4px;font:400 13px Inter,sans-serif;color:#72656D}
.lxv-q{margin:24px 0 16px;font:400 15px Inter,sans-serif;color:#2A1F27}.lxv-st{display:flex;gap:16px}.lxv-st span{font:400 28px/1 Inter,sans-serif;color:#D9CDCA;display:inline-block}
.lxv-tx{margin-top:32px;border-bottom:1px solid #D9CDCA;padding-bottom:8px;font:400 15px/1.5 Inter,sans-serif;color:#72656D;min-height:22px}
.lxv-tx.on{color:#2A1F27}.lxv-tx i{display:inline-block;width:1px;height:18px;background:#2A1F27;vertical-align:-3px;margin-left:1px}
.lxv-go{margin-top:32px;height:52px;border-radius:2px;background:#5A2443;color:#fff;font:600 13px/52px Inter,sans-serif;letter-spacing:.12em;text-align:center}
.lxv-no{margin-top:16px;font:400 13px/1.5 Inter,sans-serif;color:#72656D;text-align:center}.lxv-no u{color:#2A1F27;text-underline-offset:3px}
.lxv-fim{text-align:center;padding:24px 0 16px}.lxv-fim h2{margin:24px 0 8px}.lxv-fim p{margin:0 auto;max-width:300px;font:400 15px/1.55 Inter,sans-serif;color:#72656D}.lxv-fim p.s{margin-top:16px;font-size:13px}
.lxv-dedo{position:fixed;width:44px;height:44px;margin:-22px 0 0 -22px;border-radius:50%;background:transparent;box-shadow:inset 0 0 0 2px #2A1F27;opacity:0;z-index:2147483647;pointer-events:none}`;document.head.appendChild(st);
 const cand=[...document.querySelectorAll('body *')].filter(e=>e.getClientRects().length&&/ainda não fez nenhum pedido/i.test(e.textContent)&&/Ver catálogo/.test(e.textContent)).sort((a,b)=>a.textContent.length-b.textContent.length);
 ped=document.createElement('div');ped.className='lxj-ped';ped.innerHTML='<div class=a>Pedido 7 <span>Entregue · 24/11</span></div><div class=b><i></i><span><b>Odile</b><small>Jade · R$ 125</small></span></div><div class=c><div class=ca>Avaliar a compra <span>›</span></div><div class=cb>Opinião enviada ✓ <span></span></div></div>';
 cand[0].replaceWith(ped);cA=ped.querySelector('.ca');cB=ped.querySelector('.cb');
 sc=document.createElement('div');sc.className='lxv-sc';document.body.appendChild(sc);
 sh=document.createElement('div');sh.className='lxv-sh';sh.innerHTML='<div class=lxv-pu></div>'+
  '<div class="lxv-pn lxv-fm"><h2>Avaliar a compra</h2><div class=lxv-pc><i></i><span><b>Odile</b><small>Jade</small></span></div><div class=lxv-q>O que achou?</div><div class=lxv-st>'+'<span>★</span>'.repeat(5)+'</div><div class=lxv-tx>Conte como ficou (opcional)</div><div class=lxv-go>ENVIAR OPINIÃO</div><div class=lxv-no>Sua opinião aparece com o primeiro nome, a inicial e a cidade (María G. · Asunción), depois de uma revisão rápida. <u>Termos e privacidade</u></div></div>'+
  '<div class="lxv-pn lxv-ob"><div class=lxv-fim><svg viewBox="0 0 48 48" width=48 height=48 aria-hidden=true><circle cx=24 cy=24 r=22.5 fill=none stroke=#2A1F27 stroke-width=1.5 /><path d="M15 24.5l6 6 12-13" fill=none stroke=#2A1F27 stroke-width=1.5 /></svg><h2>Obrigado, María.</h2><p>Ficamos felizes que a Odile tenha encontrado você.</p><p class=s>Sua opinião aparece na página da peça depois de uma revisão rápida.</p></div></div>';
 document.body.appendChild(sh);fm=sh.querySelector('.lxv-fm');ob=sh.querySelector('.lxv-ob');stars=[...sh.querySelectorAll('.lxv-st span')];txt=sh.querySelector('.lxv-tx');go=sh.querySelector('.lxv-go');
 hF=fm.scrollHeight+20;hO=ob.scrollHeight+20;H=innerHeight;sh.style.height=hF+'px';
 dedo=document.createElement('div');dedo.className='lxv-dedo';document.body.appendChild(dedo);RF(0);return [hF,hO]}
const pos=e=>{const r=e.getBoundingClientRect();return [r.left+r.width/2,r.top+r.height/2]};
function toque(t,t0,el,dx=0){const k=seg(t,t0-.30,t0),o=seg(t,t0+.15,t0+.45);const a=Math.min(E(k),1-E(o))*.45;if(a<=0)return false;const [x,y]=pos(el);dedo.style.left=(x+dx)+'px';dedo.style.top=y+'px';dedo.style.opacity=a;dedo.style.transform='scale('+(1-.15*seg(t,t0,t0+.12))+')';return true}
function RF(t){
 /* 1 abrir: 1,0 → 1,7 s (0,7 s na curva) · véu 0 → .4 · conteúdo 250 ms depois */
 const ab=E(seg(t,1.0,1.7)), fe=E(seg(t,8.95,9.65)), arr=seg(t,8.6,8.95);
 /* 4 obrigado: formulário se apaga 5,15 → 5,40 · altura 5,15 → 5,85 · obrigado acende 5,40 → 6,10 subindo 8 px */
 const hk=E(seg(t,5.15,5.85)), h=hF+(hO-hF)*hk; sh.style.height=h+'px';
 const drag=t<8.95?S(arr)*40:40; const y=(1-ab)*(h+24)+drag+fe*(h+24-drag);
 sh.style.transform='translateY('+y+'px)';sc.style.opacity=(.4*ab*(1-fe)).toFixed(3);
 const ct=E(seg(t,1.25,1.7))*(1-seg(t,8.95,9.15));
 fm.style.opacity=(ct*(1-seg(t,5.15,5.40))).toFixed(3);
 const ok=E(seg(t,5.40,6.10));ob.style.opacity=(ok*(1-seg(t,8.95,9.15))).toFixed(3);ob.style.transform='translateY('+((1-ok)*8).toFixed(2)+'px)';
 /* 2 estrelas: toque na 5ª em 2,3 s; acendem uma depois da outra (40 ms) */
 stars.forEach((s,i)=>{const q=E(seg(t,2.32+i*.04,2.52+i*.04));const c=(a,b)=>Math.round(a+(b-a)*q);s.style.color='rgb('+c(0xD9,0x2A)+','+c(0xCD,0x1F)+','+c(0xCA,0x27)+')';s.style.transform='scale('+(1+.12*Math.sin(Math.PI*q))+')'});
 /* 3 texto: toque no campo 2,9 s; letras 3,05 → 4,55 s */
 const nl=Math.round(TX.length*seg(t,3.05,4.55));if(t<2.95){txt.className='lxv-tx';txt.textContent='Conte como ficou (opcional)'}else{txt.className='lxv-tx on';txt.innerHTML=TX.slice(0,nl)+(t<4.75?'<i></i>':'')}
 /* botão: aperto 4,95 s */
 go.style.filter='brightness('+(1-.12*Math.sin(Math.PI*seg(t,4.92,5.12)))+')';
 /* 5 pedido: depois de fechar, a linha troca no lugar 9,65 → 10,15 */
 const tr=E(seg(t,9.65,10.15));cA.style.opacity=(1-tr).toFixed(3);cB.style.opacity=tr.toFixed(3);
 /* dedo (só para entender o vídeo) */
 dedo.style.opacity=0;
 toque(t,0.95,cA)||toque(t,2.30,stars[4])||toque(t,2.92,txt)||toque(t,4.95,go);
 if(t>=8.45&&t<9.05){const [x]=pos(sh.querySelector('.lxv-pu'));const k=seg(t,8.45,8.6),o=seg(t,8.95,9.05);dedo.style.opacity=(Math.min(k,1-o)*.45).toFixed(3);dedo.style.left=x+'px';dedo.style.top=(sh.getBoundingClientRect().top+14)+'px';dedo.style.transform='scale(1)'}
}
return {monta,RF}})();
