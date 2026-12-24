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
        urg: true
      });
    if (mx > FX_AVISO)
      l.push({
        t: 'Margem da loja em ' + pc(mx),
        s: fxMgTxt() + 'Dólar da loja: ' + gsRaw(fxLoja('usd')) + '.',
        c: 'var(--warn)',
        b: 'Ver margem',
        act: 'view',
        id: 'fx'
      });
    var tp = trocarPlano();
    barMoedas(tp).forEach(function (m) {
      l.push({
        t: 'Bom momento para trocar ' + m.nome + ' em dólar',
        s: 'O dólar está em ' + m.txt + ', perto do mínimo dos últimos ' + S.janela + ' dias.' + (tp.needRep > 0.004 ? ' Reposição pendente: ' + usd(tp.needRep) + '.' : ''),
        c: 'var(--ok)',
        b: 'Trocar',
        act: 'view',
        id: 'fx'
      });
    });
    if (pedNovos())
      l.push({
        t: pedNovos() + (pedNovos() === 1 ? ' pedido novo' : ' pedidos novos'),
        s: 'Esperando você começar a separar' + (pedUltimo() ? ' · último às ' + fh(pedUltimo()) : '') + '.',
        c: 'var(--accent)',
        b: 'Ver pedidos',
        act: 'pedver',
        id: 'novo'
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
  // ESBOÇO Mesa da S.T.E.L.L.A (TRACO 29/11, ideia do dono 16:32): o sino = NOTIFICAÇÕES (só o que aconteceu); as PENDÊNCIAS = a MESA,
  // onde cada robô senta com os assuntos dele e o dono decide. Uma lista só (notifAgora), separada por quem é dono do assunto.
  var JANELA = { temaVer: 1 }; // o que abre janela (tarefa/ler) não leva "›" — regra 16
  function ehAviso(i) { return i.id === 'novo' || i.id === 'upd'; } // aconteceu (pedido novo, atualização pronta) → Notificações
  function roboDe(i) { return i.act === 'temaVer' ? 'semp' : (i.id === 'ajustes' || i.pix) ? 'lulinet' : 'titan'; }
  // a mesa: os seis da colmeia em volta (Argus na cabeceira, Elia ao pé, do lado do dono); papel curto de cada um
  var MESA = [['argus', 'Argus', 'confere cada versão', 'A', -90], ['titan', 'Titan', 'preços e contas', 'T', 210], ['semp', 'Semp', 'marketing', 'S', 150],
    ['lulinet', 'Lulinet', 'loja e clientes', 'L', 330], ['laulinet', 'Laulinet', 'teste de leitura', 'L', 30], ['elia', 'Elia', 'só sua', 'E', 90]];
  function notifContagem() {
    var n = 0;
    try { n = notifAgora().filter(ehAviso).length; } catch (e) {}
    return n + S.notifs.filter(function (x) { return !x.lida; }).length;
  }
  function mesaContagem() { try { return notifAgora().filter(function (i) { return !ehAviso(i); }).length; } catch (e) { return 0; } }
  function frase(s) { s = String(s || '').split(/\.\s/)[0].replace(/\.$/, '').replace(/ · veja por quê$/, ''); return /^[A-ZÀ-Ú](?![A-ZÀ-Ú0-9])/.test(s) ? s.charAt(0).toLowerCase() + s.slice(1) : s; }
  function linhaAv(i) {
    return '<button type="button" class="nvL ntL" data-act="' + i.act + '" data-id="' + esc(i.id || '') + '"><span class="nvIc"><i class="ntPt" style="background:' + i.c + '"></i></span><span class="nvTx"><b>' + esc(i.t) + '</b>' +
      (i.s ? '<small>' + esc(frase(i.s)) + '</small>' : '') + '</span>' + (JANELA[i.act] ? '' : '<i aria-hidden="true">›</i>') + '</button>';
  }
  function renderNotif() {
    var el = $('v-notif');
    if (!el || S.view !== 'notif') return;
    var ev = notifAgora().filter(ehAviso),
      h = '<div class="top"><div><h1>Notificações</h1></div></div>';
    if (!ev.length && !S.notifs.length) h += lfVazioHtml(ICO_D.notif, 'Nenhuma notificação', 'Pedidos, mensagens e pagamentos aparecem aqui assim que chegam.');
    if (ev.length) h += '<section class="nvLista">' + ev.map(linhaAv).join('') + '</section>';
    if (S.notifs.length) {
      h += (ev.length ? '<div class="lbl">Antes</div>' : '') + '<section class="nvLista">' + S.notifs.map(function (x) {
        return '<div class="ntH"><b>' + esc(x.t) + '</b><small>' + fd(x.ts) + ' · ' + fh(x.ts) + '</small>' +
          (x.acts && x.acts.length ? '<div class="ntAc">' + x.acts.map(function (a) { return '<button type="button" class="ntLk" data-act="' + a.act + '" data-id="' + esc(a.id) + '">' + esc(a.b) + '</button>'; }).join('') + '</div>' : '') + '</div>';
      }).join('') + '</section><div class="sel" style="justify-content:center"><button type="button" class="dz105" data-act="notifLimpa">Limpar</button></div>';
    }
    el.innerHTML = h;
  }
  // abrir Notificações = os avisos do histórico ficam lidos (antes do desenho: o sino e a lista saem certos juntos — o "12" do Android)
  AO_ABRIR.notif = function () {
    S.notifs.forEach(function (x) { x.lida = true; });
  };

  // ESBOÇO v2 (TRACO 29/11 20:01, ideia do dono): a MESA é a sala de reunião — limpa: os seis retratos em volta, a conversa com
  // todos e uma linha só "Todas as pendências ⌄" (fechada; os urgentes aparecem nela em vermelho e o assento de quem cuida acende).
  // Tocar num retrato = o ESCRITÓRIO dele (lugar ›, "‹ STELLA"): as pendências do setor (112a). A conversa, as Lições, o Caderno
  // e as Aulas são a 112b: só quando a S.T.E.L.L.A virar IA.
  var FOTO = {};   // os retratos aprovados são arquivos do app (www/img/stella/), um por robô
  MESA.forEach(function (r) { FOTO[r[0]] = 'img/stella/' + r[0] + '.jpg'; });
  var SETA = '<span class="dbSt"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 9l6 6 6-6"/></svg></span>';
  function itensMesa() {
    var it = notifAgora().filter(function (i) { return !ehAviso(i); }), por = {};
    MESA.forEach(function (r) { por[r[0]] = it.filter(function (i) { return roboDe(i) === r[0]; }).sort(function (a, b) { return (b.urg ? 1 : 0) - (a.urg ? 1 : 0); }).concat(mesaExtra(r[0])); });
    return por;
  }
  function renderRobo() {
    var el = $('v-robo');
    if (!el || S.view !== 'robo') return;
    var k = S.rbK || 'semp', r = MESA.filter(function (x) { return x[0] === k; })[0], pend = itensMesa()[k];
    var h = '<div class="top"><div><h1>' + r[1] + '</h1></div></div>' +
      '<div class="rbCab"><img class="rbFoto" src="' + FOTO[k] + '" alt="' + r[1] + '"><div><b>' + r[2].charAt(0).toUpperCase() + r[2].slice(1) + '</b><small>' + (k === 'argus' ? 'só informa' : 'aprende com o senhor') + '</small></div></div>';
    h += '<div class="lbl rbLb">Pendências' + (pend.length ? ' · ' + pend.length : '') + '</div>' +
      (pend.length ? '<section class="nvLista">' + pend.map(linhaAv).join('') + '</section>' : '<div class="note n-ok">nada para o senhor agora</div>');
    el.innerHTML = h;
  }
  // o que o Argus e a Elia têm para a mesa hoje (dados de verdade do app; nada inventado)
  // OS CASOS DO GRAVADOR (esboço 06/12, work/esbocos/gravador): cada erro que o app mandou sozinho, lido pelo Argus — repetidos juntos
  // num caso, com a contagem e a causa provável. Chegam da nuvem de teste em S.argCasos (a parte da NUVEM); grave = urgente.
  // o aviso sem contagem (as cotas das máquinas, cotas.py — TRACO 06/12 10:10) é linha simples, sem tela de caso
  function casoLinha(c) {
    var L = { t: c.titulo, s: c.sub || '', urg: !!c.grave, c: c.grave ? 'var(--bad)' : 'var(--warn)' };
    if (c.vezes) { L.s = c.vezes + (c.vezes === 1 ? ' vez' : ' vezes') + ' desde ' + c.desde; L.act = 'argCaso'; L.id = c.id; }
    return L;
  }
  // OS CASOS NA NUVEM (TRACO 06/12 09:04): o Argus (casos.py) escreve cada caso em stellaPendencias/caso-<assinatura> — o lugar
  // único dos avisos dos robôs (robo, titulo, sub, grave, vezes/desde/ultimo, onde, caminho, causa, porque, aparelhos, quem). O app lê
  // como a Sala lê o stellaArgus (89b): só no canal com a Central (a nuvem de teste) e com o login do dono, ao abrir a Stella, a
  // um escritório ou um caso e a cada 30 s enquanto alguma delas está aberta. robo 'argus' → S.argCasos. Nada é inventado:
  // sem login ou sem nuvem, a lista fica como estava.
  // (o AO_ABRIR roda antes de o S.view mudar: a primeira leitura espera a tela trocar)
  var PD_TELAS = ['mesa', 'robo', 'caso'], PD_VIVO = { t: 0, ultimo: '' };
  function pdLe() {
    if (PD_TELAS.indexOf(S.view) < 0 || !CANAL_NUVEM_TESTE || !S.nuvem.rt) return;
    nvApi('GET', 'stellaPendencias?pageSize=300').then(function (j) {
      var casos = (j.documents || []).map(function (d) { var o = fsMapa(d.fields); o.id = d.name.split('/').pop(); o.vezes = +o.vezes || 0; return o; })
        .filter(function (o) { return o.robo === 'argus' && !(+o.ate && +o.ate < Date.now()); })   // o aviso vencido ('ate': a cota já virou) não aparece
        .sort(function (a, b) { return (b.grave ? 1 : 0) - (a.grave ? 1 : 0) || b.vezes - a.vezes || String(b.em || '').localeCompare(String(a.em || '')); });
      // UM AVISO POR ASSUNTO (dono 12/12 22:16: "stackando urgências como groq acabou"): o mesmo título é a mesma coisa — fica o mais grave/novo
      var visto = {}; casos = casos.filter(function (o) { var k = o.titulo || o.id; if (visto[k]) return false; visto[k] = 1; return true; });
      var txt = JSON.stringify(casos);
      if (txt === PD_VIVO.ultimo) return;
      PD_VIVO.ultimo = txt; S.argCasos = casos;
      if (PD_TELAS.indexOf(S.view) >= 0) render();
    }, function () {});
  }
  function pdLiga() { setTimeout(pdLe, 0); if (!PD_VIVO.t) PD_VIVO.t = setInterval(pdLe, 30000); setTimeout(presLiga, 0); }
  function pdDesliga() { if (PD_VIVO.t && PD_TELAS.indexOf(S.view) < 0) { clearInterval(PD_VIVO.t); PD_VIVO.t = 0; } if (S.view !== 'mesa') presDesliga(); }
  // ONDE CADA ROBÔ ESTÁ (o chat novo, 12/12 20:52: "Argus · fora do ar" com ele atendendo pela nuvem): a presença ao vivo da nuvem de teste
  // (presenca/<robô>/{pc, nuvem}, a mesma que a função lê), ESCUTADA enquanto a Mesa da Stella está aberta — chega quando muda, sem
  // relógio (o canal de eventos do Realtime Database). Fechou a Mesa, fecha o canal.
  var PRES = { o: null };
  function presLiga() {
    if (S.view !== 'mesa' || PRES.o) return;
    PRES.o = vivoAbre('presenca', function (d) { S.stellaPres = d || {}; if (S.view === 'mesa') render(); }, function (revogado) { presDesliga(); if (revogado) presLiga(); });
  }
  function presDesliga() { vivoFecha(PRES.o); PRES.o = null; }
  // UM JEITO SÓ DE ESCUTAR O CANAL AO VIVO da nuvem de teste (o canal de eventos do Realtime Database: chega quando muda, sem relógio) —
  // a presença dos robôs (a Mesa) e a aula da Stella (a Central, familias/stella-agora.js). vivoAbre(caminho, chega, caiu) → a escuta (ou
  // null: sem o canal, sem o login da nuvem ou sem EventSource); chega(dado) recebe o caminho inteiro já com cada troca (put) e mistura
  // (patch), e qual parte de cima mudou (nada = todas); so = só até esta parte, por ordem de nome; caiu(revogado) = o crachá não veio (false) ou venceu (true: quem escuta abre de novo). Fecha com vivoFecha.
  // SÃO SEIS LIGAÇÕES POR VEZ, no máximo (a nuvem fala HTTP/1.1 e o celular não abre a sétima: ela espera para sempre — dono 24/12 10:34: o caderno
  // parado em "Abrindo a página…"): o que mora no mesmo lugar da nuvem vem numa escuta só.
  // A VOLTA DO SEGUNDO PLANO (dono 18/12 14:16: "deixo o app em segundo plano, e depois volto, a tela da central trava"): o celular corta a
  // escuta parada e ela não volta sozinha — ao voltar à frente (ou a internet voltar), toda escuta aberta abre de novo (caiu(true): o canal
  // repete o último passo ao religar); a recusada de vez (não religa sozinha) também.
  var VIVOS = [];
  function vivoVolta() { if (!document.hidden) VIVOS.slice().forEach(function (o) { if (o.es) o.caiu(true); }); }
  document.addEventListener('visibilitychange', vivoVolta); window.addEventListener('online', vivoVolta);
  function vivoAbre(caminho, chega, caiu, so) {
    if (!CANAL_NUVEM_TESTE || !S.nuvem || !S.nuvem.rt || typeof EventSource !== 'function') return null;
    var o = { es: 1, dado: null, caiu: caiu }; VIVOS.push(o);
    nvToken().then(function (t) {
      if (!o.es) return;   // fechou antes de o crachá chegar
      var es = o.es = new EventSource('https://' + CANAL.nuvem.p + '-default-rtdb.firebaseio.com/' + caminho + '.json?auth=' + encodeURIComponent(t) + (so ? '&orderBy=' + encodeURIComponent('"$key"') + '&endAt=' + encodeURIComponent('"' + so + '"') : ''));
      var poe = function (e) {
        var d = {}; try { d = JSON.parse(e.data); } catch (x) { return; }
        var k = String(d.path || '/').split('/').filter(Boolean);
        if (!k.length) o.dado = e.type === 'put' ? d.data : Object.assign(o.dado || {}, d.data || {});
        else { var p = o.dado = o.dado || {}; for (var i = 0; i < k.length - 1; i++) p = p[k[i]] = p[k[i]] || {}; p[k[k.length - 1]] = e.type === 'patch' ? Object.assign(p[k[k.length - 1]] || {}, d.data) : d.data; }
        chega(o.dado, k[0]);
      };
      es.addEventListener('put', poe); es.addEventListener('patch', poe);
      es.addEventListener('auth_revoked', function () { caiu(true); });
      es.onerror = function () { if (es.readyState === 2 && o.es === es) caiu(true); };   // recusada de vez: quem escuta abre de novo
    }, function () { caiu(false); });
    return o;
  }
  function vivoFecha(o) { if (o && o.es && o.es.close) o.es.close(); if (o) { o.es = null; VIVOS = VIVOS.filter(function (x) { return x !== o; }); } }
  PD_TELAS.forEach(function (v) { AO_ABRIR[v] = pdLiga; AO_SAIR[v] = function () { setTimeout(pdDesliga, 0); }; });
  // O TECLADO NA STELLA (aprovado 03/12 10:14; refeito 12/12 23:56): o tamanho de verdade do teclado (visualViewport) vai à cena — o
  // holograma se recolhe e a mesa sobe até ficar inteira acima da caixa de conversa, que já mora 16 px acima do teclado (conversa.js).
  // Começa JUNTO com o teclado: o toque na caixa (focusin) já dispara, com o último tamanho conhecido (ou 40% da tela, o do Android).
  // O TAMANHO DO TECLADO (dono 13/12 00:48, foto: o teclado aberto e nada recolheu): no app do Android a janela ENCOLHE (o teclado não
  // fica por cima), então "tela − visualViewport" dava 0 e a volta do tamanho desligava o recolher. O teclado é o maior dos dois: o
  // quanto a janela encolheu desde a maior altura nesta largura (Android) ou o quanto ele cobre por cima (Chrome/iOS). Fechar = sair da
  // caixa, ou a janela voltar ao tamanho cheio depois do toque (o "voltar" do Android baixa o teclado sem tirar o foco).
  var MS_FOCO = 0;
  // o alto do que está embaixo da mesa (a cena sobe até o nome mais baixo ficar 16 px acima): o cartão da conversa, se aparece, senão a
  // caixa — com o teclado aberto ela já mora em cima dele. Lido pela cena a cada quadro (só a Stella aberta).
  function mesaLimite() {
    var z = document.querySelector('.cvz'); if (!z || z.hidden) return 0;
    // tudo o que mora em cima da caixa: o cartão da fala e o que vai junto (a citação, a foto — dono 13/12 02:02); o que não aparece mede 0
    var y = Infinity, i = z.querySelector('input[type=text]');
    z.querySelectorAll('.cvCard, .cvJunto > div').forEach(function (e) { var r = e.getBoundingClientRect(); if (r.height > 0) y = Math.min(y, r.top); });   // (fixo na tela: offsetParent é sempre null)
    if (i) y = Math.min(y, i.getBoundingClientRect().top - 12);
    return y === Infinity ? 0 : y;
  }
  function mesaKb() {
    var sobre = window.visualViewport ? innerHeight - visualViewport.height - visualViewport.offsetTop : 0;
    return Math.max(0, telaCheia().h - innerHeight, sobre);
  }
  function mesaTeclado(e) {
    var kb = mesaKb();
    if (S.view !== 'mesa' || !ML.cena || !ML.cena.teclado) return;
    var t = e && e.type, el = document.activeElement, naCaixa = !!(el && el.closest && el.closest('.cvz') && /INPUT|TEXTAREA/.test(el.tagName));
    if (t === 'focusin' && naCaixa) MS_FOCO = Date.now();
    var aberto = t === 'focusout' ? false : naCaixa && (kb > 80 || Date.now() - MS_FOCO < 900);
    ML.cena.teclado(aberto);
  }
  if (window.visualViewport) visualViewport.addEventListener('resize', mesaTeclado);
  addEventListener('resize', mesaTeclado);
  document.addEventListener('focusin', function (e) { setTimeout(function () { mesaTeclado(e); }, 0); }); document.addEventListener('focusout', mesaTeclado);
  // entrar na Stella = a mesa nasce (e acende) de novo; sair = a cena se desfaz (sem 3D rodando escondido)
  AO_ABRIR.mesa = function () { ML.entra = true; pdLiga(); };
  AO_SAIR.mesa = function () { if (ML.cena) { ML.cena.destroi(); ML.cena = null; } setTimeout(pdDesliga, 0); };
  function mesaExtra(k) {
    if (k === 'argus') return (S.argCasos || []).map(casoLinha).concat([{ t: 'No seu celular · ' + APP_NOME + ' (' + APP_BUILD + ')', s: 'a próxima versão só chega com o selo do Argus', c: 'var(--accent-fg)', act: 'view', id: 'ajustes' }]);
    return [];
  }
  // O CASO (lugar ›; abre pela lista do Argus — o escritório dele e a Sala do Argus › Pendências): o que o Argus leu do registro, em linhas de ler (⌄), e quem conserta (Chamar ›, o mesmo da Reunião)
  function renderCaso() {
    var el = $('v-caso');
    if (!el || S.view !== 'caso') return;
    var c = (S.argCasos || []).filter(function (x) { return x.id === S.casoId; })[0];
    if (!c) { el.innerHTML = '<div class="top"><div><h1>Caso</h1></div></div>' + lfVazioHtml(ICO_D.notif, 'Caso resolvido', 'O Argus tira o caso da lista quando o erro para de aparecer.'); return; }
    var ler = function (t, v, d) { return '<details class="ctLer"><summary class="dbS">' + t + '<b class="dbV">' + esc(v) + '</b>' + dobraSeta() + '</summary><p>' + esc(d) + '</p></details>'; };
    el.innerHTML = '<div class="top"><div><h1>' + esc(c.titulo) + '</h1><p class="msSub">' + (c.grave ? '<span class="msUr">urgente</span> · ' : '') + 'Argus</p></div></div>' +
      '<section class="ctCaso">' + ler('Quando', c.vezes + (c.vezes === 1 ? ' vez' : ' vezes') + ' desde ' + c.desde, 'Última vez às ' + c.ultimo + '. ' + c.aparelhos) +
      ler('Onde', c.onde, c.caminho) + ler('Causa provável', c.causa, c.porque) + '</section>' +
      '<div class="lbl">Quem conserta</div><section class="nvLista"><button type="button" class="nvL ntL" data-act="reuChama" data-id="' + esc(c.quem) + '"><span class="nvTx"><b>Chamar a ' + esc(c.quem) + '</b><small>ela recebe o registro completo e faz o esboço do conserto</small></span><i aria-hidden="true">›</i></button></section>';
  }
  function renderMesa() {
    var el = $('v-mesa');
    if (!el || S.view !== 'mesa') return;
    var por = itensMesa();
    // A MESA NASCE UMA VEZ POR ENTRADA (dono 12/12 22:16: "a animação de entrada se repete múltiplas vezes… devia fazer uma vez e somente
    // quando entra na Stella"): cada volta do app (a presença, as pendências, o voltar do segundo plano) só ATUALIZA a cena que já está aí.
    if (ML.cena && !ML.entra && document.body.contains(ML.caixa)) { ML.cena.atualiza(mesaRobos(por)); if (typeof chatDesenha === 'function') chatDesenha(); return; }
    ML.entra = false;
    var h = '<div class="msLab" id="msLab" role="group" aria-label="Mesa da Stella"><div class="msRots"></div></div>' +
      '<div class="top"><div><h1>Stella</h1><p class="msSub">Señor, Tu Eres La Luz, Amén</p></div></div>';   // a mesa do laboratório mora no Argus (12/12 19:55)
    el.innerHTML = h;
    mesaLab(por);
  }

  // A CENTRAL STELLA = SÓ A STELLA, NUMA TELA (aprovado 16/12 18:37; antes, 03/12: duas partes, Pendências | Máquinas): o GLOBO da Mesa
  // abre esta tela (lugar ›, "‹ STELLA"); a MESMA tela abre pelos dois cliques no escudinho do PC. O que ela mostra é a Stella agora
  // (familias/stella-agora.js), inteira numa tela do celular. As pendências moram em cada robô: a Mesa indica a urgência (vermelho,
  // amarelo) e a lista fica no escritório dele. O quadro nasce uma vez; a cada desenho só troca o que mudou (o vídeo não recomeça).
  function renderCentral() {
    var el = $('v-central');
    if (!el || S.view !== 'central') return;
    if (!el.querySelector('.stTela')) el.innerHTML = '<div class="top"><div><h1>Central Stella</h1><p class="msSub stLema">Señor, Tú Eres La Luz. Amén.</p></div><button type="button" class="ic" data-act="stCtl" aria-label="Controles da Stella">' + ICO.ferr + '</button></div><div class="stTela"></div>';
    stDesenha();
  }
  // A MESA DE COMANDO (v15, dono 02/12 11:20): o laboratório 3D num arquivo à parte, que só carrega ao abrir a Stella (dono 12:52).
  // Cada robô: n = pendências dele; urgente/atenção = a cor do aviso; fora = sem notícia dele (a linha tracejada). Os do app estão de pé
  // enquanto o app roda; o Argus e a Laulinet (no site) só ficam de pé quando a central da Stella disser (stella/presenca).
  // Um ENVIO de verdade = uma pendência nova de um robô: o dado anda pela linha dele, a lente toma a cor, o feixe sobe e o globo absorve.
  var ML = { mod: null, cena: null, ant: null };
  // a vida em repouso de cada um (www/img/stella/vida/): as duas cenas "parado"; o Argus, o aro calmo com os olhos (01/12)
  // AS CENAS DO FLOW (regras aprovadas 29/11 19:20 "valem para todos"; dono 12/12 21:20: "implementar as animações que a gente elaborou
  // no google flow"): cada robô, as cenas por ESTADO — parado (a vida em repouso) · ouvindo · pensando (o Argus: conferindo) · contente
  // (o Titan: satisfeito). Todas começam e terminam no mesmo quadro neutro: o app emenda no fim de cada uma. A Elia só tem o parado.
  var VI = function (k, c) { return 'img/stella/vida/' + k + '-' + c + '.mp4'; };
  // O ARO APROVADO (a corrente 01/12 23:32 + o calmo e os 6 comportamentos de 01/12 18:20–19:25; work/esbocos/argus-aro-3d/saida, 720p) —
  // dono 12/12 22:38: "tinha uma ferramenta 3D que fez o aro encaixar na cabeça… MUITAS animações preparadas para esse aro". Na Mesa da
  // Stella, pelo mapa das cenas aprovado (02/12 17:28: "Mesa da Stella (pequeno): só Parado, Conferindo, Alerta, Selo"): parado = calmo,
  // pensando = conferindo. O recorte guarda o queixo e a gola (dono 22:41).
  var VIDA = { argus: { parado: [VI('argus', 'calmo')], pensando: [VI('argus', 'conferindo')] }, elia: { parado: [VI('elia', 'parado'), VI('elia', 'parado2')] } };
  ['semp', 'titan', 'lulinet', 'laulinet'].forEach(function (k) { VIDA[k] = { parado: [VI(k, 'parado'), VI(k, 'parado2')], ouvindo: [VI(k, 'ouvindo')], pensando: [VI(k, 'pensando')], contente: [VI(k, 'contente')] }; });
  // o estado de cada um (fica fora da cena: a Mesa é redesenhada e a cena nasce de novo no mesmo estado): base = o que toca sem parar
  // (parado; pensando enquanto trabalha) · fila = as cenas de uma vez antes de voltar à base (ouvindo ao receber, contente ao responder)
  var MS_EST = {};
  function mesaCena(k, base, fila) {
    MS_EST[k] = { base: base || 'parado', fila: (fila || []).slice() };
    if (ML.cena && ML.cena.estado) ML.cena.estado(k, MS_EST[k].base, MS_EST[k].fila);
    // o MESMO momento no escritório do Argus, pelo mapa das cenas (02/12 17:28): o dono escreve = Ouvindo; antes de responder = o aro em
    // atenção; respondendo = Falando; não conseguiu = Preocupado. (A conversa com outro robô não mexe no Argus.)
    if (k === 'argus' && typeof salaCena === 'function') {
      if (base === 'pensando') salaCena(['ouvindo', 'atencao']);
      else if ((fila || []).indexOf('contente') >= 0) salaCena(['falando']);
      else if (base === 'parado' && !(fila || []).length) salaCena(['preocupado']);
    }
  }
  function mesaRobos(por) {
    var pres = (S.stellaPres || {});
    // na ordem S.T.E.L.L.A em volta da mesa (v15), a partir do fundo no sentido do relógio
    return ['semp', 'titan', 'elia', 'lulinet', 'laulinet', 'argus'].map(function (k) { var r = MESA.filter(function (x) { return x[0] === k; })[0];
      var L = por[r[0]], urg = L.some(function (i) { return i.urg; });
      // de pé no PC · NA NUVEM (a marca viva: renovada há menos de 90 s, a mesma regra da função) · fora do ar; os do app, de pé com o app
      var p = pres[r[0]] || {}, pc = !!(p.pc && p.pc.on), nv = !!(p.nuvem && p.nuvem.on && Date.now() - (+p.nuvem.visto || 0) < 90000);
      // o ARGUS nunca está fora do ar (dono 13/12 01:58: "não faz sentido"): sem o PC e sem a nuvem acordada, ele DORME — a mensagem
      // acorda a nuvem (functions/stellamesa.js, decide → 'liga'). Fora do ar é só quem ainda não atende (a Laulinet)
      var fora = r[0] === 'laulinet' ? !(pc || nv) : false, dorme = r[0] === 'argus' && !(pc || nv);
      return { id: r[0], nome: r[1], n: L.length, cor: 0x7fd4ff, fora: fora, sub: fora ? 'fora do ar' : dorme ? 'dormindo' : (!pc && nv ? 'na nuvem' : ''), estado: urg ? 'urgente' : L.length ? 'ativo' : 'quieto' };
    });
  }
  function mesaLab(por) {
    var caixa = $('msLab');
    if (!caixa) return;
    if (ML.cena) { ML.cena.destroi(); ML.cena = null; }
    ML.caixa = caixa;
    var robos = mesaRobos(por), sem3D = !window.WebGLRenderingContext;
    if (sem3D) { caixa.classList.add('msParado'); return; }   // sem 3D: a mesa parada (as linhas e os nomes continuam no HTML)
    var vai = function (m) {
      if (S.view !== 'mesa' || !document.body.contains(caixa)) return;
      ML.cena = m.monta(caixa, { ativo: function () { return S.view === 'mesa'; }, robos: robos, limite: mesaLimite, teto: function () { var t = document.querySelector('#v-mesa > .top'); return t ? t.getBoundingClientRect().bottom : 0; }, rotulos: caixa.querySelector('.msRots'), foto: function (k) { return FOTO[k]; }, vida: function (k) { return VIDA[k] || null; }, estado: function (k) { return MS_EST[k] || null; } });
      // as pendências novas desde a última vez = os envios (a primeira abertura só mostra; nada é inventado)
      if (ML.ant) robos.forEach(function (b) { var d = b.n - (ML.ant[b.id] || 0); for (var i = 0; i < Math.min(d, 3); i++) ML.cena.envia(b.id, b.estado === 'urgente' ? 'u' : 'r'); });
      ML.ant = {}; robos.forEach(function (b) { ML.ant[b.id] = b.n; });
      if (typeof chatDesenha === 'function') chatDesenha();   // a cena nasceu: a resposta que esperava vai para o balão do robô
    };
    if (ML.mod) vai(ML.mod);
    else import('./mesa-lab.mjs').then(function (m) { ML.mod = m; vai(m); }).catch(function () { caixa.classList.add('msParado'); });
  }


