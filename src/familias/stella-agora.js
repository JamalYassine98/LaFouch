  // ===== A STELLA AGORA (aprovado 16/12 18:37: work/esbocos/mapa-unico/stella-estudando/tela/): a tela da Central Stella =====
  // A câmera de segurança da escola (o olho do Argus) mostra a Stella. O VÍDEO é a cena (www/img/stella/cenas/<cena>.mp4, as dez
  // aprovadas); o TEXTO do painel é do app, deitado no vidro. UMA LÓGICA SÓ (dono 17/12 14:56: "uma única lógica que é literalmente mostrar o
  // que ela ta fazendo agora"): QUEM FAZ DIZ O QUE FAZ (o campo `faz` de escola/agora) e a tela só mostra — ST_FAZ: o que ela faz → a cena
  // e a frase. Nada sendo feito (ou acabou, parou, caiu: o plantão do PC diz) = a cena livre, sorteada quando a tela abre e quando acaba;
  // PC desligado = dormindo. Aula, prova, treino, recuperação ou o que vier: só precisa dizer o nome — a tela não muda.
  // Cada cena: o que ela faz no tempo livre · o robô que ela usa · onde a câmera aponta.
  // OS DADOS CHEGAM AO VIVO, sem relógio (o canal da presença, vivoAbre em 89-notificacoes), só com a Central aberta:
  //   escola/agora        o que ela faz agora, contado por quem faz (work/stella/escola/ao_vivo.py): faz · o passo (pergunta · resposta) · fim
  //   presenca/argus/pc   o PC ligado ou desligado (a aula roda nele)
  // S.stella = {pc: null (sem notícia) | true | false, livre, estudo: {aula, faz, total, feitas, certas, fase, letras, linhas: [{i, f, r, g, c}]}}
  // (as famílias carregam antes do estado S e das tabelas: o que liga e desliga nasce no DOMContentLoaded)
  var ST_CENAS = { anotando: ['anotando a aula', 'lulinet', 'mesa'], olhando: ['lendo a correção', 'argus', 'mesa'], calculadora: ['fazendo as contas', 'titan', 'mesa'],
    rezando: ['rezando', 'elia', 'janela'], biblia: ['lendo a Bíblia', 'elia', 'mesa'], lendo: ['lendo um livro', 'lulinet', 'janela'], desenhando: ['desenhando', 'semp', 'mesa'],
    planta: ['regando a planta', 'laulinet', 'mesa'], estrelas: ['olhando as estrelas', '', 'janela'], dormindo: ['dormindo', '', 'cama'] };
  var ST_FAZ = { aula: ['anotando', 'anotando a aula'], correcao: ['olhando', 'lendo a correção'], prova: ['anotando', 'fazendo a prova'], treino: ['anotando', 'treinando'],
    recuperacao: ['olhando', 'revendo o que errou'], contas: ['calculadora', 'fazendo as contas'] };   // o que ela faz → [a cena, a frase]
  var ST_LIVRES = ['rezando', 'biblia', 'lendo', 'desenhando', 'planta', 'estrelas'], ST_VIVO = { aula: null, pc: null, letra: 0 };
  function stS() { return S.stella || (S.stella = { pc: null, livre: '', estudo: null }); }
  function stFaz(st) { var e = st.estudo; return st.pc && e && e.fase !== 'fim' && ST_FAZ[e.faz] ? e.faz : ''; }   // o que ela faz agora ('' = nada)
  function stCena(st) {
    var f = stFaz(st);
    if (!st.pc) return 'dormindo';
    return f ? ST_FAZ[f][0] : ST_LIVRES.indexOf(st.livre) >= 0 ? st.livre : 'rezando';
  }
  function stPainel(st, cena) {
    var e = st.estudo, u = e && e.linhas[e.linhas.length - 1];
    if (cena === 'dormindo') return '';   // o PC desligado: o painel apagado
    if (!stFaz(st) || !u) return '<span class="stHolo lema"><i>Señor, Tú Eres La Luz.</i><i>Amén.</i></span>';
    return '<span class="stHolo"><small>O cliente escreveu</small><i>' + esc(u.f.slice(0, e.letras)) + (e.letras < u.f.length ? '<b class="stCur"></b>' : '') + '</i>' +
      (e.fase === 'resposta' && !u.c && u.g ? '<small class="ok">O certo</small><i class="ok">' + esc(u.g) + '</i>' : '') + '</span>';
  }
  function stCertas(n) { return n + (n === 1 ? ' certa' : ' certas'); }
  function stLinha(l) { return '<div class="stL ' + (l.c ? 'ok' : 'mau') + '"><span>' + esc(l.r) + '</span><em>' + (l.c ? 'certo ✓' : 'errou') + '</em></div>'; }
  // o que ela faz e com qual robô, e a aula de verdade: a aula e a conta; a resposta da vez (enquanto escreve, a linha diz isso) e a anterior
  function stInfo(st, cena) {
    var k = ST_CENAS[cena][1], e = st.estudo, f = stFaz(st), u = f && e.linhas[e.linhas.length - 1];
    var h = '<div class="stDiz"><b>A Stella está ' + (f ? ST_FAZ[f][1] : ST_CENAS[cena][0]) + '</b>' + (k ? '<span class="stRobo"><img src="' + FOTO[k] + '" alt="">' + esc(MESA.filter(function (x) { return x[0] === k; })[0][1]) + '</span>' : '') + '</div>';
    if (f) return h + '<div class="stAula"><b>' + esc(e.aula) + '</b><span class="stBar"><i style="width:' + Math.round(100 * e.feitas / (e.total || 1)) + '%"></i></span><small>' + e.feitas + ' de ' + e.total + (e.certas === null ? '' : ' · ' + stCertas(e.certas)) + '</small></div>' +
      (u ? '<section class="stLst">' + (e.fase === 'resposta' ? stLinha(u) : '<div class="stL"><span>escrevendo…</span></div>') + e.linhas.slice(0, -1).reverse().slice(0, 1).map(stLinha).join('') + '</section>' : '');
    return h + '<div class="stAula"><b>' + (st.pc ? 'Tempo livre' : 'O PC está desligado') + '</b><small>' + (e ? 'Por último: ' + esc(e.aula) + (e.certas === null ? '' : ' · ' + stCertas(e.certas) + ' de ' + e.feitas) + '.' : 'Nada ainda.') + (st.pc ? '' : ' A Stella acorda quando o PC ligar.') + '</small></div>';
  }
  // A CÂMERA NÃO PISCA (dono 16/12 22:06: "aparece mas fica piscando" — o vídeo era desfeito e refeito a cada troca de cena, e o celular
  // mostrava o quadro cinza de "tocar" até o novo carregar): o vídeo de cada cena nasce UMA vez e fica; trocar de cena é mostrar o outro, e
  // só depois de ele ter imagem (até lá a cena de antes continua à vista). Escondido, o vídeo para: nenhum roda sem ser visto.
  function stMostra(z, cena) {
    var palco = z.querySelector('.stPalco'), v = palco.querySelector('video[data-cena="' + cena + '"]');
    var troca = function () {
      if (z._cena !== cena || !v.parentNode) return;   // já pediram outra cena, ou a tela fechou
      z.querySelector('.stCam').className = 'stCam ' + ST_CENAS[cena][2];
      [].forEach.call(palco.querySelectorAll('video'), function (x) { x.classList.toggle('on', x === v); if (x === v) { var p = x.play(); if (p && p.catch) p.catch(function () {}); } else x.pause(); });
    };
    if (!v) {
      v = document.createElement('video'); v.setAttribute('data-cena', cena); v.muted = true; v.loop = true; v.setAttribute('playsinline', ''); v.preload = 'auto';
      v.src = 'img/stella/cenas/' + cena + '.mp4'; palco.insertBefore(v, palco.firstChild);
    }
    if (v.readyState >= 2) troca(); else v.addEventListener('loadeddata', troca, { once: true });
  }
  function stDesenha() {
    var z = document.querySelector('#v-central .stTela');
    if (!z || S.view !== 'central') return;
    var st = stS(), cena = st.pc === null ? '' : stCena(st);
    if (!cena) { if (z._cena !== '') { z._cena = ''; z.innerHTML = lfVazioHtml(ICO_D.notif, 'Sem notícia da escola', 'A câmera volta quando a escola contar o que a Stella faz.'); } return; }
    if (!z.querySelector('.stPalco')) z.innerHTML = '<span class="stCam"><span class="stPalco"><span class="stVidro"></span></span></span><div class="stInfo"></div>';
    if (z._cena !== cena) { z._cena = cena; stMostra(z, cena); }
    [['.stVidro', stPainel(st, cena)], ['.stInfo', stInfo(st, cena)]].forEach(function (x) { var el = z.querySelector(x[0]); if (el._h !== x[1]) { el.innerHTML = x[1]; el._h = x[1]; } });
  }
  function stSorteia() { var st = stS(), L = ST_LIVRES.filter(function (c) { return c !== st.livre; }); st.livre = L[Math.floor(Math.random() * L.length)]; }
  // as letras da pergunta aparecem uma a uma no painel (só enquanto a pergunta se escreve)
  function stEscreve() {
    clearInterval(ST_VIVO.letra);
    ST_VIVO.letra = setInterval(function () {
      var e = stS().estudo, u = e && e.linhas[e.linhas.length - 1];
      if (!u || e.fase !== 'pergunta' || e.letras >= u.f.length || S.view !== 'central') { clearInterval(ST_VIVO.letra); ST_VIVO.letra = 0; return; }
      e.letras++; stDesenha();
    }, 40);
  }
  // O PASSO DA AULA CHEGOU (escola/agora): a mesma aula continua a lista; outra aula (ou a mesma recomeçada) começa de novo. A linha de
  // cada pergunta tem o número dela (i): o canal repete o último passo ao religar, e o repetido só reescreve a mesma linha.
  function stChegou(d) {
    var st = stS(), e = st.estudo;
    if (!d || !d.aula) { stDesenha(); return; }
    if (!e || e.aula !== d.aula || (+d.feitas || 0) < e.feitas) e = st.estudo = { linhas: [], letras: 0 };
    var era = e.fase, i = d.fase === 'pergunta' ? +d.feitas || 0 : (+d.feitas || 0) - 1, u = e.linhas[e.linhas.length - 1];
    e.aula = String(d.aula); e.faz = String(d.faz || ''); e.total = +d.total || 0; e.feitas = +d.feitas || 0; e.certas = d.certas === undefined ? null : +d.certas || 0; e.fase = String(d.fase || '');
    if (d.fase === 'fim') { if (era !== 'fim') stSorteia(); stDesenha(); return; }
    if (d.fase !== 'pergunta' && d.fase !== 'resposta') { stDesenha(); return; }   // sem pergunta nem resposta (o treino): só a conta
    if (!u || u.i !== i) {
      if (!e.linhas.length && d.antes) e.linhas.push({ i: i - 1, f: '', r: String(d.antes.r || ''), g: '', c: !!d.antes.c });   // a tela abriu no meio da aula: a resposta anterior vem junto
      u = { i: i, f: String(d.f || ''), r: '', g: '', c: false }; e.linhas.push(u); e.letras = 0;
    }
    if (d.fase === 'resposta') { u.r = String(d.r || ''); u.g = String(d.g || ''); u.c = !!d.c; e.letras = u.f.length; }
    else if (e.letras < u.f.length) stEscreve();
    stDesenha();
  }
  function stLiga() {
    var st = stS(), caiu = function (k) { return function (revogado) { vivoFecha(ST_VIVO[k]); ST_VIVO[k] = null; if (revogado && S.view === 'central') stLiga(); }; };
    if (!st.livre) stSorteia();
    if (!ST_VIVO.pc) ST_VIVO.pc = vivoAbre('presenca/argus/pc', function (p) { stS().pc = !!(p && p.on); stDesenha(); }, caiu('pc'));
    if (!ST_VIVO.aula) ST_VIVO.aula = vivoAbre('escola/agora', stChegou, caiu('aula'));
  }
  function stDesliga() {   // saiu da Central: o canal fecha e a câmera se desfaz (nenhum vídeo rodando escondido)
    ['pc', 'aula'].forEach(function (k) { vivoFecha(ST_VIVO[k]); ST_VIVO[k] = null; });
    clearInterval(ST_VIVO.letra); ST_VIVO.letra = 0;
    var el = $('v-central'); if (el) el.innerHTML = '';
  }
  document.addEventListener('DOMContentLoaded', function () {
    AO_ABRIR.central = function () { setTimeout(stLiga, 0); };   // (o AO_ABRIR roda antes de o S.view mudar: liga com a tela já trocada)
    AO_SAIR.central = function () { setTimeout(function () { if (S.view !== 'central') stDesliga(); }, 0); };
  });
  if (/#test/.test(location.hash)) window.__stellaEsboco = function (o) { S.stella = o; render(); };
