  // ===== VOZ DOS ROBÔS (dono 03/12 23:05 + 04/12 00:08–00:12): a ferramenta de voz na CENTRAL STELLA › Máquinas =====
  // O motor é o PC do dono (o plantão: o Qwen clona a voz do robô em várias tomadas e a RÉGUA escolhe; ninguém corrige à mão).
  // Esta tela só PEDE e MOSTRA, pela caixa de pedidos da Stella na nuvem (stellaPedidos: o pedido, o estado e a resposta; o áudio no Storage):
  //   Gerar  → stellaPedidos {acao:'voz_gera', dados:{robo, frase}} · o plantão grava, mede e responde {audio, natural, semelhanca, problemas[], palavras[], estudo, frase}
  //   Ensinar → stellaPedidos {acao:'voz_ensina', dados:{estudo, fala:'boa'|'robotica', palavras[], motivo}} · a ferramenta reaprende (regua/aprende.py)
  // PC desligado ou escudinho pausado = o pedido espera na caixa (a tela diz isso; nada se perde).
  // (as famílias carregam antes do estado S e do ACT: tudo nasce no DOMContentLoaded ou na primeira vez que a tela desenha)
  function vozS() { return S.voz || (S.voz = { robo: 'argus', frase: '', estado: 'livre', res: null, fala: '', ruins: [], motivo: '', pc: null }); }
  var VOZ_APROVADA = { argus: 1 };   // quem já tem a voz escolhida pelo dono (Argus: verdade/vozes/argus.wav, 03/12 23:31); os outros, quando o dono escolher
  function vozIco(d) { return '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">' + d + '</svg>'; }
  var VOZ_PLAY = vozIco('<path d="M8 5v14l11-7z"/>'), VOZ_ONDA = vozIco('<path d="M4 10v4M8 7v10M12 4v16M16 7v10M20 10v4"/>');
  function vozPc() {
    var p = vozS().pc;
    return '<div class="vzPc' + (p === true ? ' on' : '') + '"><i></i>' + (p === true ? 'PC ligado · o plantão ouve os pedidos' : p === false ? 'PC desligado · o pedido espera na caixa até ele ligar' : 'procurando o PC…') + '</div>';
  }
  function renderVoz() {
    var el = $('v-voz');
    if (!el || S.view !== 'voz') return;
    var v = vozS(), nome = maqNome(v.robo), h = '<div class="top"><div><h1>Vozes</h1><p class="msSub">A voz de cada robô · o motor é o PC</p></div></div>' + maqRetratos(v.robo, 'vozRobo') + vozPc();
    if (!VOZ_APROVADA[v.robo]) { el.innerHTML = h + '<div class="ctVazio">' + VOZ_ONDA.replace('width="20" height="20"', 'width="40" height="40"') + '<b>A voz de ' + nome + ' ainda não foi escolhida</b><p>Quando o senhor escolher a voz dele, aqui ele gera e aprende como o Argus.</p></div>'; return; }
    h += '<div class="lbl">Gerar</div><div class="vzCaixa"><textarea class="vzFrase" rows="2" maxlength="300" aria-label="Frase em espanhol" placeholder="Frase em espanhol" data-voz="frase">' + esc(v.frase) + '</textarea>' +
      '<button type="button" class="go" data-act="vozGera"' + (v.estado === 'gerando' ? ' disabled' : '') + '>' + (v.estado === 'gerando' ? 'Gerando…' : 'Gerar') + '</button></div>';
    if (v.estado === 'gerando') h += '<div class="vzAnda"><span class="vzBarra"><i></i></span>O PC está gravando 8 tomadas; a régua escolhe a melhor</div>';
    if (v.res) {
      var r = v.res, ok = !r.problemas.length;
      h += '<div class="lbl">Resultado</div><section class="vzRes"><div class="vzOuve"><button type="button" class="vzPlay" data-act="vozToca" aria-label="Ouvir">' + VOZ_PLAY + '</button>' +
        '<div><b>' + esc(r.frase) + '</b><small>naturalidade ' + String(r.natural).replace('.', ',') + ' · semelhança ' + String(r.semelhanca).replace('.', ',') + '</small></div></div>' +
        '<div class="vzVeredito ' + (ok ? 'ok' : 'at') + '">' + (ok ? 'A régua diz: perfeita' : 'A régua diz: ' + r.problemas.length + (r.problemas.length === 1 ? ' ponto' : ' pontos')) + '</div>' +
        (ok ? '' : '<ul class="vzProb">' + r.problemas.map(function (p) { return '<li>' + esc(p) + '</li>'; }).join('') + '</ul>') + '</section>';
      h += '<div class="lbl">Ensinar</div><section class="vzEnsina"><p class="vzQ">Como ficou para o senhor?</p><div class="ctLados" role="tablist">' +
        [['boa', 'Boa'], ['robotica', 'Robótica']].map(function (x) { return '<button type="button" class="seg' + (v.fala === x[0] ? ' on' : '') + '" role="tab" aria-selected="' + (v.fala === x[0]) + '" data-act="vozFala" data-id="' + x[0] + '">' + x[1] + '</button>'; }).join('') + '</div>';
      if (v.fala === 'robotica') {
        h += '<p class="vzQ">Qual palavra soa robótica?</p><div class="vzPals">' + r.palavras.map(function (p) {
          var on = v.ruins.indexOf(p) >= 0; return '<button type="button" class="vzPal' + (on ? ' on' : '') + '" aria-pressed="' + on + '" data-act="vozPal" data-id="' + esc(p) + '">' + esc(p) + '</button>';
        }).join('') + '</div><input class="vzMotivo" type="text" maxlength="200" aria-label="O que o senhor ouviu" placeholder="O que o senhor ouviu (ex.: o S soa como X)" data-voz="motivo" value="' + esc(v.motivo) + '">';
      }
      if (v.fala) h += '<button type="button" class="go" data-act="vozEnsina">Ensinar</button>';
      h += '</section>';
    }
    el.innerHTML = h;
  }
  document.addEventListener('DOMContentLoaded', function () {
    ACT.vozAbre = function () { setView('voz'); };
    ACT.vozRobo = function (k) { var v = vozS(); if (v.robo !== k) { v.robo = k; v.res = null; v.fala = ''; v.ruins = []; } render(); };
    ACT.vozFala = function (k) { vozS().fala = k === 'robotica' ? 'robotica' : 'boa'; if (vozS().fala === 'boa') vozS().ruins = []; render(); };
    ACT.vozPal = function (p) { var L = vozS().ruins, i = L.indexOf(p); if (i >= 0) L.splice(i, 1); else L.push(p); render(); };
    ACT.vozGera = function () {
      var f = (vozS().frase || '').trim(); if (!f) return lfToast('Escreva a frase primeiro', 'atencao');
      vozS().estado = 'gerando'; vozS().res = null; vozS().fala = ''; vozS().ruins = []; vozS().motivo = ''; render();
      vozCaixa('voz_gera', 'Gerar a voz de ' + maqNome(vozS().robo) + ': ' + f, { robo: vozS().robo, frase: f });
    };
    ACT.vozEnsina = function () {
      var v = vozS(); if (!v.res || !v.fala) return;
      vozCaixa('voz_ensina', 'Ensinar a voz de ' + maqNome(v.robo) + ' (' + (v.fala === 'boa' ? 'boa' : 'robótica') + ')', { estudo: String(v.res.estudo || ''), fala: v.fala, palavras: v.ruins.slice(0, 20), motivo: String(v.motivo || '').slice(0, 300) })
        .then(function (ok) { if (ok) lfToast('Ensinado: a ferramenta reaprende no PC', 'ok'); });
      v.fala = ''; v.ruins = []; v.motivo = ''; render();
    };
    // o áudio mora no Storage de teste (stellaVozes/{robo}/{pedido}.mp3) e só o dono lê: baixa com o login dele e toca
    ACT.vozToca = function () {
      var r = vozS().res; if (!r || !r.audio) return;
      if (r.url) { try { new Audio(r.url).play(); } catch (e) {} return; }
      nvToken().then(function (t) { return fetch('https://firebasestorage.googleapis.com/v0/b/' + CANAL.nuvem.balde + '/o/' + encodeURIComponent(r.audio) + '?alt=media', { headers: { Authorization: 'Firebase ' + t } }); })
        .then(function (x) { if (!x.ok) throw new Error('http ' + x.status); return x.blob(); })
        .then(function (b) { r.url = URL.createObjectURL(b); new Audio(r.url).play(); }, function () { lfToast('Não consegui tocar o áudio', 'erro'); });
    };
    document.addEventListener('input', function (e) { var k = e.target && e.target.getAttribute && e.target.getAttribute('data-voz'); if (k) vozS()[k] = e.target.value; });
  });
  // A CAIXA DE PEDIDOS DA STELLA (stellaPedidos, regras da NUVEM 04/12 00:38): o dono (login da nuvem do app) cria o pedido para o
  // robô escolhido; o plantão do PC (work/stella/central/ponte_stella.py, com o crachá do robô) faz e responde no mesmo documento
  // (estado feito|falhou + resposta JSON). Aqui: cria, olha a cada 5 s e mostra. PC ligado = stellaMaquinas/pc com "vivo" recente.
  function vozFs(o) { var f = {}; Object.keys(o).forEach(function (k) { var v = o[k]; f[k] = Array.isArray(v) ? { arrayValue: { values: v.map(function (x) { return { stringValue: String(x) }; }) } } : v && typeof v === 'object' ? { mapValue: { fields: vozFs(v) } } : { stringValue: String(v) }; }); return f; }
  function vozCaixa(acao, ordem, dados) {
    var v = vozS(), id = 'voz' + Date.now() + Math.floor(Math.random() * 1e6), nome = 'projects/' + CANAL.nuvem.p + '/databases/(default)/documents/stellaPedidos/' + id;
    var falha = function (m) { v.estado = 'livre'; render(); lfToast(m, 'erro'); return false; };
    if (!S.nuvem || !S.nuvem.rt) return Promise.resolve(falha('Entre na nuvem em Ajustes › Cópias e nuvem para pedir ao PC'));
    return nvToken().then(function (t) {
      return fetch(nvDb().replace(/\/$/, '') + ':commit', { method: 'POST', headers: { 'Content-Type': 'application/json', Authorization: 'Bearer ' + t },
        body: JSON.stringify({ writes: [{ update: { name: nome, fields: vozFs({ para: v.robo, de: 'dono', acao: acao, ordem: ordem.slice(0, 2000), estado: 'novo', dados: dados }) },
          currentDocument: { exists: false }, updateTransforms: [{ fieldPath: 'quando', setToServerValue: 'REQUEST_TIME' }] }] }) });
    }).then(relResposta).then(function () {
      if (acao !== 'voz_gera') return true;
      return vozEspera(id, Date.now());
    }, function (e) { return falha(relMotivo(e, 'o pedido não chegou ao PC')); });
  }
  function vozEspera(id, t0) { // a cada 5 s até feito | falhou (o pedido não se perde: com o PC desligado ele espera na caixa)
    var v = vozS();
    return new Promise(function (ok) { setTimeout(ok, 5000); }).then(function () {
      return nvApi('GET', 'stellaPedidos/' + id).then(function (d) {
        var f = (d && d.fields) || {}, est = f.estado && f.estado.stringValue, resp = f.resposta && f.resposta.stringValue;
        if (est === 'feito') { var r = {}; try { r = JSON.parse(resp || '{}'); } catch (e) {} v.estado = 'livre'; v.res = { audio: r.audio || '', natural: r.natural, semelhanca: r.semelhanca, problemas: r.problemas || [], palavras: r.palavras || [], estudo: r.estudo || '', frase: r.frase || v.frase }; render(); return true; }
        if (est === 'falhou') { var e = ''; try { e = JSON.parse(resp || '{}').erro || ''; } catch (x) {} v.estado = 'livre'; render(); lfToast('O PC não conseguiu: ' + (e || 'sem motivo'), 'erro'); return false; }
        if (S.view !== 'voz' || Date.now() - t0 > 15 * 60000) { v.estado = 'livre'; render(); lfToast('O pedido ficou na caixa: o PC faz quando ligar', 'atencao'); return false; }
        return vozEspera(id, t0);
      });
    });
  }
  // o PC está ligado? (o plantão escreve stellaMaquinas/pc com "vivo" = hora do servidor) — lido ao abrir a tela e a cada 30 s com ela aberta
  var vozPcVez = null;
  function vozPcLe() {
    if (!S.nuvem || !S.nuvem.rt) { vozS().pc = null; return; }
    nvApi('GET', 'stellaMaquinas/pc').then(function (d) {
      var t = d && d.fields && d.fields.vivo && Date.parse(d.fields.vivo.timestampValue); var era = vozS().pc;
      vozS().pc = !!t && Date.now() - t < 3 * 60000; if (era !== vozS().pc && S.view === 'voz') render();
    }, function () { if (vozS().pc !== false && S.view === 'voz') { vozS().pc = false; render(); } });
  }
  document.addEventListener('DOMContentLoaded', function () { // a tabela AO_ABRIR/AO_SAIR nasce depois das famílias (40-formatos-venda.js)
    AO_ABRIR.voz = function () { vozPcLe(); if (!vozPcVez) vozPcVez = setInterval(vozPcLe, 30000); };
    AO_SAIR.voz = function () { if (vozPcVez) { clearInterval(vozPcVez); vozPcVez = null; } };
  });
  if (/#test/.test(location.hash)) window.__vozEsboco = function (o) { Object.assign(vozS(), o); render(); };
