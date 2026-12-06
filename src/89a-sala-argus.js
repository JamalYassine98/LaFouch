  // A SALA DO ARGUS no celular (dono 03/12 14:17, esboço work/esbocos/salas-celular/esboco_sala_argus_final.png; fundamento
  // da casa 03/12 14:12): na Stella o dono VÊ o robô trabalhando — o trabalho é a cena. Uma tela de celular, sem rolar: o nome e os
  // números da rodada, a fila dos trabalhos dele, ele ao vivo, a parede de olhos em carrossel (a tela da vez no meio; amarelo =
  // atenção), o selo por cima do quadro no fim e, ao pé da cena, Pendências ⌄ | Mesa de trabalho › numa faixa azulada.
  // Tocar num olho = a CÂMERA AMPLIADA daquele olho (lugar ›, "‹ Sala do Argus"). PARTE 1: o desenho com dados de verdade — a rodada
  // ao vivo (S.argusRodada) chega da nuvem na parte 2; até lá a sala diz que não há conferência agora, sem nada inventado.
  // A conversa com ele é a parte 3 (quando a S.T.E.L.L.A virar IA). Sem "escuro" nem "1×": o app é só escuro e só letra 1× (dono 14:35).
  // o trabalho que está rodando vai na linha dos números (dono 03/12 17:48: saíram os botões 'Conferir o app · Conferir o site · Caminho
  // app → site' — o pedido de rodada vai pela caixa de mensagens)
  var SA_QUE = { app: 'Conferindo o app', site: 'Conferindo o site', cam: 'Caminho app → site' };
  function saSelo(r) { return !!(r && r.selo && (typeof r.selo === 'object' ? r.selo.dado : r.selo)); }   // o selo vem como { dado, … } (dono 03/12 17:48: 'Selo dado' falso)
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
      '<span class="saTela">' + (saFotoOlho(o.n) ? '<img alt="" src="' + saFotoOlho(o.n) + '">' : o.tela ? '' : '<span class="saLivre">' + ICO_OLHO + '</span>') + '</span>' +
      '<span class="saEt"><i></i>' + saNomeOlho(o.n) + (o.tela ? ' · ' + esc(o.tela) : '') + '</span></button>';
  }
  var ICO_OLHO = '<svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M2 12s3.6-7 10-7 10 7 10 7-3.6 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/></svg>';
  function renderSalaArgus() {
    var el = $('v-argus');
    if (!el || S.view !== 'argus') return;
    var r = saRodada(), pend = itensMesa().argus, vez = S.saVez || 1;
    var roda = r && !saSelo(r) && r.feitas < r.total;
    var nums = r ? (roda && SA_QUE[r.que] ? SA_QUE[r.que] + ' · ' : '') + '<b>' + r.feitas + '</b>/' + r.total + ' telas · <b>' + r.toques + '</b> toques · <b>' + r.avisos + '</b> ' + (r.avisos === 1 ? 'aviso' : 'avisos') : saSemRodada();
    var est = r ? (saSelo(r) ? 'Selo dado' : roda ? 'Conferindo' : 'Em repouso') : 'Em repouso';
    var ant = ((vez + SA_OLHOS - 2) % SA_OLHOS) + 1, pro = (vez % SA_OLHOS) + 1;
    var h = '<div class="top saCab"><div><h1>Argus</h1></div><span class="saNums">' + nums + '</span></div>' +
      '<div class="saBar"><i style="width:' + (r ? Math.round(100 * r.feitas / Math.max(1, r.total)) : 0) + '%"></i></div>' +
      '<div class="saBloco"><section class="saCena"><div class="saQ"><video class="saV" muted playsinline loop autoplay src="' + VIDA.argus[0] + '"></video>' +
      (roda ? '<span class="saRec"><i></i>AO VIVO</span>' : '') + '<span class="saEst' + (saSelo(r) ? ' ok' : '') + '">' + est + '</span></div>' +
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
    var h = '<div class="top saCab"><div><h1>' + saNomeOlho(o.n) + '</h1></div><span class="saNums">' + (o.tela ? ((o.estado === 'at' || o.estado === 'al') ? 'parado' : 'conferindo') + ' · <b>' + esc(o.tela) + '</b>' : 'livre') + '</span></div>' +
      '<div class="saCam' + (o.estado === 'at' || o.estado === 'al' ? ' at' : '') + '"><span class="saTela">' + (saFotoOlho(o.n) ? '<img alt="" src="' + saFotoOlho(o.n) + '">' + saZona(o.n) : o.tela ? '' : '<span class="saLivre">' + ICO_OLHO + '<small>nenhuma tela agora</small></span>') + '</span></div>';
    var av = r && r.aviso && r.aviso.olho === o.n ? r.aviso : null;
    if (av) h += '<section class="saAv"><b>Atenção · conferi duas vezes</b><p>' + esc(av.texto || '') + '</p><div class="saTh">' +
      [['agora', 'Agora'], ['aprovado', 'Aprovado']].map(function (x, i) { var u = saUrl(av.fotos && av.fotos[x[0]]); return '<button type="button" data-act="saFotos" data-id="' + i + '">' + (u ? '<img alt="" src="' + u + '">' : '') + '<span>' + x[1] + '</span></button>'; }).join('') + '</div></section>';
    if (av) {} else if (feitos.length || fila.length) {
      h += '<section class="saLst">' + feitos.map(function (f) { return '<div class="' + (f.res === 'falha' ? 'mau' : 'ok') + '"><span>' + esc(f.tela) + '</span><span>' + (f.res === 'falha' ? 'aviso' : 'conferida ✓') + '</span></div>'; }).join('') +
        (o.tela ? '<div class="ag"><span>' + esc(o.tela) + '</span><span>conferindo</span></div>' : '') +
        fila.map(function (t) { return '<div><span>' + esc(t) + '</span><span>na fila</span></div>'; }).join('') + '</section>';
    } else h += '<div class="note n-ok">' + (r ? 'nada para este olho nesta rodada' : saSemRodada()) + '</div>';
    el.innerHTML = h;
  }
  // a zona tracejada do aviso, no lugar exato, por cima da foto (as medidas vêm em % da foto: t, h, l, r)
  function saZona(n) {
    var r = saRodada(), av = r && r.aviso && r.aviso.olho === n ? r.aviso : null, z = av && av.zona;
    return z ? '<span class="saZona" style="top:' + z.t + '%;height:' + z.h + '%;left:' + z.l + '%;right:' + z.r + '%"></span>' : '';
  }
  // FOTOS DO AVISO (lugar ›, "‹ Olho N"): Uma de cada vez (desliza) | Comparar arrastando (a linha mostra agora × aprovado)
  function renderArgFotos() {
    var el = $('v-argfotos');
    if (!el || S.view !== 'argfotos') return;
    var r = saRodada(), av = r && r.aviso, k = S.saFt === 'cmp' ? 'cmp' : 'um', i = S.saFi ? 1 : 0;
    if (!av) { el.innerHTML = '<div class="top"><div><h1>Fotos do aviso</h1></div></div><div class="note n-ok">o aviso já foi resolvido</div>'; return; }
    var A = saUrl(av.fotos.agora), B = saUrl(av.fotos.aprovado), z = av.zona ? '<span class="saZona" style="top:' + av.zona.t + '%;height:' + av.zona.h + '%;left:' + av.zona.l + '%;right:' + av.zona.r + '%"></span>' : '';
    var h = '<div class="top"><div><h1>Fotos do aviso</h1></div></div><div class="ctLados" role="tablist">' + [['um', 'Uma de cada vez'], ['cmp', 'Comparar arrastando']].map(function (x) {
      return '<button type="button" class="seg' + (k === x[0] ? ' on' : '') + '" role="tab" aria-selected="' + (k === x[0]) + '" data-act="saFt" data-id="' + x[0] + '">' + x[1] + '</button>'; }).join('') + '</div>';
    if (k === 'um') h += '<div class="saVf" data-act="saFi" data-id="' + (1 - i) + '"><span class="saIn"><img alt="" src="' + (i ? B : A) + '">' + z + '</span><span class="saEt2' + (i ? ' ok' : '') + '">' + (i ? 'Aprovado' : 'Agora') + '</span></div>' +
      '<div class="saPts"><i class="' + (i ? '' : 'on') + '"></i><i class="' + (i ? 'on' : '') + '"></i></div>';
    else h += '<div class="saVf saCmp" style="--x:' + (S.saFx || 60) + '%"><span class="saIn"><img alt="" src="' + A + '"><span class="saCima"><img alt="" src="' + B + '"></span>' + z + '</span><span class="saDv"><b>‹ ›</b></span><span class="saEt2">Agora | Aprovado</span></div>';
    el.innerHTML = h;
    var c = el.querySelector('.saCmp');
    if (c) c.onpointerdown = function (e) {   // arrastar a linha: à esquerda a foto de agora, à direita o retrato aprovado
      var move = function (ev) { var b = c.getBoundingClientRect(); S.saFx = Math.max(0, Math.min(100, Math.round(100 * (ev.clientX - b.left) / b.width))); c.style.setProperty('--x', S.saFx + '%'); };
      c.setPointerCapture(e.pointerId); move(e); c.onpointermove = move; c.onpointerup = function () { c.onpointermove = null; };
    };
  }
