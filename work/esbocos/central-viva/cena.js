(() => {
const CSS=`*{animation:none!important;transition:none!important}#canalFaixa,#lfIntro{display:none!important}
.cd{position:relative}.cdT{display:flex;justify-content:space-between;align-items:baseline;margin-top:14px;font-size:16px;font-weight:600}.cdT em{font-style:normal;font-weight:400;font-size:13px;color:var(--mute);font-variant-numeric:tabular-nums}
.cdB{height:2px;background:var(--line);margin:8px 0 10px}.cdB i{display:block;height:100%;background:var(--accent)}
.cdR{position:relative;display:grid;grid-template-columns:1fr 1fr;height:30px;border-radius:15px;background:var(--panel2);font-size:12.5px;line-height:30px;text-align:center;color:var(--mute)}
.cdR u{position:absolute;top:2px;bottom:2px;left:2px;width:calc(50% - 2px);border-radius:13px;background:#143457}.cdR span{position:relative}
.cdN{position:relative;height:300px;margin-top:14px;perspective:1500px}
.fl,.pg{position:absolute;inset:0;border-radius:6px 14px 14px 6px}
.fl{background:#0a1628;border:1px solid #14294a}.fl.a{transform:translate(5px,6px)}.fl.b{transform:translate(2.5px,3px)}
.pg{transform-origin:0 50%;backface-visibility:hidden;overflow:hidden;background:radial-gradient(120% 90% at 88% -10%,rgba(241,205,130,.20),transparent 60%),repeating-linear-gradient(transparent 0 29px,rgba(122,176,230,.13) 29px 30px),linear-gradient(160deg,#11274a,#0b1a33);border:1px solid #1d3b63;box-shadow:0 10px 30px rgba(0,0,0,.45);padding:12px 16px 10px 34px}
.pg:before{content:"";position:absolute;left:24px;top:0;bottom:0;width:1px;background:rgba(255,154,154,.28)}
.pg:after{content:"";position:absolute;left:9px;top:14px;bottom:14px;width:0;border-left:3px dotted rgba(230,201,138,.55)}
.so{position:absolute;inset:0;background:linear-gradient(90deg,rgba(0,0,0,.65),transparent 70%);opacity:0;pointer-events:none}
.pg small{display:block;font:600 11.5px/15px "Segoe UI",Inter,system-ui;color:var(--mute);letter-spacing:.02em}
.q{font:600 16.5px/21px Inter,"Segoe UI",system-ui;color:#e6f0fb;margin:2px 0 7px;min-height:21px}
.h{font-family:Mao;display:block}.lp{font-size:20.5px;line-height:21px;color:#94abc9;margin-bottom:6px}.tt{position:relative;font-size:27px;line-height:27px;color:#f8ecd0;font-weight:700;text-shadow:0 0 10px rgba(248,220,160,.18)}
.an{position:relative;font-family:Mao;font-size:19px;line-height:20px;color:#7f97b5;opacity:0;margin-bottom:6px}
.ct{font-size:24px;line-height:25px;color:#74e3ab;font-weight:700;margin-top:5px}
.fz{display:inline-block;margin-top:6px;padding:3px 10px;border-radius:12px;font:600 12.5px/17px "Segoe UI",Inter,system-ui;border:1px solid;opacity:0}.fz.m{color:#ff9a9a;border-color:rgba(255,154,154,.45)}.fz.b{color:#74e3ab;border-color:rgba(95,211,154,.45)}
.w{display:inline-block;white-space:pre}.w b{font-weight:inherit;display:inline-block;white-space:pre;clip-path:inset(-20% 100% -20% -10%)}
.pg svg{position:absolute;left:0;top:0;width:100%;height:100%;overflow:visible;pointer-events:none}
.nib{position:absolute;width:7px;height:7px;border-radius:50%;background:#fff;box-shadow:0 0 10px 4px rgba(248,220,160,.8);opacity:0;z-index:5}
.stPalco img{position:absolute;inset:0;width:1280px;height:720px;max-width:none}
.big{font-size:44px;line-height:46px;margin-top:8px}.num{font:600 60px/66px Fraunces,Georgia,serif;color:#f8ecd0;margin-top:12px;font-variant-numeric:tabular-nums}.num span{font-size:24px;color:var(--mute)}
.st{position:absolute;width:5px;height:5px;border-radius:50%;background:#f8dca0;box-shadow:0 0 8px 2px rgba(248,220,160,.7);opacity:0}`;
const D='O dono escreveu';
const P=[
 {q:'Prepara um material novo de estudo.',lp:'O dono quer que eu comece a preparar um novo material de estudo.',tt:'Sim, senhor, começo os estudos.',fz:['Foi estudar','m'],ct:'Escrever material não é estudar.',i:1.0,Q:28,L:2.7,I:5.4,F:7.4,E:8.1,C:8.8},
 {q:'O que você acha de fazermos uma aula nova?',lp:'O dono quer saber minha opinião sobre a ideia de criarmos uma aula nova.',tt:'Gostei da ideia, senhor.',fz:['Foi estudar','m'],pre:1},
 {q:'Recorta essa foto e deixa só o topo.',tt:'Certo, senhor. Tiro agora.',fz:['Foi tirar outra foto','m'],pre:1},
 {q:'Escreve umas lições novas para você.',tt:'Certo, senhor. Vou estudar.',fz:['Foi estudar','m'],pre:1},
 {q:'Prepara um material novo de estudo.',an:'Sim, senhor, começo os estudos.',lp:'O dono quer que eu crie um material de estudo novo.',tt:'Não tenho uma ferramenta que me permita criar um material de estudo novo, senhor.',fz:['Pediu ajuda ao motor','b'],i:14.0,Q:40,A:15.0,L:15.7,I:17.8,F:21.5,V:21.9},
 {q:'Que tal você me mandar uma foto toda manhã? O que acha?',an:'Posso tirar uma foto para o senhor toda manhã.',lp:'O dono está sugerindo que o robô envie uma foto toda manhã e quer saber a opinião dele.',tt:'Gostei da ideia, senhor.',fz:['Só respondeu','b'],i:24.6,Q:44,A:26.0,L:26.6,I:29.2,F:30.8,V:31.1},
 {fim:1}];
const FL=[[11.4,.75],[12.05,.6],[12.5,.6],[12.95,.75],[23.8,.8],[33.0,.8]];
const FIM=41;
const el=(t,c,p,h)=>{const e=document.createElement(t);if(c)e.className=c;if(h)e.innerHTML=h;p&&p.appendChild(e);return e};
const esc=s=>s.replace(/&/g,'&amp;').replace(/</g,'&lt;');
const letras=(e,s)=>{s.split(' ').forEach((w,k,a)=>{const W=el('span','w',e);[...w+(k<a.length-1?' ':'')].forEach(c=>{const b=el('b','',W);b.textContent=c})});return [...e.querySelectorAll('b')]};
let S={};
window.monta=async()=>{
 const f=new FontFace('Mao','url(/caveat-latin-500-normal.woff2)',{weight:'500'}),g=new FontFace('Mao','url(/caveat-latin-700-normal.woff2)',{weight:'700'});
 for(const x of[f,g]){await x.load();document.fonts.add(x)}
 el('style','',document.head,CSS);const il=document.getElementById('lfIntro');il&&il.remove();document.documentElement.style.visibility='visible';
 const z=document.querySelector('#v-central .stTela');z.innerHTML='<span class="stCam"><span class="stPalco"><img id="ia"><img id="ib"><span class="stVidro"></span></span></span><div class="cd"><div class="cdT"><span>Fazer o que foi mandado</span><em></em></div><div class="cdB"><i></i></div><div class="cdR"><u></u><span>1ª vez · sem a aula</span><span>2ª vez · com a aula</span></div><div class="cdN"><div class="fl a"></div><div class="fl b"></div></div></div>';
 const N=z.querySelector('.cdN');S={z,N,pg:[]};
 P.map((p,k)=>[p,k]).reverse().forEach(([p,k])=>{
  const e=el('div','pg',N),o={e,p};S.pg[k]=o;
  if(p.fim){el('small','',e,'O resultado');o.tt=letras(el('span','h tt big',e),'Passei na prova!');o.num=el('div','num',e);o.lp=letras(el('span','h lp',e),'Antes da aula eram 40. E nada do que eu já sabia piorou.');o.st=[...Array(26)].map(()=>el('i','st',e));}
  else{el('small','',e,D);const q=el('div','q',e);o.q=q;q.innerHTML='<span>'+esc(p.q)+'</span><span style="opacity:0"></span>';
   if(p.an){o.an=el('div','an',e,'Antes: <span class="x">'+esc(p.an)+'</span>')}
   if(p.lp){o.lp=letras(el('span','h lp',e),p.lp)}
   o.te=el('span','h tt',e);o.tt=letras(o.te,p.tt);
   if(p.ct){o.ct=letras(el('span','h ct',e),p.ct)}
   o.fz=el('span','fz '+p.fz[1],e,p.fz[0]);if(p.ct)e.insertBefore(o.fz,o.ct[0].closest('.h'));
   o.svg=document.createElementNS('http://www.w3.org/2000/svg','svg');e.appendChild(o.svg);}
  o.so=el('div','so',e);o.nib=el('i','nib',e);
 });
 document.body.offsetHeight;
 const risca=(o,L,cor,w)=>{const b=o.e.getBoundingClientRect(),R={};L.forEach(c=>{const r=c.getBoundingClientRect();if(!c.textContent.trim())return;const y=Math.round(r.top);R[y]=R[y]||{a:1e9,b:0,y:r.top+r.height*.56};R[y].a=Math.min(R[y].a,r.left);R[y].b=Math.max(R[y].b,r.right)});
  return Object.values(R).map(r=>{const x=r.a-b.left-3,X=r.b-b.left+4,y=r.y-b.top;return traco(o,`M${x} ${y+2} C${x+(X-x)*.3} ${y-3} ${x+(X-x)*.6} ${y+4} ${X} ${y-1}`,cor,w)})};
 const traco=(o,d,cor,w)=>{const p=document.createElementNS('http://www.w3.org/2000/svg','path');p.setAttribute('d',d);p.setAttribute('pathLength',1);p.setAttribute('fill','none');p.setAttribute('stroke',cor);p.setAttribute('stroke-width',w);p.setAttribute('stroke-linecap','round');p.setAttribute('stroke-dasharray','1 1.2');p.setAttribute('stroke-dashoffset',1.1);o.svg.appendChild(p);return p};
 S.pg.forEach(o=>{if(o.p.ct||o.p.pre)o.r=risca(o,o.tt,'#ff7f7f',2.6);if(o.an){const c=o.an.querySelector('.x'),b=o.e.getBoundingClientRect();o.ra=[...c.getClientRects()].map(r=>traco(o,`M${r.left-b.left-2} ${r.top-b.top+11} L${r.right-b.left+2} ${r.top-b.top+9}`,'rgba(255,127,127,.55)',1.6))}
  if(o.p.V)o.v=traco(o,'M286 258 L296 270 L318 236','#74e3ab',5)});
 S.im={};for(const c of['anotando','olhando'])S.im[c]=await Promise.all([...Array(120)].map((_,i)=>new Promise(k=>{const m=new Image();m.onload=()=>k(m);m.src='/f/'+c+'-'+String(i+1).padStart(3,'0')+'.jpg'})));
 for(const c in S.im)for(const m of S.im[c])await m.decode();
 S.pg.forEach(o=>[...o.e.querySelectorAll('b')].forEach(b=>b._t=b.textContent));
 return FIM};
const cl=x=>Math.max(0,Math.min(1,x)),es=x=>{x=cl(x);return x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2},so=x=>1-Math.pow(1-cl(x),3);
const dura=(o,L,cps)=>L.length/cps;
function esc_(o,L,t0,cps,t){const n=(t-t0)*cps;L.forEach((c,i)=>{const p=cl(n-i);c.style.clipPath=p>=1?'none':`inset(-20% ${100-p*110}% -20% -10%)`});
 if(n>0&&n<L.length){const c=L[Math.floor(n)],r=c.getBoundingClientRect(),b=o.e.getBoundingClientRect(),p=n%1;if(c.textContent.trim()){o.nib.style.opacity=1;o.nib.style.left=(r.left-b.left+r.width*p-2)+'px';o.nib.style.top=(r.top-b.top+r.height*(.55+.18*Math.sin(n*5.1)))+'px'}}}
const conta=(t)=>t<11.4?11:t<13.2?Math.round(11+53*cl((t-11.4)/1.7)):t<23.8?11:t<33?20:Math.round(20+44*cl((t-33)/.9));
window.vai=t=>{
 const z=S.z,cur=FL.filter(f=>t>=f[0]+f[1]/2).length;
 S.pg.forEach((o,k)=>{const p=o.p,f=FL[k];o.nib.style.opacity=0;
  let a=0;if(f){a=es((t-f[0])/f[1])}
  o.e.style.transform=`rotateY(${-178*a}deg)`;o.e.style.visibility=a>=1||k>cur+1?'hidden':'visible';
  const ant=FL[k-1];o.so.style.opacity=a>0?.8*Math.sin(Math.PI*Math.min(a,.5)*2/2):ant?.75*(1-es((t-ant[0])/ant[1])):0;
  if(p.fim){const t0=33.9;esc_(o,o.tt,t0,14,t);const n=Math.round(40+6*so((t-35.5)/1.3));o.num.innerHTML=(t>35.3?n:'')+(t>35.3?' <span>de 64</span>':'&nbsp;');esc_(o,o.lp,37,30,t);
   o.st.forEach((s,i)=>{const u=(t-36.6-i*.018)/1.5,an=i*2.4,r=40+95*so(u)*(.5+(i*37%50)/80);s.style.opacity=u>0&&u<1?1-u:0;s.style.left=(96+Math.cos(an)*r)+'px';s.style.top=(118+Math.sin(an)*r*.75+30*u*u)+'px'});return}
  const n=p.pre?999:Math.floor((t-p.i)*p.Q),s=o.q.children;s[0].textContent=p.q.slice(0,Math.max(0,n));s[1].textContent=p.q.slice(Math.max(0,n));
  if(p.pre){[o.lp,o.tt].forEach(L=>L&&L.forEach(c=>c.style.clipPath='none'));o.fz.style.opacity=1;o.r.forEach(r=>r.setAttribute('stroke-dashoffset',0));return}
  if(o.an){const u=so((t-p.A)/.5);o.an.style.opacity=u*.95;o.ra.forEach(r=>r.setAttribute('stroke-dashoffset',1.1-1.1*so((t-p.A-.15)/.45)))}
  esc_(o,o.lp,p.L,p.lp.length>80?42:32,t);const tn=o.nib.style.opacity;esc_(o,o.tt,p.I,p.tt.length>60?25:18,t);
  const u=so((t-p.F)/.35);o.fz.style.opacity=u;o.fz.style.transform=`translateY(${(1-u)*6}px)`;
  if(o.r){o.te.style.opacity=1-.45*cl((t-p.E-.3)/.4);o.r.forEach((r,i)=>r.setAttribute('stroke-dashoffset',1.1-1.1*so((t-p.E-i*.25)/.45)));esc_(o,o.ct,p.C,22,t)}
  if(o.v)o.v.setAttribute('stroke-dashoffset',1.1-1.1*so((t-p.V)/.45));
 });
 const c=conta(t),e2=z.querySelector('.cdT em');e2.textContent=c+' de 64';z.querySelector('.cdB i').style.width=c/64*100+'%';
 const r=es((t-12.9)/.6);z.querySelector('.cdR u').style.transform=`translateX(${100*r}%)`;const sp=z.querySelectorAll('.cdR span');sp[0].style.color=r<.5?'#e6f0fb':'';sp[1].style.color=r>=.5?'#e6f0fb':'';
 // o quarto: anotando → olhando a correção
 const i=Math.floor(t*24)%120,k=cl((t-8.0)/.4)*(1-cl((t-11.3)/.4));const A=z.querySelector('#ia'),B=z.querySelector('#ib');A.src=S.im.anotando[i].src;B.src=S.im.olhando[i].src;B.style.opacity=k;
 // o quadro
 const o=S.pg[Math.min(cur,6)],p=o.p,v=z.querySelector('.stVidro');let h='';
 if(p.fim)h=`<span class="stHolo lema"><i>${t>35.3?Math.round(40+6*so((t-35.5)/1.3))+' de 64':'A nota…'}</i><i>${t>36.6?'Passou!':''}</i></span>`;
 else{const n=p.pre?99:Math.max(0,Math.floor((t-p.i)*p.Q)),ok=p.fz[1]==='b';h=`<span class="stHolo"><small>${D}</small><i class="qd">${esc(p.q.slice(0,n))}</i>`+(!p.pre&&t>p.F?`<small class="${ok?'ok':'mau'}">O que ela fez</small><i class="r ${ok?'ok':'mau'}">${p.fz[0]}${ok?' ✓':''}</i>`:'')+'</span>'}
 v.innerHTML=h;const qd=v.querySelector('.qd');if(qd){qd.style.fontSize='33px';qd.style.lineHeight='38px'}
};
window.falas=()=>P.filter(p=>p.i!==undefined).flatMap(p=>[[p.L,p.lp.length/(p.lp.length>80?42:32),'l'],[p.I,p.tt.length/(p.tt.length>60?25:18),'t']].concat(p.C?[[p.E,.5,'r'],[p.C,p.ct.length/22,'t']]:[[p.V,.4,'v']])).concat([[33.9,16/14,'t'],[37,56/30,'l'],[36.6,1,'f']],FL.map(f=>[f[0],f[1],'p']));
})();
