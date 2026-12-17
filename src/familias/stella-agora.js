  // ===== A STELLA AGORA (aprovado 16/12 18:37: work/esbocos/mapa-unico/stella-estudando/tela/): a tela da Central Stella =====
  // A câmera de segurança da escola (o olho do Argus) mostra a Stella. O VÍDEO é a cena (www/img/stella/cenas/<cena>.mp4, as dez
  // aprovadas); o TEXTO do painel é do app, deitado no vidro. UMA LÓGICA SÓ (dono 17/12 14:56: "uma única lógica que é literalmente mostrar o
  // que ela ta fazendo agora"): QUEM FAZ DIZ O QUE FAZ (o campo `faz` de escola/agora) e a tela só mostra — ST_FAZ: o que ela faz → a cena
  // e a frase. Nada sendo feito (ou acabou, parou, caiu: o plantão do PC diz) = a cena livre, sorteada quando a tela abre e quando acaba;
  // PC desligado = dormindo. Aula, prova, treino, recuperação ou o que vier: só precisa dizer o nome — a tela não muda.
  // Cada cena: o que ela faz no tempo livre · o robô que ela usa. A câmera mostra o QUARTO INTEIRO (dono 17/12 15:28), o vídeo sem recorte.
  // OS DADOS CHEGAM AO VIVO, sem relógio (o canal da presença, vivoAbre em 89-notificacoes), só com a Central aberta:
  //   escola/agora        o que ela faz agora, contado por quem faz (work/stella/escola/ao_vivo.py): faz · o passo (pergunta · resposta) · fim
  //   presenca/argus/pc   o PC ligado ou desligado (a aula roda nele)
  //   escola/boletim      a última nota de cada matéria, contada pela escola a cada estudo que acaba (ao_vivo.conta_boletim): [{n, v}]
  // S.stella = {pc: null (sem notícia) | true | false, livre, boletim: [[matéria, nota]], estudo: {aula, faz, total, feitas, certas, fase, letras, q: {i, f, r, g, c} (a pergunta da vez)}}
  // (as famílias carregam antes do estado S e das tabelas: o que liga e desliga nasce no DOMContentLoaded)
  var ST_CENAS = { anotando: ['anotando a aula', 'lulinet'], olhando: ['lendo a correção', 'argus'], calculadora: ['fazendo as contas', 'titan'],
    rezando: ['rezando', 'elia'], biblia: ['lendo a Bíblia', 'elia'], lendo: ['lendo um livro', 'lulinet'], desenhando: ['desenhando', 'semp'],
    planta: ['regando a planta', 'laulinet'], estrelas: ['olhando as estrelas', ''], dormindo: ['dormindo', ''] };
  var ST_FAZ = { aula: ['anotando', 'anotando a aula'], correcao: ['olhando', 'lendo a correção'], prova: ['anotando', 'fazendo a prova'], treino: ['anotando', 'treinando'],
    recuperacao: ['olhando', 'revendo o que errou'], contas: ['calculadora', 'fazendo as contas'] };   // o que ela faz → [a cena, a frase]
  var ST_LIVRES = ['rezando', 'biblia', 'lendo', 'desenhando', 'planta', 'estrelas'], ST_VIVO = { aula: null, pc: null, bol: null, letra: 0 };
  function stS() { return S.stella || (S.stella = { pc: null, livre: '', estudo: null }); }
  function stFaz(st) { var e = st.estudo; return st.pc && e && e.fase !== 'fim' && ST_FAZ[e.faz] ? e.faz : ''; }   // o que ela faz agora ('' = nada)
  function stCena(st) {
    var f = stFaz(st);
    if (!st.pc) return 'dormindo';
    return f ? ST_FAZ[f][0] : ST_LIVRES.indexOf(st.livre) >= 0 ? st.livre : 'rezando';
  }
  function stPainel(st, cena) {
    var e = st.estudo, u = e && e.q;
    if (cena === 'dormindo') return '';   // o PC desligado: o painel apagado
    if (!stFaz(st) || !u) return '<span class="stHolo lema"><i>Señor, Tú Eres La Luz.</i><i>Amén.</i></span>';
    var k = u.c ? 'ok' : 'mau', cheio = e.fase === 'resposta' && (u.f + u.r + (u.c ? '' : u.g)).length > 90;   // o quadro inteiro: a pergunta em cima, a resposta dela embaixo (dono 17/12 17:20–17:27)
    return '<span class="stHolo' + (cheio ? ' cheio' : '') + '"><small>O cliente escreveu</small><i>' + esc(u.f.slice(0, e.letras)) + (e.letras < u.f.length ? '<b class="stCur"></b>' : '') + '</i>' +
      (e.fase === 'resposta' ? '<small class="' + k + '">Ela respondeu · ' + (u.c ? 'certo ✓' : 'errou') + '</small><i class="r ' + k + '">' + esc(u.r) + '</i>' +
        (!u.c && u.g ? '<small class="ok">O certo</small><i class="r ok">' + esc(u.g) + '</i>' : '') : '') + '</span>';
  }
  function stCertas(n) { return n + (n === 1 ? ' certa' : ' certas'); }
  // O BOLETIM (dono 17/12 17:26–17:42: "embaixo ter o boletim dela" · "vai justamente anotando os erros e acertos, ai no final de todo o estudo o
  // boletim" · "um boletim normal"): uma tabela só. DURANTE a aula ou a prova, o boletim DELA (acertos, erros, faltam, a nota até agora), anotado
  // a cada resposta; QUANDO O ESTUDO ACABA, o boletim de todas as matérias (a última nota de cada uma, contada pela escola).
  function stBoletim(titulo, B) {
    return B.length ? '<section class="stBol"><b>' + titulo + '</b>' + B.map(function (x) { return '<div><span>' + esc(x[0]) + '</span><em>' + x[1] + '</em></div>'; }).join('') + '</section>' : '';
  }
  function stDaProva(e) { return [['Acertos', e.certas], ['Erros', e.feitas - e.certas], ['Faltam', e.total - e.feitas], ['Nota até agora', e.feitas ? Math.round(100 * e.certas / e.feitas) : '—']]; }
  // o que ela faz e com qual robô, e a aula de verdade: a aula e a conta; a resposta da vez (enquanto escreve, a linha diz isso) e a anterior
  function stInfo(st, cena) {
    var k = ST_CENAS[cena][1], e = st.estudo, f = stFaz(st);
    var h = '<div class="stDiz"><b>A Stella está ' + (f ? ST_FAZ[f][1] : ST_CENAS[cena][0]) + '</b>' + (k ? '<span class="stRobo"><img src="' + FOTO[k] + '" alt="">' + esc(MESA.filter(function (x) { return x[0] === k; })[0][1]) + '</span>' : '') + '</div>';
    if (f) return h + '<div class="stAula"><b>' + esc(e.aula) + '</b><span class="stBar"><i style="width:' + Math.round(100 * e.feitas / (e.total || 1)) + '%"></i></span><small>' + e.feitas + ' de ' + e.total + '</small></div>' + (e.certas === null ? '' : stBoletim('Boletim da prova', stDaProva(e)));
    return h + '<div class="stAula"><b>' + (st.pc ? 'Tempo livre' : 'O PC está desligado') + '</b><small>' + (e ? 'Por último: ' + esc(e.aula) + (e.certas === null ? '' : ' · ' + stCertas(e.certas) + ' de ' + e.feitas) + '.' : 'Nada ainda.') + (st.pc ? '' : ' A Stella acorda quando o PC ligar.') + '</small></div>' + stBoletim('Boletim', st.boletim || []);
  }
  // A CÂMERA NÃO PISCA (dono 16/12 22:06: "aparece mas fica piscando" — o vídeo era desfeito e refeito a cada troca de cena, e o celular
  // mostrava o quadro cinza de "tocar" até o novo carregar): o vídeo de cada cena nasce UMA vez e fica; trocar de cena é mostrar o outro, e
  // só depois de ele ter imagem (até lá a cena de antes continua à vista). Escondido, o vídeo para: nenhum roda sem ser visto.
  function stMostra(z, cena) {
    var palco = z.querySelector('.stPalco'), v = palco.querySelector('video[data-cena="' + cena + '"]');
    var troca = function () {
      if (z._cena !== cena || !v.parentNode) return;   // já pediram outra cena, ou a tela fechou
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
      var e = stS().estudo, u = e && e.q;
      if (!u || e.fase !== 'pergunta' || e.letras >= u.f.length || S.view !== 'central') { clearInterval(ST_VIVO.letra); ST_VIVO.letra = 0; return; }
      e.letras++; stDesenha();
    }, 40);
  }
  // O PASSO DA AULA CHEGOU (escola/agora): a mesma aula continua; outra aula (ou a mesma recomeçada) começa de novo. A pergunta da vez
  // tem o número dela (i): o canal repete o último passo ao religar, e o repetido só reescreve a mesma pergunta.
  function stChegou(d) {
    var st = stS(), e = st.estudo;
    if (!d || !d.aula) { stDesenha(); return; }
    if (!e || e.aula !== d.aula || (+d.feitas || 0) < e.feitas) e = st.estudo = { q: null, letras: 0 };
    var era = e.fase, i = d.fase === 'pergunta' ? +d.feitas || 0 : (+d.feitas || 0) - 1, u = e.q;
    e.aula = String(d.aula); e.faz = String(d.faz || ''); e.total = +d.total || 0; e.feitas = +d.feitas || 0; e.certas = d.certas === undefined ? null : +d.certas || 0; e.fase = String(d.fase || '');
    if (d.fase === 'fim') { if (era !== 'fim') stSorteia(); stDesenha(); return; }
    if (d.fase !== 'pergunta' && d.fase !== 'resposta') { stDesenha(); return; }   // sem pergunta nem resposta (o treino): só a conta
    if (!u || u.i !== i) {
      u = e.q = { i: i, f: String(d.f || ''), r: '', g: '', c: false }; e.letras = 0;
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
    if (!ST_VIVO.bol) ST_VIVO.bol = vivoAbre('escola/boletim', function (b) { stS().boletim = (b || []).map(function (x) { return [String(x.n || ''), +x.v || 0]; }); stDesenha(); }, caiu('bol'));
  }
  function stDesliga() {   // saiu da Central: o canal fecha e a câmera se desfaz (nenhum vídeo rodando escondido)
    ['pc', 'aula', 'bol'].forEach(function (k) { vivoFecha(ST_VIVO[k]); ST_VIVO[k] = null; });
    clearInterval(ST_VIVO.letra); ST_VIVO.letra = 0;
    var el = $('v-central'); if (el) el.innerHTML = '';
  }
  document.addEventListener('DOMContentLoaded', function () {
    AO_ABRIR.central = function () { setTimeout(stLiga, 0); };   // (o AO_ABRIR roda antes de o S.view mudar: liga com a tela já trocada)
    AO_SAIR.central = function () { setTimeout(function () { if (S.view !== 'central') stDesliga(); }, 0); };
  });
  if (/#test/.test(location.hash)) window.__stellaEsboco = function (o) { S.stella = o; render(); };
