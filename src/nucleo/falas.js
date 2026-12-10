  // ===== O BANCO DE FALAS: A VOZ DOS ROBÔS NA CONVERSA (esboço argus-fala, dono 10/12: "será que não tem um banco de voz?") =====
  // A resposta do robô chega em TEXTO, na hora, como sempre. Quando ela traz a ETIQUETA da fala (m.fala = robô + frase + versão da voz,
  // feita pelo cérebro), o SOM mora no banco: stellaVozes/<robô>/<etiqueta>.mp3 (o mesmo lugar e a mesma regra das vozes da tela Voz),
  // gravado UMA vez pelo estúdio do PC. O app só busca e toca:
  //   frase que já está no banco = toca na hora (mesmo com o PC desligado); frase nova = "preparando a voz" até o estúdio gravar.
  // A versão da voz faz parte da etiqueta: voz melhorada pela escola = etiqueta nova = o banco regrava sozinho; aqui nada muda.
  // UMA chave de som para tudo o que fala na conversa (S.somRobos; a voz do aparelho do modo conversa obedece à mesma — conversa.js).
  var BF = { st: {}, som: {}, el: null, tocando: '' }, BF_PRAZO = 90000;
  // UM jeito de baixar um som das vozes (o banco de falas e a tela Voz): o arquivo do Storage, com o login do dono → o endereço para tocar
  function bfBaixa(cam) {
    return nvToken().then(function (t) { return fetch('https://firebasestorage.googleapis.com/v0/b/' + CANAL.nuvem.balde + '/o/' + encodeURIComponent(cam) + '?alt=media', { headers: { Authorization: 'Firebase ' + t } }); })
      .then(function (x) { if (!x.ok) throw new Error('http ' + x.status); return x.blob(); }).then(function (b) { return URL.createObjectURL(b); });
  }
  function bfLigada() { return S.somRobos !== false; }
  function bfEstado(m) { return BF.tocando === m.fala ? 'falando' : BF.st[m.fala] || 'pronta'; }   // preparando · pronta · falando · sem
  // o aparelho só deixa tocar som depois de um TOQUE do dono: o tocador nasce no toque de Enviar (chatEnvia) e é o mesmo para todas as falas
  function bfAbre() {
    if (!BF.el) { BF.el = new Audio(); BF.el.onended = BF.el.onerror = function () { BF.tocando = ''; chatDesenha(); }; }
    return BF.el;
  }
  function bfPara() { if (BF.el) BF.el.pause(); BF.tocando = ''; chatDesenha(); }
  function bfToca(ch) {
    var a = bfAbre(); a.src = BF.som[ch]; BF.tocando = ch; chatDesenha();
    var p = a.play(); if (p && p.catch) p.catch(function () { if (BF.tocando === ch) { BF.tocando = ''; chatDesenha(); } });
  }
  // busca a fala no banco; sozinha = toca quando chegar (a resposta que acabou de chegar, ou o toque no alto-falante)
  function bfBusca(robo, ch, sozinha) {
    var pronta = function () { BF.st[ch] = 'pronta'; if (sozinha && bfLigada()) bfToca(ch); else chatDesenha(); };
    if (BF.som[ch]) return pronta();
    if (BF.st[ch] === 'preparando') return;
    BF.st[ch] = 'preparando'; chatDesenha();
    var t0 = Date.now();
    (function olha() {   // ainda não está no banco = o estúdio do PC está gravando: olha de novo a cada 3 s (o mesmo passo da resposta), até 90 s
      bfBaixa('stellaVozes/' + robo + '/' + ch + '.mp3').then(function (u) { BF.som[ch] = u; pronta(); },
        function () { if (Date.now() - t0 > BF_PRAZO) { BF.st[ch] = 'sem'; return chatDesenha(); } setTimeout(olha, 3000); });
    })();
  }
  function bfToque(m) { if (BF.tocando === m.fala) bfPara(); else bfBusca(m.de, m.fala, true); }   // o alto-falante do balão: toca de novo / para
  function bfChave() { S.somRobos = !bfLigada(); if (!bfLigada()) { bfPara(); if (window.speechSynthesis) speechSynthesis.cancel(); } saveSoon(); chatDesenha(); }
  if (/(^|[#&])test\b/.test(location.hash)) window.__falaEsboco = function (ch, st) { BF.tocando = st === 'falando' ? ch : ''; BF.st[ch] = st === 'falando' ? 'pronta' : st; chatDesenha(); };
