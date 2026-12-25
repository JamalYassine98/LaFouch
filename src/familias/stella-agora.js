  // ===== A STELLA AGORA (aprovado 16/12 18:37: work/esbocos/mapa-unico/stella-estudando/tela/): a tela da Central Stella =====
  // A câmera de segurança da escola (o olho do Argus) mostra a Stella. O VÍDEO é a cena (www/img/stella/cenas/<cena>.mp4, as dez
  // aprovadas e, desde 24/12, a dela escutando com as duas reações); o TEXTO do painel é do app, deitado no vidro. UMA LÓGICA SÓ (dono 17/12 14:56: "uma única lógica que é literalmente mostrar o
  // que ela ta fazendo agora"): QUEM FAZ DIZ O QUE FAZ (o campo `faz` de escola/agora) e a tela só mostra — ST_FAZ: o que ela faz → a cena e a
  // frase. Nada sendo feito = o TEMPO LIVRE: a cena é a do que ela ESCREVEU que quis (o caderno dela, no PC: cerebro/livre.py) — sem sorteio
  // (a Central nova, aprovada 22/12 00:41: work/esbocos/central-viva); PC desligado = dormindo. A câmera mostra o QUARTO INTEIRO (dono 17/12
  // 15:28), o vídeo sem recorte. O caderno e as telas de dentro (Boletim, Caderno, Material de estudo): stella-caderno.js.
  // OS DADOS CHEGAM AO VIVO, sem relógio (o canal da presença, vivoAbre em 89-notificacoes), só com a Central aberta:
  //   escola/agora        o que ela faz agora, contado por quem faz (work/stella/escola/ao_vivo.py): faz · o passo (pergunta · resposta) · fim
  //   presenca/argus/pc   o PC ligado ou desligado (a aula roda nele)
  //   escola/boletim      as matérias, com a nota e o dia da última prova e as aulas · escola/caderno o que ela quis e escreveu no tempo livre ·
  //   escola/material     o que espera por ela: o rascunho para o dono ler, as aulas da folha e quantas conversas (aula_ao_vivo.conta_tela: contados quando mudam)
  // S.stella = {pc: null (sem notícia) | true | false, notas, indice, pags, ver, ix, mao, fora, material (stella-caderno.js), estudo: {aula, nome, faz, rodada, antes, total, feitas, certas, fase, pags: as páginas, ix: a que ela escreve, letras, t0}}
  // (as famílias carregam antes do estado S e das tabelas: o que liga e desliga nasce no DOMContentLoaded)
  var ST_FAZ = { aula: ['anotando', 'anotando a aula'], correcao: ['olhando', 'lendo a correção'], prova: ['anotando', 'fazendo a prova'], treino: ['anotando', 'treinando'],
    recuperacao: ['olhando', 'revendo o que errou'], contas: ['calculadora', 'fazendo as contas'], ouvir: ['escutando', 'escutando'] };   // o que ela faz → [a cena, a frase]
  var ST_REAGE = { escutando: ['entendeu', 'duvida'] };   // a cena em que ela REAGE quando a resposta aparece (dono 24/12 23:10): [acertou, errou]
  var ST_ONDA = Array.from({ length: 27 }, function (_, k) { return '<i style="--a:' + (.25 + .7 * Math.abs(Math.sin(k * 1.7) * Math.cos(k * .45))).toFixed(2) + ';animation-delay:-' + (k * 37 % 115 / 100).toFixed(2) + 's"></i>'; }).join('');   // o som que ela escuta, no painel
  var ST_TELAS = ['central', 'stbib', 'stbol', 'stmat', 'staula'], ST_VIVO = { esc: null, pc: null, letra: 0 };
  function stS() { return S.stella || (S.stella = { pc: null, estudo: null }); }
  function stFaz(st) { var e = st.estudo, f = e && ((e.q && e.q.faz) || e.faz); return st.pc && e && e.fase !== 'fim' && ST_FAZ[f] ? f : ''; }   // o que ela faz agora ('' = nada): o da pergunta que está NO QUADRO (a cena anda com o quadro), ou o do passo sem pergunta
  function stSaiu(e) { var u = e && e.q; return !!(u && u.pronta && e.letras >= u.e.length + u.r.length); }   // a caneta acabou a resposta: o quadro mostra se ela acertou
  function stCena(st) {
    var f = stFaz(st), c = f && ST_FAZ[f][0], r = ST_REAGE[c];
    if (!st.pc) return 'dormindo';
    if (f) return r && stSaiu(st.estudo) ? r[st.estudo.q.c ? 0 : 1] : c;
    var p = cdHoje(st);   // o tempo livre: a cena do que ela ESCREVEU que quis (sem sorteio); descansar = a planta; acabou a prova e ainda não quis nada = as estrelas
    return p ? { rever: 'olhando', estudar: 'lendo', reler: 'lendo', perguntar: 'anotando', pedir: 'estrelas', desenhar: 'desenhando', descansar: 'planta' }[p.faz] || 'estrelas' : 'estrelas';
  }
  function stPainel(st, cena) {
    var e = st.estudo, u = e && e.q;
    if (cena === 'dormindo') return '';   // o PC desligado: o painel apagado
    if (!stFaz(st) || !u) return '<span class="stHolo lema"><i>Señor, Tú Eres La Luz.</i><i>Amén.</i></span>';
    if (cena === 'escutando') return '<span class="stHolo"><small>' + esc(u.p) + '</small><span class="stOnda' + (stAnim() ? '' : ' para') + '">' + ST_ONDA + '</span></span>';   // a pergunta é um som: o painel mostra a onda, e o que ela ouviu aparece quando ela responde
    var fim = stSaiu(e), k = u.c ? 'ok' : 'mau';   // o quadro: a pergunta e o que ela fez; o que ela escreve mora no caderno (stella-caderno.js)
    return '<span class="stHolo' + (u.f.length > 60 ? ' cheio' : '') + '"><small>' + (u.de ? (u.de === 'dono' ? 'O dono' : 'O cliente') + ' escreveu' : esc(u.p || cdNome(e.nome || e.aula))) + '</small><i>' + esc(u.f) + '</i>' +
      (fim ? '<small class="' + k + '">' + (u.fez ? 'O que ela fez' : 'Ela respondeu') + '</small><i class="r ' + k + '">' + esc(u.fez || (u.c ? 'certo' : 'errou')) + (u.c ? ' ✓' : '') + '</i>' : '') + '</span>';
  }
  // o que ela faz e por quê, a conta sempre à vista (certas · erradas · quantas faltam, e as mesmas perguntas antes da aula) e o caderno dela
  function stInfo(st, cena) {
    var e = st.estudo, f = stFaz(st), p = cdHoje(st), h;
    if (f && e.q) {
      var mau = e.feitas - e.certas;
      h = '<div class="stDiz"><b>' + esc(e.nome || e.aula) + '</b><small>' + (e.rodada === 2 ? 'com a aula nova' : e.rodada === 1 ? 'antes da aula' : ST_FAZ[f][1]) + '</small></div>' +
        '<div class="stConta"><span class="ok"><b>' + e.certas + '</b> ' + (e.certas === 1 ? 'certa' : 'certas') + '</span><button type="button" class="mau" data-act="cdErradas"' + (mau ? '' : ' disabled') + '><b>' + mau + '</b> ' + (mau === 1 ? 'errada' : 'erradas') + '</button><span>' + e.feitas + ' de ' + e.total + '</span></div>' +
        '<span class="stBar"><i class="ok" style="width:' + 100 * e.certas / (e.total || 1) + '%"></i><i class="mau" style="width:' + 100 * mau / (e.total || 1) + '%"></i></span>' +
        (e.rodada === 2 && e.antes !== undefined ? '<p class="stAntes">Nestas mesmas ' + e.feitas + ', antes da aula: ' + e.antes + (e.antes === 1 ? ' certa' : ' certas') + '</p>' : '') + cdCaderno(cdMesa());
    } else if (f) {   // o que ela faz não tem perguntas (o treino, as contas): o nome e quanto já andou
      h = '<div class="stDiz"><b>' + esc(e.nome || e.aula) + '</b><small>' + ST_FAZ[f][1] + '</small></div>' + (e.total ? '<div class="stConta"><span></span><span>' + e.feitas + ' de ' + e.total + '</span></div><span class="stBar"><i class="ok" style="width:' + 100 * e.feitas / e.total + '%"></i></span>' : '') + cdCaderno(cdMesa());
    } else if (!st.pc) h = '<div class="stDiz"><b>O PC está desligado</b><small>A Stella acorda quando ele ligar.</small></div>' + cdCaderno(cdMesa());
    else h = '<div class="stDiz"><b>' + (p ? { rever: 'Revendo o que errou', estudar: 'Estudando', reler: 'Relendo a conversa', perguntar: 'Escrevendo uma pergunta', pedir: 'Pensando num pedido', descansar: 'Descansando', desenhar: 'Desenhando', prova: 'Terminou a prova' }[p.faz] : 'Tempo livre') + '</b><small>' + (p && p.desenho ? esc(p.porque) : st.fora ? 'Enquanto o senhor esteve fora, ' + esc(st.fora) : p ? 'Tempo livre' : 'Ela ainda não escreveu no caderno') + '</small></div>' + cdCaderno(cdMesa());
    return h + cdLugares(st);
  }
  // A CÂMERA NÃO PISCA (dono 16/12 22:06: "aparece mas fica piscando" — o vídeo era desfeito e refeito a cada troca de cena, e o celular
  // mostrava o quadro cinza de "tocar" até o novo carregar): o vídeo de cada cena nasce UMA vez e fica; trocar de cena é mostrar o outro, e
  // só depois de ele ter imagem (até lá a cena de antes continua à vista). Escondido, o vídeo para: nenhum roda sem ser visto.
  function stVideo(palco, cena) {   // o vídeo desta cena: o que já nasceu, ou nasce agora
    var v = palco.querySelector('video[data-cena="' + cena + '"]');
    if (!v) {
      v = document.createElement('video'); v.setAttribute('data-cena', cena); v.muted = true; v.loop = true; v.setAttribute('playsinline', ''); v.preload = 'auto';
      v.src = 'img/stella/cenas/' + cena + '.mp4'; palco.insertBefore(v, palco.firstChild);
    }
    return v;
  }
  function stMostra(z, cena) {
    var palco = z.querySelector('.stPalco'), v = stVideo(palco, cena), reage = Object.keys(ST_REAGE).some(function (k) { return ST_REAGE[k].indexOf(cena) >= 0; });
    (ST_REAGE[cena] || []).forEach(function (c) { stVideo(palco, c); });   // enquanto ela escuta, as reações já vão chegando: na hora, nenhuma espera
    var troca = function () {
      if (z._cena !== cena || !v.parentNode) return;   // já pediram outra cena, ou a tela fechou
      [].forEach.call(palco.querySelectorAll('video'), function (x) {   // só a cena à vista anda — e só ela leva a marca (autoplay) que o app usa para retomar os vídeos de laço na volta do segundo plano (18/12)
        var anda = x === v && stAnim();   // as animações desligadas (os Controles da Stella): a cena aparece, parada
        x.classList.toggle('on', x === v); x.autoplay = anda;
        if (x === v && reage) x.currentTime = 0;   // a reação começa do começo
        if (anda) { var p = x.play(); if (p && p.catch) p.catch(function () {}); } else x.pause();
      });
    };
    if (v.readyState >= 2) troca(); else v.addEventListener('loadeddata', troca, { once: true });
  }
  function stPoe(el, h) { if (el._h !== h) { var a = cdPagina(el); el.innerHTML = h; el._h = h; cdPronto(el, a); } }
  function stDesenha() {
    if (CD_GR) stPoe(CD_GR.corpo, cdCaderno(cdSt()));   // o caderno grande, aberto da Central ou da Biblioteca
    var z = document.querySelector('#v-central .stTela');
    if (!z || S.view !== 'central') return;
    var st = stS(), cena = st.pc === null ? '' : stCena(st);
    if (!cena) { if (z._cena !== '') { z._cena = ''; z.innerHTML = lfVazioHtml(ICO_D.notif, 'Sem notícia da escola', 'A câmera volta quando a escola contar o que a Stella faz.'); } return; }
    if (!z.querySelector('.stPalco')) z.innerHTML = '<span class="stCam"><span class="stPalco"><span class="stVidro"></span></span></span><div class="stInfo"></div>';
    if (z._cena !== cena) { z._cena = cena; stMostra(z, cena); }
    stPoe(z.querySelector('.stVidro'), stPainel(st, cena)); stPoe(z.querySelector('.stInfo'), stInfo(st, cena));
  }
  // CADA PÁGINA INTEIRA (dono 24/12 20:36: "ate chegar o ponto se ela acertou ou não e dali passar a próxima pagina"): a pergunta à vista, a caneta escreve a
  // resposta, o acertou ou errou aparece e FICA à vista — só então vira. Ela responde em meio segundo e a página leva uns três: ao virar, a caneta vai
  // para a pergunta em que ela está AGORA. As que passaram nesse tempo ficam no caderno (e.pags) e o dono volta quando quiser (st.ver).
  // A prova que acabou, ou a seguinte que já começou, esperam a página da vez terminar (e.acabou, st.segue).
  // No tempo livre é a mesma caneta: a página que chega com a Central aberta (a escrita ou o desenho) é feita à vista, no tempo que ela levou (st.mao).
  var ST_LE = 700, ST_LETRA = 55, ST_FICA = 1100, ST_FICA_MAU = 1900, ST_FICA_REAGE = 3000;   // ms: a pergunta à vista antes de a caneta andar · cada letra · o acertou à vista · o errou com o certo à vista · a reação dela à vista
  function stAlvo(u) { return u.pronta ? u.e.length + u.r.length + (u.c ? 0 : u.g.length) : 0; }   // quantas letras ela escreve nesta página
  function stEscreve() {
    if (ST_VIVO.letra) return;
    ST_VIVO.letra = setInterval(function () {
      var st = stS(), e = st.estudo, u = e && e.pags[e.ix], para = function () { clearInterval(ST_VIVO.letra); ST_VIVO.letra = 0; };
      if (S.view !== 'central' && !CD_GR) return para();
      if (!stFaz(st)) return stLivre(para);
      var ult = e.pags.length - 1, vira = function () {
        if (st.segue) { st.estudo = st.segue; st.segue = null; } else if (e.ix < ult) { e.ix = ult; e.q = e.pags[ult]; e.letras = e.t0 = e.a0 = e.fim = 0; } else if (e.acabou) e.fase = 'fim';
        else return; stDesenha();
      };
      if (!u) return st.segue || e.acabou ? vira() : para();
      if (!e.t0) e.t0 = Date.now();   // a página apareceu
      if (!u.pronta) return e.ix < ult || st.segue || e.acabou ? vira() : para();   // sem resposta ainda: a pergunta espera na página · a que se perdeu no caminho (ela já está adiante): a caneta não espera o que não vem mais (dono 24/12 17:18)
      var alvo = stAlvo(u), agora = Date.now(), n;
      if (!e.a0) e.a0 = Math.max(agora, e.t0 + ST_LE);   // a resposta chegou: a caneta começa agora, ou depois de a pergunta ser lida
      n = Math.min(alvo, Math.max(0, Math.floor((agora - e.a0) / Math.min(ST_LETRA, 1500 / alvo))));
      if (e.letras !== n) { e.letras = n; stDesenha(); }
      if (n < alvo) return;
      if (!e.fim) { e.fim = agora; stDesenha(); }
      if (agora - e.fim >= (ST_REAGE[(ST_FAZ[u.faz] || [])[0]] ? ST_FICA_REAGE : u.c ? ST_FICA : ST_FICA_MAU)) { if (e.ix < ult || st.segue || e.acabou) vira(); else para(); }
    }, 33);
  }
  function stLivre(para) {   // a caneta no tempo livre: as páginas novas, uma a uma; a pronta fica à vista antes de virar para a seguinte
    var st = stS(), ult = cdTem(st) - 1, agora = Date.now(), a;
    if (st.ix === undefined || (st.mao === undefined && st.ix >= ult)) return para();
    if (st.mao === undefined) { st.ix++; st.mao = 0; st.t0 = 0; }
    a = cdAcha(st, st.ix); if (!a) return para();
    if (a.x.id.charAt(0) === 'p') { st.ix += a.x.n - 1 - a.k; st.mao = undefined; stDesenha(); return; }   // a prova já foi vista ao vivo: a caneta passa por ela
    if (!a.p) return para();   // a página ainda vem: quem chega chama a caneta de novo
    if (!st.t0) st.t0 = agora;
    var alvo = cdAlvo(a.p), s = 1000 * (a.p.s || 3), foi = agora - st.t0; st.mao = Math.min(alvo, alvo * foi / s);
    if (foi > s + (st.ix < ult ? 2500 : 0)) st.mao = undefined;
    stDesenha();
  }
  // O PASSO DA AULA CHEGOU (escola/agora): a mesma aula continua; outra aula (ou a mesma recomeçada) começa de novo. A pergunta da vez
  // tem o número dela (i): o canal repete o último passo ao religar, e o repetido só reescreve a mesma pergunta.
  function stChegou(d) {
    var st = stS(), e = st.segue || st.estudo, ve = (S.view === 'central' || CD_GR) && stFaz(st) && st.estudo.pags.length;   // ve = há uma página à vista: a prova nova espera ela terminar
    if (!d || !d.aula) { stDesenha(); return; }
    if (!e || e.aula !== d.aula || (+d.feitas || 0) < e.feitas) { e = { q: null, pags: [], ix: 0, letras: 0, t0: 0 }; if (ve) { st.segue = e; stEscreve(); } else { st.estudo = e; st.segue = null; } }
    var i = d.fase === 'pergunta' ? +d.feitas || 0 : (+d.feitas || 0) - 1;
    e.aula = String(d.aula); e.faz = String(d.faz || ''); e.total = +d.total || 0; e.feitas = +d.feitas || 0; e.certas = d.certas === undefined ? null : +d.certas || 0; if (d.fase === 'fim' && ve && e.pags.length) e.acabou = true; else e.fase = String(d.fase || ''); e.nome = String(d.nome || ''); e.c = String(d.cad || 'Diário'); e.rodada = +d.rodada || 0; e.antes = d.antes === undefined ? undefined : +d.antes || 0;
    if (d.fase === 'fim') { if (e.acabou) stEscreve(); stDesenha(); return; }
    if (d.fase !== 'pergunta' && d.fase !== 'resposta') { stDesenha(); return; }   // sem pergunta nem resposta (o treino): só a conta
    var de = e.pags.filter(function (x) { return x.i === i; })[0];   // a página deste passo
    if (!de) { de = { i: i, f: String(d.f || ''), de: String(d.de || ''), p: String(d.p || ''), e: '', r: '', g: '', fez: '', c: false, s: 0, pronta: false }; e.pags.push(de); e.q = e.pags[e.ix]; }
    de.faz = e.faz;   // o que ela faz NESTA pergunta (a aula que errou vira 'correcao' na resposta): a cena troca quando o quadro chega nela
    if (d.fase === 'resposta') { de.e = String(d.e || ''); de.r = String(d.r || ''); de.fez = String(d.fez || ''); de.g = String(d.g || ''); de.c = !!d.c; de.s = +d.s || 0; de.pronta = true; }
    stEscreve(); stDesenha();
  }
  function stLista(b) { return Array.isArray(b) ? b.filter(Boolean) : b && typeof b === 'object' ? Object.keys(b).map(function (k) { return b[k]; }) : []; }   // a nuvem devolve a lista com buraco como objeto
  function stPinta() { stDesenha(); renderStBib(); renderStBol(); renderStMat(); renderStAula(); }   // chegou notícia: só a tela aberta se redesenha
  // A ESCOLA NUMA ESCUTA SÓ (dono 24/12 10:34): cada parte dela e quem a recebe. As páginas do caderno ficam de fora (o 'só até material'): vêm uma parte por vez (cdBusca).
  var ST_CHEGA = {
    agora: stChegou, controles: stCtlChegou,
    boletim: function (b) { stS().notas = stLista(b).map(function (x) { return { n: String(x.n || ''), v: x.v === undefined ? null : +x.v, d: String(x.d || ''), aulas: stLista(x.aulas).map(function (a) { return [String(a.n || ''), +a.v || 0, String(a.d || '')]; }) }; }); stPinta(); },
    caderno: function (d) { d = d || {}; var st = stS(), novo = !st.indice, aqui = novo || st.ix === undefined ? null : cdParte(st, st.ix); st.indice = stLista(d.indice); st.indice.forEach(function (x) { x.c = String(x.c || 'Diário'); }); if (aqui) st.ix = cdConta(st, aqui); st.fora = String(d.fora || ''); if (novo) st.ix = cdTem(st) - 1; stEscreve(); stPinta(); },
    material: function (d) { stS().material = d && d.frases ? { aulas: stLista(d.aulas), frases: d.frases } : null; stPinta(); }   // sem a lista: sem notícia (não é folha vazia)
  };
  function stLiga() {
    var st = stS(), caiu = function (k) { return function (revogado) { vivoFecha(ST_VIVO[k]); ST_VIVO[k] = null; if (revogado && ST_TELAS.indexOf(S.view) >= 0) stLiga(); }; };
    if (!ST_VIVO.pc) ST_VIVO.pc = vivoAbre('presenca/argus/pc', function (p) { stS().pc = !!(p && p.on); stDesenha(); }, caiu('pc'));
    if (!ST_VIVO.esc) ST_VIVO.esc = vivoAbre('escola', function (d, qual) { (qual ? [qual] : Object.keys(ST_CHEGA)).forEach(function (k) { if (ST_CHEGA[k]) ST_CHEGA[k](d && d[k]); }); }, caiu('esc'), 'material');
  }
  function stDesliga() {   // saiu da Central: a câmera se desfaz (nenhum vídeo rodando escondido); saiu também das telas de dentro: o canal fecha
    if (S.view !== 'central') { clearInterval(ST_VIVO.letra); ST_VIVO.letra = 0; var el = $('v-central'); if (el) el.innerHTML = ''; }
    if (ST_TELAS.indexOf(S.view) < 0) ['pc', 'esc'].forEach(function (k) { vivoFecha(ST_VIVO[k]); ST_VIVO[k] = null; });
    if (S.view !== 'central') cdSolta();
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
    var topo = '<div class="stCtl">' + stChave('anim', 'Animações', 'Desligadas, as cenas ficam paradas.', c.anim, false) + stChave('voz', 'Vozes', 'Ligadas, o PC gera a voz de quem fala.', c.voz, p === 'voz' || !pc);
    return topo + (e === 'parado' ? '' : '<b>Estudo</b><p class="hint">' + diz + '</p>' +   // começar um estudo mora no Material de estudo, onde se lê antes
        '<button type="button" class="go" data-act="stEstuda"' + (pc && !esp ? '' : ' disabled') + '>' + (esp || (e === 'estudando' ? 'Pausar' : 'Continuar')) + '</button><button type="button" class="mini stCtlX" data-act="stCancela"' + (esp ? ' disabled' : '') + '>Cancelar estudo</button>') + '<b>O PC</b><p class="hint">' + (pc ? 'Ligado. Religar resolve quando ela para de responder.' : 'Desligado. Ligue o computador para a Stella acordar.') + '</p><button type="button" class="mini stCtlX" data-act="stReliga"' + (pc ? '' : ' disabled') + '>Religar a Stella</button></div>';
  }
  function stCtlDesenha() {
    renderStMat();   // o botão de estudar do Material mostra o mesmo estado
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
    ACT.stReliga = function () {
      lfConfirma({ t: 'Religar a Stella?', f: 'Ela para o que está fazendo e volta sozinha.', b: 'Religar', fn: function () { stellaPede('rel' + Date.now(), { para: { stringValue: 'argus' }, de: { stringValue: 'dono' }, acao: { stringValue: 'religar' }, ordem: { stringValue: 'religar a Stella' }, estado: { stringValue: 'novo' } }).then(function (ok) { lfToast(ok ? 'A Stella vai religar' : 'Não deu para mandar a ordem ao PC.', ok ? 'ok' : 'erro'); }); } });
    };
    ACT.stCancela = function () {
      lfConfirma({ t: 'Cancelar o estudo?', f: 'O que ela estudou nesta vez não entra na memória. O que espera na folha continua lá.', b: 'Cancelar estudo', fn: function () { stCtlPede('cancelar'); } });
    };
  });
  document.addEventListener('DOMContentLoaded', function () {
    ST_TELAS.forEach(function (v) {
      AO_ABRIR[v] = function () { setTimeout(function () { stLiga(); stEscreve(); }, 0); };   // (o AO_ABRIR roda antes de o S.view mudar: liga com a tela já trocada) · a caneta continua de onde estava
      AO_SAIR[v] = function () { setTimeout(stDesliga, 0); };
    });
  });
  if (/#test/.test(location.hash)) { window.__stellaEsboco = function (o) { S.stella = o; render(); }; window.__stellaChegou = function (d) { stChegou(d); }; }
