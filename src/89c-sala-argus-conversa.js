  // O ESCRITÓRIO DO ARGUS — a CONVERSA (Mesa parte 4; a Sala aprovada 03/12 14:17 com "a conversa embaixo"; a caixa única 03/12 08:40;
  // dono 15:50: "terminar a caixa de mensagens no escritório dele"). É o componente único (src/nucleo/conversa.js), PRESO embaixo da
  // Sala: o dono fala com o ARGUS sem código e sem mesa aberta. O caminho é o de sempre da Stella: um pedido stellaPedidos
  // {para:'argus', acao:'conversa', dados:{texto, lugar:'sala'}}; a ponte do PC responde no jeito do Argus (a escada grátis: PC → Groq)
  // e grava a resposta no pedido; o app olha o pedido a cada 3 s até 1 min. PC fora = a fala dele diz isso (nunca fica mudo).
  var SA_CV = null, SA_PRAZO = 60000;
  function saConversa() {
    if (S.view !== 'argus') { if (SA_CV) { SA_CV.remove(); SA_CV = null; } return; }
    if (!SA_CV) {
      SA_CV = cvCria({ id: 'saConversa', ph: 'Fale com o Argus…', vazio: 'Fale com o Argus: ele responde do PC, aqui no escritório dele.',
        quem: function (m) { return m.de === 'argus' ? 'Argus' : ''; }, rosto: function (m) { return m.de === 'argus' ? 'img/stella/argus.jpg' : ''; }, envia: saEnvia });
      SA_CV.doca(true);
    }
    SA_CV.desenha(S.saConv || []);
  }
  function saEnvia(t) {
    var L = S.saConv = (S.saConv || []).slice(-48), eu = { de: 'dono', texto: t, em: new Date().toISOString(), indo: 1 }, ele = { de: 'argus', texto: '', pensando: 1 };
    L.push(eu, ele); SA_CV.desenha(L);
    var fim = function (texto, erro) { delete eu.indo; delete ele.pensando; ele.texto = texto; if (erro) ele.erro = 1; saveSoon(); if (SA_CV) SA_CV.desenha(S.saConv); };
    saPede(t).then(function (id) {
      if (!id) return fim('Não consegui mandar agora: entre na nuvem em Ajustes.', true);
      delete eu.indo; if (SA_CV) SA_CV.desenha(S.saConv);
      var t0 = Date.now();
      (function olha() {
        nvApi('GET', 'stellaPedidos/' + id).then(function (d) {
          var f = (d && d.fields) || {}, est = (f.estado || {}).stringValue;
          if (est === 'feito') { var r = {}; try { r = JSON.parse((f.resposta || {}).stringValue || '{}'); } catch (e) {} return fim(r.texto || '…'); }
          if (est === 'falhou') return fim('O Argus não respondeu agora.', true);
          if (Date.now() - t0 > SA_PRAZO) return fim('O Argus está fora agora (o PC pode estar desligado). A mensagem fica com ele.', true);
          setTimeout(olha, 3000);
        }, function () { if (Date.now() - t0 > SA_PRAZO) fim('O Argus está fora agora.', true); else setTimeout(olha, 3000); });
      })();
    });
  }
  function saPede(t) {   // o pedido de conversa (a mesma caixa de pedidos da Stella; a regra da NUVEM confere tudo)
    if (!S.nuvem || !S.nuvem.rt || typeof nvToken !== 'function') return Promise.resolve(null);
    var id = 'conv' + Date.now() + Math.floor(Math.random() * 1e6), nome = 'projects/' + CANAL.nuvem.p + '/databases/(default)/documents/stellaPedidos/' + id;
    var f = { para: { stringValue: 'argus' }, de: { stringValue: 'dono' }, acao: { stringValue: 'conversa' }, ordem: { stringValue: 'conversa no escritório' },
      estado: { stringValue: 'novo' }, dados: { mapValue: { fields: { texto: { stringValue: t }, lugar: { stringValue: 'sala' } } } } };
    return nvToken().then(function (tk) {
      return fetch(nvDb().replace(/\/$/, '') + ':commit', { method: 'POST', headers: { 'Content-Type': 'application/json', Authorization: 'Bearer ' + tk },
        body: JSON.stringify({ writes: [{ update: { name: nome, fields: f }, currentDocument: { exists: false }, updateTransforms: [{ fieldPath: 'quando', setToServerValue: 'REQUEST_TIME' }] }] }) });
    }).then(function (r) { return r && r.ok ? id : null; }, function () { return null; });
  }
