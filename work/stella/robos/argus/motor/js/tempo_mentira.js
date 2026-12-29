// ARGUS · o TEMPO DE MENTIRA da foto (dono 30/11 08:30). Entra antes do app (depois da base e do relógio) só quando o Argus tira a FOTO
// (gravar e comparar retratos): o relógio, os temporizadores, os quadros de animação e o performance.now só andam quando o Argus manda
// (window.__argusTempo.avanca(ms)) — a foto sai do MESMO instante em qualquer máquina (o Mochi que pisca, a contagem, o carrossel).
// Nos testes de tempo e de toque ele NÃO entra: lá vale o relógio de verdade. A base do Argus guardou o relógio de verdade antes (__argusReal).
// solta(): a aba deixa de ser foto e vira a TELA de um olho (o aparelho dele, 15/12) — o tempo de mentira passa a andar junto com o de
// verdade (o temporizador de verdade, guardado antes de trocar, empurra 16 ms a cada 16 ms — 28/12: eram 50, e a tela do olho andava a 20 passos por segundo, aos pulinhos, antes mesmo de virar vídeo): nada que já estava marcado se perde, e o toque
// do olho (que espera a curva da animação) termina. Sem isto o toque esperava para sempre (02:15: "Toque nele" travou 60 s).
(()=>{if(window.__argusTempo||!window.__ArgusFakeTimers)return;
 const real=window.setInterval.bind(window);
 const c=window.__ArgusFakeTimers.withGlobal(window).install({now:__T0__,toFake:['setTimeout','clearTimeout','setInterval','clearInterval','Date','requestAnimationFrame','cancelAnimationFrame','performance'],loopLimit:100000});
 window.__argusTempo={avanca:ms=>{try{c.tick(ms)}catch(e){return 'erro: '+e}return c.now},agora:()=>c.now,pendentes:()=>c.countTimers(),solta:()=>{if(!window.__argusSolto)window.__argusSolto=real(()=>{try{c.tick(16)}catch(e){}},16);return 1}};})();
