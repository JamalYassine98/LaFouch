/* IDEIAS 23 · linha do tempo da conversa da Lana (v2, dono 29/11 21:41: falas mais humanas, pergunta perto/longe,
   a Lana aponta para o quadro, a boca mexe quando ela fala, logo oficial do WhatsApp). F(t) desenha o instante t (segundos). */
const $=s=>document.querySelector(s);
const ease=x=>1-Math.pow(1-Math.min(1,Math.max(0,x)),4); /* parecida com a curva aprovada (.165,.84,.44,1) */
const VEL=30; /* letras por segundo da legenda (ritmo da voz) */
const CENAS=[[1,0,8,'','‹ Início'],[9,8,17.5,'Etapa 1 de 5','‹ Voltar'],[2,17.5,25,'Etapa 2 de 5','‹ Voltar'],[3,25,34,'Etapa 3 de 5','‹ Voltar'],[4,34,63,'Etapa 4 de 5','‹ Voltar'],[5,63,74,'Etapa 5 de 5','‹ Início']];
const LEG=[[0.4,'Oi, Maria! Que bom te ver por aqui. Eu sou a Lana.'],[3.4,'Vou te ajudar a descobrir o grau do seu óculos de leitura. É rapidinho!'],
[8.4,'Me conta uma coisa: você tem dificuldade só pra ler de perto, ou pra ver de longe também?'],[13.4,'Ah, então é com esse teste mesmo! Isso é super comum, viu?'],
[17.9,'E pra eu já começar pela lente certa: quantos anos você tem?'],[22.3,'Obrigada! Então vamos começar pela lente +2.50.'],
[25.4,'Agora pode tirar os óculos, tá? E segura o celular a um palmo do rosto.'],[28.0,'Afasta só mais um pouquinho…'],[29.8,'Isso, perfeito! Me avisa quando estiver pronta.'],
[34.3,'Lê pra mim, em voz alta, o que está escrito no quadro.'],[38.6,'Muito bem!'],[40.2,'E agora, com essa um pouco mais fraca?'],[43.6,'Isso mesmo!'],
[45.2,'E com esta aqui?'],[48.6,'Sem problema nenhum! Isso é normal depois dos 40.'],[51.2,'Vamos tentar uma no meio do caminho.'],
[53.2,'Lê essa pra mim?'],[56.4,'Ótimo!'],[57.7,'Agora só pra eu ter certeza, lê essa outra?'],
[63.4,'Prontinho, Maria! O seu grau é +1.75.'],[67.5,'Se quiser, passa na loja pra experimentar. Vai ser um prazer te receber!']];
const OUVE=[[11.6,12.8],[20.4,21.6],[31.6,32.6],[37,38],[42,43],[46.6,47.8],[54.6,55.8],[59.6,60.8]];
const FALA=[[12.8,'“Só de perto.”'],[21.6,'“Sessenta e um.”'],[32.6,'“Pronto.”'],[38,'“Bom café.”'],[43,'“Leia a bula antes.”'],[47.8,'“Hum… tá embaçado.”'],[55.8,'“O bolo saiu do forno.”'],[60.8,'“A mesa é nova.”']];
const RODADAS=[[34,'+2.50','Bom café!',30,38.3,'Leu certinho!'],[40,'+2.00','Leia a bula antes.',24,43.3,'Leu certinho!'],[45,'+1.50','Não use se violado.',17,0,''],
[53,'+1.75','O bolo saiu do forno.',20,56.1,'Leu certinho!'],[57.5,'+1.75','A mesa é nova.',20,61.1,'Confirmado!']];
const TOQUES=[[7.0,'#b1'],[72,'#b5']];
function ultimo(L,t){let r=null;for(const e of L)if(e[0]<=t)r=e;return r}
function F(t){
  const c=CENAS.find(c=>t>=c[1]&&t<c[2])||CENAS[CENAS.length-1];
  $('#et').textContent=c[3];$('#back').textContent=c[4];
  for(const k of CENAS){const s=$('#s'+k[0]);
    if(k!==c){s.style.opacity=0;continue}
    const ent=ease((t-k[1]-0.25)/0.45),sai=Math.min(1,Math.max(0,(k[2]-t)/0.2));
    s.style.opacity=(k[0]===1&&t<0.25?1:Math.min(ent,sai)).toFixed(3);s.style.transform='translateY('+((1-ent)*8).toFixed(2)+'px)'}
  /* legenda no ritmo da voz; "falando" enquanto ainda escreve (+0,3 s de fim de frase) */
  const l=ultimo(LEG,t),leg=$('#leg');let fal=false;
  if(l){const n=Math.floor((t-l[0])*VEL);leg.textContent=l[1].slice(0,n);fal=(t-l[0])<l[1].length/VEL+0.3}else leg.textContent='';
  /* na medida a Lana vai para o lado do quadro e aponta; no alto fica só a legenda */
  const med=c[0]===4,lw=$('#lw');
  const em=med?ease((t-34-0.1)/0.5):0;lw.style.opacity=(1-em).toFixed(3);lw.style.width=(92*(1-em)).toFixed(1)+'px';
  /* boca: abre e fecha quando fala, "o" pequeno quando escuta ou espera */
  const ab=fal?(2+7*Math.abs(Math.sin(t*14))*(0.6+0.4*Math.abs(Math.sin(t*5.3)))):0;
  for(const b of [$('#boca'),$('#boca2')]){const w=fal?8:6,h=fal?Math.max(2,ab):6;b.style.width=w+'px';b.style.height=h.toFixed(1)+'px';b.style.marginLeft=(-w/2)+'px';b.style.marginTop=(-h/2).toFixed(1)+'px'}
  /* escutando */
  const o=OUVE.find(o=>t>=o[0]&&t<o[1]);const ov=$('#ouve');
  ov.style.opacity=o?Math.min(1,(t-o[0])/0.2,(o[1]-t)/0.2).toFixed(2):0;
  [...$('#wav').children].forEach((b,i)=>b.style.height=(4+12*Math.abs(Math.sin(t*7+i*1.3))).toFixed(1)+'px');
  /* o que a pessoa disse: fica até a próxima fala da Lana */
  const f=ultimo(FALA,t),tr=$('#tr');
  if(f&&(!l||l[0]<f[0])&&f[0]>=c[1]){tr.innerHTML='Você: <b>'+f[1]+'</b>';tr.style.opacity=Math.min(1,(t-f[0])/0.25)}else{tr.innerHTML='';tr.style.opacity=0}
  /* a Lana respira */
  $('#lan').style.transform='translateY('+(Math.sin(t*2.2)*1.6).toFixed(2)+'px)';
  $('#ap').style.transform='translateY('+(Math.sin(t*2.2)*1.2).toFixed(2)+'px)';
  /* perto/longe e idade escolhidos */
  $('#pp1').style.color=t>=13?'#5A2443':'';$('#o60').style.color=t>=21.8?'#5A2443':'';
  /* 3 · distância: sensor de ré */
  const na=t>=29.5,q=$('#q3');
  q.style.boxShadow=na?'0 0 0 6px rgba(47,107,71,'+(0.09*ease((t-29.5)/0.5))+'),0 0 26px rgba(47,107,71,'+(0.19*ease((t-29.5)/0.5))+')':'none';
  $('#d3').textContent=na?'Assim está ótimo!':'Um pouco mais longe…';$('#d3b').textContent=na?'≈ 30 cm · um palmo':'≈ '+Math.round(20+Math.min(1,(t-25)/4.5)*8)+' cm';
  $('#dm').style.color=na?'#2f6b47':'#72656D';$('#cel').style.transform='scale('+(na?1:1.12-Math.min(1,(t-25)/4.5)*.12).toFixed(3)+')';
  /* 4 · rodadas da medida */
  const r=ultimo(RODADAS,t);
  if(r){$('#lente').textContent='LENTE '+r[1];const fr=$('#frase');fr.textContent=r[2];fr.style.fontSize=r[3]+'px';
    fr.style.opacity=(t<34.6?1:ease((t-r[0])/0.35)).toFixed(3);
    const ok=$('#ok');ok.lastChild.textContent=r[5];ok.style.opacity=r[4]&&t>=r[4]?Math.min(1,(t-r[4])/0.25):0}
  /* 5 · o grau aparece */
  const g=ease((t-63.6)/0.7);$('#grau').style.opacity=g;$('#grau').style.transform='scale('+(0.96+0.04*g)+')';
  $('#rec').style.opacity=ease((t-65.5)/0.5);
  /* toque */
  const tp=TOQUES.find(x=>t>=x[0]&&t<x[0]+0.6),rp=$('#rip');
  if(tp){const b=$(tp[1]).getBoundingClientRect(),k=(t-tp[0])/0.6;rp.style.left=(b.left+b.width/2)+'px';rp.style.top=(b.top+b.height/2)+'px';rp.style.opacity=(0.18*(1-k)).toFixed(3);rp.style.transform='scale('+(0.3+1.5*k)+')'}else rp.style.opacity=0;
}
window.F=F;window.DUR=74;F(0);
