/* IDEIAS 21 · camadas DESCEM do topo — v3 (dono 29/11 15:29: "não está fluida, dá umas cortadas"; "escolher um fundo que condiz com o menu: ele transiciona
   entre as cores e não fica luxuoso"; "uma leve animação para o ✕, assim o cliente consegue se guiar").
   Causas e jeito natural:
   (1) cortadas: a v2 animava o recorte (clip-path), que o navegador refaz a cada quadro na CPU; o natural é mover a camada (transform), que roda na placa de vídeo
       do celular — a camada desce inteira por dentro de uma janela presa embaixo do topo. (No vídeo, cada quadro é desenhado no tempo exato: 30 quadros por segundo.)
   (2) cores: o topo e as camadas têm o MESMO fundo, sempre (branco quente #FFFCFB): o topo é superfície de usar (tem botões, ESTUDO §46), então nada troca de cor ao abrir.
   (3) ✕: a sacola some (encolhe e apaga, 200 ms) e o ✕ entra girando um quarto de volta até assentar (450 ms, a mesma curva), no MESMO lugar da sacola; ao fechar, o inverso.
   Fica do aprovado (08k/61c): 0,7 s, curva .165,.84,.44,1 nos dois sentidos, fio vinho de 2 px na borda que vem na frente, dois tempos (conteúdo 250 ms depois, 450 ms;
   na saída some primeiro, 200 ms). Fica da v1/v2: de cima para baixo para todas as camadas; foco (logo, ícones e flutuantes somem); ✕ sempre na sacola (15:20).
   Conteúdo = os aprovados: menu 08g (E), busca 08l v3 (Em alta), conta 08m (Entrar), sacola 08m ("Sua sacola").
   Com "reduzir movimento": a camada só aparece e some (150 ms), sem descer, sem fio e sem giro do ✕. */
(()=>{if(window.__lxc)return;window.__lxc=1;
const T=700,E='cubic-bezier(.165,.84,.44,1)',RM=matchMedia('(prefers-reduced-motion: reduce)').matches,BR=window.__lxcBR||'#F9F6F5'; /* fundo B aprovado 16:04 */
const top=document.querySelector('.top'),H=Math.round(top.getBoundingClientRect().height);
const st=document.createElement('style');st.textContent=`
.top{background:${BR}!important}
#lxc{position:fixed;left:0;right:0;top:${H}px;bottom:0;z-index:2147482000;overflow:hidden;visibility:hidden;pointer-events:none;font-family:Inter,sans-serif;color:#2A1F27}
#lxc.on{visibility:visible;pointer-events:auto}
#lxc .pn{position:absolute;inset:0;background:${BR};transform:translateY(-100%);will-change:transform;overflow:auto}
#lxc .fio{position:absolute;left:0;right:0;bottom:0;height:2px;background:#5A2443;opacity:0}
#lxc .in{padding:24px 16px 48px;opacity:0}
#lxc .m a{display:flex;align-items:center;height:56px;font:400 17px/1 Inter,sans-serif;color:#2A1F27;text-decoration:none}
#lxc .m a.of{color:#5A2443!important}#lxc .m .g{height:24px}
#lxc .m a.pq{font-size:13px;color:#7d6f77;height:44px}
#lxc .cp{display:flex;align-items:center;gap:12px;height:56px;border-bottom:1px solid #2A1F27;font:400 17px/1 Inter,sans-serif;color:#7d6f77}
#lxc .rot{font:400 13px/1 Inter,sans-serif;color:#7d6f77;margin:24px 0 8px}
#lxc .ea a{display:block;font:400 17px/1 Fraunces,serif;color:#2A1F27;height:44px;line-height:44px;text-decoration:none}
#lxc h2{font:400 28px/1.2 Fraunces,serif;margin:0 0 24px}
#lxc .lf{display:block;font:400 13px/1 Inter,sans-serif;color:#7d6f77;margin-top:16px}
#lxc .li{height:44px;border-bottom:1px solid #e0d5d2}
#lxc .bt{display:flex;align-items:center;justify-content:center;height:56px;margin-top:32px;background:#5A2443;color:#fff;font:500 13px/1 Inter,sans-serif;letter-spacing:.12em;text-transform:uppercase;border-radius:2px}
#lxc .lk{display:block;text-align:center;margin-top:16px;font:400 15px/1 Inter,sans-serif;color:#5A2443}
#lxc .pc{display:grid;grid-template-columns:88px 1fr auto;gap:16px;align-items:center;padding:16px 0;border-bottom:1px solid #e0d5d2}
#lxc .pc img{width:88px;height:66px;object-fit:contain;mix-blend-mode:multiply}
#lxc .pc b{display:block;font:400 17px/1.2 Fraunces,serif}#lxc .pc small{display:block;font:400 13px/1.3 Inter,sans-serif;color:#7d6f77;margin-top:4px}
#lxc .pc span{font:400 15px/1 Inter,sans-serif;font-variant-numeric:tabular-nums}
#lxc .tot{display:flex;justify-content:space-between;padding:16px 0;font:400 15px/1 Inter,sans-serif}
#bagbtn{position:relative}
#bagbtn .lxc-x{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;opacity:0;pointer-events:none}
`;document.head.appendChild(st);
const c=document.createElement('div');c.id='lxc';c.innerHTML='<div class=pn><div class=in></div><div class=fio></div></div>';document.documentElement.appendChild(c);
const pn=c.querySelector('.pn'),fio=c.querySelector('.fio'),inn=c.querySelector('.in');
const bag=document.querySelector('#bagbtn');
bag.insertAdjacentHTML('beforeend','<span class=lxc-x><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#2A1F27" stroke-width="1.4"><path d="M6 6l12 12M18 6L6 18"/></svg></span>');
const X=bag.querySelector('.lxc-x'),bagIc=[...bag.children].filter(e=>e!==X);
const peca=(ref,n,cor,p)=>`<div class=pc><img src="/dados/f/${ref}" alt=""><div><b>${n}</b><small>${cor} · ${ref.split('_')[0]}</small></div><span>${p}</span></div>`;
const CONT={
 mnb:`<nav class=m><a>Solar</a><a>Leitura</a><a>Armações</a><a class=of style="color:#5A2443">Ofertas</a><div class=g></div><a>Feminino</a><a>Masculino</a><a>Unissex</a><div class=g></div><a>Descubra o seu formato</a><a>Descubra o seu grau</a><div class=g></div><a class=pq>Atacado ›</a></nav>`,
 sbtn:`<div class=cp><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#7d6f77" stroke-width="1.6"><circle cx="11" cy="11" r="7"/><path d="M20 20l-4-4"/></svg>Busque pelo nome ou código</div><div class=rot>Em alta</div><div class=ea><a>Redondo</a><a>Gatinho</a><a>Quadrado</a><a>Hexagonal</a></div>`,
 contabtn:`<h2>Entrar</h2><span class=lf>E-mail</span><div class=li></div><span class=lf>Senha</span><div class=li></div><div class=bt>Entrar</div><a class=lk>Criar conta</a>`,
 bagbtn:`<h2>Sua sacola</h2>${peca('SL2290_503348613.jpg','Lucien','Âmbar','R$ 95')}${peca('SL2300_2388903172.jpg','Inès','Conhaque','R$ 95')}<div class=tot><span>Total</span><span>R$ 190</span></div><div class=bt>Prosseguir com o pagamento</div><a class=lk>Continuar comprando</a>`};
let aberto=null;
const A=(el,k,o)=>el.animate(k,Object.assign({easing:E,fill:'forwards'},o));
const outros=()=>[...(top.querySelector('.bar')||top).children].filter(e=>e!==bag).concat([...document.querySelectorAll('a.wa,.lfat')]);
function abre(b){aberto=b.id;inn.innerHTML=CONT[b.id];c.classList.add('on');
  if(RM){pn.style.transform='none';inn.style.opacity=1;A(pn,[{opacity:0},{opacity:1}],{duration:150});document.documentElement.classList.add('lxc-foco');bagIc.forEach(e=>e.style.opacity=0);X.style.opacity=1;return}
  outros().forEach(e=>A(e,[{opacity:1},{opacity:0}],{duration:200}));
  bagIc.forEach(e=>A(e,[{opacity:1,transform:'scale(1)'},{opacity:0,transform:'scale(.7)'}],{duration:200}));
  A(X,[{opacity:0,transform:'rotate(-90deg) scale(.6)'},{opacity:1,transform:'rotate(0) scale(1)'}],{delay:250,duration:450});
  A(pn,[{transform:'translateY(-100%)'},{transform:'translateY(0)'}],{duration:T});
  A(fio,[{opacity:1},{opacity:1,offset:.99},{opacity:0}],{duration:T+250});
  A(inn,[{opacity:0},{opacity:1}],{delay:250,duration:450})}
function fecha(){aberto=null;
  if(RM){A(pn,[{opacity:1},{opacity:0}],{duration:150}).onfinish=limpa;document.documentElement.classList.remove('lxc-foco');bagIc.forEach(e=>e.style.opacity='');X.style.opacity=0;return}
  A(inn,[{opacity:1},{opacity:0}],{duration:200});
  A(X,[{opacity:1,transform:'rotate(0) scale(1)'},{opacity:0,transform:'rotate(90deg) scale(.6)'}],{duration:200});
  A(fio,[{opacity:0},{opacity:1}],{duration:1,delay:200});
  const a=A(pn,[{transform:'translateY(0)'},{transform:'translateY(-100%)'}],{delay:200,duration:T});
  const dv=200+T*.6; /* os ícones voltam enquanto a camada termina de subir */
  outros().forEach(e=>A(e,[{opacity:0},{opacity:1}],{delay:dv,duration:450}));
  bagIc.forEach(e=>A(e,[{opacity:0,transform:'scale(.7)'},{opacity:1,transform:'scale(1)'}],{delay:dv,duration:450}));
  a.onfinish=limpa}
function limpa(){c.classList.remove('on')}
document.addEventListener('click',ev=>{const b=ev.target.closest&&ev.target.closest('#mnb,#sbtn,#bagbtn,#contabtn');if(!b)return;
  ev.preventDefault();ev.stopImmediatePropagation();
  if(aberto){if(b.id==='bagbtn')fecha()}else abre(b)},true);
document.addEventListener('keydown',e=>{if(e.key==='Escape'&&aberto)fecha()},true);
})()
