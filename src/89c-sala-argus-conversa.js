  // A MESA DA STELLA — QUEM FALA (aprovado 03/12 08:40–09:09; parte 2 das Conversas, dono 05/12 22:39): a resposta do robô no chat único
  // (src/nucleo/chat-unico.js) faz QUEM FALA crescer e o aro dele acender (a cena). A fala em si fica só no CARTÃO da conversa
  // (ajuste aprovado 12/12 21:34, dono 21:13: "o balão de baixo é melhor para conversas, assim polui menos a tela") — saiu o balão
  // holográfico em cima do retrato. null = a vez do dono (ninguém cresce).
  function msFala(m) {
    var cena = typeof ML === 'object' && ML.cena;
    if (cena && cena.fala) cena.fala(m ? m.de : null);
    return !!(m && cena && cena.fala);
  }
