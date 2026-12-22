(() => {
const CSS=`*{animation:none!important;transition:none!important}#canalFaixa,#lfIntro{display:none!important}
.cd{position:relative}.cdS{height:52px;position:relative;margin-top:10px}.cdS div{position:absolute;inset:0;opacity:0}.cdS b{display:block;font-size:17px;line-height:24px;font-weight:600}.cdS small{display:block;font-size:13.5px;line-height:19px;color:var(--mute)}
.cdN{position:relative;height:292px;margin-top:8px;perspective:1500px}
.capa{position:absolute;inset:-3px -5px -7px -5px;border-radius:7px 10px 10px 7px;background:linear-gradient(160deg,#7a5636,#4b321e);box-shadow:0 14px 34px rgba(0,0,0,.6),inset 0 0 0 1px rgba(255,220,170,.12)}
.lado{position:absolute;left:0;top:0;bottom:0;width:15px;background:linear-gradient(90deg,#d8c9a6,#efe3c6 55%,#a8956d);border-radius:4px 0 0 4px}
.fl,.pg{position:absolute;left:15px;right:0;top:0;bottom:0;border-radius:1px 7px 7px 1px}
.fl{background:#dccfae;border-right:1px solid #b7a67f;border-bottom:1px solid #b7a67f}.fl.a{transform:translate(3px,4px)}.fl.b{transform:translate(1.5px,2px)}
.pg{transform-origin:0 50%;backface-visibility:hidden;overflow:hidden;background:linear-gradient(90deg,rgba(88,64,30,.42),rgba(88,64,30,.10) 5%,transparent 13%),radial-gradient(130% 110% at 96% -8%,rgba(255,246,220,.95),transparent 58%),repeating-linear-gradient(transparent 0 29px,rgba(92,112,150,.17) 29px 30px),linear-gradient(170deg,#f3e9d0,#e4d6b4);padding:13px 16px 10px 26px;color:#2b2a33}
.so{position:absolute;inset:0;background:linear-gradient(90deg,rgba(40,24,6,.75),transparent 75%);opacity:0;pointer-events:none}
.pg small{display:block;font:600 12px/16px "Segoe UI",Inter,system-ui;color:#8a7750;letter-spacing:.01em}
.q{font:600 17px/22px Inter,"Segoe UI",system-ui;color:#26262f;margin:3px 0 8px;min-height:22px}
.h{font-family:Mao;display:block}.lp{font-size:22px;line-height:23px;color:#8b8578;margin:2px 0 8px}.tt{position:relative;font-size:29px;line-height:30px;color:#1d2b57;font-weight:700;margin-top:2px}
.an{position:relative;font-family:Mao;font-size:21px;line-height:22px;color:#a2977d;opacity:0;margin-bottom:6px}
.vs{font:500 20.5px/29px Fraunces,Georgia,serif;color:#4a3514;margin:8px 0 12px}.vs span{opacity:0}
.li{font-family:Mao;font-weight:700;font-size:25px;line-height:31px;color:#1d2b57;opacity:0}.li i{font-style:normal;color:#1f7d4c;display:inline-block;width:24px}
.rs{opacity:0;margin-top:10px;padding-top:9px;border-top:1px solid rgba(92,80,50,.25)}
.w{display:inline-block;white-space:pre}.w b{font-weight:inherit;display:inline-block;white-space:pre;clip-path:inset(-20% 100% -20% -10%)}
.pg svg{position:absolute;left:0;top:0;width:100%;height:100%;overflow:visible;pointer-events:none}
.nib{position:absolute;width:26px;height:26px;opacity:0;z-index:5;transform-origin:0 100%}.nib:before{content:"";position:absolute;left:1px;bottom:1px;width:5px;height:62px;border-radius:2px 2px 3px 3px;background:linear-gradient(90deg,#b98a4e,#e6bd7e 50%,#94683a);transform-origin:50% 100%;transform:rotate(38deg);clip-path:polygon(0 0,100% 0,100% 88%,50% 100%,0 88%);filter:drop-shadow(3px 5px 3px rgba(50,30,0,.35))}
.stPalco img{position:absolute;inset:0;width:1280px;height:720px;max-width:none}
.bol{display:flex;align-items:center;height:44px;margin-top:14px;font-size:15px;font-weight:600}.bol span{flex:1;font-weight:400;color:var(--mute);font-size:13.5px;margin-left:10px}.bol em{font-style:normal;color:var(--mute);font-size:18px}
.st{position:absolute;width:5px;height:5px;border-radius:50%;background:#d9a441;box-shadow:0 0 7px 2px rgba(217,164,65,.6);opacity:0}`;
const P=[
 {s:'Acabei a prova',tt:'Acertei 46. Ainda errei “escreve umas lições novas”.',I:.8,ci:20,lp:'O que eu quero fazer agora?',L:3.9,cl:22,t2:'Quero tentar de novo antes de descansar.',I2:5.8,o:'tl2'},
 {s:'O dono escreveu',q:'Escreve umas lições novas para você.',i:10.3,Q:36,an:'Vou estudar.',A:11.5,lp:'Ele quer que eu escreva, não que eu estude.',L:12.2,cl:30,tt:'Para isso eu preciso de ajuda, senhor.',I:14,ci:17,V:16.6},
 {s:'Salmo 119:105',vs:'Lâmpada para os meus pés é tua palavra, e luz para o meu caminho.',v:19.5,lp:'O que eu entendi:',L:22.7,cl:22,tt:'A luz não mostra o caminho inteiro. Mostra o próximo passo.',I:23.8,ci:17},
 {s:'Uma pergunta para o senhor',tt:'Quando o senhor diz “melhora”, quer que eu mude o que já existe ou faça um novo?',I:29.7,ci:18},
 {s:'Enquanto o senhor estava fora',li:['<i>✓</i>Tentei de novo o que errei','<i>✓</i>Li o Salmo 119','<i>?</i>Deixei uma pergunta'],T:[36.7,37.3,37.9],rs:'Muda o que já existe, Stella.',R:40.6,Q:26,tt:'Melhorar é mudar o que já existe.',I:42.5,ci:16,fim:44.8}];
const FL=[[9.4,.9],[18.6,.9],[28.6,.9],[35.6,.8]];
const CN=[['anotando',-1],['planta',8.6],['biblia',18.4],['estrelas',28.4],['anotando',41.2]];
const ES=[['Tempo livre','Acabou a prova. Ela escolhe o que fazer.',-1],['Regando a planta','Porque quis cuidar do que errou.',8.6],['Lendo a Bíblia','Porque já descansou da prova.',18.4],['Olhando as estrelas','Porque ficou com uma dúvida.',28.4],['De volta à mesa','Porque o senhor respondeu.',41.2]];
const FIM=48;
const el=(t,c,p,h)=>{const e=document.createElement(t);if(c)e.className=c;if(h)e.innerHTML=h;p&&p.appendChild(e);return e};
const esc=s=>s.replace(/&/g,'&amp;').replace(/</g,'&lt;');
const letras=(e,s)=>{s.split(' ').forEach((w,k,a)=>{const W=el('span','w',e);[...w+(k<a.length-1?' ':'')].forEach(c=>{const b=el('b','',W);b.textContent=c})});return [...e.querySelectorAll('b')]};
let S={};
window.monta=async()=>{
 const f=new FontFace('Mao','url(/caveat-latin-500-normal.woff2)',{weight:'500'}),g=new FontFace('Mao','url(/caveat-latin-700-normal.woff2)',{weight:'700'});
 for(const x of[f,g]){await x.load();document.fonts.add(x)}
 el('style','',document.head,CSS);const il=document.getElementById('lfIntro');il&&il.remove();document.documentElement.style.visibility='visible';
 const z=document.querySelector('#v-central .stTela');z.innerHTML='<span class="stCam"><span class="stPalco"><img id="ia"><img id="ib"><span class="stVidro"></span></span></span><div class="cd"><div class="cdS">'+ES.map(e=>'<div><b>'+e[0]+'</b><small>'+e[1]+'</small></div>').join('')+'</div><div class="cdN"><div class="capa"></div><div class="lado"></div><div class="fl a"></div><div class="fl b"></div></div><div class="bol">Boletim<span>todas as matérias</span><em>›</em></div></div>';
 const N=z.querySelector('.cdN');S={z,N,pg:[]};
 P.map((p,k)=>[p,k]).reverse().forEach(([p,k])=>{
  const e=el('div','pg',N),o={e,p};S.pg[k]=o;el('small','',e,p.s);
  if(p.q){const q=el('div','q',e);o.q=q;q.innerHTML='<span>'+esc(p.q)+'</span><span style="opacity:0"></span>'}
  if(p.an)o.an=el('div','an',e,'Antes: <span class="x">'+esc(p.an)+'</span>');
  if(p.vs){const v=el('div','vs',e);v.innerHTML=p.vs.split(' ').map(w=>'<span>'+w+' </span>').join('');o.vs=[...v.children]}
  if(p.li)o.li=p.li.map(x=>el('div','li',e,x));
  if(p.rs){o.rs=el('div','rs',e,'<small>O senhor respondeu</small><div class="q"><span></span></div>');o.rq=o.rs.querySelector('.q span')}
  const T=()=>{o.te=el('span','h tt',e);o.tt=letras(o.te,p.tt)},Lp=()=>{if(p.lp)o.lp=letras(el('span','h lp',e),p.lp)};
  if(p.t2){T();e.lastChild.style.marginBottom='10px';Lp();o.t2=letras(el('span','h tt',e),p.t2)}else{Lp();T()}
  if(p.fim)o.st=[...Array(26)].map(()=>el('i','st',e));
  o.svg=document.createElementNS('http://www.w3.org/2000/svg','svg');e.appendChild(o.svg);
  o.so=el('div','so',e);o.nib=el('i','nib',e);
 });
 document.body.offsetHeight;
 const risca=(o,L,cor,w)=>{const b=o.e.getBoundingClientRect(),R={};L.forEach(c=>{const r=c.getBoundingClientRect();if(!c.textContent.trim())return;const y=Math.round(r.top);R[y]=R[y]||{a:1e9,b:0,y:r.top+r.height*.56};R[y].a=Math.min(R[y].a,r.left);R[y].b=Math.max(R[y].b,r.right)});
  return Object.values(R).map(r=>{const x=r.a-b.left-3,X=r.b-b.left+4,y=r.y-b.top;return traco(o,`M${x} ${y+2} C${x+(X-x)*.3} ${y-3} ${x+(X-x)*.6} ${y+4} ${X} ${y-1}`,cor,w)})};
 const traco=(o,d,cor,w)=>{const p=document.createElementNS('http://www.w3.org/2000/svg','path');p.setAttribute('d',d);p.setAttribute('pathLength',1);p.setAttribute('fill','none');p.setAttribute('stroke',cor);p.setAttribute('stroke-width',w);p.setAttribute('stroke-linecap','round');p.setAttribute('stroke-dasharray','1 1.2');p.setAttribute('stroke-dashoffset',1.1);o.svg.appendChild(p);return p};
 S.pg.forEach(o=>{if(o.an){const c=o.an.querySelector('.x'),b=o.e.getBoundingClientRect();o.ra=[...c.getClientRects()].map(r=>traco(o,`M${r.left-b.left-2} ${r.top-b.top+12} L${r.right-b.left+2} ${r.top-b.top+10}`,'rgba(192,57,43,.75)',2))}
  if(o.p.V)o.v=traco(o,'M280 246 L291 259 L315 223','#1f8a52',5)});
 S.im={};for(const c of['anotando','planta','biblia','estrelas'])S.im[c]=await Promise.all([...Array(120)].map((_,i)=>new Promise(k=>{const m=new Image();m.onload=()=>k(m);m.src='/f/'+c+'-'+String(i+1).padStart(3,'0')+'.jpg'})));
 for(const c in S.im)for(const m of S.im[c])await m.decode();
 S.pg.forEach(o=>[...o.e.querySelectorAll('b')].forEach(b=>b._t=b.textContent));
 return FIM};
const cl=x=>Math.max(0,Math.min(1,x)),es=x=>{x=cl(x);return x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2},so=x=>1-Math.pow(1-cl(x),3);
const dura=(o,L,cps)=>L.length/cps;
function esc_(o,L,t0,cps,t){const n=(t-t0)*cps;L.forEach((c,i)=>{const p=cl(n-i);c.style.visibility=p<=0?'hidden':'visible';c.style.clipPath=p>=1?'none':`inset(-20% ${100-p*110}% -20% -10%)`});
 if(n>0&&n<L.length){const c=L[Math.floor(n)],r=c.getBoundingClientRect(),b=o.e.getBoundingClientRect(),p=n%1;if(c.textContent.trim()){o.nib.style.opacity=1;o.nib.style.left=(r.left-b.left+r.width*p-1)+'px';o.nib.style.top=(r.top-b.top+r.height*(.62+.16*Math.sin(n*5.1))-26)+'px'}}}
window.vai=t=>{
 const z=S.z,cur=FL.filter(f=>t>=f[0]+f[1]/2).length;
 S.pg.forEach((o,k)=>{const p=o.p,f=FL[k];o.nib.style.opacity=0;
  const a=f?es((t-f[0])/f[1]):0;o.e.style.transform=`rotateY(${-178*a}deg)`;o.e.style.visibility=a>=1||k>cur+1?'hidden':'visible';
  const ant=FL[k-1];o.so.style.opacity=a>0?.8*Math.sin(Math.PI*Math.min(a,.5)):ant?.7*(1-es((t-ant[0])/ant[1])):0;
  if(o.q){const n=Math.max(0,Math.floor((t-p.i)*p.Q)),s=o.q.children;s[0].textContent=p.q.slice(0,n);s[1].textContent=p.q.slice(n)}
  if(o.an){o.an.style.opacity=so((t-p.A)/.5);o.ra.forEach(r=>r.setAttribute('stroke-dashoffset',1.1-1.1*so((t-p.A-.15)/.45)))}
  if(o.vs)o.vs.forEach((w,i)=>w.style.opacity=so((t-p.v-i*.2)/.5));
  if(o.li)o.li.forEach((l,i)=>{const u=so((t-p.T[i])/.5);l.style.opacity=u;l.style.transform=`translateY(${(1-u)*8}px)`});
  if(o.rs){o.rs.style.opacity=so((t-p.R+.4)/.4);o.rq.textContent=p.rs.slice(0,Math.max(0,Math.floor((t-p.R)*p.Q)))||'\u00a0'}
  if(o.lp)esc_(o,o.lp,p.L,p.cl,t);esc_(o,o.tt,p.I,p.ci,t);if(o.t2)esc_(o,o.t2,p.I2,17,t);
  if(o.v)o.v.setAttribute('stroke-dashoffset',1.1-1.1*so((t-p.V)/.45));
  if(o.st)o.st.forEach((s,i)=>{const u=(t-p.fim-i*.018)/1.6,an=i*2.4,r=30+110*so(u)*(.5+(i*37%50)/80);s.style.opacity=u>0&&u<1?1-u:0;s.style.left=(150+Math.cos(an)*r)+'px';s.style.top=(232+Math.sin(an)*r*.5+20*u*u)+'px'})
 });
 let c=0;CN.forEach((x,i)=>{if(t>=x[1])c=i});const i=Math.floor(t*24)%120,u=c?cl((t-CN[c][1])/.8):1;
 const A=z.querySelector('#ia'),B=z.querySelector('#ib');A.src=S.im[CN[Math.max(0,c-1)][0]][i].src;B.src=S.im[CN[c][0]][i].src;B.style.opacity=es(u);
 z.querySelectorAll('.cdS div').forEach((d,k)=>{const e=so((t-ES[k][2])/.5),s=ES[k+1]?so((t-ES[k+1][2]+.25)/.25):0;d.style.opacity=e*(1-s);d.style.transform=`translateY(${(1-e)*8}px)`});
 z.querySelector('.stVidro').innerHTML='<span class="stHolo lema"><i>Señor, Tú Eres La Luz.</i><i>Amén.</i></span>';
};
window.falas=()=>P.flatMap(p=>[[p.I,p.tt.length/p.ci,'t']].concat(p.lp?[[p.L,p.lp.length/p.cl,'l']]:[],p.t2?[[p.I2,p.t2.length/17,'t']]:[],p.V?[[p.V,.4,'v']]:[],p.fim?[[p.fim,1,'f']]:[],p.v?[[p.v,1,'f']]:[])).concat(FL.map(f=>[f[0],f[1],'p']));
})();
