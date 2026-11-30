// ARGUS · o TEMPO DE MENTIRA da foto (dono 30/11 08:30). Entra antes do app (depois da base e do relógio) só quando o Argus tira a FOTO
// (gravar e comparar retratos): o relógio, os temporizadores, os quadros de animação e o performance.now só andam quando o Argus manda
// (window.__argusTempo.avanca(ms)) — a foto sai do MESMO instante em qualquer máquina (o Mochi que pisca, a contagem, o carrossel).
// Nos testes de tempo e de toque ele NÃO entra: lá vale o relógio de verdade. A base do Argus guardou o relógio de verdade antes (__argusReal).
(()=>{if(window.__argusTempo||!window.__ArgusFakeTimers)return;
 const c=window.__ArgusFakeTimers.withGlobal(window).install({now:__T0__,toFake:['setTimeout','clearTimeout','setInterval','clearInterval','Date','requestAnimationFrame','cancelAnimationFrame','performance'],loopLimit:100000});
 window.__argusTempo={avanca:ms=>{try{c.tick(ms)}catch(e){return 'erro: '+e}return c.now},agora:()=>c.now,pendentes:()=>c.countTimers()};})();
