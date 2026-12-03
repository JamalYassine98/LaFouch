  // ===== O app é só escuro (dono 02/12 09:39): sem escolha de tema. =====
  // As barras do Android (em cima e embaixo) na cor do fundo do app, uma vez ao abrir (plugin LfBars, v464).
  // Quando o dono pedir um APK novo, esta cor vai para o tema do próprio Android e esta chamada sai.
  try {
    var LFB = window.Capacitor && window.Capacitor.Plugins && window.Capacitor.Plugins.LfBars;
    if (LFB && LFB.set) LFB.set({ cor: '#0f1216', escuro: true }).catch(function () {});
  } catch (e) {}
