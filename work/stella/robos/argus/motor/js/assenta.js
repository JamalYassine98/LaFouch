// ARGUS · o movimento acabou? (motor/dedo.py: assenta). O que a página sabe de si: nada mudou nela por 150 ms (base.js: vigia/parou), e
// nenhuma animação do CSS que tem fim ainda corre. A dobra muda uma classe só, e desliza 0,32 s sem mais nada mudar na página: sem olhar as
// animações, media-se no meio do caminho ("abre ali mas não fecha", 01/01/2027). Devolve os ms até a última mudança; null = não acabou em <ate> ms.
async(ate)=>{const A=window.__argus,R=window.__argusReal,t0=R.now(),quadro=()=>new Promise(r=>{requestAnimationFrame(()=>requestAnimationFrame(r));R.st(r,1000)}),
  correm=()=>document.getAnimations().filter(a=>{const t=a.effect&&a.effect.getComputedTiming();return a.playState==='running'&&t&&t.endTime<=ate});
 await quadro();if(!window.__argusVigia)A.vigia();const ms=await A.parou(ate);
 for(;;){const F=correm(),falta=ate-(R.now()-t0);if(!F.length)return ms>=ate-150?null:ms;if(falta<=0)return null;
  await Promise.race([Promise.all(F.map(a=>a.finished.catch(()=>0))),new Promise(r=>R.st(r,falta))]);await quadro()}}
