  // A SALA DO ARGUS no celular (dono 03/12 14:17, esboço work/argus/esbocos/salas-celular/esboco_sala_argus_final.png; fundamento
  // da casa 03/12 14:12): na Stella o dono VÊ o robô trabalhando — o trabalho é a cena. Uma tela de celular, sem rolar: o nome e os
  // números da rodada, a fila dos trabalhos dele, ele ao vivo, a parede de olhos em carrossel (a tela da vez no meio; amarelo =
  // atenção), o selo por cima do quadro no fim e, ao pé da cena, Pendências ⌄ | Mesa de trabalho › numa faixa azulada.
  // Tocar num olho = a CÂMERA AMPLIADA daquele olho (lugar ›, "‹ Sala do Argus"). PARTE 1: o desenho com dados de verdade — a rodada
  // ao vivo (S.argusRodada) chega da nuvem na parte 2; até lá a sala diz que não há conferência agora, sem nada inventado.
  // A conversa com ele é a parte 3 (quando a S.T.E.L.L.A virar IA). Sem "escuro" nem "1×": o app é só escuro e só letra 1× (dono 14:35).
  var SA_TRAB = [['app', 'Conferir o app'], ['site', 'Conferir o site'], ['cam', 'Caminho app → site']];
  var SA_OLHOS = 8;
  function saRodada() { return S.argusRodada || null; }   // parte 2: { que, feitas, total, toques, avisos, seg, olhos: [{ n, tela, estado }], selo }
  function saOlho(n) {
    var r = saRodada(), o = r && r.olhos ? r.olhos.filter(function (x) { return x.n === n; })[0] : null;
    return o || { n: n, tela: '', estado: 'livre' };
  }
  function saNomeOlho(n) { return 'Olho ' + n; }
  function saMon(o, cls) {
    var at = o.estado === 'at' || o.estado === 'al';
    return '<button type="button" class="saMon' + (cls ? ' ' + cls : '') + (at ? ' at' : '') + '" data-act="saOlho" data-id="' + o.n + '" aria-label="Ampliar o ' + saNomeOlho(o.n) + '">' +
      '<span class="saTela">' + (o.tela ? '' : '<span class="saLivre">' + ICO_OLHO + '</span>') + '</span>' +
      '<span class="saEt"><i></i>' + saNomeOlho(o.n) + (o.tela ? ' · ' + esc(o.tela) : '') + '</span></button>';
  }
  var ICO_OLHO = '<svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M2 12s3.6-7 10-7 10 7 10 7-3.6 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/></svg>';
  function renderSalaArgus() {
    var el = $('v-argus');
    if (!el || S.view !== 'argus') return;
    var r = saRodada(), pend = itensMesa().argus, vez = S.saVez || 1;
    var nums = r ? '<b>' + r.feitas + '</b>/' + r.total + ' telas · <b>' + r.toques + '</b> toques · <b>' + r.avisos + '</b> ' + (r.avisos === 1 ? 'aviso' : 'avisos') : 'nenhuma conferência agora';
    var est = r ? (r.selo ? 'Selo dado' : 'Conferindo') : 'Em repouso';
    var ant = ((vez + SA_OLHOS - 2) % SA_OLHOS) + 1, pro = (vez % SA_OLHOS) + 1;
    var h = '<div class="top saCab"><div><h1>Argus</h1></div><span class="saNums">' + nums + '</span></div>' +
      '<div class="saBar"><i style="width:' + (r ? Math.round(100 * r.feitas / Math.max(1, r.total)) : 0) + '%"></i></div>' +
      '<div class="saFila">' + SA_TRAB.map(function (t) { return '<span class="saTr' + (r && r.que === t[0] ? ' on' : '') + '">' + t[1] + '</span>'; }).join('') + '</div>' +
      '<div class="saBloco"><section class="saCena"><div class="saQ"><video class="saV" muted playsinline loop autoplay src="' + VIDA.argus[0] + '"></video>' +
      (r ? '<span class="saRec"><i></i>AO VIVO</span>' : '') + '<span class="saEst' + (r && r.selo ? ' ok' : '') + '">' + est + '</span></div>' +
      '<div class="saLb">' + saNomeOlho(vez) + (saOlho(vez).tela ? ' <b>' + esc(saOlho(vez).tela) + '</b>' : ' <b>livre</b>') + '</div>' +
      '<div class="saCar">' + saMon(saOlho(ant), 'lado e') + saMon(saOlho(vez), 'on') + saMon(saOlho(pro), 'lado d') + '</div>' +
      '<div class="saPts">' + Array.apply(null, Array(SA_OLHOS)).map(function (_, i) { var o = saOlho(i + 1); return '<i class="' + (i + 1 === vez ? 'on' : (o.estado === 'at' || o.estado === 'al') ? 'at' : '') + '"></i>'; }).join('') + '</div></section>' +
      '<div class="saFaixa"><button type="button" class="saF" data-act="saPend" aria-expanded="' + !!S.saPend + '"><span>Pendências<small>' + (pend.length ? pend.length + (pend.length === 1 ? ' coisa' : ' coisas') : 'nada agora') + '</small></span>' + SETA + '</button>' +
      '<button type="button" class="saF" data-act="view" data-id="ajustes"><span>Mesa de trabalho<small>Ajustes</small></span><i aria-hidden="true">›</i></button></div>' +
      (S.saPend ? '<section class="nvLista saPendL">' + (pend.length ? pend.map(linhaAv).join('') : '<div class="note n-ok">nada para o senhor agora</div>') + '</section>' : '');
    el.innerHTML = h;
  }
  // a câmera ampliada: o MESMO olho, com a lista real do que ele conferiu e do que falta (parte 2 traz a tela ao vivo e os avisos)
  function renderArgCam() {
    var el = $('v-argcam');
    if (!el || S.view !== 'argcam') return;
    var o = saOlho(S.saVez || 1), r = saRodada(), feitos = (o.feitos || []), fila = (o.fila || []);
    var h = '<div class="top saCab"><div><h1>' + saNomeOlho(o.n) + '</h1></div><span class="saNums">' + (o.tela ? 'conferindo · <b>' + esc(o.tela) + '</b>' : 'livre') + '</span></div>' +
      '<div class="saCam' + (o.estado === 'at' || o.estado === 'al' ? ' at' : '') + '"><span class="saTela">' + (o.tela ? '' : '<span class="saLivre">' + ICO_OLHO + '<small>nenhuma tela agora</small></span>') + '</span></div>';
    if (feitos.length || fila.length) {
      h += '<section class="saLst">' + feitos.map(function (f) { return '<div class="' + (f.res === 'falha' ? 'mau' : 'ok') + '"><span>' + esc(f.tela) + '</span><span>' + (f.res === 'falha' ? 'aviso' : 'conferida ✓') + '</span></div>'; }).join('') +
        (o.tela ? '<div class="ag"><span>' + esc(o.tela) + '</span><span>conferindo</span></div>' : '') +
        fila.map(function (t) { return '<div><span>' + esc(t) + '</span><span>na fila</span></div>'; }).join('') + '</section>';
    } else h += '<div class="note n-ok">' + (r ? 'nada para este olho nesta rodada' : 'quando o Argus conferir, aqui aparece o que este olho fez') + '</div>';
    el.innerHTML = h;
  }
