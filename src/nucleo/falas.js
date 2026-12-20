  // ===== O BANCO DE FALAS: A VOZ DOS ROBÔS NA CONVERSA (esboço argus-fala, dono 10/12: "será que não tem um banco de voz?") =====
  // A resposta do robô chega em TEXTO, na hora, como sempre. Quando ela traz as ETIQUETAS das falas (m.falas: uma por FRASE da resposta,
  // na ordem — dono 10/12 16:09; etiqueta = robô + frase + versão da voz, feita pelo cérebro), o SOM de cada frase mora no banco: stellaVozes/<robô>/<etiqueta>.mp3 (o mesmo lugar e a mesma regra das vozes da tela Voz),
  // gravado UMA vez pelo estúdio do PC. O app só busca e toca:
  //   frase que já está no banco = toca na hora (mesmo com o PC desligado); frase nova = "preparando a voz" até o estúdio gravar.
  // A versão da voz faz parte da etiqueta: voz melhorada pela escola = etiqueta nova = o banco regrava sozinho; aqui nada muda.
  // UMA chave de som para tudo o que fala na conversa (S.somRobos; a voz do aparelho do modo conversa obedece à mesma — conversa.js).
  var BF = { st: {}, som: {}, vindo: {}, el: null, tocando: '', vez: 0 }, BF_PRAZO = 90000;
  // UM jeito de baixar um arquivo do Storage com o login do dono → o endereço para usar: o som das vozes (o banco de falas e a tela Voz) e a
  // arquivo que quem responde manda na conversa (chatArquivoPede, nucleo/chat-unico.js)
  function bfBaixa(cam) {
    return nvToken().then(function (t) { return fetch('https://firebasestorage.googleapis.com/v0/b/' + CANAL.nuvem.balde + '/o/' + encodeURIComponent(cam) + '?alt=media', { headers: { Authorization: 'Firebase ' + t } }); })
      .then(function (x) { if (!x.ok) throw new Error('http ' + x.status); return x.blob(); }).then(function (b) { return URL.createObjectURL(b); });
  }
  // O ENDEREÇO DE ABRIR um arquivo da nuvem (o vídeo e o documento que quem responde manda — chatArquivoAbre): o link com a senha do próprio
  // arquivo, que só quem pode LER o arquivo consegue pedir (o dono). Serve ao tocador (o vídeo toca sem baixar inteiro antes) e ao aparelho
  // (o navegador dele abre ou guarda o documento — dentro do aplicativo, um link de baixar comum não abre nada)
  function bfLink(cam) {
    var u = 'https://firebasestorage.googleapis.com/v0/b/' + CANAL.nuvem.balde + '/o/' + encodeURIComponent(cam);
    return nvToken().then(function (t) { return fetch(u, { headers: { Authorization: 'Firebase ' + t } }); })
      .then(function (x) { if (!x.ok) throw new Error('http ' + x.status); return x.json(); })
      .then(function (j) { var k = String(j.downloadTokens || '').split(',')[0]; if (!k) throw new Error('sem link'); return u + '?alt=media&token=' + encodeURIComponent(k); });
  }
  function bfLigada() { return S.somRobos !== false; }
  function bfId(m) { return m.falas.join('+'); }   // a fala inteira de uma resposta = as frases dela, na ordem
  function bfEstado(m) { var id = bfId(m); return BF.tocando === id ? 'falando' : BF.st[id] || 'pronta'; }   // preparando · pronta · falando · sem
  // o aparelho só deixa tocar som depois de um TOQUE do dono: o tocador nasce no toque de Enviar (chatEnvia) e é o mesmo para todas as falas
  function bfAbre() { return BF.el || (BF.el = new Audio()); }
  function bfPara() { BF.vez++; if (BF.el) BF.el.pause(); BF.tocando = ''; chatDesenha(); }
  // UMA frase do banco → o endereço para tocar. Ainda não está lá = o estúdio do PC está gravando: olha de novo a cada 3 s (o mesmo passo
  // da resposta), até 90 s. Quem pede a mesma frase ao mesmo tempo espera a mesma busca; frase já baixada não é baixada de novo.
  function bfUma(robo, et) {
    if (BF.som[et]) return Promise.resolve(BF.som[et]);
    if (BF.vindo[et]) return BF.vindo[et];
    var t0 = Date.now();
    return BF.vindo[et] = new Promise(function (ok, nao) {
      (function olha() {
        bfBaixa('stellaVozes/' + robo + '/' + et + '.mp3').then(function (u) { BF.som[et] = u; delete BF.vindo[et]; ok(u); },
          function () { if (Date.now() - t0 > BF_PRAZO) { delete BF.vindo[et]; return nao(); } setTimeout(olha, 3000); });
      })();
    });
  }
  // fala a resposta: frase por frase, na ordem; a que ainda não chegou ao banco = "preparando a voz" até chegar (a seguinte já vem vindo
  // enquanto esta toca). Outra fala (ou parar) no meio = esta desiste (BF.vez).
  function bfFala(m) {
    var id = bfId(m), L = m.falas, vez = ++BF.vez, i = 0, a = bfAbre(), minha = function () { return BF.vez === vez; };
    var fim = function (st) { BF.st[id] = st; BF.tocando = ''; chatDesenha(); };
    (function proxima() {
      if (i >= L.length) return fim('pronta');
      if (!BF.som[L[i]]) { BF.st[id] = 'preparando'; BF.tocando = ''; chatDesenha(); }
      bfUma(m.de, L[i]).then(function (u) {
        if (!minha()) return;
        if (L[i + 1]) bfUma(m.de, L[i + 1]).catch(function () {});
        BF.st[id] = 'pronta'; BF.tocando = id; chatDesenha(); i++;
        a.onended = function () { if (minha()) proxima(); }; a.onerror = function () { if (minha()) fim('pronta'); };
        a.src = u; var p = a.play(); if (p && p.catch) p.catch(function () { if (minha()) fim('pronta'); });
      }, function () { if (minha()) fim(i ? 'pronta' : 'sem'); });
    })();
  }
  function bfNova(m) { if (bfLigada()) bfFala(m); }   // a resposta que acabou de chegar: fala sozinha, se a chave de som está ligada
  function bfToque(m) { var id = bfId(m); if (BF.tocando === id || BF.st[id] === 'preparando') { BF.st[id] = 'pronta'; bfPara(); } else bfFala(m); }   // o alto-falante do balão: ouvir de novo / parar
  function bfChave() { S.somRobos = !bfLigada(); if (!bfLigada()) { bfPara(); if (window.speechSynthesis) speechSynthesis.cancel(); } saveSoon(); chatDesenha(); }
  if (/(^|[#&])test\b/.test(location.hash)) window.__falaEsboco = function (id, st) { BF.tocando = st === 'falando' ? id : ''; BF.st[id] = st === 'falando' ? 'pronta' : st; chatDesenha(); };
