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
  // S.stella = {pc: null (sem notícia) | true | false, livre, boletim: [[matéria, nota]], estudo: {aula, faz, total, feitas, certas, fase, letras, lido, q: {i, f, r, g, c, pronta, faz} (a pergunta que o quadro escreve), vez (a que espera o quadro)}}
  // (as famílias carregam antes do estado S e das tabelas: o que liga e desliga nasce no DOMContentLoaded)
  var ST_CENAS = { anotando: ['anotando a aula', 'lulinet'], olhando: ['lendo a correção', 'argus'], calculadora: ['fazendo as contas', 'titan'],
    rezando: ['rezando', 'elia'], biblia: ['lendo a Bíblia', 'elia'], lendo: ['lendo um livro', 'lulinet'], desenhando: ['desenhando', 'semp'],
    planta: ['regando a planta', 'laulinet'], estrelas: ['olhando as estrelas', ''], dormindo: ['dormindo', ''] };
  var ST_FAZ = { aula: ['anotando', 'anotando a aula'], correcao: ['olhando', 'lendo a correção'], prova: ['anotando', 'fazendo a prova'], treino: ['anotando', 'treinando'],
    recuperacao: ['olhando', 'revendo o que errou'], contas: ['calculadora', 'fazendo as contas'] };   // o que ela faz → [a cena, a frase]
  var ST_LIVRES = ['rezando', 'biblia', 'lendo', 'desenhando', 'planta', 'estrelas'], ST_VIVO = { aula: null, pc: null, bol: null, letra: 0 };
  function stS() { return S.stella || (S.stella = { pc: null, livre: '', estudo: null }); }
  function stFaz(st) { var e = st.estudo, f = e && ((e.q && e.q.faz) || e.faz); return st.pc && e && e.fase !== 'fim' && ST_FAZ[f] ? f : ''; }   // o que ela faz agora ('' = nada): o da pergunta que está NO QUADRO (a cena anda com o quadro), ou o do passo sem pergunta
  function stCena(st) {
    var f = stFaz(st);
    if (!st.pc) return 'dormindo';
    return f ? ST_FAZ[f][0] : ST_LIVRES.indexOf(st.livre) >= 0 ? st.livre : 'rezando';
  }
  function stPainel(st, cena) {
    var e = st.estudo, u = e && e.q;
    if (cena === 'dormindo') return '';   // o PC desligado: o painel apagado
    if (!stFaz(st) || !u) return '<span class="stHolo lema"><i>Señor, Tú Eres La Luz.</i><i>Amén.</i></span>';
    var k = u.c ? 'ok' : 'mau', nf = u.f.length, nr = e.letras - nf, ng = nr - u.r.length, cheio = u.pronta && stAlvo(u) > 90;   // o quadro inteiro: a pergunta em cima, a resposta dela embaixo (dono 17/12 17:20–17:27)
    var cur = function (n, t) { return n < t.length ? '<b class="stCur"></b>' : ''; };   // o ponto de luz fica onde ela está escrevendo
    return '<span class="stHolo' + (cheio ? ' cheio' : '') + '"><small>O cliente escreveu</small><i>' + esc(u.f.slice(0, e.letras)) + cur(e.letras, u.f) + '</i>' +
      (u.pronta && nr > 0 ? '<small class="' + k + '">Ela respondeu' + (nr >= u.r.length ? ' · ' + (u.c ? 'certo ✓' : 'errou') : '') + '</small><i class="r ' + k + '">' + esc(u.r.slice(0, nr)) + cur(nr, u.r) + '</i>' +
        (!u.c && u.g && ng > 0 ? '<small class="ok">O certo</small><i class="r ok">' + esc(u.g.slice(0, ng)) + cur(ng, u.g) + '</i>' : '') : '') + '</span>';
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
      [].forEach.call(palco.querySelectorAll('video'), function (x) {   // só a cena à vista anda — e só ela leva a marca (autoplay) que o app usa para retomar os vídeos de laço na volta do segundo plano (18/12)
        var anda = x === v && stAnim();   // as animações desligadas (os Controles da Stella): a cena aparece, parada
        x.classList.toggle('on', x === v); x.autoplay = anda;
        if (anda) { var p = x.play(); if (p && p.catch) p.catch(function () {}); } else x.pause();
      });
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
  // O QUADRO ESCREVE TUDO NO MESMO RITMO (dono 18/12: "a mesma sincronia do que o quadro já é"): a pergunta, a resposta dela e o certo aparecem
  // letra a letra, no MESMO relógio; a resposta escrita fica o tempo de lê-la (o mesmo relógio: uma batida por letra) e só então o quadro passa
  // à pergunta que espera (vez). O PC não espera o quadro: a conta do boletim anda na hora, e com o quadro ocupado só a pergunta mais nova espera.
  function stAlvo(u) { return u.f.length + (u.pronta ? u.r.length + (u.c ? 0 : u.g.length) : 0); }   // quantas letras o quadro tem para escrever
  function stEscreve() {
    if (ST_VIVO.letra) return;
    ST_VIVO.letra = setInterval(function () {
      var e = stS().estudo, u = e && e.q, alvo = u ? stAlvo(u) : 0, para = function () { clearInterval(ST_VIVO.letra); ST_VIVO.letra = 0; };
      if (!u || S.view !== 'central') return para();
      if (e.letras < alvo) { e.letras++; stDesenha(); return; }
      if (!u.pronta) return para();   // a pergunta está escrita: espera a resposta dela chegar
      if (e.lido < alvo - u.f.length) { e.lido++; return; }   // o tempo de ler a resposta
      if (!e.vez) return para();
      e.q = e.vez; e.vez = null; e.letras = 0; e.lido = 0; stDesenha();
    }, 40);
  }
  // O PASSO DA AULA CHEGOU (escola/agora): a mesma aula continua; outra aula (ou a mesma recomeçada) começa de novo. A pergunta da vez
  // tem o número dela (i): o canal repete o último passo ao religar, e o repetido só reescreve a mesma pergunta.
  function stChegou(d) {
    var st = stS(), e = st.estudo;
    if (!d || !d.aula) { stDesenha(); return; }
    if (!e || e.aula !== d.aula || (+d.feitas || 0) < e.feitas) e = st.estudo = { q: null, vez: null, letras: 0, lido: 0 };
    var era = e.fase, i = d.fase === 'pergunta' ? +d.feitas || 0 : (+d.feitas || 0) - 1, u = e.q;
    e.aula = String(d.aula); e.faz = String(d.faz || ''); e.total = +d.total || 0; e.feitas = +d.feitas || 0; e.certas = d.certas === undefined ? null : +d.certas || 0; e.fase = String(d.fase || '');
    if (d.fase === 'fim') { if (era !== 'fim') stSorteia(); stDesenha(); return; }
    if (d.fase !== 'pergunta' && d.fase !== 'resposta') { stDesenha(); return; }   // sem pergunta nem resposta (o treino): só a conta
    var de = e.vez && e.vez.i === i ? e.vez : u && u.i === i ? u : null;   // a pergunta deste passo: a do quadro, a que espera, ou uma nova
    if (!de) {
      de = { i: i, f: String(d.f || ''), r: '', g: '', c: false, pronta: false };
      if (!u || !u.pronta) { e.q = de; e.letras = 0; e.lido = 0; }   // o quadro livre (ou a pergunta dele ficou sem resposta): escreve esta
      else e.vez = de;                                              // o quadro ainda escreve ou mostra a resposta anterior: esta espera
    }
    de.faz = e.faz;   // o que ela faz NESTA pergunta (a aula que errou vira 'correcao' na resposta): a cena troca quando o quadro chega nela
    if (d.fase === 'resposta') { de.r = String(d.r || ''); de.g = String(d.g || ''); de.c = !!d.c; de.pronta = true; }
    stEscreve(); stDesenha();
  }
  function stLiga() {
    var st = stS(), caiu = function (k) { return function (revogado) { vivoFecha(ST_VIVO[k]); ST_VIVO[k] = null; if (revogado && S.view === 'central') stLiga(); }; };
    if (!st.livre) stSorteia();
    if (!ST_VIVO.pc) ST_VIVO.pc = vivoAbre('presenca/argus/pc', function (p) { stS().pc = !!(p && p.on); stDesenha(); }, caiu('pc'));
    if (!ST_VIVO.aula) ST_VIVO.aula = vivoAbre('escola/agora', stChegou, caiu('aula'));
    if (!ST_VIVO.ctl) ST_VIVO.ctl = vivoAbre('escola/controles', stCtlChegou, caiu('ctl'));
    if (!ST_VIVO.bol) ST_VIVO.bol = vivoAbre('escola/boletim', function (b) { stS().boletim = (b || []).map(function (x) { return [String(x.n || ''), +x.v || 0]; }); stDesenha(); }, caiu('bol'));
  }
  function stDesliga() {   // saiu da Central: o canal fecha e a câmera se desfaz (nenhum vídeo rodando escondido)
    ['pc', 'aula', 'bol', 'ctl'].forEach(function (k) { vivoFecha(ST_VIVO[k]); ST_VIVO[k] = null; });
    clearInterval(ST_VIVO.letra); ST_VIVO.letra = 0;
    var el = $('v-central'); if (el) el.innerHTML = '';
  }
  // ===== OS CONTROLES DA STELLA (esboço 19/12; dono: "um botão que abre a janela onde dá três opções"): as animações, as vozes e o estudo =====
  // O botão redondo ao lado do título abre a janela de baixo (lfJanela). Dois interruptores (ligar · desligar: o .swrow dos Ajustes) e o estudo da
  // FOLHA: parado = "Iniciar estudo"; ao iniciar, o MESMO botão vira Pausar / Continuar e aparece o Cancelar (que pergunta antes, com a peça de sempre: lfConfirma).
  // S.stella.ctl = {anim, voz, estudo: 'parado' | 'estudando' | 'pausado', folha: quantas coisas esperam, pede, quer}.
  //   · as ANIMAÇÕES são deste aparelho (as cenas da câmera andam ou ficam paradas: lf_stAnim) — mudam na hora;
  //   · as VOZES e o ESTUDO são do PC: o estado vem dele, ao vivo (escola/controles: stCtlChegou) e a ordem vai a ele pela caixa de pedidos
  //     da Stella (stellaPede, acao 'controle': {que, faz}).
  // pede = a ordem que o dono deu e o PC ainda não confirmou ('voz' · 'iniciar' · 'pausar' · 'continuar' · 'cancelar'); quer = o estado que a
  // confirma. Quem espera mostra que espera (o interruptor apagado; o botão diz "Iniciando…") — a tela só muda de estado quando o PC confirma;
  // a nuvem recusou ou o PC não confirmou em 30 s: o aviso de erro de sempre (lfToast) e a tela volta ao que o PC diz.
  var ST_JAN = null, ST_ESPERA = 0;
  var ST_PEDE = { iniciar: 'Iniciando…', pausar: 'Pausando…', continuar: 'Continuando…', cancelar: 'Cancelando…' };
  var ST_ORDEM = { iniciar: ['inicia', 'estudando'], pausar: ['pausa', 'pausado'], continuar: ['continua', 'estudando'], cancelar: ['cancela', 'parado'] };   // a ordem → o que o PC faz e o estado que a confirma
  function stAnim() { try { return localStorage.getItem('lf_stAnim') !== '0'; } catch (e) { return true; } }
  function stCtl() { var st = stS(); return st.ctl || (st.ctl = { anim: stAnim(), voz: true, estudo: 'parado', folha: 0, pede: '', quer: null }); }
  function stCtlChegou(d) {   // o PC contou (escola/controles): o estudo da folha, quantas coisas esperam e se as vozes são geradas
    var c = stCtl(); d = d || {};
    c.estudo = d.estudo === 'estudando' || d.estudo === 'pausado' ? d.estudo : 'parado'; c.folha = +d.folha || 0; c.voz = d.voz !== false;
    if (c.pede && (c.pede === 'voz' ? c.voz : c.estudo) === c.quer) { c.pede = ''; clearTimeout(ST_ESPERA); }
    stCtlDesenha();
  }
  function stChave(k, nome, diz, on, espera) {   // ligar e desligar = o interruptor que o app já tem (Ajustes › Usar biometria: .swrow .sw)
    return '<label class="swrow"><span>' + nome + '<small class="hint">' + diz + '</small></span><span class="sw"><input type="checkbox" role="switch" data-k="' + k + '"' + (on ? ' checked' : '') + (espera ? ' disabled' : '') + ' aria-label="' + nome + '"><i></i></span></label>';
  }
  function stCtlHtml() {
    var c = stCtl(), pc = stS().pc, e = c.estudo, p = c.pede, esp = ST_PEDE[p];
    var diz = !pc ? 'O PC está desligado. O estudo espera por ele.' : e === 'estudando' ? 'Estudando o que esperava na folha.' : e === 'pausado' ? 'Pausado. Continua de onde parou.' :
      c.folha ? c.folha + (c.folha === 1 ? ' coisa espera na folha.' : ' coisas esperam na folha.') : 'Nada espera na folha.';
    var topo = '<div class="stCtl">' + stChave('anim', 'Animações', 'Desligadas, as cenas ficam paradas.', c.anim, false) + stChave('voz', 'Vozes', 'Ligadas, o PC gera a voz de quem fala.', c.voz, p === 'voz' || !pc) + '<b>Estudo</b>';
    return topo + '<p class="hint">' + diz + '</p>' +
      (e === 'parado' ? '<button type="button" class="go" data-act="stEstuda"' + (pc && c.folha && !esp ? '' : ' disabled') + '>' + (esp || 'Iniciar estudo') + '</button>' :
        '<button type="button" class="go" data-act="stEstuda"' + (pc && !esp ? '' : ' disabled') + '>' + (esp || (e === 'estudando' ? 'Pausar' : 'Continuar')) + '</button><button type="button" class="mini stCtlX" data-act="stCancela"' + (esp ? ' disabled' : '') + '>Cancelar estudo</button>') + '</div>';
  }
  function stCtlDesenha() {
    if (!ST_JAN) return;
    ST_JAN.corpo.innerHTML = stCtlHtml();
    [].forEach.call(ST_JAN.corpo.querySelectorAll('.sw input'), function (i) { i.onchange = function () { stCtlPede(i.getAttribute('data-k'), i.checked); }; });
  }
  function stCtlPede(o, liga) {
    var c = stCtl();
    if (o === 'anim') {   // deste aparelho: guarda e a cena à vista anda ou para na hora
      try { localStorage.setItem('lf_stAnim', liga ? '1' : '0'); } catch (e) {}
      c.anim = !!liga; var z = document.querySelector('#v-central .stTela'); if (z && z._cena) stMostra(z, z._cena);
      stCtlDesenha(); return;
    }
    var m = o === 'voz' ? [liga ? 'liga' : 'desliga', !!liga] : ST_ORDEM[o];
    var nao = function (t) { if (c.pede !== o) return; c.pede = ''; clearTimeout(ST_ESPERA); stCtlDesenha(); lfToast(t, 'erro'); };
    c.pede = o; c.quer = m[1]; stCtlDesenha();
    clearTimeout(ST_ESPERA); ST_ESPERA = setTimeout(function () { nao('O PC não confirmou. Tente de novo.'); }, 30000);
    stellaPede('ctl' + Date.now() + Math.floor(Math.random() * 1e6), { para: { stringValue: 'argus' }, de: { stringValue: 'dono' }, acao: { stringValue: 'controle' }, ordem: { stringValue: 'os controles da Stella' },
      estado: { stringValue: 'novo' }, dados: { mapValue: { fields: { que: { stringValue: o === 'voz' ? 'voz' : 'estudo' }, faz: { stringValue: m[0] } } } } })
      .then(function (ok) { if (!ok) nao('Não deu para mandar a ordem ao PC.'); });
  }
  document.addEventListener('DOMContentLoaded', function () {
    ACT.stCtl = function () { lfJanela({ titulo: 'Controles da Stella', cls: 'stCtlJn', monta: function (c, api) { ST_JAN = api; stCtlDesenha(); }, aoFechar: function () { ST_JAN = null; } }); };
    ACT.stEstuda = function () { var e = stCtl().estudo; stCtlPede(e === 'parado' ? 'iniciar' : e === 'estudando' ? 'pausar' : 'continuar'); };
    ACT.stCancela = function () {
      lfConfirma({ t: 'Cancelar o estudo?', f: 'O que ela estudou nesta vez não entra na memória. O que espera na folha continua lá.', b: 'Cancelar estudo', fn: function () { stCtlPede('cancelar'); } });
    };
  });
  document.addEventListener('DOMContentLoaded', function () {
    AO_ABRIR.central = function () { setTimeout(stLiga, 0); };   // (o AO_ABRIR roda antes de o S.view mudar: liga com a tela já trocada)
    AO_SAIR.central = function () { setTimeout(function () { if (S.view !== 'central') stDesliga(); }, 0); };
  });
  if (/#test/.test(location.hash)) { window.__stellaEsboco = function (o) { S.stella = o; render(); }; window.__stellaChegou = function (d) { stChegou(d); }; }
