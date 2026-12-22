  // ===== O CADERNO DA STELLA e as telas de dentro da Central: Boletim · Caderno · Material de estudo =====
  // Um caderno só: na prova, a página que ela escreve AGORA (a pergunta, o que entendeu a lápis, a resposta a tinta, a correção); no tempo
  // livre, a última página que ela escreveu (caderno.jsonl do PC). O que se mostra é o que ela escreveu: nenhuma frase daqui é nossa.
  // S.stella.caderno = [{h, faz, quero, porque, lapis, tinta}] da mais nova para a mais velha · .notas = [{n, v, d, aulas: [[nome, nota, dia]]}]
  // (v null = ainda sem prova) · .material = [{id, t, m, estado: 'ler' | 'folha', diz, regras: [{c: capítulo} | {t: a regra, x: o que diz}], prova: [as
  // perguntas novas], n}] — tudo contado pelo PC (work/stella/escola/aula_ao_vivo.conta_tela).
  var ST_QUIS = { rever: 'Reviu um erro da prova', reler: 'Releu a conversa', perguntar: 'Deixou uma pergunta', descansar: 'Descansou' };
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
    return '<div class="cdPg" data-k="' + d.k + '" data-n="' + d.n + '"><div class="cdTx"><small>' + esc(d.topo) + '</small>' + (d.q ? '<p class="cdQ">' + esc(d.q) + '</p>' : '') + cdTexto('cdLp', d.lapis, n, 0) + cdTexto('cdTt' + (d.mau && fim ? ' x' : ''), d.tinta, n, a) +
      (d.fez ? '<p class="cdFz ' + (d.mau ? 'mau' : 'ok') + (fim ? '' : ' cdIn') + '">' + esc(d.fez) + (d.mau ? '' : ' ✓') + '</p>' : '') + cdTexto('cdCt', d.certo, n, b) + '</div></div>';
  }
  function cdLivro(d, n, i, total, vivo) {   // i de total: a página à vista; vivo = ela está escrevendo e o senhor olha outra
    var b = function (v, t, ok) { return '<button type="button" data-act="cdVira" data-id="' + v + '" aria-label="' + t + '"' + (ok ? '' : ' disabled') + '>' + (v < 0 ? '‹' : '›') + '</button>'; };
    return '<div class="cdL"><i class="cdCapa"></i><i class="cdLado"></i><i class="cdFl a"></i><i class="cdFl b"></i>' + cdFolha(d, n) +
      '<div class="cdPe">' + b(-1, 'Página anterior', i > 0) + (vivo ? '<button type="button" class="cdVivo" data-act="cdVivo">voltar para agora</button>' : '<span>' + (d.conta || 'página ' + (i + 1) + ' de ' + total) + '</span>') + b(1, 'Próxima página', i < total - 1) + '</div></div>';
  }
  function cdDaProva(u) { return { k: 'p' + u.i, n: u.i, conta: 'pergunta ' + (u.i + 1), topo: (u.de === 'dono' ? 'O dono' : 'O cliente') + ' escreveu', q: u.f, lapis: u.e, tinta: u.r, fez: u.fez, mau: u.pronta && !u.c, certo: u.pronta && !u.c ? u.g : '' }; }
  function cdDoLivre(p, n) { return { k: 'l' + n, n: n, topo: ST_QUIS[p.faz] + ' · ' + p.h, lapis: p.lapis || p.quero, tinta: p.tinta || p.porque }; }
  function cdProva(e) { var i = e.ver === null ? e.ix : e.ver; return cdLivro(cdDaProva(e.pags[i]), i === e.ix ? e.letras : undefined, i, e.ix + 1, e.ver !== null); }
  function cdLivre(st) {   // o caderno do tempo livre: a última página à vista (a mais nova é a última do caderno)
    var C = st.caderno || [], t = C.length, i = st.cdVer === undefined || st.cdVer === null ? t - 1 : st.cdVer; return t ? cdLivro(cdDoLivre(C[t - 1 - i], i), undefined, i, t) : '';
  }
  // depois de cada desenho: a letra desce até a página caber, e a página que mudou VIRA (a de antes por cima da nova)
  function cdPronto(el, antes) {
    var L = el.querySelector('.cdL'); if (!L) return;
    var pg = L.querySelector('.cdPg'), tx = pg.firstChild, cabe = function () { var k = 1; pg.style.removeProperty('--k'); while (tx.scrollHeight > tx.clientHeight + 1 && k > .6) { k -= .04; pg.style.setProperty('--k', k); } };
    cabe(); if (document.fonts && document.fonts.status !== 'loaded') document.fonts.ready.then(cabe);   // a letra dela ainda carrega: mede de novo com ela
    if (!antes || antes.dataset.k === pg.dataset.k) return;
    var volta = +antes.dataset.n > +pg.dataset.n, v = volta ? pg : antes; if (!volta) L.insertBefore(antes, L.querySelector('.cdPe'));
    v.classList.add('vira'); if (REDUCED) { if (!volta) antes.remove(); return; }
    if (volta) L.insertBefore(antes, pg);
    var q = [{ transform: 'rotateY(0deg)' }, { transform: 'rotateY(-178deg)' }], an = v.animate(volta ? q.reverse() : q, { duration: 280, easing: 'cubic-bezier(.45,.05,.3,1)' });
    an.onfinish = function () { antes.remove(); pg.classList.remove('vira'); };
  }
  function cdPagina(el) { var p = el.querySelector('.cdPg'); if (p) p = p.cloneNode(true); return p; }
  function cdMuda(i) {   // olhar outra página
    var st = stS(), e = st.estudo, prova = S.view === 'central' && stFaz(st) && e && e.pags.length;
    if (prova) e.ver = i >= e.ix ? null : Math.max(0, i); else st.cdVer = Math.max(0, Math.min((st.caderno || []).length - 1, i));
    if (S.view === 'stcad') renderStCad(); else stDesenha();
  }
  function cdOnde() { var st = stS(), e = st.estudo; return S.view === 'central' && stFaz(st) && e && e.pags.length ? (e.ver === null ? e.ix : e.ver) : st.cdVer === undefined || st.cdVer === null ? (st.caderno || []).length - 1 : st.cdVer; }
  document.addEventListener('DOMContentLoaded', function () {
    ACT.cdVira = function (v) { cdMuda(cdOnde() + +v); };
    ACT.cdVivo = function () { cdMuda(Infinity); };
    ACT.cdErradas = function () {   // tocar em "erradas": a errada anterior à página que está à vista (depois da primeira, volta à última)
      var e = stS().estudo, i = cdOnde(), M = e.pags.map(function (u, k) { return u.pronta && !u.c && k < e.ix ? k : -1; }).filter(function (k) { return k >= 0; }), a = M.filter(function (k) { return k < i; });
      if (M.length) cdMuda(a.length ? a[a.length - 1] : M[M.length - 1]);
    };
    var x0 = null, y0 = 0;   // virar com o dedo
    document.addEventListener('touchstart', function (ev) { x0 = ev.target.closest && ev.target.closest('.cdL') ? ev.touches[0].clientX : null; y0 = ev.touches[0].clientY; }, { passive: true });
    document.addEventListener('touchend', function (ev) { if (x0 === null) return; var t = ev.changedTouches[0], dx = t.clientX - x0; x0 = null; if (Math.abs(dx) > 40 && Math.abs(dx) > 1.5 * Math.abs(t.clientY - y0)) cdMuda(cdOnde() + (dx < 0 ? 1 : -1)); }, { passive: true });
  });
  // as linhas de lugar embaixo do caderno (›)
  function cdLugares(st) {
    var N = (st.notas || []).filter(function (x) { return x.v !== null; }), M = (st.material || []).filter(function (x) { return x.estado === 'ler'; }).length, C = st.caderno || [];
    var L = [['stbol', 'Boletim', N.length ? N.length + ' matérias com nota' : 'Ainda sem prova'], ['stmat', 'Material de estudo', M ? M + ' para o senhor ler' : 'Nada para ler agora', M], ['stcad', 'Caderno', C.length ? C.length + (C.length === 1 ? ' página' : ' páginas') : 'Ainda em branco']];
    return '<section class="nvLista cdLug">' + L.map(function (x) { return '<button type="button" class="nvL" data-act="view" data-id="' + x[0] + '"><span class="nvTx"><b>' + x[1] + '</b><small' + (x[3] ? ' class="cdAv"' : '') + '>' + x[2] + '</small></span><i aria-hidden="true">›</i></button>'; }).join('') + '</section>';
  }
  function cdTopo(t, s) { return '<div class="top"><div><h1>' + t + '</h1><p class="saNums">' + s + '</p></div></div>'; }
  // BOLETIM: todas as matérias; a nota é a da ÚLTIMA prova, com o dia. Tocar abre as aulas ali mesmo (⌄)
  function renderStBol() {
    var el = $('v-stbol'); if (!el || S.view !== 'stbol') return;
    var N = stS().notas || [];
    var h = cdTopo('Boletim', 'a nota da última prova de cada matéria') + (!N.length ? lfVazioHtml(ICO_D.notif, 'Sem notícia da escola', 'As notas aparecem quando o PC contar.') : '<section class="cdBol">' + N.map(function (x) {
      if (x.v === null) return '<div class="cdMt vz"><span>' + esc(x.n) + '</span><small>' + (x.livre ? 'não tem prova: a escolha é dela' : 'ainda sem prova') + '</small></div>';
      var min = x.aulas.filter(function (a) { return a[1] !== null; }).sort(function (a, b) { return a[1] - b[1]; })[0];   // a aula mais fraca não se esconde atrás de uma nota alta
      return '<details class="cdMt"><summary><span>' + esc(x.n) + (min && min[1] <= x.v - 10 ? '<em>a aula mais baixa: ' + min[1] + '</em>' : '') + '</span><small>' + esc(x.d) + '</small><b class="' + (x.v >= 90 ? 'ok' : x.v < 75 ? 'mau' : '') + '">' + x.v + '</b>' + dobraSeta() + '</summary>' +
        x.aulas.map(function (a) { return '<div><span>' + esc(a[0]) + '</span><small>' + esc(a[2] || '') + '</small><b>' + (a[1] === null ? 'sem prova' : a[1]) + '</b></div>'; }).join('') + '</details>'; }).join('') + '</section>');
    if (el._h !== h || !el.firstChild) { el.innerHTML = h; el._h = h; }   // nada mudou: as dobras abertas ficam
  }
  // CADERNO: o mesmo caderno, do tamanho da tela; as páginas viram com o dedo
  function renderStCad() {
    var el = $('v-stcad'); if (!el || S.view !== 'stcad') return;
    var a = cdPagina(el), h = cdLivre(stS());
    el.innerHTML = cdTopo('Caderno', 'o que a Stella quis fazer e o que escreveu') + (h ? '<section class="cdTds">' + h + '</section>' : lfVazioHtml(ICO_D.notif, 'Ainda em branco', 'O que ela escrever no tempo livre aparece aqui.')); cdPronto(el, a);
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
