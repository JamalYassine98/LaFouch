{
  const p=document.querySelector('openbone-player'),cam=document.createElement('div'),pe=document.createElement('div');cam.id='cam';pe.id='pe';p.before(cam);cam.append(p);cam.after(pe);
  pe.innerHTML='<span id="bs"><button type="button">Chegar perto</button> <button type="button">Chamar</button></span><span id="fps"></span>';
  const [b,c]=pe.querySelectorAll("button"),f=pe.lastChild;c.onclick=()=>window.ela&&ela.chamar();b.onclick=()=>{b.textContent=cam.classList.toggle('perto')?'Ver o quarto':'Chegar perto'};
  f.textContent='Abrindo…';addEventListener('error',e=>{f.textContent='Erro: '+e.message});addEventListener('unhandledrejection',e=>{f.textContent='Erro: '+(e.reason&&e.reason.message||e.reason)});
  let n=0,t0=0,antes=null;const conta=t=>{const P=p.player;if(P&&P!==antes&&P.instance){antes=P;window.ela=vida(P.instance,MEDIDAS);const d=P.draw.bind(P);P.draw=(...a)=>{n++;return d(...a)}}if(!t0)t0=t;if(t-t0>=1000){if(n)f.textContent=Math.round(n*1000/(t-t0))+' por segundo';n=0;t0=t}requestAnimationFrame(conta)};requestAnimationFrame(conta);
}
