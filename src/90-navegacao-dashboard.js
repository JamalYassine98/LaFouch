  // ===== Navegação entre abas e Dashboard. =====
  // Troca de aba.
  // window.__slide = +1 / -1 é posto por quem navega pela barra de baixo ou pelas abas Vendas·WhatsApp·Site: a tela desliza.
  // Sem isso (ex.: botão Catálogo na tela Início) vale a cascata de sempre.
  var NV_ROLA = {};   // a rolagem de cada tela quando se saiu dela (só na memória)
  function setView(v) {
    // trocar de tela solta a altura que a tela anterior estava segurando (dobras que fecham: src/98z-s374.js, lfSegura)
    segH = 0;
    document.body.style.minHeight = '';
    // v444: no modo cliente (iPad da loja) só existe o catálogo
    if (S.modoCli && v !== 'vendas') v = 'vendas';
    if (S.view !== v) { if (AO_SAIR[S.view]) AO_SAIR[S.view](); if (AO_ABRIR[v]) AO_ABRIR[v](); }   // o que cada tela faz ao sair e ao abrir (40-formatos-venda)
    var mudou = S.view !== v;
    if (mudou) NV_ROLA[S.view] = window.scrollY || 0;   // onde se estava nesta tela: o voltar devolve ao mesmo ponto (regra 16)
    S.onlAba = v === 'onl' ? window.__onlAba || '' : '';
    window.__onlAba = '';
    S.view = v;
    document.documentElement.dataset.view = v;
    document.documentElement.classList.toggle('semBarra', semBarra(v));
    document.documentElement.classList.toggle('visita', emVisita(v));   // a tela aberta no <html>: o CSS de uma área inteira mora num lugar só (ex.: a aba azul da Stella)
    S.msg = '';
    // o endereço só mostra a tela (o voltar mora na pilha, src/99c-navegacao-s435.js): troca no lugar e mantém a guarda do voltar
    try { history.replaceState(history.state, '', '#' + v); } catch (e) {}
    render();
    window.scrollTo(0, 0);
    if (mudou && window.__navVolta && NV_ROLA[v]) {   // voltar (‹, aparelho, sino) = de onde se saiu — no quadro seguinte, com a tela já medida
      var y = NV_ROLA[v];
      requestAnimationFrame(function () { if (S.view === v) window.scrollTo({ top: y, left: 0, behavior: 'instant' }); });
    }
    var dir = window.__slide || 0,
      el = $('v-' + v),
      lado = !REDUCED && el && dir;
    window.__slide = 0;
    if (lado) {
      el.classList.remove('slideL', 'slideR');
      void el.offsetWidth;
      el.classList.add(dir > 0 ? 'slideL' : 'slideR');
      setTimeout(function () {
        el.classList.remove('slideL', 'slideR');
      }, 450);
    } else {
      // S289 (luxo, vídeo S252): fora da barra, ir entra pela direita e voltar (ou ir ao Início) pela esquerda
      if (mudou && !REDUCED && el) {
        var cl = window.__navVolta || v === 'inicio' ? 'lxVolta' : 'lxIr';
        el.classList.remove('lxIr', 'lxVolta', 'enter');
        void el.offsetWidth;
        el.classList.add(cl);
        setTimeout(function () {
          el.classList.remove(cl);
        }, 420);
        if (typeof animGraficos === 'function') animGraficos(el);
      } else animEnter(el);
      if (v === 'inicio' && window.animInicio) window.animInicio();
      else if (window.animTela) window.animTela(v);
    }
  }
  // Navegação principal.
  function renderNav() {
    var n = $('mainnav'),
      sl = n.scrollLeft;
    n.textContent = '';
    var sn = $('sino'),
      nn = notifContagem();
    if (sn) sn.innerHTML = ico('notif', 24) + (nn ? '<i>' + nn + '</i>' : '');
    var sn2 = $('sino2');
    if (sn2) sn2.innerHTML = ico('notif', 24) + (nn ? '<i>' + nn + '</i>' : ''); // o sino também aparece na aba WhatsApp
    navItens().forEach(function (v) {
      var on = navOn(v[0]);
      var b = btn('mn' + (on ? ' on' : ''), '', function () {
        if (window.__barraSegurou && window.__barraSegurou()) return;
        var bs = [].slice.call($('mainnav').querySelectorAll('.mn')),
          ia = bs.indexOf($('mainnav').querySelector('.mn.on')),
          ib = bs.indexOf(b);
        if (ia >= 0 && ia === ib) return; // já está nesta aba: nada acontece
        window.__slide = ia >= 0 && ib >= 0 && ia !== ib ? (ib > ia ? 1 : -1) : 0;
        if (v[0] === 'inicio') setView('inicio');
        else if (grpGet(v[0])) grpAbre(grpGet(v[0]));
        else inicioGo(v[0]);
      });
      var gg = grpGet(v[0]),
        pi = gg && gg.ico ? ico(gg.ico, 24) : gg && gg.itens.length > 1 ? grpIcoPar(gg.itens[0], gg.itens[1], 24) : ''; // S374: família tem ícone próprio
      b.innerHTML = gg
        ? '<span class="mi' + (pi ? '' : ' gi') + '">' + (pi || gg.itens.slice(0, 2).map(function (x) { return '<i>' + ico(x, 17) + '</i>'; }).join('')) + (grpAviso(gg) ? '<em class="bd">' + grpAviso(gg) + '</em>' : '') + '</span><span>' + esc(v[1]) + '</span>'
        : '<span class="mi">' + ico(v[0], 22) + '</span><span>' + v[1] + '</span>';
      b.setAttribute('aria-label', v[1]);
      b.setAttribute('data-id', v[0]);
      if (on) b.setAttribute('aria-current', 'page');
      n.appendChild(b);
    });
    grpAbasRender();
    VIEWS.forEach(function (v) {
      $('v-' + v[0]).hidden = S.view !== v[0];
    });
    $('v-dia').hidden = S.view !== 'dia';
    var on = n.querySelector('.mn.on');
    n.scrollLeft = sl;
    if (on) {
      var lo = on.offsetLeft,
        hi = lo + on.offsetWidth;
      if (lo < sl || hi > sl + n.clientWidth)
        n.scrollLeft = Math.max(0, lo - (n.clientWidth - on.offsetWidth) / 2);
    }
  }

  // ---------- dashboard
  function sumBy(a, k) {
    return a.reduce(function (x, s) {
      return x + s[k];
    }, 0);
  }
  // Vendas de um período.
  function periodSales(days) {
    var from = days === 0 ? new Date().setHours(0, 0, 0, 0) : Date.now() - days * DAY;
    return S.sales.filter(function (s) {
      return !s.estorno && s.ts >= from;
    });
  }
  // Aba Dashboard.
  // A tela do Dashboard inteira: preparo, desenho (dashDesenha) e acabamentos — nenhum arquivo embrulha esta função.
  function renderDash() {
    if (S.view === 'dash' && S.dTab === 'hoje' && S.per === 'hoje') S.per = 'mes'; // "Hoje" mora na tela do dia
    // a aba Hoje mostra o "Resultado do mês" (S._resMes), que é calculado no desenho da aba Reservas: ela é desenhada antes, com os dados de agora
    if (S.view === 'dash' && S.dTab === 'hoje') {
      try {
        S.dTab = 'din';
        dashDesenha();
      } catch (e) {}
      S.dTab = 'hoje';
    }
    dashDesenha();
    try {
      d48Mes();
    } catch (e) {}
    padTela();
  }
  function dashDesenha() {
    if (S.view !== 'dash' && !S._rtudo) return;
    var el = $('v-dash'),
      ps = vendasPeriodo(),
      c = colchao();
    var tot = sumBy(ps, 'price'),
      pcs = sumBy(ps, 'qty'),
      rep = sumBy(ps, 'rep'),
      repU = sumBy(ps, 'repUSD'),
      con = sumBy(ps, 'contas'),
      col = sumBy(ps, 'colch'),
      mel = sumBy(ps, 'melh'),
      liv = sumBy(ps, 'livre');
    var sep = rep + con + col + mel;
    var need = repU * S.fx.pyg,
      gap = need - rep;
    var m30 = periodSales(30),
      con30 = sumBy(m30, 'contas'),
      tm = totalMensal(),
      cp = Math.min(100, (con30 / tm) * 100);
    var perHtml = ''; // v465: o período agora fica no cabeçalho ("Este mês ⌄")
    var html = dHeadHtml();
    var sp = separacaoMoedas(ps),
      ms = moedasVistas(sp),
      sepEq = eq3(sp.sep),
      livEq = eq3(sp.livre);
    var kpHtml =
      '<section class="kpis" aria-label="Resumo">' +
      kpi3('Vendido', sp.vend, ms, '', '≈ ' + totVendas(ps, 'price') + ' · ' + pcs + ' peça(s) em ' + ps.length + ' venda(s)') +
      kpi3('Separar das vendas', sp.sep, ms, 'var(--warn)', (tot ? pc(sepEq / tot) : '0%') + ' do vendido') +
      kpi3('Lucro livre', sp.livre, ms, 'var(--ok)', (tot ? pc(livEq / tot) : '0%') + ' do vendido') +
      '<div class="kpi"><div class="lbl">Dólar hoje</div><b>' +
      gsRaw(S.fx.pyg) +
      '</b><div class="hint" style="margin-top:2px">por US$ 1</div><b style="font-size:20px;display:block;margin-top:8px">' +
      'R$ ' + S.fx.brl.toFixed(2).replace('.', ',') +
      '</b><div class="hint">por US$ 1 · <a href="#fx" data-act="view" data-id="fx" style="color:var(--accent-fg)">ver câmbio</a></div></div></section>';
    // vendas do período, uma a uma, com o valor exato na moeda em que foram recebidas
    var vendHtml =
      '<section class="card col"><div><h2 style="margin:0;font-size:16px">Vendas do período</h2><div class="hint" style="margin:2px 0 0">' +
      (ps.length ? 'Cada venda com o valor exato recebido, na moeda de cada pagamento. Entrou no total: <b>' + esc(recebidoDe(ps) || gs(0)) + '</b>.' : 'Nenhuma venda neste período.') +
      '</div></div>';
    if (ps.length) {
      vendHtml +=
        '<div class="split">' +
        ps
          .slice()
          .sort(function (a, b) {
            return b.ts - a.ts;
          })
          .slice(0, 20)
          .map(function (s) {
            return (
              '<div class="sl"><span>' +
              esc(vendaNome(s)) +
              '<small>' +
              fd(s.ts) +
              ' às ' +
              fh(s.ts) +
              '</small></span><b>' +
              esc(exatoDe(s)) +
              '</b></div>'
            );
          })
          .join('') +
        '</div>' +
        '<div class="hint" style="margin:0">' +
        '<a href="#hist" data-act="view" data-id="hist" style="color:var(--accent-fg)">Ver tudo no Histórico</a></div>';
    }
    vendHtml += '</section>';
    var head = html;
    html = '';
    var parts = [
      ['Reposição da mercadoria', usd0(repU) + ' guardados em dólar', rep, '#6cc3e0'],
      ['Contas da loja e de casa', 'Obrigatório', con, '#943d6f'],
      [
        'Colchão de segurança',
        'Reserva contra alta do dólar e do custo (' + pc(c.pct) + ')',
        col,
        '#e9c27a'
      ],
      ['Caixa de melhorias', 'Opcional, nunca trava venda', mel, 'var(--info)'],
      ['Lucro livre', 'Seu dinheiro', liv, '#5fd39a']
    ];
    html +=
      '<section class="card col"><div><h2 style="margin:0;font-size:16px">Quanto separar do que você vendeu</h2></div>';
    html +=
      '<div class="bar">' +
      parts
        .map(function (p) {
          return (
            '<i style="width:' +
            (tot ? Math.max(0, (p[2] / tot) * 100) : 0) +
            '%;background:' +
            p[3] +
            '"></i>'
          );
        })
        .join('') +
      '</div><div class="split">' +
      parts
        .map(function (p, i) {
          return (
            '<div class="sl"><span><span class="sp" style="background:' +
            p[3] +
            '"></span>' +
            (i + 1) +
            '. ' +
            p[0] +
            '<small>' +
            p[1] +
            '</small></span><b>' +
            gs(p[2]) +
            '</b></div>'
          );
        })
        .join('') +
      '</div></section>';
    var secSep = sepTabelaHtml(sp, ms);
    html = '';
    html += '<div class="two">';
    html +=
      '<section class="card col"><h2 style="margin:0;font-size:16px">Reposição em dólar</h2><div style="font-size:14px">Guardado para repor: <b>' +
      usd0(repU) +
      '</b></div>' +
      '<div class="hint" style="margin:0">Separado nas vendas: ' +
      gs(rep) +
      ' · Custo de repor hoje: ' +
      gs(need) +
      '</div>' +
      '<div class="note ' +
      (gap > 0 ? 'n-warn' : 'n-ok') +
      '">' +
      (gap > 0
        ? 'O dólar subiu desde essas vendas. Faltam ' +
          gs(gap) +
          ' para repor. ' +
          (col >= gap
            ? 'O colchão acumulado (' + gs(col) + ') cobre.'
            : 'O colchão (' + gs(col) + ') não cobre tudo.')
        : 'Sobram ' + gs(-gap) + ' em relação ao custo de repor hoje.') +
      '</div></section>';
    html +=
      '<section class="card col"><h2 style="margin:0;font-size:16px">Contas dos últimos 30 dias</h2><div style="font-size:14px"><b>' +
      gs(con30) +
      '</b> separados de <b>' +
      gs(tm) +
      '</b> por mês</div>' +
      '<div class="bar"><i style="width:' +
      cp +
      '%;background:var(--accent)"></i></div><div class="hint" style="margin:0">' +
      Math.round(cp) +
      '% coberto. Vendidas ' +
      sumBy(m30, 'qty') +
      ' de ' +
      volumeEfetivo() +
      ' peças esperadas no mês. Cada peça separa ' +
      gs(contasPeca()) +
      ' para as contas. <a href="#desp" data-act="view" data-id="desp" style="color:var(--accent-fg)">Editar despesas</a></div></section>';
    html += '</div>';
    var secTwo = html;
    html = '';
    html +=
      '<section class="card col"><div><h2 style="margin:0;font-size:16px">Saúde da margem</h2></div><div style="overflow-x:auto"><table class="tb"><thead><tr><th>Tipo</th><th>Preço</th><th>Reposição hoje</th><th>Contas/peça</th><th>Trava</th><th>Folga</th><th>Situação</th></tr></thead><tbody>';
    var worst = null;
    TIPOS.forEach(function (t) {
      var rp = Math.round(t.repUSD * S.fx.pyg),
        cpz = contasPeca(),
        trava = rp + cpz;
      if (!t.price) {
        html +=
          '<tr><td>' +
          t.label +
          '</td><td>livre</td><td>' +
          gs(rp) +
          '</td><td>' +
          gs(cpz) +
          '</td><td>' +
          gs(trava) +
          '</td><td>definido na venda</td><td>—</td></tr>';
        return;
      }
      var fo = t.price - trava,
        fp = fo / t.price,
        st =
          fp >= 0.15
            ? ['Seguro', 'n-ok']
            : fp > 0
              ? ['Apertado', 'n-warn']
              : ['Subir preço', 'n-bad'];
      if (!worst && fp < 0.15) worst = { t: t, trava: trava, fp: fp };
      html +=
        '<tr><td>' +
        t.label +
        '</td><td>' +
        gs(t.price) +
        '</td><td>' +
        gs(rp) +
        '</td><td>' +
        gs(cpz) +
        '</td><td>' +
        gs(trava) +
        '</td><td>' +
        gs(fo) +
        ' · ' +
        pc(fp) +
        '</td><td><span class="note ' +
        st[1] +
        '" style="padding:3px 10px;display:inline-block;font-size:12px">' +
        st[0] +
        '</span></td></tr>';
    });
    html += '</tbody></table></div>';
    if (worst) {
      var minimo = Math.ceil(worst.trava / (1 - 0.15) / 1000) * 1000;
      html +=
        '<div class="note n-warn">Antes de subir o preço de ' +
        worst.t.label +
        ': revise as despesas, negocie o próximo lote e venda só acima da trava (' +
        gs(worst.trava) +
        '). Se mesmo assim a folga não voltar a 15%, o mínimo sugerido é ' +
        gs(minimo) +
        '.</div>';
    } else
      html +=
        '<div class="note n-ok">Todos os preços têm folga acima de 15% da trava. Nada a mexer. Subir preço é sempre a última sugestão do app.</div>';
    html += '</section>';
    el.innerHTML =
      head +
      '<div id="dtabBody">' +
      dashCompose({ per: perHtml, kp: kpHtml, repor: reporHtml(sp), colch: '', vend: vendHtml, sep: secSep, two: secTwo, margem: html }) +
      '</div>';
  }

  // ---------- câmbio
