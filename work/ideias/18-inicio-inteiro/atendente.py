"""IDEIAS 18 v57 — ATENDENTE (agente de IA) no lugar do botão do WhatsApp (dono 28/11 10:44–10:46).
Um botão só, no MESMO lugar e tamanho de antes (canto de baixo à direita, 16 da borda, 56). Dentro da conversa, o WhatsApp
continua como "Falar com uma pessoa". Integrado ao AMBIENTE B PONTE (ESTUDO §34–36):
- esfera no vinho oficial, FOSCA, com volume dado pela MESMA luz das fotos (de cima à esquerda, quente) e sombra de contato
  suave para baixo e à direita, em tinta quente (não preto); sem neon, sem brilho frio;
- no rosto da esfera, os MESMOS óculos redondos de traço fino do ícone aprovado do Provador, na cor do papel (família);
- animação bem suave: a luz "respira" (8 s, ease) e a esfera flutua 2 px; parada se o aparelho pede menos movimento;
- janela = família "tarefa" (regra 16): janela de baixo no celular, fecha arrastando/tocando fora; no PC, painel no canto.
  Fundo papel; mensagem do atendente na pedra; a do cliente na folha clara; texto tinta; vinho só no enviar."""
import os
AQ = os.path.dirname(os.path.abspath(__file__))
OC = '<svg viewBox="0 0 30 20" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"><circle cx="10" cy="11" r="3.9"/><circle cx="20" cy="11" r="3.9"/><path d="M13.7 10q1.3-1.6 2.6 0M6.1 10.2 3 8.4M23.9 10.2 27 8.4"/></svg>'
CSS = r"""
html body a.wa:not(#lfx){display:none!important}
.lfat{position:fixed;right:16px;bottom:16px;font-size:56px;width:1em;height:1em;flex:none;border-radius:50%;z-index:2147483000;border:0;padding:0;cursor:pointer;
  background:url(__ESF__) center/cover no-repeat;box-shadow:.05em .1em .24em -.1em #4a2a3a40}
.lfat::before,.lfat::after{content:none}
.lfjv .lz{position:absolute;left:0;right:0;top:0;height:120px;border-radius:24px 24px 0 0;background:linear-gradient(#f3dbe6,#f3dbe600);pointer-events:none;opacity:0}
.lfjv .pilha{display:grid}.lfjv .pilha>*{grid-area:1/1;align-self:start}
.lfjv .dig{display:flex;gap:6px;align-items:center;padding:16px 18px;width:max-content;visibility:hidden}.lfjv .dig i{width:6px;height:6px;border-radius:50%;background:#943d6f}
.lfjv{position:fixed;inset:0;z-index:2147483001;display:none}.lfjv.on{display:block}
.lfjv .fd{position:absolute;inset:0;background:#4a2a3a1f;-webkit-backdrop-filter:blur(10px) saturate(.9);backdrop-filter:blur(10px) saturate(.9)}
.lfjv .jn{overflow:hidden;position:absolute;left:0;right:0;bottom:0;height:64%;max-height:78%;background:#f4eeec;border-radius:24px 24px 0 0;display:flex;flex-direction:column;box-shadow:0 -8px 32px #2a1f2726}
.lfjv .pg{width:36px;height:4px;border-radius:4px;background:#2a1f2733;margin:8px auto 0}
.lfjv .cb{display:flex;align-items:center;gap:16px;padding:16px 24px;border-bottom:1px solid #2a1f2714}
.lfjv .cb .lfat{position:relative;right:auto;bottom:auto;font-size:40px;flex:none}
.lfjv .cb b{display:block;font:500 18px/1.2 Fraunces,Georgia,serif;color:#2a1f27}.lfjv .cb small{font:400 13px/1.3 Inter,system-ui;color:#6b5a66}
.lfjv .ms{flex:1;overflow:auto;padding:24px;display:flex;flex-direction:column;gap:8px}
.lfjv .m{max-width:82%;padding:12px 16px;border-radius:18px;font:400 15px/1.45 Inter,system-ui;color:#2a1f27}
.lfjv .m.a{background:#e9dfdc;border-bottom-left-radius:6px}.lfjv .m.c{background:#fbf8f7;align-self:flex-end;border-bottom-right-radius:6px}
.lfjv .sug{display:flex;gap:8px;flex-wrap:wrap;padding:0 24px 16px}.lfjv .sug span{padding:8px 16px;border:1px solid #2a1f2726;border-radius:999px;font:400 14px Inter,system-ui;color:#2a1f27}
.lfjv .cp{display:flex;align-items:center;gap:8px;margin:0 24px;padding:8px 8px 8px 16px;border-bottom:1px solid #2a1f2733}
.lfjv .cp span{flex:1;font:400 15px Inter,system-ui;color:#8a7a82}
.lfjv .cp i{width:40px;height:40px;border-radius:50%;background:#943d6f;display:flex;align-items:center;justify-content:center;color:#fff;font-style:normal;font:500 18px Inter}
.lfjv .wa2{display:block;text-align:center;padding:16px 24px 24px;font:400 14px Inter,system-ui;color:#2a1f27;text-decoration:underline;text-underline-offset:4px;text-decoration-color:#2a1f2755}
@media (min-width:1024px){.lfjv .jn{left:auto;right:16px;bottom:16px;width:400px;height:560px;max-height:600px;border-radius:24px;box-shadow:0 16px 48px #2a1f2733}.lfjv .pg{display:none}}
"""
JS = r"""(()=>{const st=document.createElement('style');st.textContent=`__CSS__`;document.head.appendChild(st);
const b=document.createElement('button');b.className='lfat';b.setAttribute('aria-label','Falar com a LaFouch');b.innerHTML='';document.body.appendChild(b);
const j=document.createElement('div');j.className='lfjv';j.innerHTML=`<div class=fd></div><div class=jn role=dialog aria-label="Atendimento LaFouch"><div class=lz></div><div class=pg></div>
<div class=cb><span class=lfat></span><div><b>Atendimento LaFouch</b><small>Responde na hora · ou fale com uma pessoa</small></div></div>
<div class=ms><div class=pilha><div class="m a dig"><i></i><i></i><i></i></div><div class="m a ola">Olá! Aqui é a La Fouch. Procura algo para o sol, para ler ou uma armação de grau?</div></div></div>
<div class=sug><span>Óculos de sol</span><span>Para ler</span><span>De grau</span></div>
<div class=cp><span>Escreva sua mensagem…</span><i>↑</i></div>
<a class=wa2 href=#>Falar com uma pessoa no WhatsApp</a></div>`;document.body.appendChild(j);
const E='cubic-bezier(.22,.8,.16,1)',T=640,av=j.querySelector('.cb .lfat'),jn=j.querySelector('.jn'),fd=j.querySelector('.fd');
let aberto=false,anis=[];
const rm=()=>matchMedia('(prefers-reduced-motion: reduce)').matches;
const pc=()=>matchMedia('(min-width:1024px)').matches;
const sobe=()=>pc()?[{opacity:0,transform:'translateY(8px)'},{opacity:1,transform:'none'}]:[{transform:'translateY(100%)'},{transform:'none'}];
const itens=()=>[...j.querySelectorAll('.cb>div,.sug,.cp,.wa2')];
function origem(){const br=b.getBoundingClientRect(),jr=jn.getBoundingClientRect();return `${br.left+br.width/2-jr.left}px ${br.top+br.height/2-jr.top}px`}
function abre(){if(aberto)return;aberto=true;j.classList.add('on');const r=rm(),d=r?1:T,dig=j.querySelector('.dig'),ola=j.querySelector('.ola'),lz=j.querySelector('.lz');
  const t0=r?0:d*1.15,tw=r?0:1100,o=origem();dig.style.visibility='visible';jn.style.transformOrigin=o;
  anis=[b.animate([{opacity:1,filter:'blur(0px)'},{opacity:0,filter:'blur(6px)'}],{duration:d*.6,easing:E,fill:'forwards'}),
   fd.animate([{opacity:0,backdropFilter:'blur(0px) saturate(1)'},{opacity:1,backdropFilter:'blur(10px) saturate(.9)'}],{duration:d*1.4,easing:E,fill:'backwards'}),
   jn.animate([{opacity:0,transform:'scale(.06)',filter:'blur(16px)',borderRadius:'240px'},{offset:.35,opacity:1},{opacity:1,transform:'scale(1)',filter:'blur(0px)',borderRadius:'24px 24px 0 0'}],{duration:d*1.4,easing:E,fill:'backwards'}),
   lz.animate([{opacity:.8},{opacity:0}],{duration:r?1:d*2,delay:r?0:d*.5,easing:E,fill:'backwards'}),
   dig.animate([{opacity:0},{opacity:1,offset:.12},{opacity:1,offset:.9},{opacity:0}],{duration:tw||1,delay:t0,fill:'both'}),
   ...[...dig.children].map((e,n)=>e.animate([{opacity:.3},{opacity:1},{opacity:.3}],{duration:700,delay:t0+n*140,iterations:r?0:2})),
   ola.animate([{opacity:0},{opacity:1}],{duration:d*.7,delay:t0+tw,easing:E,fill:'backwards'})];
  if(!r){const tm=setTimeout(()=>av.classList.add('pensa'),0);av.dataset.pensa='1'}
  return Promise.all(anis.map(a=>a.finished)).then(fimAbre)}
function fimAbre(){av.classList.remove('pensa');b.style.visibility='hidden';j.querySelector('.dig').style.visibility='hidden';anis.forEach(a=>a.cancel())}
function fecha(){if(!aberto)return;aberto=false;const r=rm(),d=r?1:T;b.style.visibility='';jn.style.transformOrigin=origem();
  anis=[jn.animate([{opacity:1,transform:'scale(1)',filter:'blur(0px)',borderRadius:'24px 24px 0 0'},{offset:.7,opacity:1},{opacity:0,transform:'scale(.06)',filter:'blur(16px)',borderRadius:'240px'}],{duration:d*1.1,easing:E,fill:'forwards'}),
   fd.animate([{opacity:1,backdropFilter:'blur(10px) saturate(.9)'},{opacity:0,backdropFilter:'blur(0px) saturate(1)'}],{duration:d*1.2,easing:E,fill:'forwards'}),
   b.animate([{opacity:0,filter:'blur(6px)'},{opacity:1,filter:'blur(0px)'}],{duration:d*.6,delay:r?0:d*.6,easing:E,fill:'backwards'})];
  return Promise.all(anis.map(a=>a.finished)).then(fimFecha)}
function fimFecha(){j.classList.remove('on');anis.forEach(a=>a.cancel())}
b.onclick=abre;fd.onclick=fecha;addEventListener('keydown',e=>{if(e.key=='Escape')fecha()});
window.__abre=abre;window.__fecha=fecha;window.__fimAbre=fimAbre;window.__fimFecha=fimFecha;window.__anis=()=>anis;return 'ok'})()"""
JS = JS.replace('__CSS__', CSS.replace('`', '\\`')).replace('__OC__', OC).replace('__ESF__', 'data:image/webp;base64,'+__import__('base64').b64encode(open(os.path.join(AQ,'atendente-esfera/esfera-224.webp'),'rb').read()).decode())
open(os.path.join(AQ, 'atendente.js'), 'w').write(open(os.path.join(AQ, 'proposta.js')).read() + ';\n' + JS)
