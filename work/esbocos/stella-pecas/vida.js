/* A VIDA DA STELLA (dono 22/12 14:37: "esse quartinho e dela, pode fazer O QUE quiser")
   Ninguem gravou cena nenhuma. A cabeca QUER (quer), o corpo FAZ (cada parte vai de onde esta ate onde quer chegar), o quarto LEMBRA (o relogio da mesa so anda quando a mao faz).
   vida(instancia, medidas) devolve { chamar(), quer, estado() }.  As medidas e os movimentos saem de ossos.py. */
function vida(I,K){
  const S=I.skeleton,A=I.animationState,G=Math.PI/180,osso=n=>S.boneById_(n),ate01=x=>Math.min(1,Math.max(0,x)),liso=(a,b,x)=>{const u=ate01((x-a)/(b-a));return u*u*(3-2*u)};
  const FAIXAS=['quarto','mesa','olhar','corpo','fala','pisca'],F={};FAIXAS.forEach((n,i)=>{F[n]=A.setAnimation(i,n,n==='quarto',0);F[n].speed=0});
  // ir de onde esta ate onde quer, sem nunca pular: se a vontade muda no meio, segue dali com a velocidade que tinha
  const ir=(x,tempo,calma)=>{let de=x,v0=0,p=1,D=1,alvo=x;const o={x,v:0,para(q){if(q===alvo)return;de=o.x;alvo=q;D=tempo*(.45+.55*Math.sqrt(Math.abs(q-de)));v0=o.v*D;p=0},
    passo(dt){if(p>=1){o.v=0;return}const r=calma?calma(o.x):1;p=Math.min(1,p+dt*r/D);const u=p,h=u*u*u*(10-15*u+6*u*u),k=u-6*u**3+8*u**4-3*u**5,n=de+(alvo-de)*h+v0*k;o.v=dt>0?(n-o.x)/dt:0;o.x=ate01(n);if(p>=1){o.x=alvo;o.v=0}}};return o};
  const mola=(f,am)=>{let x=0,v=0;return(q,dt)=>{const w=2*Math.PI*f,n=Math.max(1,Math.ceil(dt*480)),d=dt/n;for(let i=0;i<n;i++){v+=(w*w*(q-x)-2*am*w*v)*d;x+=v*d}return x}};
  const olhar=ir(0,1.45,a=>1/(1+1.9*Math.exp(-(((a-.10)/.055)**2)))),corpo=ir(0,1.75),ar=ir(0,.55),lento=()=>{let x=0;return(q,dt,s)=>x+=(q-x)*(1-Math.exp(-dt/s))};
  const mechas=Object.entries(K.mechas).map(([n,m])=>({n,...m,preso:0,atras:lento(),mola:mola(m.f,.42)})),cabAtras=lento(),falaAtras=lento();
  let q=0,m=0,ritmo=1,abre=0,fecha=0,pisca=-1,proxima=3,sopro=0,agora=0,vira0=-9,fala=0,espera=0,mostrou=false;
  const quer={olhar:false,mao:'fazer',falar:0};
  const E=K.escreve,noPapel=()=>E.some(([a,b])=>m>a+.01&&m<b-.01);
  // ela decide o que a mao faz enquanto conversa, pelo que esta na mao: acaba a palavra; o que esta no ar segue ate a beira do papel; um desenho comprido fica pela metade, menos se falta pouco
  function onde(){for(const[a,b]of E){if(m<a)return a===E[2][0]?K.toca-.22:Math.max(m,a);if(m<b)return b-a<1||(m-a)/(b-a)>.75?b:m}return K.fim}
  let limite=1e9;
  const vira=v=>{if(quer.olhar===v)return;quer.olhar=v;olhar.para(v?1:0);corpo.para(v?1:0);if(v&&olhar.x<.05)vira0=agora;quer.mao=v?'parar':'fazer';limite=v?onde():1e9};
  const chamar=()=>{vira(true);quer.falar=2.3;espera=1.3;mostrou=mostrou||m>=K.fim};
  const pinta=(id,f)=>{const o=S.slotById_(id),c=o.color;o.color=[c[0],c[1],c[2],f(c[3])]};
  function braco(){   // o ombro anda com o corpo e a mao fica onde esta: o cotovelo se acerta
    const t=osso('tronco'),p=osso('pulso'),r=t.rotation*G,ox=K.cx+t.x+K.ombro[0]*Math.cos(r)-K.ombro[1]*Math.sin(r),oy=K.cy-(t.y+K.ombro[0]*Math.sin(r)+K.ombro[1]*Math.cos(r)),px=p.x+K.cx,py=K.cy-p.y,dx=ox-px,dy=oy-py,d=Math.hypot(dx,dy),f=K.antebraco;
    const u1=59+48*liso(150,205,d),u2=(d-f)*1.012,u=(u1+u2+Math.hypot(u1-u2,14))/2,al=(d*d+f*f-u*u)/(2*d),h=Math.sqrt(Math.max(f*f-al*al,1)),ex=px+dx/d*al-dy/d*h,ey=py+dy/d*al+dx/d*h,a=Math.atan2(ey-py,ex-px)-K.A0,b=Math.atan2(oy-ey,ox-ex)-K.B0;
    for(const s of['','sombra-']){const o=osso(s+'antebraco');o.rotation=o.data.rotation-a/G}const o=osso('braco');o.rotation=o.data.rotation-(b-a)/G;o.scaleX=u/K.braco;
  }
  I.advance=dt=>{
    agora+=dt;q+=dt;sopro+=dt;
    // a mao: so faz se quer, e para devagar
    let ate=limite;if(!quer.olhar&&olhar.x>.12)for(const[a,b]of E)if(m<b-.01){ate=Math.max(m,a);break}   // so escreve olhando para o papel
    const falta=ate-m,vai=ar.x<.03?ate01(falta/.3):0;ritmo+=(Math.min(vai,1)-ritmo)*(1-Math.exp(-dt/.09));if(falta<=0)ritmo=0;m=Math.min(K.fim,m+dt*ritmo,Math.max(m,ate));
    const parada=(quer.olhar||olhar.x>.3)&&(ate-m<.02)&&m<K.fim&&E.some(([a,b])=>m>a+.01&&m<=b+.02);ar.para(parada?1:0);
    // os olhos no senhor: fala, espera, e volta ao que estava fazendo
    olhar.passo(dt);corpo.passo(dt);ar.passo(dt);
    if(quer.olhar&&olhar.x>.97){if(quer.falar>0){quer.falar-=dt;fala+=dt}else if((espera-=dt)<=0)vira(false)}
    if(m>=K.fim&&!mostrou&&!quer.olhar){mostrou=true;vira(true);espera=2.2}   // terminou: quer mostrar
    const fa=quer.falar>0&&olhar.x>.97?ate01(.18+.85*Math.abs(Math.sin(6.6*fala+.9*Math.sin(2.3*fala)))*(.6+.4*Math.sin(3.1*fala+1))):0;abre+=(fa-abre)*(1-Math.exp(-dt/.035));
    if(olhar.x>.985){if(pisca<0){if((proxima-=dt)<=0)pisca=0}else{pisca+=dt;if(pisca>.26){pisca=-1;proxima=1.8+Math.random()*2.8}}}else pisca=-1;fecha=pisca<0?0:Math.min(liso(0,.08,pisca),1-liso(.12,.26,pisca));
    // as faixas
    F.quarto.time=q;F.mesa.time=Math.min(m,K.fim-1e-4);F.olhar.time=Math.min(olhar.x,1-1e-6);F.corpo.time=Math.min(corpo.x,1-1e-6);F.fala.time=abre;F.pisca.time=fecha;
    S.setToSetupPose();A.apply();
    // o que e do corpo dela, por cima do que as maos fazem
    const a=olhar.x,c=corpo.x,res=Math.sin(2*Math.PI*sopro/3.9),w=agora-vira0,giro=(w<.6?.9*Math.sin(Math.PI*ate01(w/.6))**2:0)-5.6*c,t=osso('tronco'),cb=osso('cabeca'),fl=falaAtras(abre,dt,.1);
    t.rotation+=.25*res+giro;t.y+=.5*res+2.4*c-2.4*Math.sin(Math.PI*c);cb.x-=3.2*Math.sin(Math.PI*a);cb.rotation+=-.55*giro+2.2*cabAtras(a,dt,.13)-3.4*Math.sin(Math.PI*a)+1.1*fl*Math.sin(3.1*agora)+.35*Math.sin(2*Math.PI*sopro/3.9-.7);
    for(const z of mechas){if(z.folga){const d=a-z.preso,g=Math.abs(d);z.preso+=Math.sign(d)*Math.max(g-z.folga,0)+Math.sign(d)*Math.min(g,z.folga)*Math.min(1,dt/1.3)}else z.preso=a;osso(z.n).rotation-=z.a*(a-z.mola(z.atras(z.preso,dt,z.d),dt))}
    if(ar.x>0){const l=ar.x,x=6*l,y=12*l;for(const n of['pulso',m<=K.solta?'lapis-marrom':m>=K.pega?'lapis-vermelho':'pulso'].filter((n,i,L)=>L.indexOf(n)===i)){const o=osso(n);o.x+=x;o.y+=y}const o=osso('sombra-pulso');o.x+=x+2*l;o.y+=y-12.5*l;pinta('s-sombra',x=>x*(1-.4*l))}
    pinta('s-quadro-luz',x=>ate01(x+.30*(K.olha[Math.round(m*10)]||0)));
    braco();S.update(dt);S.updateWorldTransform();
  };
  I.advance(0);S.resetPhysics();
  return{chamar,quer,estado:()=>({mesa:+m.toFixed(3),altura:+olhar.x.toFixed(3),corpo:+corpo.x.toFixed(3),ar:+ar.x.toFixed(2),ritmo:+ritmo.toFixed(2),limite,noPapel:noPapel(),...quer})};
}
