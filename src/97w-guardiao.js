  // ===== S189 (aprovado 12/11/2026): GUARDIÃO DO APP =====
  // Confere os dados no próprio aparelho, sem internet e sem mandar nada para fora (ao abrir, 08:00, ao fechar o caixa e
  // depois de sincronizar = sempre que o Início é desenhado). No Início: 1 cartão só com o que precisa do dono + botão;
  // tudo certo = 1 linha verde. Tocar abre todas as conferências por assunto; cada aviso explica a conta e leva à tela
  // que resolve. "Silenciar 7 dias" por aviso. Separado do porteiro (que testa o app antes de cada versão).
  // O nome do guardião (Titan, dono 22/11) sai DESTA constante, em toda tela: Pendências, sino, Início e Preços.
  var LF_TITAN = 'Titan';
  S.guardMudo = S.guardMudo || {};
  var GUARD_H = 36e5;
  function guardPedidos() { return (S.pedidos || []).filter(function (p) { return p && !p.teste && p.st !== 'canc'; }); }
  function guardChecks() {
    var ag = Date.now(), L = [];
    var add = function (g, k, t, n, o) { L.push(Object.assign({ g: g, k: k, t: t, n: n, ok: !n }, o || {})); };
    // Dinheiro
    var cc = typeof ccDias === 'function' ? ccDias() : 0, fal = window.__fechoAlerta && window.__fechoAlerta(); if (fal && fal.id !== 'caixa') fal = null; // ESBOÇO: 'Fechar o dia?' é sugestão, não caixa que não bate
    add('Dinheiro', 'caixa', 'Caixa conferido', fal ? 1 : cc >= 7 ? 1 : 0, { tp: fal ? 'Caixa de hoje não bate' : 'Conferir o caixa', s: fal ? fal.s || 'o caixa de hoje não bate' : cc === Infinity ? 'ainda não conferiu' : cc >= 7 ? 'faz ' + cc + ' dias' : '', b: 'Conferir', act: 'view', id: 'caixa', urg: !!fal });
    var venc = typeof avisosVenc === 'function' ? avisosVenc(3) : [];
    add('Dinheiro', 'contas', 'Contas vencendo em 3 dias', venc.length, { s: venc.slice(0, 2).map(function (a) { return a.e.nome; }).join(', '), b: 'Ver', act: 'view', id: 'desp' });
    var fxTs = (S.fx && S.fx.ts) || 0, fxH = fxTs ? Math.floor((ag - fxTs) / GUARD_H) : 999;
    add('Dinheiro', 'cambio', 'Câmbio atualizado', fxH > 24 ? 1 : 0, { tp: 'Câmbio velho', s: fxH > 24 ? (fxTs ? 'há ' + Math.floor(fxH / 24) + ' dia(s)' : 'nunca atualizado') : 'há ' + fxH + ' h', b: 'Atualizar', act: 'view', id: 'fx' });
    // Estoque e preço
    var it = S.items || [];
    var neg = it.filter(function (x) { return x.qty < 0; });
    add('Estoque e preço', 'neg', 'Estoque negativo', neg.length, { s: neg.slice(0, 3).map(function (x) { return x.ref; }).join(', '), b: 'Ver', act: 'view', id: 'estoque', urg: neg.length > 0 });
    var semC = it.filter(function (x) { return x.qty > 0 && !(+x.custo > 0) && !(+x.usd > 0); });
    var rs = {}; semC.forEach(function (x) { rs[x.ref] = 1; });
    add('Estoque e preço', 'custo', 'Peça sem custo (lucro errado)', Object.keys(rs).length, { s: Object.keys(rs).slice(0, 3).join(', '), b: 'Ver', act: 'view', id: 'estoque' });
    var ab = (S.sales || []).filter(function (s) { return !s.estorno && s.ts > ag - 7 * 24 * GUARD_H && s.livre < 0 && !s.motivo && !s.brinde; });
    add('Estoque e preço', 'piso', 'Venda abaixo do piso sem motivo', ab.length, { s: ab.length ? 'últimos 7 dias' : '', b: 'Ver', act: 'view', id: 'hist' });
    var sf = typeof fotoPendModelos === 'function' ? fotoPendModelos() : 0;
    add('Estoque e preço', 'foto', 'Peça publicada sem foto', sf, { b: 'Fotografar', act: 'semfoto' });
    // Site e pedidos
    var P = guardPedidos(), su = typeof susAbertas === 'function' ? susAbertas() : [];
    add('Site e pedidos', 'susp', 'Reserva suspeita', su.length, { tp: su.length ? 'Reserva suspeita · pedido ' + su[0].p.num : '', s: su.length ? susSub(su[0]) : '', b: 'Ver', act: 'susAbre', id: su.length ? su[0].pid : '', urg: su.length > 0, prim: true });
    var pns = P.filter(function (p) { return p.pg === 'pago' && p.st === 'novo' && ag - (p.tokTs || p.ts || ag) > 2 * GUARD_H; });
    add('Site e pedidos', 'sep', 'Pedido pago não separado (+2 h)', pns.length, { s: pns.slice(0, 2).map(function (p) { return '#' + (p.num || p.id); }).join(', '), b: 'Separar', act: 'view', id: 'ped', urg: pns.length > 0 });
    var pix = P.filter(function (p) { return p.pg !== 'pago' && p.pag === 'pix' && !p.comp && ag - (p.ts || ag) > 15 * 60000 && ag - (p.ts || ag) < 48 * GUARD_H; });
    add('Site e pedidos', 'pix', 'PIX esperando há mais de 15 min', pix.length, { s: pix.length ? 'sem confirmação do e-mail do Nubank' : '', b: 'Ver', act: 'view', id: 'ped' });
    var itau = P.filter(function (p) { return p.pg !== 'pago' && p.comp && !p.recus; });
    add('Site e pedidos', 'itau', 'Comprovante aguardando conferência', itau.length, { s: itau.slice(0, 2).map(function (p) { return '#' + (p.num || p.id); }).join(', '), b: 'Conferir', act: 'view', id: 'ped', urg: itau.length > 0 });
    var ata = typeof ataTrocasEstranhas === 'function' ? ataTrocasEstranhas() : [];
    if (typeof ataTrocasEstranhas === 'function') add('Site e pedidos', 'ata', 'Conta atacadista trocando muito de aparelho', ata.length, { s: ata.slice(0, 2).map(function (a) { return a.nome; }).join(', '), b: 'Ver', act: 'view', id: 'clientes' });
    if (typeof cntFechPend === 'function') add('Dinheiro', 'fech', 'Fechamento do mês pronto', cntFechPend(), { s: 'resultado, margem por categoria e descontos', b: 'Ver', act: 'cntFech' });
    var ltv = typeof ataLotesVencendo === 'function' ? ataLotesVencendo() : [];
    if (typeof ataLotesVencendo === 'function') add('Site e pedidos', 'atalote', 'Lote de atacado vence amanhã', ltv.length, { s: ltv.slice(0, 2).map(function (a) { return a.nome; }).join(', '), b: 'Ver', act: 'ataLotes' });
    // Aparelhos e cópias
    var sy = typeof syncVisivel === 'function' && syncVisivel() && typeof syncEstadoTxt === 'function' ? syncEstadoTxt() : null;
    if (sy) add('Aparelhos e cópias', 'sync', 'Sincronização', sy[0] === 'bad' ? 1 : 0, { tp: 'Sincronização com erro', s: sy[1], b: 'Ver', act: 'view', id: 'ajustes' });
    var bkd = S.backupTs ? Math.floor((ag - S.backupTs) / (24 * GUARD_H)) : -1;
    add('Aparelhos e cópias', 'bk', 'Cópia de segurança', bkd < 0 || bkd > 7 ? 1 : 0, { tp: 'Fazer cópia de segurança', s: bkd < 0 ? 'nenhuma cópia' : 'há ' + bkd + ' dia(s)', b: 'Fazer', act: 'view', id: 'ajustes' });
    var semDet = (S.grp || []).reduce(function (a, g) { return a + (typeof grpFalta === 'function' ? grpFalta(g) : 0); }, 0);
    add('Aparelhos e cópias', 'lote', 'Lote sem detalhe', semDet, { b: 'Completar', act: 'inicio', id: 'lotes' });
    L.forEach(function (c) { var m = S.guardMudo[c.k]; if (!c.ok && m && m > ag) c.mudo = true; });
    S.guardTs = ag;
    return L;
  }
  function guardIco() { return '<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3l8 3v6c0 4.5-3.4 8.2-8 9-4.6-.8-8-4.5-8-9V6z"/><path d="M8.5 12l2.5 2.5 4.5-5"/></svg>'; }
  // cartão do Início
  function guardInicioHtml() {
    var L = guardChecks(), pr = L.filter(function (c) { return !c.ok && !c.mudo; }).sort(function (a, b) { return (b.urg ? 1 : 0) - (a.urg ? 1 : 0); });
    var hr = fh(S.guardTs);
    if (!pr.length) return '<section class="card guardOk noconta" data-act="guardAbre" role="button" tabindex="0">' + guardIco() + '<span><b>Tudo certo</b> · conferido ' + hr + '</span></section>';
    // S265 (14/11/2026): no Início o Guardião é UMA linha que abre as Pendências; a lista mora lá (uma lista só)
    var nG = pr.length; // o número é o mesmo que as Pendências mostram em "precisa de você agora"
    try { if (typeof notifAgora === 'function' && typeof urgente === 'function') nG = Math.max(nG, notifAgora().filter(urgente).length); } catch (e) {}
    return '<section class="card guardC guard1 noconta" data-act="view" data-id="mesa" role="button" tabindex="0"><div class="guardT">' + guardIco() + '<b>Stella · ' + nG + (nG === 1 ? ' coisa' : ' coisas') + ' para olhar</b><i class="guardCh" aria-hidden="true">›</i></div></section>';
  }
  // Mesa da S.T.E.L.L.A (112a, dono 29/11 20:11): tocar num retrato = o ESCRITÓRIO dele (lugar ›, "‹ STELLA")
  ACT.msVer = function (k) {
    if (!MESA.some(function (x) { return x[0] === k; })) return;
    if (k === 'argus') return ACT.view('argus');   // o Argus tem a SALA dele (dono 03/12 14:17); os outros, o escritório até a sala de cada um chegar
    S.rbK = k; return ACT.view('robo');
  };
  // Sala do Argus: tocar num olho = a câmera ampliada dele; Pendências = a tela dela (argpend)
  ACT.saOlho = function (n) { n = +n; if (!(n >= 1 && n <= 8)) return; S.saVez = n; return ACT.view('argcam'); };
  // Fotos do aviso: tocar numa foto do aviso abre as duas (a tocada primeiro); a escolha de dois lados troca o jeito de ver
  // O ROSTO DO ARGUS (dono 12/12 21:20): no escritório, tocar no rostinho do canto = o retrato grande (o de quando ele está livre); tocar
  // no retrato = as câmeras dos olhos de volta. Livre de novo, o retrato é o de sempre (89a: a escolha some sozinha).
  ACT.saRetrato = function () { S.saRetrato = !S.saRetrato; render(); };
  ACT.saFotos = function (i) { S.saFi = +i ? 1 : 0; S.saFt = 'um'; return ACT.view('argfotos'); };
  ACT.saFt = function (k) { S.saFt = k === 'cmp' ? 'cmp' : 'um'; render(); };
  ACT.saFi = function (i) { S.saFi = +i ? 1 : 0; render(); };
  // Central Stella (dono 03/12): Pendências | Máquinas, escolha de dois lados (o desenho mora em 89-notificacoes, renderCentral)
  ACT.argCaso = function (id) { S.casoId = id; setView('caso'); };
  ACT.ctAba = function (k) { S.ctAba = k === 'maq' ? 'maq' : 'pend'; render(); };
  // todas as conferências por assunto
  ACT.guardAbre = function () {
    lfJanela({
      titulo: LF_TITAN,
      monta: function (c) {
        var L = guardChecks(), G = {};
        L.forEach(function (x) { (G[x.g] = G[x.g] || []).push(x); });
        c.innerHTML = '<div class="col" style="gap:12px;padding:0 16px 16px"><div class="hint" style="margin:0">conferido hoje ' + fh(S.guardTs) + ' · ' + L.length + ' conferências · no próprio aparelho, sem internet</div>' +
          Object.keys(G).map(function (g) {
            return '<section class="card col" style="gap:0"><div class="lbl">' + g.toUpperCase() + '</div>' + G[g].map(function (x) {
              var st = x.ok ? '<b style="color:var(--ok)">' + ICO.chk + (x.s && /^há /.test(x.s) ? ' ' + esc(x.s) : '') + '</b>' : '<b style="color:' + (x.urg ? 'var(--bad)' : 'var(--warn)') + '">' + (x.n > 1 || x.k === 'neg' ? x.n : '!') + '</b>';
              return '<div class="sl guardI"><span>' + esc(x.ok ? x.t : x.tp || x.t) + (!x.ok && x.s ? '<small>' + esc(x.s) + '</small>' : '') + '</span><span style="display:flex;gap:6px;align-items:center">' + st +
                (!x.ok ? '<button type="button" class="gBtn" data-act="' + x.act + '" data-id="' + esc(x.id || '') + '">' + esc(x.b || 'Ver') + '</button>' + (x.mudo ? '<small class="mu">silenciado</small>' : '<button type="button" class="gMudo" data-act="guardMudo" data-id="' + x.k + '" aria-label="Silenciar 7 dias">silenciar</button>') : '') + '</span></div>';
            }).join('') + '</section>';
          }).join('') + '</div>';
      }
    });
  };
  ACT.guardMudo = function (k) {
    S.guardMudo[k] = Date.now() + 7 * 24 * GUARD_H;
    saveSoon();
    lfToast('Silenciado por 7 dias', 'ok');
    ACT.guardAbre();
  };
  // chamado por atencaoItens (Pendências)
  function atencaoGuardiao(it) {
    // S265: TUDO o que o Guardião achou entra nas Pendências (antes só o urgente); o que as Pendências já mostram por conta própria não repete
    guardChecks().forEach(function (c) {
      if (c.ok || c.mudo) return;
      var tt = c.tp || c.t;
      if (it.some(function (x) { return x.t === tt || x.t === c.t; })) return;
      if (c.k === 'contas' && it.some(function (x) { return /venc/i.test((x.s || '') + ' ' + (x.t || '')); })) return;
      if (c.k === 'bk' && it.some(function (x) { return /backup|cópia/i.test(x.t || ''); })) return;
      var x = { t: tt + (c.n > 1 ? ' · ' + c.n : ''), s: c.s || '', c: c.urg ? 'var(--bad)' : 'var(--warn)', urg: true, b: c.b || 'Ver', act: c.act, id: c.id || '', guard: c.k, prim: !!c.prim };
      if (c.prim) it.unshift(x); else it.push(x); // 74r: a reserva suspeita é a 1ª linha
    });
  }
