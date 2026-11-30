  // ===== Mesa da S.T.E.L.L.A · a tela (112a): o desenho da mesa, a Mesa e o escritório de cada robô (lógica: logica.js) =====
  // a mesa: desenho de linhas (elipse, anel, fio do centro até quem tem assunto), o retrato de cada um num círculo de 52 px,
  // nome · número embaixo; quem tem urgente ganha o anel vermelho; quem tem assunto pulsa devagar (parado com "reduzir movimento")
  function mesaSvg(por) {
    var cx = 180, cy = 146, rx = 112, ry = 66, tot = 0, cad = '', fio = '', clip = '';
    MESA.forEach(function (r) { tot += por[r[0]].length; });
    MESA.forEach(function (r) {
      var a = r[3] * Math.PI / 180, x = (cx + (rx + 34) * Math.cos(a)).toFixed(1), y = cy + (ry + 40) * Math.sin(a), n = por[r[0]].length,
        ur = por[r[0]].some(function (i) { return i.urg; });
      clip += '<clipPath id="msCl-' + r[0] + '"><circle cx="' + x + '" cy="' + y.toFixed(1) + '" r="26"/></clipPath>';
      if (n) fio += '<line x1="' + cx + '" y1="' + cy + '" x2="' + x + '" y2="' + y.toFixed(1) + '" class="msFio"/>';
      cad += '<g class="msC' + (n ? ' on' : '') + (ur ? ' ur' : '') + '" data-act="msVer" data-id="' + r[0] + '" role="button" tabindex="0" aria-label="' + r[1] + (n ? ', ' + n : '') + '">' +
        '<image href="' + mesaFoto(r[0]) + '" x="' + (x - 26).toFixed(1) + '" y="' + (y - 26).toFixed(1) + '" width="52" height="52" clip-path="url(#msCl-' + r[0] + ')" preserveAspectRatio="xMidYMid slice"/>' +
        '<circle cx="' + x + '" cy="' + y.toFixed(1) + '" r="26" class="msBola"/>' +
        '<text x="' + x + '" y="' + (y + (r[3] === -90 ? -36 : 46)).toFixed(1) + '" class="msNome">' + r[1] + (n ? ' · ' + n : '') + '</text></g>';
    });
    return '<svg class="msSvg" viewBox="0 0 360 300" role="group" aria-label="Mesa da Stella"><defs>' + clip + '</defs>' +
      '<ellipse cx="' + cx + '" cy="' + cy + '" rx="' + rx + '" ry="' + ry + '" class="msMesaT"/>' +
      '<ellipse cx="' + cx + '" cy="' + cy + '" rx="' + (rx - 14) + '" ry="' + (ry - 10) + '" class="msAnel"/>' + fio +
      '<text x="' + cx + '" y="' + (cy - 8) + '" class="msMarca">STELLA</text><text x="' + cx + '" y="' + (cy + 24) + '" class="msTot">' + tot + '</text>' + cad + '</svg>';
  }
  var MESA_SETA = '<span class="dbSt"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 9l6 6 6-6"/></svg></span>';
  function renderMesa() {
    var el = $('v-mesa');
    if (!el || S.view !== 'mesa') return;
    var por = itensMesa(), tot = 0, urg = 0;
    MESA.forEach(function (r) { tot += por[r[0]].length; urg += por[r[0]].filter(function (i) { return i.urg; }).length; });
    // embaixo da mesa, UMA linha que abre no lugar (⌄), fechada: "Todas as pendências", à direita os urgentes em vermelho · o total
    var h = '<div class="top"><div><h1>Stella</h1></div></div>' + mesaSvg(por) +
      '<details class="col rbD msTodas"><summary class="dbS"><b>Todas as pendências</b><b class="dbV">' + (urg ? '<span class="msUr">' + urg + (urg === 1 ? ' urgente' : ' urgentes') + '</span> · ' : '') + tot + '</b>' + MESA_SETA + '</summary>';
    MESA_ORDEM.forEach(function (k) {
      var L = por[k];
      if (L.length) h += '<div class="lbl">' + mesaRobo(k)[1] + ' · ' + L.length + '</div><section class="nvLista">' + L.map(avisoLinha).join('') + '</section>';
    });
    el.innerHTML = h + '</details>';
  }
  // o escritório: título = nome; retrato 72 px + papel + "aprende com o senhor" (o Argus só informa); as pendências do setor
  function renderRobo() {
    var el = $('v-robo');
    if (!el || S.view !== 'robo') return;
    var r = mesaRobo(S.rbK) || mesaRobo('titan'), k = r[0], L = itensMesa()[k];
    el.innerHTML = '<div class="top"><div><h1>' + r[1] + '</h1></div></div>' +
      '<div class="rbCab"><img class="rbFoto" src="' + mesaFoto(k) + '" alt="' + r[1] + '"><div><b>' + r[2].charAt(0).toUpperCase() + r[2].slice(1) + '</b><small>' + (k === 'argus' ? 'só informa' : 'aprende com o senhor') + '</small></div></div>' +
      '<div class="lbl rbLb">Pendências' + (L.length ? ' · ' + L.length : '') + '</div>' +
      (L.length ? '<section class="nvLista">' + L.map(avisoLinha).join('') + '</section>' : '<div class="note n-ok">nada para o senhor agora</div>');
  }
