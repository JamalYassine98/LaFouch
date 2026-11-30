/* IDEIAS 21e v2 (dono 29/11 16:12–16:19): UM ícone só, pequeno e translúcido, no canto de cima (II tocando · ▶ pausado), como a Apple e a Oliver Peoples;
   tocar no PRÓPRIO filme também pausa/toca (costume do Instagram), sem nada no centro da imagem; SEM botão de som (o filme é feito para ver sem som).
   O filme inteiro é um botão com nome invisível para leitor de tela ("Pausar o vídeo" / "Tocar o vídeo"); só conta como toque se o dedo não se mexer
   (quem arrasta para rolar não pausa).
   IDEIAS 21e · o vídeo "cinema" da peça (dono 29/11 16:04; estudo ESTUDO §45; base: página da peça B1 v21 + Avaliações v5 + fundo B + cinza #72656D).
   - É FILME, não anúncio: mesma largura e cenário das fotos, sem caixa nem borda, 48 px acima e abaixo; o 1º quadro é IGUAL à foto parada (nada pisca).
   - Toca sozinho só quando metade dele está na tela, mudo, em laço curto (6–10 s); para quando sai da tela.
   - Controles num grupo só no canto de cima à direita (onde o som já foi aprovado 13:20): PAUSAR/TOCAR e SOM, círculos translúcidos (tinta 35% + desfoque),
     área de toque 44 px. A pausa é obrigatória (WCAG 2.2.2). Aparecem com o filme (450 ms, a curva do site).
   - Legenda curta embaixo, cinza 13 px, como etiqueta de museu ("Lucien em âmbar"). Sem título de seção.
   - Reduzir movimento ou economia de dados: fica a foto parada e só o botão ▶ (não toca sozinho).
   No esboço o filme é SIMULADO com a foto do Semp (um movimento lento de câmera); o de verdade é o que o Semp recomendar gravar. */
(()=>{if(window.CIN)return;
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
const v=document.querySelector('.lx6 .lx-video.tem'); if(!v)return; const img=v.querySelector('img'); const som=v.querySelector('.lx-som'); som&&som.remove();
const st=document.createElement('style');st.textContent=`
.lx6{--cinza:#72656D}
.lx6 .lx-video.tem img{transform-origin:55% 40%;will-change:transform}
.lx-ctl{position:absolute;right:8px;top:8px;display:flex;gap:0}
.lx-ctl button{width:44px;height:44px;border:0;background:transparent;padding:0;display:grid;place-items:center}
.lx-ctl i{width:32px;height:32px;border-radius:50%;background:rgba(42,31,39,.35);backdrop-filter:blur(8px);-webkit-backdrop-filter:blur(8px);display:grid;place-items:center;color:#fff;position:relative}
.lx-ctl i>span{position:absolute;inset:0;display:grid;place-items:center}
.lx-ctl svg{width:16px;height:16px}
.lx-leg{margin:8px 0 0;font:400 13px/1.3 Inter,sans-serif;color:#72656D}
`;document.head.appendChild(st);
const P='<svg viewBox="0 0 24 24" fill="#fff"><rect x="6.5" y="5" width="3.5" height="14" rx="1"/><rect x="14" y="5" width="3.5" height="14" rx="1"/></svg>';
const T='<svg viewBox="0 0 24 24" fill="#fff"><path d="M8 5.5v13l11-6.5z"/></svg>';
const M='<svg viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="1.6"><path d="M4 9h4l5-4v14l-5-4H4z"/><path d="M17 9l4 6M21 9l-4 6"/></svg>';
const c=document.createElement('div');c.className='lx-ctl';c.innerHTML=`<button aria-label="Pausar o vídeo" data-p><i><span class=ip>${P}</span><span class=it>${T}</span></i></button>`;v.appendChild(c);
const ip=c.querySelector('.ip'),it=c.querySelector('.it');
const leg=document.createElement('p');leg.className='lx-leg';leg.textContent='Lucien em âmbar';v.after(leg);
v.setAttribute('role','button');v.setAttribute('tabindex','0');
let x0=0,y0=0; v.addEventListener('pointerdown',e=>{x0=e.clientX;y0=e.clientY});
v.addEventListener('pointerup',e=>{if(Math.hypot(e.clientX-x0,e.clientY-y0)<10)window.CIN.aperta()});
const ease=t=>1-Math.pow(1-t,3);
let tocando=false,filme=0,desde=-1,troca=-1,pausadoPelaPessoa=false,vt=0;
function pinta(){
  /* filme simulado: câmera lenta que se aproxima e volta (laço de 8 s, começa e termina no mesmo quadro) */
  const k=(1-Math.cos(2*Math.PI*filme/8000))/2; img.style.transform=`scale(${1+0.06*k}) translate(${-1.2*k}%,${-1.5*k}%)`;
  const a=desde<0?0:Math.min(1,(vt-desde)/450); c.style.opacity=RM?1:ease(a);
  const b=troca<0?1:Math.min(1,(vt-troca)/200); const mostraPausa=tocando; ip.style.opacity=mostraPausa?b:1-b; it.style.opacity=mostraPausa?1-b:b;
  const nm=tocando?'Pausar o vídeo':'Tocar o vídeo';c.querySelector('[data-p]').setAttribute('aria-label',nm);v.setAttribute('aria-label',nm)}
window.CIN={
  tick(dt){vt+=dt; const r=v.getBoundingClientRect(),vis=Math.max(0,Math.min(r.bottom,innerHeight)-Math.max(r.top,0))/r.height;
    if(!RM&&!pausadoPelaPessoa){ if(vis>=.5&&!tocando){tocando=true;if(desde<0)desde=vt;troca=vt} else if(vis<.5&&tocando){tocando=false;troca=vt} }
    if(tocando)filme+=dt; pinta()},
  aperta(){pausadoPelaPessoa=tocando; tocando=!tocando; if(desde<0)desde=vt; troca=vt; pinta()}};
c.style.opacity=RM?1:0; ip.style.opacity=RM?0:1; it.style.opacity=RM?1:0; pinta();
})()
