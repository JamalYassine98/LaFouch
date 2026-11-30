/* IDEIAS 22 · CATÁLOGO no padrão (dono 29/11 16:39: "pode remover os corações também, vamos ao esboço com todas as suas propostas").
   Mapa: inventario-catalogo.jpg. Base = os aprovados: cartão do Início v51 (folha pedra, canto 18, nome do Semp, "Cor · preço", bolinhas só 2+),
   topo aprovado (B1 v15/v18 + fundo papel claro 29/11), fundos (papel #F4EEEC para olhar), cinza #72656D, vinho profundo #5A2443 na ação,
   recorte das fotos (29/11 16:04), esfera da atendente (28/11). Classes com o prefixo da família: lxc-cat-. Nomes do Semp: os aprovados no Início;
   os que faltavam (BR44145, GR3345, SL2270, SL2275, SL2280, SL2305) são PROVISÓRIOS, só para o esboço (no site vêm do cadastro). */
(()=>{if(window.__lxcat)return;window.__lxcat=1;
const SEMP={AC1055:['Céleste','Rosé'],GR3340:['Bastien','Ônix'],GR3350:['Clémence','Cristal'],SL2250:['Sabine','Ouro'],SL2255:['Marceau','Grafite'],SL2260:['Juliette','Ônix'],
 AC1050:['Élise','Ametista'],SL2265:['Colette','Pérola'],SL2285:['Rémy','Ônix'],SL2300:['Inès','Conhaque'],SL2290:['Lucien','Âmbar'],
 BR44145:['Aurèle','Ouro'],GR3345:['Gaspard','Conhaque'],SL2270:['Odile','Jade'],SL2275:['Hugo','Conhaque'],SL2280:['Maxime','Safira'],SL2305:['Victor','Ônix']};
const st=document.createElement('style');st.textContent=`
html,body,main,#vitrine,section.sec,#vscr{background:#F4EEEC!important} /* a seção da vitrine tinha o rosa antigo próprio: a faixa entre o topo e a página */
#grid .card{background:#E9DFDC!important;border:0!important;box-shadow:none!important;border-radius:18px!important;overflow:hidden}
#grid .card .fav,#grid .card .shine,#grid .card .ref,#grid .card .uvc{display:none!important}
#grid .card .ph{background:transparent!important}
#grid .card .ph img{mix-blend-mode:multiply}
#grid .card .info{padding:12px 16px 24px!important}
#grid .card .nm{font:500 18px/1.2 Fraunces,serif!important;color:#2A1F27!important;letter-spacing:0!important}
#grid .card .pr{font:400 14px/1.2 Inter,sans-serif!important;color:#2A1F27!important;margin-top:8px!important;display:block}
#grid .card .esw.lxc-cat-1{display:none!important}
#grid .card .av{font:400 12px/1.3 Inter,sans-serif!important;color:#72656D!important}
.vback,.vback *{color:#5A2443!important}
a.lfgf{color:#5A2443!important}
.lfgen button{color:#72656D!important;font-weight:400!important}
.lfgen button.on{color:#2A1F27!important}
.lfgen button.on::after{background:#5A2443!important}
.vtit h1,.vtit h2,.vtit .h1,.vtit [class*=tit]{font:400 28px/1.2 Fraunces,serif!important;color:#2A1F27!important}
`;document.head.appendChild(st);
const pinta=()=>document.querySelectorAll('#grid .card').forEach(c=>{if(c.dataset.lxc)return;const nm=c.querySelector('.nm'),pr=c.querySelector('.pr'),sw=c.querySelector('.esw');
  const code=(nm&&nm.textContent.trim())||'';const n=SEMP[code];if(!n)return;c.dataset.lxc=1;nm.textContent=n[0];if(pr)pr.textContent=n[1]+' · '+pr.textContent.trim();
  if(sw&&sw.children.length<2)sw.classList.add('lxc-cat-1')});
pinta();new MutationObserver(pinta).observe(document.body,{childList:true,subtree:true});
})()
