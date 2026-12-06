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
        quem: function (m) { return m.de === 'argus' ? 'Argus' : ''; }, rosto: function (m) { return m.de === 'argus' ? 'img/stella/argus.jpg' : ''; },
        nomes: function () { return ['Argus']; }, envia: saEnvia });
      SA_CV.doca(true);
    }
    SA_CV.desenha(S.saConv || []);
  }
  function saEnvia(t) { rbFala(S.saConv = (S.saConv || []).slice(-48), 'argus', 'sala', SA_CV, t); }
  // UMA fala para um robô, num lugar (sala = o escritório dele · mesa = a Mesa da Stella): a sua mensagem, o "pensando…" dele e a
  // resposta que a ponte do PC grava no pedido (o app olha a cada 3 s, até 1 min). O mesmo caminho para todos os robôs.
  var RB_NOME = { argus: 'O Argus', titan: 'O Titan', semp: 'O Semp', elia: 'A Elia', lulinet: 'A Lulinet', laulinet: 'A Laulinet' };
  function rbFala(L, para, lugar, cv, t) {
    var eu = { de: 'dono', texto: t, em: new Date().toISOString(), indo: 1 }, ele = { de: para, texto: '', pensando: 1 };
    L.push(eu, ele); cv.desenha(L);
    var fim = function (texto, erro) { delete eu.indo; delete ele.pensando; ele.texto = texto; ele.em = new Date().toISOString(); if (erro) ele.erro = 1; saveSoon(); cv.desenha(L); };
    if (para !== 'argus') return fim(RB_NOME[para] + ' ainda não conversa: só o Argus, até a Stella virar IA.', true);   // a 112b; a regra da NUVEM só aceita o Argus
    saPede(t, lugar).then(function (id) {
      if (!id) return fim('Não consegui mandar agora: entre na nuvem em Ajustes.', true);
      delete eu.indo; cv.desenha(L);
      var t0 = Date.now();
      (function olha() {
        nvApi('GET', 'stellaPedidos/' + id).then(function (d) {
          var f = (d && d.fields) || {}, est = (f.estado || {}).stringValue;
          if (est === 'feito') { var r = {}; try { r = JSON.parse((f.resposta || {}).stringValue || '{}'); } catch (e) {} return fim(r.texto || '…'); }
          if (est === 'falhou') return fim(RB_NOME[para] + ' não respondeu agora.', true);
          if (Date.now() - t0 > SA_PRAZO) return fim(RB_NOME[para] + ' está fora agora (o PC pode estar desligado). A mensagem fica com ele.', true);
          setTimeout(olha, 3000);
        }, function () { if (Date.now() - t0 > SA_PRAZO) fim(RB_NOME[para] + ' está fora agora.', true); else setTimeout(olha, 3000); });
      })();
    });
  }
  function saPede(t, lugar) {   // o pedido de conversa (a mesma caixa de pedidos da Stella; a regra da NUVEM confere tudo)
    if (!S.nuvem || !S.nuvem.rt || typeof nvToken !== 'function') return Promise.resolve(null);
    var id = 'conv' + Date.now() + Math.floor(Math.random() * 1e6), nome = 'projects/' + CANAL.nuvem.p + '/databases/(default)/documents/stellaPedidos/' + id;
    var f = { para: { stringValue: 'argus' }, de: { stringValue: 'dono' }, acao: { stringValue: 'conversa' }, ordem: { stringValue: 'conversa no escritório' },
      estado: { stringValue: 'novo' }, dados: { mapValue: { fields: { texto: { stringValue: t }, lugar: { stringValue: lugar || 'sala' } } } } };
    return nvToken().then(function (tk) {
      return fetch(nvDb().replace(/\/$/, '') + ':commit', { method: 'POST', headers: { 'Content-Type': 'application/json', Authorization: 'Bearer ' + tk },
        body: JSON.stringify({ writes: [{ update: { name: nome, fields: f }, currentDocument: { exists: false }, updateTransforms: [{ fieldPath: 'quando', setToServerValue: 'REQUEST_TIME' }] }] }) });
    }).then(function (r) { return r && r.ok ? id : null; }, function () { return null; });
  }

  // A CONVERSA NA MESA DA STELLA (aprovada 03/12 08:40–09:09; parte 2 das Conversas, dono 05/12 22:39): a MESMA caixa (presa) e as
  // falas em BALÃO no lugar de cada robô — quem fala cresce e o aro acende (a cena), o balão nunca cobre outro retrato (sobe até ficar
  // livre). Fala-se com quem se chama pelo nome no começo ("Titan, …"); sem nome, com o Argus (o único que conversa até a 112b).
  var MS_CV = null, MS_ROBOS = ['argus', 'titan', 'semp', 'elia', 'lulinet', 'laulinet'];
  function msConversa() {
    if (S.view !== 'mesa') { if (MS_CV) { MS_CV.remove(); MS_CV = null; } msBalao(null); return; }
    if (!MS_CV) {
      MS_CV = cvCria({ id: 'msConversa', ph: 'Fale com a Stella…', vazio: 'Chame pelo nome: "Titan, …" ou "Argus, …".',
        quem: function (m) { return m.de === 'dono' ? '' : (RB_NOME[m.de] || '').replace(/^[OA] /, ''); },
        rosto: function (m) { return MS_ROBOS.indexOf(m.de) >= 0 ? 'img/stella/' + m.de + '.jpg' : ''; },
        fala: function (m) { return msBalao(m); },
        nomes: function () { return MS_ROBOS.concat(['Stella']); },
        ouve: function (n, ligado) { var cena = typeof ML === 'object' && ML.cena; if (cena && cena.ouve) cena.ouve(n, ligado); },   // o globo pulsa com a voz
        envia: function (t) {
          var n = t.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase(), para = MS_ROBOS.filter(function (k) { return n.indexOf(k) === 0; })[0] || 'argus';
          rbFala(S.msConv = (S.msConv || []).slice(-48), para, 'mesa', MS_CV, t);
        } });
      MS_CV.doca(true);
    }
    MS_CV.desenha(S.msConv || []);
  }
  function msBalao(m) {   // o balão em cima do retrato de quem falou; null = a vez do dono (sai o balão, ninguém cresce)
    var velho = document.getElementById('msBalao'), cena = typeof ML === 'object' && ML.cena;
    if (cena && cena.fala) cena.fala(m ? m.de : null);
    if (!m) { if (velho) velho.remove(); return true; }
    var rot = cena && cena.onde && cena.onde(m.de), caixa = document.getElementById('msLab');
    if (!rot || !caixa) { if (velho) velho.remove(); return false; }   // sem a cena (sem 3D): a resposta fica acima da caixa
    var b = velho && velho.dataset.k === m.de + '|' + m.texto ? velho : null;   // o mesmo balão: não anima de novo, só se ajeita
    if (!b) {
      if (velho) velho.remove();
      b = document.createElement('p'); b.id = 'msBalao'; b.className = 'msBalao'; b.dataset.k = m.de + '|' + m.texto;
      b.innerHTML = '<b>' + esc((RB_NOME[m.de] || '').replace(/^[OA] /, '')) + '</b><span></span>';
      caixa.querySelector('.msRots').appendChild(b);
      // as letras chegam como a fala (≈ 40 por segundo; reduzir movimento = de uma vez): o balão cresce junto, preso pela BASE (sobe)
      var sp = b.querySelector('span'), tx = m.texto, n = 0;
      if (!REDUCED) (function letra() { if (!b.isConnected) return; n = Math.min(tx.length, n + 2); sp.textContent = tx.slice(0, n); msPoe(b, rot, caixa); if (n < tx.length) setTimeout(letra, 50); })();
      else sp.textContent = tx;
    }
    // a cena põe os nomes no lugar a cada quadro: o balão se ajeita no próximo quadro (e no seguinte, quando a cena acabou de nascer)
    var poe = function () { if (b.isConnected) msPoe(b, rot, caixa); };
    poe(); requestAnimationFrame(function () { poe(); requestAnimationFrame(poe); });
    return true;
  }
  function msPoe(b, rot, caixa) {
    var cx = caixa.getBoundingClientRect(), r = rot.getBoundingClientRect(), x = r.left + r.width / 2 - cx.left, y = r.top - cx.top - 72;   // em cima do retrato
    var bx0 = Math.max(8, Math.min(cx.width - b.offsetWidth - 8, x - b.offsetWidth / 2)), bx1 = bx0 + b.offsetWidth, top = y - b.offsetHeight, voltas = 0;
    // nunca cobre outro retrato: sobe até ficar livre (os retratos = o quadrado de 64 px em cima de cada nome)
    var outros = [].slice.call(caixa.querySelectorAll('.rot')).filter(function (e) { return e !== rot; }).map(function (e) { var q = e.getBoundingClientRect(); return { l: q.left + q.width / 2 - 32 - cx.left, r: q.left + q.width / 2 + 32 - cx.left, t: q.top - 64 - cx.top, b: q.top - cx.top }; });
    while (voltas++ < 20 && outros.some(function (o) { return bx0 < o.r && bx1 > o.l && top < o.b && top + b.offsetHeight > o.t; })) top -= 16;
    var base = Math.max(8, top) + b.offsetHeight;   // a BASE do balão: ele cresce para cima com as letras, sem pular
    b.style.left = bx0 + 'px'; b.style.top = 'auto'; b.style.bottom = (cx.height - base) + 'px';
    b.style.setProperty('--fio', Math.max(8, y + 8 - base) + 'px');   // o fio de luz vai até o retrato
    b.style.setProperty('--seta', Math.max(16, Math.min(b.offsetWidth - 16, x - bx0)) + 'px');
  }
