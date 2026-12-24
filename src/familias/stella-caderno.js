  // ===== O CADERNO DA STELLA, UM SÓ (aprovado 22/12 01:21: work/esbocos/caderno-unico), e as telas de dentro da Central: Boletim · Material de estudo =====
  // Tudo o que ela escreveu e desenhou, em ordem: as provas, os erros revistos, os desenhos, o descanso — e, no fim, a prova que ela faz AGORA. O que
  // se mostra é o que ela escreveu: nenhuma frase daqui é nossa. O PC conta o ÍNDICE (escola/caderno: as partes, da mais velha para a mais nova) e as
  // páginas de cada parte (escola/paginas/<id>); o app busca só a parte que está à vista.
  // S.stella.indice = [{id, t: o título, d: quando, n: quantas páginas}] · .pags = {id: [as páginas]} · .ver = a página que o dono olha, contada no
  // caderno inteiro (null = onde ela está) · .ix = a página guardada em que a caneta está (chegou página nova com a Central aberta: ela a escreve à vista)
  // .notas = [{n, v, d, aulas: [[nome, nota, dia]]}] (v null = ainda sem prova) · .material = [{id, t, m, estado: 'ler' | 'folha', diz, regras: [{c:
  // capítulo} | {t: a regra, x: o que diz}], prova: [as perguntas novas], n}] — tudo contado por work/stella/escola/aula_ao_vivo.conta_tela.
  var ST_QUIS = { rever: 'Reviu um erro da prova', estudar: 'Estudou uma aula', reler: 'Releu a conversa', perguntar: 'Deixou uma pergunta', descansar: 'Descansou', desenhar: 'Desenhou' };
  var CD_COR = { vermelho: '#cf4a3c', laranja: '#e08a3c', amarelo: '#eebf3f', verde: '#5da05a', azul: '#4d83bd', roxo: '#8a63b0', rosa: '#e08aa8', marrom: '#8d5b36', cinza: '#97938a', preto: '#3a3835' };   // os lápis de cor dela
  // UMA PÁGINA POR VEZ, SEMPRE INTEIRA (dono 22/12 00:32: "por que o caderno parece cortado? … parece cobrindo até o chat?"): o caderno acaba
  // acima da conversa; o texto comprido diminui a letra da página (cdCabe). O que ela ainda não escreveu já ocupa o seu lugar, escondido: a
  // página não se mexe enquanto a caneta anda. n = quantas letras ela já escreveu (sem n = a página pronta).
  function cdTexto(cls, t, n, de) {   // um trecho: o escrito, a ponta da caneta e o que falta (escondido)
    if (!t) return '';
    var k = Math.max(0, Math.min(t.length, n - de));
    return '<p class="' + cls + '"><span>' + esc(t.slice(0, k)) + (k > 0 && k < t.length ? '<b class="stPonta"></b>' : '') + '</span>' + (k < t.length ? '<span class="cdIn">' + esc(t.slice(k)) + '</span>' : '') + '</p>';
  }
  function cdFolha(d, n) {
    if (n === undefined) n = Infinity;
    var a = (d.lapis || '').length, b = a + (d.tinta || '').length, fim = n >= b;
    return '<div class="cdPg" data-k="' + d.k + '" data-n="' + d.n + '"><div class="cdTx"><small>' + esc(d.topo) + '</small>' + (d.pede ? '<p class="cdPq">' + esc(d.pede) + '</p>' : '') + (d.q ? '<p class="cdQ">' + esc(d.q) + '</p>' : '') + cdTexto('cdLp', d.lapis, n, 0) + cdTexto('cdTt' + (d.mau && fim ? ' x' : ''), d.tinta, n, a) +
      (d.desenho ? cdDesenho(d.desenho, n - b) : '') + (d.fez ? '<p class="cdFz ' + (d.mau ? 'mau' : 'ok') + (fim ? '' : ' cdIn') + '">' + esc(d.fez) + (d.mau ? '' : ' ✓') + '</p>' : '') + cdTexto('cdCt', d.certo, n, b) + '</div></div>';
  }
  // O DESENHO DELA (dono 22/12 01:12 "desenhar e colorir"): as partes que ela fez, na ordem da mão — primeiro o lápis, traço por traço; depois a cor,
  // parte por parte, o vaivém do lápis de cor dentro do contorno. Nada é retocado. n = quanto a mão já andou (cdMao = o desenho inteiro)
  var CD_TRACO = 14, CD_PINTA = 16;
  function cdFecha(p) { return p.forma !== 'linha' && CD_COR[p.cor]; }
  function cdMao(D) { var P = stLista(D.partes); return P.length * CD_TRACO + P.filter(cdFecha).length * CD_PINTA; }
  function cdForma(p) {   // → o traço (d) e a caixa em volta
    var X = String(p.pontos || '').split(' ').map(function (q) { return q.split(',').map(Number); }), xs = X.map(function (q) { return q[0]; }), ys = X.map(function (q) { return q[1]; });
    if (p.forma === 'circulo') {
      var c = X[0], r = Math.max(2, Math.hypot(X[1][0] - c[0], X[1][1] - c[1]));
      return { d: 'M' + (c[0] - r) + ' ' + c[1] + 'a' + r + ' ' + r + ' 0 1 1 ' + 2 * r + ' 0a' + r + ' ' + r + ' 0 1 1 ' + -2 * r + ' 0Z', b: [c[0] - r, c[1] - r, c[0] + r, c[1] + r] };
    }
    var n = X.length, fecha = p.forma !== 'linha', curva = p.forma === 'redondo' || (!fecha && n > 2), em = function (k) { return fecha ? X[(k + n) % n] : X[Math.max(0, Math.min(n - 1, k))]; }, d = 'M' + X[0].join(' ');
    for (var k = 0; k < (fecha ? n : n - 1); k++) {
      var a = em(k - 1), b = em(k), e = em(k + 1), f = em(k + 2);
      d += curva ? 'C' + [b[0] + (e[0] - a[0]) / 6, b[1] + (e[1] - a[1]) / 6, e[0] - (f[0] - b[0]) / 6, e[1] - (f[1] - b[1]) / 6, e[0], e[1]].map(function (v) { return Math.round(v * 10) / 10; }).join(' ') : 'L' + e.join(' ');
    }
    return { d: d + (fecha ? 'Z' : ''), b: [Math.min.apply(null, xs) - 8, Math.min.apply(null, ys) - 8, Math.max.apply(null, xs) + 8, Math.max.apply(null, ys) + 8] };
  }
  function cdDesenho(D, n) {
    var P = stLista(D.partes), F = P.map(cdForma), i = 0, lapis = '', cor = '', anda = function (tam) { var k = Math.max(0, Math.min(1, (n - i) / tam)); i += tam; return k; };
    F.forEach(function (f) { var k = anda(CD_TRACO); if (k > 0) lapis += '<path d="' + f.d + '" pathLength="1" stroke-dasharray="1 1" stroke-dashoffset="' + (1 - k) + '"/>'; });
    P.forEach(function (p, j) {
      if (!cdFecha(p)) return; var k = anda(CD_PINTA); if (k <= 0) return;
      var b = F[j].b, z = 'M' + b[0] + ' ' + b[1], y = b[1], v = 0; while (y < b[3]) { y += 3.4; v = 1 - v; z += 'L' + (v ? b[2] : b[0]) + ' ' + Math.round(y * 10) / 10; }
      cor += '<clipPath id="cdC' + j + '"><path d="' + F[j].d + '"/></clipPath><path clip-path="url(#cdC' + j + ')" d="' + z + '" pathLength="1" stroke="' + CD_COR[p.cor] + '" stroke-dasharray="1 1" stroke-dashoffset="' + (1 - k) + '"/>';
    });
    return '<svg class="cdDs" viewBox="0 0 300 168" role="img" aria-label="' + esc(D.nome || 'Desenho') + '"><g fill="none" stroke-width="4.6" stroke-linecap="round" stroke-linejoin="round" opacity=".82">' + cor + '</g><g fill="none" stroke="#4d4a44" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">' + lapis + '</g></svg>';
  }
  function cdLivro(d, n, i, total, vivo) {   // a página i (de total) à vista; vivo = ela escreve noutra e o dono olha esta
    var b = function (v, t, ok) { return '<button type="button" data-act="cdVira" data-id="' + v + '" aria-label="' + t + '"' + (ok ? '' : ' disabled') + '>' + (v < 0 ? '‹' : '›') + '</button>'; };
    return '<div class="cdL"><i class="cdCapa"></i><i class="cdLado"></i><i class="cdFl a"></i><i class="cdFl b"></i>' + cdFolha(d, n) +
      '<div class="cdPe">' + b(-1, 'Página anterior', i > 0) + (vivo ? '<button type="button" class="cdVivo" data-act="cdVivo">voltar para agora</button>' : '<button type="button" class="cdIr" data-act="cdIr" aria-label="Ir para outra parte do caderno">' + (d.conta || 'página ' + (i + 1) + ' de ' + total) + ' ⌄</button>') + b(1, 'Próxima página', i < total - 1) + '</div></div>';
  }
  // uma página, como o caderno a desenha: a da prova (a de agora e a guardada têm os mesmos campos) e a do tempo livre
  // (dono 24/12 10:50: "Devia ter a pergunta e a aula não?"): numa conversa, quem escreveu; num exercício (sem u.de), a aula, o que ela pergunta (u.p) e se acertou
  function cdDaProva(u, num, i, aula) { return { k: 'p' + i, n: i, conta: 'pergunta ' + num, topo: u.de ? (u.de === 'dono' ? 'O dono' : 'O cliente') + ' escreveu' : aula, pede: u.de ? '' : u.p, q: u.f, lapis: u.e, tinta: u.r, fez: u.fez || (u.pronta === false ? '' : u.c ? 'Acertou' : 'Errou'), mau: u.pronta !== false && !u.c, certo: u.pronta !== false && !u.c ? u.g : '' }; }
  function cdNome(t) { return 'Prova: ' + t.charAt(0).toUpperCase() + t.slice(1); }   // como o índice do PC a chama
  function cdDoLivre(p, i, t) { return { k: 'l' + i, n: i, topo: (p.faz === 'estudar' ? t : ST_QUIS[p.faz]) + ' · ' + p.h, lapis: p.lapis || p.quero, tinta: p.desenho ? '' : p.tinta || p.porque, desenho: p.desenho }; }
  // O CADERNO INTEIRO: as partes guardadas e, depois delas, as páginas da prova que ela faz agora
  function cdTem(st) { return (st.indice || []).reduce(function (s, x) { return s + x.n; }, 0); }
  function cdAcha(st, i) {   // a página i do que está guardado → {x: a parte, k: a página dentro dela, p: a página, ou undefined enquanto não chega}
    var I = st.indice || [], de = 0, m = 0; while (m < I.length && i >= de + I[m].n) { de += I[m].n; m++; }
    if (!I[m]) return null; var L = (st.pags || {})[I[m].id]; if (!L || L.length < I[m].n) cdBusca(I[m].id);
    return { x: I[m], k: i - de, p: L && L[i - de] };
  }
  var CD_BUSCA = {};   // as partes que estão vindo da nuvem: a escuta fecha quando a parte chega inteira
  function cdBusca(id) {
    if (CD_BUSCA[id]) return;
    var larga = function () { vivoFecha(CD_BUSCA[id]); delete CD_BUSCA[id]; };
    CD_BUSCA[id] = vivoAbre('escola/paginas/' + id, function (d) {
      var st = stS(), L = stLista(d), x = (st.indice || []).filter(function (y) { return y.id === id; })[0]; if (!L.length) return;
      (st.pags = st.pags || {})[id] = L; if (!x || L.length >= x.n) larga(); stEscreve(); stDesenha();
    }, larga);
  }
  function cdSolta() { Object.keys(CD_BUSCA).forEach(function (id) { vivoFecha(CD_BUSCA[id]); delete CD_BUSCA[id]; }); }   // saiu da Central
  function cdProvaAgora(st) { var e = st.estudo; return stFaz(st) && e && e.pags.length ? e : null; }
  function cdAgora(st) { var T = cdTem(st), e = cdProvaAgora(st); return e ? T + e.ix : Math.min(st.ix === undefined ? T - 1 : st.ix, T - 1); }   // onde a caneta dela está
  function cdHoje(st) { var a = cdAcha(st, cdAgora(st)); return cdProvaAgora(st) ? null : a && a.p || null; }   // a última página dela, no tempo livre: a cena e a frase da tela saem daqui
  function cdCaderno(st) {
    var T = cdTem(st), e = cdProvaAgora(st), agora = cdAgora(st), total = e ? T + e.ix + 1 : T, i = st.ver === undefined || st.ver === null ? agora : Math.min(st.ver, total - 1), vivo = i !== agora && (!!e || st.mao !== undefined);
    if (total < 1) return '';
    if (i >= T) return cdLivro(cdDaProva(e.pags[i - T], e.pags[i - T].i + 1, i, cdNome(e.nome || e.aula)), i === agora ? e.letras : undefined, i, total, vivo);
    var a = cdAcha(st, i); if (!a.p) return cdLivro({ k: 'v' + i, n: i, topo: 'Abrindo a página…' }, undefined, i, total, vivo);
    return cdLivro(a.p.faz === 'prova' ? cdDaProva(a.p, a.k + 1, i, a.x.t) : cdDoLivre(a.p, i, a.x.t), i === agora ? st.mao : undefined, i, total, vivo);
  }
  function cdAlvo(p) { return p.faz === 'prova' ? (p.e || '').length + (p.r || '').length + (p.c ? 0 : (p.g || '').length) : (p.lapis || p.quero || '').length + (p.desenho ? cdMao(p.desenho) : (p.tinta || p.porque || '').length); }
  // depois de cada desenho: a letra desce até a página caber, e a página que mudou VIRA (a de antes por cima da nova)
  function cdPronto(el, antes) {
    var L = el.querySelector('.cdL'); if (!L) return;
    var pg = L.querySelector('.cdPg'), tx = pg.firstChild, cabe = function () { var k = 1; pg.style.removeProperty('--k'); while (tx.scrollHeight > tx.clientHeight + 1 && k > .6) { k -= .04; pg.style.setProperty('--k', k); } };
    cabe(); if (document.fonts && document.fonts.status !== 'loaded') document.fonts.ready.then(cabe);   // a letra dela ainda carrega: mede de novo com ela
    if (!antes || antes.dataset.n === pg.dataset.n) return;
    var volta = +antes.dataset.n > +pg.dataset.n, v = volta ? pg : antes; if (!volta) L.insertBefore(antes, L.querySelector('.cdPe'));
    v.classList.add('vira'); if (REDUCED) { if (!volta) antes.remove(); return; }
    if (volta) L.insertBefore(antes, pg);
    var q = [{ transform: 'rotateY(0deg)' }, { transform: 'rotateY(-178deg)' }], an = v.animate(volta ? q.reverse() : q, { duration: 280, easing: 'cubic-bezier(.45,.05,.3,1)' });
    an.onfinish = function () { antes.remove(); pg.classList.remove('vira'); };
  }
  function cdPagina(el) { var p = el.querySelector('.cdPg'); if (p) p = p.cloneNode(true); return p; }
  function cdOnde() { var st = stS(); return st.ver === undefined || st.ver === null ? cdAgora(st) : st.ver; }
  function cdMuda(i) { var st = stS(), agora = cdAgora(st); st.ver = i === null || (i >= agora && (cdProvaAgora(st) || st.mao !== undefined || i >= cdTem(st) - 1)) ? null : Math.max(0, i); stDesenha(); }   // olhar outra página (null = onde ela está)
  document.addEventListener('DOMContentLoaded', function () {
    ACT.cdVira = function (v) { cdMuda(cdOnde() + +v); };
    ACT.cdVivo = function () { cdMuda(null); };
    ACT.cdIr = function () {   // O ÍNDICE: as partes do caderno, da mais nova para a mais velha (uma prova tem 64 páginas); tocar abre a 1ª página dela
      var de = 0, L = (stS().indice || []).map(function (x) { var y = { x: x, i: de }; de += x.n; return y; }).reverse();
      lfJanela({ titulo: 'Ir para', cls: 'cdIrJn', monta: function (c, api) {
        api.corpo.innerHTML = '<section class="nvLista">' + L.map(function (y) { return '<button type="button" class="nvL" data-i="' + y.i + '"><span class="nvTx"><b>' + esc(y.x.t) + '</b><small>' + esc(y.x.d) + '</small></span></button>'; }).join('') + '</section>';
        [].forEach.call(api.corpo.querySelectorAll('.nvL'), function (b) { b.onclick = function () { api.fecha(true); cdMuda(+b.dataset.i); }; });
      } });
    };
    ACT.cdErradas = function () {   // tocar em "erradas": a errada anterior à página que está à vista (depois da primeira, volta à última)
      var st = stS(), e = cdProvaAgora(st), T = cdTem(st), i = cdOnde(); if (!e) return;
      var M = e.pags.map(function (u, k) { return u.pronta && !u.c && k < e.ix ? T + k : -1; }).filter(function (k) { return k >= 0; }), a = M.filter(function (k) { return k < i; });
      if (M.length) cdMuda(a.length ? a[a.length - 1] : M[M.length - 1]);
    };
    var x0 = null, y0 = 0;   // virar com o dedo
    document.addEventListener('touchstart', function (ev) { x0 = ev.target.closest && ev.target.closest('.cdL') ? ev.touches[0].clientX : null; y0 = ev.touches[0].clientY; }, { passive: true });
    document.addEventListener('touchend', function (ev) { if (x0 === null) return; var t = ev.changedTouches[0], dx = t.clientX - x0; x0 = null; if (Math.abs(dx) > 40 && Math.abs(dx) > 1.5 * Math.abs(t.clientY - y0)) cdMuda(cdOnde() + (dx < 0 ? 1 : -1)); }, { passive: true });
  });
  // as linhas de lugar embaixo do caderno (›)
  function cdLugares(st) {
    var N = (st.notas || []).filter(function (x) { return x.v !== null; }), M = (st.material || []).filter(function (x) { return x.estado === 'ler'; }).length;
    var L = [['stbol', 'Boletim', N.length ? N.length + ' matérias com nota' : 'Ainda sem prova'], ['stmat', 'Material de estudo', M ? M + ' para o senhor ler' : 'Nada para ler agora', M]];
    return '<section class="nvLista cdLug">' + L.map(function (x) { return '<button type="button" class="nvL" data-act="view" data-id="' + x[0] + '"><span class="nvTx"><b>' + x[1] + '</b><small' + (x[3] ? ' class="cdAv"' : '') + '>' + x[2] + '</small></span><i aria-hidden="true">›</i></button>'; }).join('') + '</section>';
  }
  function cdTopo(t, s) { return '<div class="top"><div><h1>' + t + '</h1><p class="saNums">' + s + '</p></div></div>'; }
  // BOLETIM: todas as matérias; a nota é a da ÚLTIMA prova, com o dia. Tocar abre as aulas ali mesmo (⌄)
  function renderStBol() {
    var el = $('v-stbol'); if (!el || S.view !== 'stbol') return;
    var N = stS().notas || [];
    var h = cdTopo('Boletim', 'a nota da última prova de cada matéria') + (!N.length ? lfVazioHtml(ICO_D.notif, 'Sem notícia da escola', 'As notas aparecem quando o PC contar.') : '<section class="cdBol">' + N.map(function (x) {
      if (x.v === null) return '<div class="cdMt vz"><span>' + esc(x.n) + '</span><small>ainda sem prova</small></div>';
      var min = x.aulas.filter(function (a) { return a[1] !== null; }).sort(function (a, b) { return a[1] - b[1]; })[0];   // a aula mais fraca não se esconde atrás de uma nota alta
      return '<details class="cdMt"><summary><span>' + esc(x.n) + (min && min[1] <= x.v - 10 ? '<em>a aula mais baixa: ' + min[1] + '</em>' : '') + '</span><small>' + esc(x.d) + '</small><b class="' + (x.v >= 90 ? 'ok' : x.v < 75 ? 'mau' : '') + '">' + x.v + '</b>' + dobraSeta() + '</summary>' +
        x.aulas.map(function (a) { return '<div><span>' + esc(a[0]) + '</span><small>' + esc(a[2] || '') + '</small><b>' + (a[1] === null ? 'sem prova' : a[1]) + '</b></div>'; }).join('') + '</details>'; }).join('') + '</section>');
    if (el._h !== h || !el.firstChild) { el.innerHTML = h; el._h = h; }   // nada mudou: as dobras abertas ficam
  }
  // MATERIAL DE ESTUDO: ler ANTES de ela estudar. É tela (não janela) porque a barra da conversa fica embaixo: lê e fala com ela ao mesmo tempo
  function renderStMat() {
    var el = $('v-stmat'); if (!el || S.view !== 'stmat') return;
    var st = stS(), m = (st.material || [])[0], c = stCtl(), n = 0, h;
    if (!m) h = cdTopo('Material de estudo', 'o que ela prepara para estudar') + lfVazioHtml(ICO_D.notif, 'Nada para ler agora', 'Peça uma aula para a Stella. O rascunho aparece aqui antes de ela estudar.');
    else {
      var p = function (x) { return String(x || '').split('\n').map(function (l) { return '<p>' + esc(l) + '</p>'; }).join(''); }, ler = m.estado === 'ler', indo = ler ? ST_APROVA === m.id : !!c.pede;
      h = cdTopo('Material de estudo', esc(m.m) + ' · escrito pela Stella') + '<section class="cdMat"><h2>' + esc(m.t) + '</h2>' + (m.diz ? p(m.diz) : '') + stLista(m.regras).map(function (r) {
        return r.c ? '<h3>' + esc(r.c) + '</h3>' + (r.x ? p(r.x) : '') : r.t ? '<div class="cdRg"><i>' + (++n) + '</i><div><b>' + esc(r.t) + '</b>' + p(r.x) + '</div></div>' : p(r.x); }).join('') +
        '<details class="cdMt"><summary><span>As perguntas novas da prova</span><small>' + stLista(m.prova).length + ' de ' + m.n + '</small>' + dobraSeta() + '</summary>' + stLista(m.prova).map(function (q) { return '<div><span>' + esc(q) + '</span></div>'; }).join('') + '</details>' +
        '<p class="hint">' + (ler ? 'Para mudar algo, fale com ela aqui embaixo.' : c.estudo === 'estudando' ? 'Ela está estudando.' : 'Aprovado. Ela estuda quando o senhor mandar.') + '</p><button type="button" class="go" data-act="' + (ler ? 'stAprova' : 'stEstuda') + '"' + (indo || !st.pc ? ' disabled' : '') + '>' +
        (ler ? (indo ? 'Aprovando…' : 'Aprovar o material') : ST_PEDE[c.pede] || { estudando: 'Pausar', pausado: 'Continuar' }[c.estudo] || 'Começar a estudar') + '</button></section>';
    }
    if (el._h !== h || !el.firstChild) { el.innerHTML = h; el._h = h; }
  }
  // APROVAR AQUI é a MESMA ordem do cartão da conversa (chatAulaManda + a espera única): a tela só muda quando o PC conta que foi para a folha
  var ST_APROVA = '';
  document.addEventListener('DOMContentLoaded', function () {
    ACT.stAprova = function () {
      var m = (stS().material || [])[0]; if (!m || ST_APROVA) return;
      var fim = function (erro) { ST_APROVA = ''; renderStMat(); if (erro) lfToast(erro, 'erro'); };
      ST_APROVA = m.id; renderStMat();
      chatAulaManda(m.id).then(function (id) {
        if (!id) return fim('Não deu para mandar a ordem ao PC.');
        pedidoEspera(id, function (p) { if (p.est === 'feito') { fim(); lfToast('Aprovado: está na folha', 'ok'); } else if (p.est === 'falhou' || p.est === 'sumiu') fim('O PC não conseguiu guardar o material.'); });
      });
    };
  });
