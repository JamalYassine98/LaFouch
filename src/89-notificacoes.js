  /* ===== Notificações: o que precisa de atenção agora + registro dos alertas do dólar ===== */
  ICO_D.notif = '<path d="M18 16v-5a6 6 0 1 0-12 0v5l-2 2h16zM10 21h4"/>';
  S.notifs = [];
  S.fxMgUlt = 0;
  // Itens ao vivo: tudo que o Dashboard chama de "Atenção agora" + o estado da margem da loja.
  // Avisos (sino e aba) só quando a margem passa de 1%: acima da base por pouco não merece alerta.
  var FX_AVISO = 0.015 - 1e-9; // avisa quando a margem passa de 1,5% (base 1%)
  function fxMgTxt() {
    var a = fxMargemInfo('pyg'),
      b = fxMargemInfo('brl'),
      t = [];
    if (a.m > FX_AVISO) t.push('O dólar está ' + pc(a.acima) + ' acima da menor cotação de ' + FX_JANELA + ' dias');
    if (b.m > FX_AVISO) t.push('O real por dólar está ' + pc(b.acima) + ' acima da menor cotação de ' + FX_JANELA + ' dias');
    return t.length ? t.join('. ') + '. ' : '';
  }
  // Avisos que pedem você agora (o resto fica em "Para acompanhar").
  function urgente(i) {
    return i.c === 'var(--bad)' || i.id === 'novo' || i.id === 'fx' || i.urg === true;
  }
  // v441: a lista é montada uma vez por redesenho (a barra, o Início e a tela de avisos usavam a mesma conta várias vezes)
  var NA_C = null;
  function notifAgora() {
    var tk = typeof RENDER_TICK === 'number' ? RENDER_TICK : 0;
    if (NA_C && NA_C.tk === tk && Date.now() - NA_C.t < 300) return NA_C.l.slice();
    var l = notifAgora0();
    NA_C = { tk: tk, t: Date.now(), l: l };
    return l.slice();
  }
  function notifAgora0() {
    var l = pixSemParItens(), // 39: dinheiro que entrou e a nuvem não soube ligar a um pedido vem primeiro (97z-pix-email.js)
      n0 = l.length,
      mg = fxMargemInfo('pyg'),
      mb = fxMargemInfo('brl'),
      mx = Math.max(mg.m, mb.m);
    var up = typeof updPendente === 'function' ? updPendente() : 0;
    if (up)
      l.push({
        t: 'Atualização do app pronta',
        s: 'A versão ' + (updMarca().nome || up) + ' já foi baixada. Toque para aplicar; leva poucos segundos.',
        c: 'var(--accent)',
        b: 'Atualizar agora',
        act: 'updagora',
        id: 'upd',
        urg: true,
        aviso: true
      });
    if (mx > FX_AVISO)
      l.push({
        t: 'Margem da loja em ' + pc(mx),
        s: fxMgTxt() + 'Dólar da loja: ' + gsRaw(fxLoja('usd')) + '.',
        c: 'var(--warn)',
        b: 'Ver margem',
        act: 'view',
        id: 'fx',
        robo: 'titan'
      });
    var tp = trocarPlano();
    barMoedas(tp).forEach(function (m) {
      l.push({
        t: 'Bom momento para trocar ' + m.nome + ' em dólar',
        s: 'O dólar está em ' + m.txt + ', perto do mínimo dos últimos ' + S.janela + ' dias.' + (tp.needRep > 0.004 ? ' Reposição pendente: ' + usd(tp.needRep) + '.' : ''),
        c: 'var(--ok)',
        b: 'Trocar',
        act: 'view',
        id: 'fx',
        robo: 'titan'
      });
    });
    if (pedNovos())
      l.push({
        t: pedNovos() + (pedNovos() === 1 ? ' pedido novo' : ' pedidos novos'),
        s: 'Esperando você começar a separar' + (pedUltimo() ? ' · último às ' + fh(pedUltimo()) : '') + '.',
        c: 'var(--accent)',
        b: 'Ver pedidos',
        act: 'pedver',
        id: 'novo',
        aviso: true
      });
    try {
      atencaoItens().forEach(function (i) {
        l.push(i);
      });
    } catch (e) {}
    // o que o Titan marca como 1ª linha (74r: reserva suspeita) sobe para logo depois do dinheiro sem par (39)
    return l.slice(0, n0).concat(l.filter(function (x) { return x.prim; }), l.slice(n0).filter(function (x) { return !x.prim; }));
  }
  // Moedas (guarani e real) com o dólar perto do mínimo e algo para trocar: base das duas notificações.
  function barMoedas(tp) {
    var r = [];
    [
      ['pyg', 'guaranis', 1],
      ['brl', 'reais', 2]
    ].forEach(function (m) {
      var c = cotacaoPar(m[0], 'usd');
      if (c && c.barato && tp.passos.some(function (x) { return x.de === m[0]; }))
        r.push({ nome: m[1], bit: m[2], txt: m[0] === 'pyg' ? gsRaw(Math.round(c.hoje)) : 'R$ ' + nf(c.hoje, 'brl') });
    });
    return r;
  }
  // Registra no histórico quando a margem sobe ou volta ao normal.
  function notifVerifica() {
    var mx = Math.max(fxMargemInfo('pyg').m, fxMargemInfo('brl').m),
      alta = mx > FX_AVISO ? 1 : 0;
    var bm = barMoedas(trocarPlano()),
      bar = 0;
    bm.forEach(function (m) {
      bar |= m.bit;
    });
    if (bar !== S.fxBaratoUlt) {
      var novos = bm.filter(function (m) {
        return !(S.fxBaratoUlt & m.bit);
      });
      S.fxBaratoUlt = bar;
      if (novos.length && window.__avTocaTipo) window.__avTocaTipo('d');
      novos.forEach(function (m) {
        S.notifs.unshift({ ts: Date.now(), lida: false, t: 'Dólar barato: bom momento para trocar ' + m.nome, s: 'Dólar em ' + m.txt + ', perto do mínimo dos últimos ' + S.janela + ' dias.' });
      });
      S.notifs = S.notifs.filter(function (x) {
        return Date.now() - x.ts < 60 * DAY;
      }).slice(0, 60);
    }
    if (alta === S.fxMgUlt) return;
    S.fxMgUlt = alta;
    S.notifs.unshift({
      ts: Date.now(),
      lida: false,
      t: alta ? 'Margem da loja subiu para ' + pc(mx) : 'Margem da loja voltou a ' + pc(FX_MARGEM),
      s: alta ? fxMgTxt() + 'Dólar da loja: ' + gsRaw(fxLoja('usd')) + '.' : 'O dólar acalmou. Dólar da loja: ' + gsRaw(fxLoja('usd')) + '.'
    });
    S.notifs = S.notifs.filter(function (x) {
      return Date.now() - x.ts < 60 * DAY;
    }).slice(0, 60);
  }
  // 112a: o sino = NOTIFICAÇÕES, só o que aconteceu (aviso:true: pedido novo, atualização pronta) + o registro dos alertas do dólar;
  // o resto da lista são as pendências, que moram na Mesa (src/familias/mesa.js)
  function notifContagem() {
    var n = 0;
    try { n = notifAgora().filter(function (i) { return i.aviso; }).length; } catch (e) {}
    return n + S.notifs.filter(function (x) { return !x.lida; }).length;
  }
  // a linha de um aviso, a mesma no sino, na Mesa e no escritório: o ponto da cor (85), o título, a frase curta do aviso e o "›"
  // quando leva a outra tela (o que abre janela, janela:true, não leva "›" — regra 16)
  function avisoLinha(i) {
    return '<button type="button" class="nvL ntL" data-act="' + i.act + '" data-id="' + esc(i.id || '') + '"><span class="nvIc"><i class="ntPt" style="background:' + i.c + '"></i></span><span class="nvTx"><b>' + esc(i.t) + '</b>' +
      (i.s ? '<small>' + esc(i.s) + '</small>' : '') + '</span>' + (i.janela ? '' : '<i aria-hidden="true">›</i>') + '</button>';
  }
  function renderNotif() {
    var el = $('v-notif');
    if (!el || S.view !== 'notif') return;
    var ev = notifAgora().filter(function (i) { return i.aviso; }),
      h = '<div class="top"><div><h1>Notificações</h1></div></div>';
    if (!ev.length && !S.notifs.length) h += lfVazioHtml(ICO_D.notif, 'Nenhuma notificação', 'Pedidos, mensagens e pagamentos aparecem aqui assim que chegam.');
    if (ev.length) h += '<section class="nvLista">' + ev.map(avisoLinha).join('') + '</section>';
    if (S.notifs.length)
      h += (ev.length ? '<div class="lbl">Antes</div>' : '') + '<section class="nvLista">' + S.notifs.map(function (x) {
        return '<div class="ntH"><b>' + esc(x.t) + '</b><small>' + fd(x.ts) + ' · ' + fh(x.ts) + '</small>' +
          (x.acts && x.acts.length ? '<div class="ntAc">' + x.acts.map(function (a) { return '<button type="button" class="ntLk" data-act="' + a.act + '" data-id="' + esc(a.id) + '">' + esc(a.b) + '</button>'; }).join('') + '</div>' : '') + '</div>';
      }).join('') + '</section><div class="sel" style="justify-content:center"><button type="button" class="dz105" data-act="notifLimpa">Limpar</button></div>';
    el.innerHTML = h;
    S.notifs.forEach(function (x) { x.lida = true; });
  }
