// ARGUS · pronta para a FOTO (o mesmo no simulador e no Android): vídeos parados no começo, TODAS as imagens já desenhadas (no máximo 5 s
// de verdade) e as animações do CSS no ponto fixo (base.js A.parar). Uma foto que chega depois da outra não muda o que o Argus vê.
async()=>{for(const v of document.querySelectorAll('video')){try{v.pause();v.currentTime=0}catch(e){}}
 await Promise.race([Promise.all([...document.images].map(i=>i.complete?0:(i.decode?i.decode().catch(()=>0):0))),new Promise(r=>window.__argusReal.st(r,5000))]);
 window.__argus.parar();return 1}
