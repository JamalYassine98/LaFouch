/* IDEIAS 23 · a conversa da Lana com o MOTOR DE VERDADE dela (MOCHI do site, só na cópia de teste do kit).
   Dono 29/11 21:50–22:02: a Lana fica em cima (o quadro livre para ler), com todas as animações dela, a bandeja de lentes
   (ela pega a lente e lança no quadro), sem WhatsApp/compartilhar, a Luna trabalha por trás (nada aparece).
   F(t) desenha a tela no instante t; as ações da Lana são marcadas uma vez em AGENDA (relógio do teste). */
(function(){
const $=s=>document.querySelector('#lxdemo '+s);
const ease=x=>1-Math.pow(1-Math.min(1,Math.max(0,x)),4);
const VEL=30;
const CENAS=[[1,0,8,'','‹ Início'],[9,8,17.5,'Etapa 1 de 5','‹ Voltar'],[2,17.5,25,'Etapa 2 de 5','‹ Voltar'],[3,25,34,'Etapa 3 de 5','‹ Voltar'],[4,34,64,'Etapa 4 de 5','‹ Voltar'],[5,64,75,'Etapa 5 de 5','‹ Início']];
const LEG=[[0.6,'Oi, Maria! Que bom te ver por aqui. Eu sou a Lana.'],[3.6,'Vou te ajudar a descobrir o grau do seu óculos de leitura. É rapidinho!'],
[8.4,'Me conta uma coisa: você tem dificuldade só pra ler de perto, ou pra ver de longe também?'],[13.4,'Ah, então é com esse teste mesmo! Isso é super comum, viu?'],
[17.9,'E pra eu já começar pela lente certa: quantos anos você tem?'],[22.3,'Obrigada! Então vamos começar pela lente +2.50.'],
[25.4,'Agora pode tirar os óculos, tá? E segura o celular a um palmo do rosto.'],[28.0,'Afasta só mais um pouquinho…'],[29.8,'Isso, perfeito! Me avisa quando estiver pronta.'],
[35.6,'Lê pra mim, em voz alta, o que está escrito no quadro.'],[39.6,'Muito bem!'],[41.4,'E agora, com essa um pouco mais fraca?'],[45.0,'Isso mesmo!'],
[46.6,'E com esta aqui?'],[49.9,'Sem problema nenhum! Isso é normal depois dos 40.'],[52.4,'Vamos tentar uma no meio do caminho.'],
[54.6,'Lê essa pra mim?'],[57.9,'Ótimo!'],[59.2,'Agora só pra eu ter certeza, lê essa outra?'],
[64.4,'Prontinho, Maria! O seu grau é +1.75.'],[68.4,'Se quiser, passa na loja pra experimentar. Vai ser um prazer te receber!']];
const OUVE=[[11.6,12.8],[20.4,21.6],[31.6,32.6],[38,39.2],[43.4,44.6],[47.9,49.1],[56,57.2],[61.2,62.4]];
const FALA=[[12.8,'“Só de perto.”'],[21.6,'“Sessenta e um.”'],[32.6,'“Pronto.”'],[39.2,'“Bom café.”'],[44.6,'“Leia a bula antes.”'],[49.1,'“Hum… tá embaçado.”'],[57.2,'“O bolo saiu do forno.”'],[62.4,'“A mesa é nova.”']];
/* rodadas: [início, lente, frase, tamanho, hora do "leu certinho", texto, lança a lente?] */
const RODADAS=[[34.4,'+2.50','Bom café!',30,39.5,'Leu certinho!',1],[40.6,'+2.00','Leia a bula antes.',24,44.9,'Leu certinho!',1],[46,'+1.50','Não use se violado.',17,0,'',1],
[53.8,'+1.75','O bolo saiu do forno.',20,57.5,'Leu certinho!',1],[58.8,'+1.75','A mesa é nova.',20,62.7,'Confirmado!',0]];
const LENTES=['+3.00','+2.50','+2.00','+1.75','+1.50','+1.25','+1.00'];
const TOQUES=[[7.0,'#b1'],[73,'#b5']];
let M=null;
function ultimo(L,t){let r=null;for(const e of L)if(e[0]<=t)r=e;return r}
function centro(el){const r=el.getBoundingClientRect();return [r.left+r.width/2,r.top+r.height/2]}
function ang(a,b){return Math.atan2(b[1]-a[1],b[0]-a[0])*180/Math.PI}
function maoLana(){const r=M.el.getBoundingClientRect();return [r.left+r.width*.82,r.top+r.height*.62]}
/* ---------- a Lana ---------- */
function monta(){
  const D=document.querySelector('#lxdemo'),lw=$('#lw'),r=lw.getBoundingClientRect();
  M=window.__LXMOCHI(D,r.left,r.top);M.el.style.opacity=1;M.rel=1;M.modo='livre';M.ocioso=false;M.vara(0);window.__lana=M;
  $('#bdj').innerHTML=LENTES.map(g=>'<i data-g="'+g+'">'+g+'</i>').join('');
  const v=document.createElement('div');v.className='voa';v.id='lxvoa';D.appendChild(v);
  agenda()}
function em(t,f){setTimeout(()=>{try{f()}catch(e){console.log('lana',e)}},Math.round(t*1000))}
function agenda(){
  /* a boca acompanha cada fala (mesmo ritmo da legenda) */
  LEG.forEach(l=>em(l[0],()=>{M.rel=1;M.fala(Math.round(l[1].length/VEL*1000)+250)}));
  /* chegada: tchau */
  em(0.3,()=>M.acena());
  /* escuta: olha para a pessoa; resposta boa: balança a cabeça que sim */
  OUVE.forEach(o=>em(o[0],()=>M.olha(0,0.3)));
  em(12.9,()=>M.sim());em(21.7,()=>M.sim());em(32.7,()=>M.sim());
  em(13.4,()=>M.olhaPara(...centro($('#pp1'))));em(21.9,()=>M.olhaPara(...centro($('#o60'))));
  /* preparar: ajeita os óculos quando pede para tirar os óculos; joinha quando a distância fica certa */
  em(25.6,()=>M.gesto('ajusta'));em(29.6,()=>M.gesto('joinha'));
  /* medida: pega a lente na bandeja, lança no quadro e aponta para a frase */
  RODADAS.forEach(r=>{
    if(r[6]){em(r[0],()=>{M.vara(0);const ch=$('#bdj [data-g="'+r[1]+'"]');M.olhaPara(...centro(ch));M.bracos(null,Math.max(10,Math.min(80,ang(maoLana(),centro(ch)))))})}
    em(r[0]+1.25,()=>{M.vara(1);const f=centro($('#frase'));M.mira(Math.max(20,Math.min(85,ang(maoLana(),f))),30,420);M.olhaPara(...f)});
    if(r[4])em(r[4]-0.1,()=>{M.sim()});
  });
  em(49.3,()=>{M.inclina(-9)});em(52.4,()=>{M.inclina(0)});
  em(62.8,()=>M.gesto('palminha'));
  /* resultado: comemora */
  em(64.1,()=>{M.vara(0);M.cara('f');M.gesto('comemora')});em(66.6,()=>M.cara('n'));
  em(70.5,()=>M.acena());
}
/* ---------- a tela ---------- */
function F(t){
  const c=CENAS.find(c=>t>=c[1]&&t<c[2])||CENAS[CENAS.length-1];
  $('#et').textContent=c[3];$('#back').textContent=c[4];
  for(const k of CENAS){const s=$('#s'+k[0]);
    if(k!==c){s.style.opacity=0;continue}
    const ent=ease((t-k[1]-0.25)/0.45),sai=Math.min(1,Math.max(0,(k[2]-t)/0.2));
    s.style.opacity=(k[0]===1&&t<0.25?1:Math.min(ent,sai)).toFixed(3);s.style.transform='translateY('+((1-ent)*8).toFixed(2)+'px)'}
  const l=ultimo(LEG,t),leg=$('#leg');
  if(l){leg.textContent=l[1].slice(0,Math.floor((t-l[0])*VEL))}else leg.textContent='';
  const o=OUVE.find(o=>t>=o[0]&&t<o[1]),ov=$('#ouve');
  ov.style.opacity=o?Math.min(1,(t-o[0])/0.2,(o[1]-t)/0.2).toFixed(2):0;
  [...$('#wav').children].forEach((b,i)=>b.style.height=(4+12*Math.abs(Math.sin(t*7+i*1.3))).toFixed(1)+'px');
  const f=ultimo(FALA,t),tr=$('#tr');
  if(f&&(!l||l[0]<f[0])&&f[0]>=c[1]){tr.innerHTML='Você: <b>'+f[1]+'</b>';tr.style.opacity=Math.min(1,(t-f[0])/0.25)}else{tr.innerHTML='';tr.style.opacity=0}
  $('#pp1').style.color=t>=13?'#5A2443':'';$('#o60').style.color=t>=21.8?'#5A2443':'';
  /* sensor de ré */
  const na=t>=29.5,q=$('#q3');
  q.style.boxShadow=na?'0 0 0 6px rgba(47,107,71,'+(0.09*ease((t-29.5)/0.5))+'),0 0 26px rgba(47,107,71,'+(0.19*ease((t-29.5)/0.5))+')':'none';
  $('#d3').textContent=na?'Assim está ótimo!':'Um pouco mais longe…';$('#d3b').textContent=na?'≈ 30 cm · um palmo':'≈ '+Math.round(20+Math.min(1,(t-25)/4.5)*8)+' cm';
  $('#dm').style.color=na?'#2f6b47':'#72656D';$('#cel').style.transform='scale('+(na?1:1.12-Math.min(1,(t-25)/4.5)*.12).toFixed(3)+')';
  /* medida: bandeja, lente voando e quadro */
  const r=ultimo(RODADAS,t),v=document.getElementById('lxvoa'),q4=$('#q4');
  [...$('#bdj').children].forEach(ch=>{const g=ch.dataset.g,usada=RODADAS.some(x=>x[1]===g&&x[0]+1.2<=t&&r&&r[1]!==g),vez=r&&r[1]===g&&t>=r[0]+0.5;ch.className=vez?'vez':usada?'us':''});
  if(r){const fly=r[6]?(t-r[0]-0.5)/0.7:2,lab=$('#lente'),fr=$('#frase');
    const pronto=!r[6]||t>=r[0]+1.2;
    lab.textContent='LENTE '+(pronto?r[1]:(ultimo(RODADAS.filter(x=>x[0]<r[0]),t)||r)[1]);
    if(r[6]&&fly>=0&&fly<=1){const a=centro($('#bdj [data-g="'+r[1]+'"]')),b=centro(lab),k=ease(fly),x=a[0]+(b[0]-a[0])*k,y=a[1]+(b[1]-a[1])*k-Math.sin(Math.PI*fly)*70,sc=1+0.5*Math.sin(Math.PI*fly);
      v.style.left=x+'px';v.style.top=y+'px';v.style.opacity=1;v.style.transform='scale('+sc.toFixed(3)+') rotate('+(-14+14*k).toFixed(1)+'deg)'}else v.style.opacity=0;
    const enc=r[6]?(t-r[0]-1.2)/0.6:2;q4.style.boxShadow=enc>=0&&enc<=1?'0 0 0 '+(6*(1-enc)).toFixed(1)+'px rgba(90,36,67,'+(0.22*(1-enc)).toFixed(3)+')':'none';
    const pr=RODADAS[RODADAS.indexOf(r)-1];if(pronto){fr.textContent=r[2];fr.style.fontSize=r[3]+'px';fr.style.opacity=ease((t-(r[6]?r[0]+1.2:r[0]))/0.35).toFixed(3)}else if(pr){fr.textContent=pr[2];fr.style.fontSize=pr[3]+'px';fr.style.opacity=(1-ease((t-r[0])/0.3)).toFixed(3)}else fr.style.opacity=0;
    const ok=$('#ok');ok.lastChild.textContent=r[5];ok.style.opacity=r[4]&&t>=r[4]?Math.min(1,(t-r[4])/0.25):0}
  else v.style.opacity=0;
  const g=ease((t-64.6)/0.7);$('#grau').style.opacity=g;$('#grau').style.transform='scale('+(0.96+0.04*g)+')';
  $('#rec').style.opacity=ease((t-66.5)/0.5);
  const tp=TOQUES.find(x=>t>=x[0]&&t<x[0]+0.6),rp=$('#rip');
  if(tp){const b=$(tp[1]).getBoundingClientRect(),k=(t-tp[0])/0.6;rp.style.left=(b.left+b.width/2)+'px';rp.style.top=(b.top+b.height/2)+'px';rp.style.opacity=(0.18*(1-k)).toFixed(3);rp.style.transform='scale('+(0.3+1.5*k)+')'}else rp.style.opacity=0;
}
window.LXF=F;window.LXMONTA=monta;window.LXDUR=75;
})();
