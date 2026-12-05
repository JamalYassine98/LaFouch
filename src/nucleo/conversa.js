  // ===== A CONVERSA — UM COMPONENTE SÓ (dono 03/12 08:40: "uma caixa de conversa única"; 05/12 17:19: "é o mesmo chat") =====
  // O mesmo desenho e o mesmo jeito para toda conversa do app: a da MESA (o laboratório: o dono e as sessões) e a do ESCRITÓRIO de
  // cada robô (hoje o Argus). Muda só com quem se fala (o título, o "Fale com …" e para onde vai a mensagem). Dois estados:
  //   FECHADA: o botão redondo no canto (a bolinha avisa resposta nova) — ou, "presa" (doca), só a caixa embaixo, sempre à vista;
  //   ABERTA: o painel de baixo com a conversa inteira e a caixa; abre na última mensagem, sobe com o teclado, fecha no ⌄, Esc ou fora.
  // A caixa: o campo "Fale com …" com o MICROFONE dentro (fala vira texto, quando o aparelho sabe) + o enviar redondo ao lado.
  var CV_ICO = function (d) { return '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="' + d + '"/></svg>'; };
  var CV_MIC = 'M12 3a3 3 0 0 1 3 3v5a3 3 0 0 1-6 0V6a3 3 0 0 1 3-3zM5 11a7 7 0 0 0 14 0M12 18v3';
  // o: { id, titulo, ph ("Fale com …"), vazio (texto da conversa vazia), quem(m) (rótulo pequeno em cima da fala, ou ''), envia(texto) }
  function cvCria(o) {
    var c = document.getElementById(o.id);
    if (c && c._cv) return c._cv;
    c = document.createElement('div'); c.id = o.id; c.className = 'cvz';
    c.innerHTML = '<button type="button" class="tvBola" aria-label="Abrir a ' + esc(o.titulo.toLowerCase()) + '">' + CV_ICO('M4 5h16v11H9l-5 4z') + '</button>' +
      '<div class="tvFundo"></div><section class="tvPainel" role="dialog" aria-label="' + esc(o.titulo) + '"><div class="tvTopo"><b>' + esc(o.titulo) + '</b>' +
      '<button type="button" class="tvFecha" aria-label="Fechar a conversa">' + CV_ICO('M6 9l6 6 6-6') + '</button></div><div class="tvLista" aria-live="polite"></div>' +
      '<form class="tvCx"><span class="cvCampo"><input type="text" maxlength="500" aria-label="' + esc(o.ph) + '" placeholder="' + esc(o.ph) + '">' +
      '<button type="button" class="cvMic" aria-label="Falar em vez de escrever">' + CV_ICO(CV_MIC) + '</button></span>' +
      '<button type="submit" class="tvEnv" aria-label="Enviar">' + CV_ICO('M5 12h14M13 6l6 6-6 6') + '</button></form></section>';
    var api = { el: c, msgs: [], vistas: 0 };
    var inp = c.querySelector('input');
    api.abre = function (sim) {
      c.classList.toggle('aberta', !!sim); document.documentElement.classList.toggle('tvTrava', !!sim);
      if (sim) { api.vistas = api.msgs.length; api.desenha(); api.teclado(); } else inp.blur();
      api.bolinha();
    };
    api.teclado = function () { // o painel fica em cima do teclado (o mesmo jeito das janelas de baixo)
      if (!window.visualViewport) return;
      c.style.setProperty('--tvTec', Math.max(0, innerHeight - visualViewport.height - visualViewport.offsetTop) + 'px');
      var L = c.querySelector('.tvLista'); if (L) L.scrollTop = L.scrollHeight;
    };
    api.desenha = function (lista) {
      if (lista) api.msgs = lista;
      var L = c.querySelector('.tvLista');
      L.innerHTML = api.msgs.length ? api.msgs.map(function (m) {
        var q = o.quem ? o.quem(m) : '';
        return '<p class="tvB ' + (m.de === 'dono' ? 'eu' : 'cl') + (m.erro ? ' err' : '') + '">' + (q ? '<small class="tvQuem">' + esc(q) + '</small>' : '') + esc(m.texto) +
          (m.indo ? ' <small>· enviando</small>' : m.pensando ? ' <small>· pensando…</small>' : m.erro ? ' <small>· não foi</small>' : '') + '</p>';
      }).join('') : '<p class="tvVazio">' + esc(o.vazio) + '</p>';
      L.scrollTop = L.scrollHeight;   // sempre na última mensagem
      if (c.classList.contains('aberta')) api.vistas = api.msgs.length;
      api.bolinha();
    };
    api.bolinha = function () { c.querySelector('.tvBola').classList.toggle('nova', api.msgs.slice(api.vistas).some(function (m) { return m.de !== 'dono'; })); };
    api.doca = function (sim) { c.classList.toggle('doca', !!sim); };   // presa embaixo (só a caixa) ou o botão redondo
    api.remove = function () { if (c.classList.contains('aberta')) api.abre(false); c.remove(); };
    c.querySelector('.tvBola').onclick = function () { api.abre(true); };
    inp.onfocus = function () { if (!c.classList.contains('aberta')) api.abre(true); };   // presa: tocar na caixa abre a conversa inteira
    c.querySelector('.tvFecha').onclick = c.querySelector('.tvFundo').onclick = function () { api.abre(false); };
    c.querySelector('form').onsubmit = function (ev) { ev.preventDefault(); var t = inp.value.trim(); if (!t) return; inp.value = ''; o.envia(t, api); };
    // o MICROFONE: a fala vira texto no campo (o reconhecimento do próprio aparelho); aparelho que não sabe = o microfone não aparece
    var Rec = window.SpeechRecognition || window.webkitSpeechRecognition, mic = c.querySelector('.cvMic');
    if (!Rec) mic.hidden = true;
    else mic.onclick = function () {
      var r = new Rec(); r.lang = 'pt-BR'; r.interimResults = false; mic.classList.add('on');
      r.onresult = function (e) { inp.value = (inp.value ? inp.value + ' ' : '') + e.results[0][0].transcript; };
      r.onend = function () { mic.classList.remove('on'); }; r.start();
    };
    document.addEventListener('keydown', function (ev) { if (ev.key === 'Escape' && c.classList.contains('aberta')) api.abre(false); });
    if (window.visualViewport) visualViewport.addEventListener('resize', api.teclado);
    c._cv = api; document.body.appendChild(c); api.desenha();
    return api;
  }
