  // ===== O GRAVADOR DE BORDO (06/12, aprovado pelo dono 00:32; esboço work/esbocos/gravador/ESBOCO.md) =====
  // Cresceu do RELATÓRIO DE ERRO do Teste (28/11) — um lugar só (regra 7). Vale nos DOIS canais (decisão do dono 06/12 00:20, que
  // trocou a de 28/11 "o oficial nunca liga"): grava SEMPRE os últimos minutos, só na memória do aparelho (um anel: o mais velho sai):
  //   erros (error, promessa recusada, console.error, com a pilha) · travadas (cada quadro > 50 ms, com o que rodava) e quadros/s
  //   (1 s medido depois de cada toque e troca de tela — quando importa) · rede (endereço SEM chaves nem consulta, tempo, resposta;
  //   nunca o conteúdo) · sincronização (contagens e estado, gravSync) · o caminho (telas e QUAL botão — nunca o que foi digitado) ·
  //   o aparelho (versão, canal, memória, internet, bateria baixa).
  // PRIVACIDADE (nos dois canais): nada de clientes, valores, textos, fotos, senhas, chaves ou tokens — só o técnico.
  // ERRO GRAVE (o app quebrou · travada > 2 s · sincronização presa) → o pacote vai SOZINHO para relatorios/ da nuvem de TESTE
  // (CANAL.diagnostico — o oficial também, com a conta anônima técnica; nunca a nuvem da loja). No máximo 20 por hora por aparelho
  // (id <uid>_<hora>_<0-19>); o mesmo caso repetido na hora só SOMA (vezes + 1 no documento que já foi), não reenvia.
  // Quem lê: o Argus (os casos na Central Stella) e as sessões (`python3 tools/relatorios.py`). PEDIDO (parte 2, dono 08/12: "a
  // ferramenta da Stella → Argus + sessões"): na mesa, a ordem 'diagnostico' devolve, na resposta, o pacote do CÔMODO de quem pediu
  // (cada cômodo tem o seu gravador); `tools/relatorios.py pacote <arquivo>` o lê. #semgrav = o app sem o gravador
  // (o Argus mede o peso com e sem: passou de 1%, não publica).
  // UM lugar só para "o que deu errado com a nuvem de teste" (regra 17: estados honestos): sem rede de verdade × a nuvem recusou.
  // relResposta: a resposta da nuvem → o JSON, ou um erro com .recusa = { codigo: 400, motivo: 'ADMIN_ONLY_OPERATION' }
  function relResposta(r) {
    return r.json().catch(function () { return {}; }).then(function (j) {
      if (r.ok) return j;
      var m = j && j.error && (j.error.message || j.error.status) || j && j.motivo || ('HTTP ' + r.status);
      var e = new Error(String(m)); e.recusa = { codigo: r.status, motivo: String(m).split(':')[0].trim().slice(0, 60) }; throw e;
    });
  }
  // a frase que o dono vê (e manda à TRACO): sem rede → "Sem internet…"; recusa → "A nuvem de teste recusou: <motivo> (<código>)"
  function relMotivo(e, oQue) {
    if (e && e.recusa) return 'A nuvem de teste recusou: ' + e.recusa.motivo + ' (' + e.recusa.codigo + ').';
    return 'Sem internet: ' + oQue + '. Tente de novo.';
  }
  // o fetch de antes do gravador: o que o próprio gravador pede à nuvem não entra no anel
  var REL_FETCH = window.fetch && window.fetch.bind(window);
  // o login anônimo do aparelho no projeto de teste (CANAL.diagnostico), guardado no aparelho e renovado sozinho — UM lugar só:
  // o gravador e o teste ao vivo (src/nucleo/teste-ao-vivo.js) entram com a mesma conta
  function relConta() {
    var K = CANAL.diagnostico.k;
    var le = function (k) { try { return JSON.parse(localStorage.getItem(k) || 'null'); } catch (e) { return null; } };
    var c = le('lf_rel_conta');
    if (c && c.tok && c.exp > Date.now() + 60000) return Promise.resolve(c);
    var url = c && c.rt ? 'https://securetoken.googleapis.com/v1/token?key=' + K : 'https://identitytoolkit.googleapis.com/v1/accounts:signUp?key=' + K;
    var corpo = c && c.rt ? 'grant_type=refresh_token&refresh_token=' + encodeURIComponent(c.rt) : JSON.stringify({ returnSecureToken: true });
    return REL_FETCH(url, { method: 'POST', headers: { 'Content-Type': c && c.rt ? 'application/x-www-form-urlencoded' : 'application/json' }, body: corpo })
      .then(relResposta)
      .then(function (j) {
        var n = { uid: j.localId || j.user_id, tok: j.idToken || j.id_token, rt: j.refreshToken || j.refresh_token, exp: Date.now() + (+(j.expiresIn || j.expires_in) || 3600) * 1000 };
        if (!n.uid || !n.tok) throw new Error('sem login');
        try { localStorage.setItem('lf_rel_conta', JSON.stringify(n)); } catch (e) {}
        return n;
      });
  }
  // o próprio app, como texto: o nome de uma tela ou de um botão está escrito nele; o nome de um cliente, não (o mapa vivo, aqui embaixo)
  var APP_FUNCAO = arguments.callee;
  // a sincronização conta o que fez a cada ciclo (src/97-sync.js) — o gravador decide sozinho quando ela está PRESA
  var gravSync = function () {};
  // o PACOTE dos últimos minutos, pedido (parte 2 do gravador: a ordem 'diagnostico' da mesa, src/nucleo/teste-ao-vivo.js) — o
  // mesmo pacote que vai sozinho com o erro grave. Sem o gravador (#semgrav) não há pacote: quem pede ouve o porquê
  var relPacote = function () { throw new Error('o gravador está desligado neste app (#semgrav)'); };
  function relLiga() {
    if (/semgrav/.test(location.hash)) return;
    var ANEL = [], JANELA = 5 * 60000, MAX = 300;
    var R = { acao: '', tela: '', fila: Promise.resolve(), casos: {}, bat: false, syncRuim: 0, syncAvisou: false, medindo: false };
    var P = CANAL.diagnostico.p;
    var corta = function (t, n) { t = String(t == null ? '' : t); return t.length > n ? t.slice(0, n) : t; };
    var le = function (k) { try { return JSON.parse(localStorage.getItem(k) || 'null'); } catch (e) { return null; } };
    var guarda = function (k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) {} };
    // o anel: cada coisa com a hora; sai o que passou da janela. Cheio, sai primeiro o ROTINEIRO (o pedido que deu certo, os quadros/s,
    // a sincronização ok) — o app pede o câmbio às dezenas num segundo, e o mais velho de tudo era o ERRO que o pacote existe para levar
    function rotina(o) { return o.k === 'qps' || (o.k === 'rede' && typeof o.r === 'number' && o.r < 400) || (o.k === 'sync' && o.e === 'ok'); }
    function solta(a, n) {   // tira n do anel a: os rotineiros mais velhos primeiro; sem eles, os mais velhos
      for (var i = 0; i < a.length && n > 0;) { if (rotina(a[i])) { a.splice(i, 1); n--; } else i++; }
      if (n > 0) a.splice(0, n);
    }
    function grava(k, o) {
      o = o || {}; o.t = Date.now(); o.k = k; ANEL.push(o);
      while (ANEL.length && o.t - ANEL[0].t > JANELA) ANEL.shift();
      if (ANEL.length > MAX) solta(ANEL, ANEL.length - MAX);
    }
    // o endereço sem a consulta (?key=…, tokens) e curto. Diz QUAL coleção, nunca QUAL documento: depois de /documents/ os nomes
    // dos documentos (o uid, o código da sala — a chave dela —, o id do cliente) viram "…"; fora dali, o pedaço que é um número
    // comprido ou um id longo também
    function endereco(u) {
      u = String(u || ''); var q = u.indexOf('?'), c = (q >= 0 ? u.slice(0, q) : u).replace(/^https?:\/\//, '').split('/'), d = c.indexOf('documents');
      c = c.map(function (x, i) { return (d >= 0 && i > d && (i - d) % 2 === 0) || /\d{5,}/.test(x) || x.length > 24 ? '…' : x; });
      return corta(c.join('/') + (q >= 0 ? '?…' : ''), 90);
    }
    // A PRIVACIDADE NA SAÍDA (parte 1: "nada de clientes, valores, textos digitados, senhas, chaves ou tokens — só o técnico"), UM
    // lugar só para tudo o que sai do aparelho (o pacote e o erro grave): o texto livre que o app escreve (a mensagem do erro, o
    // console, a frase da sincronização) passa por aqui. Sai: (1) toda palavra que existe nos DADOS da loja (clientes, peças, notas,
    // as chaves da nuvem — os dados guardados, PERSIST) ou num campo da tela agora (o digitado); (2) todo número (valor, telefone,
    // documento — o mesmo "#" com que o Argus junta os casos, motor/casos.py); (3) o e-mail; (4) o texto entre aspas que não é um nome
    // técnico (uma frase; também a que o corte deixou sem a aspa de fechar). A PILHA é técnica (arquivo:linha:coluna) — só a linha da mensagem dela passa pela limpeza.
    var PALAVRA = /[\p{L}\p{N}][\p{L}\p{N}_@.+-]*/gu;
    function segredos() {
      var s = new Set(), vai = function (v, n) {
        if (n > 6 || v == null) return;
        if (typeof v === 'string') { if (v.length <= 400 && v.indexOf('data:') !== 0) (v.match(PALAVRA) || []).forEach(function (w) { if (w.length >= 3) s.add(w.toLowerCase()); }); }
        else if (typeof v === 'object') Object.keys(v).forEach(function (k) { if (k !== 'fotos') vai(v[k], n + 1); });
      };
      try { (typeof PERSIST !== 'undefined' ? PERSIST : []).forEach(function (k) { if (k !== 'fotos') vai(S[k], 0); }); } catch (e) {}
      [].forEach.call(document.querySelectorAll('input,textarea'), function (e) { if (e.type !== 'checkbox' && e.type !== 'radio') vai(e.value, 0); });
      return s;
    }
    function limpa(t, sg) {
      return String(t == null ? '' : t)
        .replace(/(["'“«])([^"'”»]{1,200})(["'”»]|$)/g, function (x, a, m, b) { return /^[A-Za-z_$][\w$.]{0,40}$/.test(m) ? x : a + '…' + b; })
        .replace(PALAVRA, function (w) { return /@/.test(w) ? '…@…' : /\d/.test(w) ? '#' : sg.has(w.toLowerCase()) ? '…' : w; });
    }
    // a pilha: as linhas da mensagem (não as do "em arquivo:linha") passam pela limpeza
    function limpaPilha(p, sg) { return String(p || '').split('\n').map(function (l) { return /^\s*at |@\S*:\d+:\d+/.test(l) ? l : limpa(l, sg); }).join('\n'); }
    // ---- o caminho: QUAL botão (data-act; nunca o texto) e cada tela aberta (o setView marca <html data-view>)
    document.addEventListener('click', function (e) {
      var a = e.target && e.target.closest && e.target.closest('[data-act],button,a');
      if (!a) return;
      R.acao = corta(a.getAttribute('data-act') || ((a.tagName === 'A' ? 'link' : 'botão') + (a.id ? '#' + a.id : '')), 40);
      grava('toque', { a: R.acao }); quadros();
    }, true);
    try {
      new MutationObserver(function () {
        var v = document.documentElement.dataset.view || '';
        if (v && v !== R.tela) { R.tela = v; grava('tela', { v: corta(v, 30) }); quadros(); }
      }).observe(document.documentElement, { attributes: true, attributeFilter: ['data-view'] });
    } catch (e) {}
    // ---- O MAPA VIVO (dono 01/01/2027 08:47: "é possível ele se atualizar sozinho ao vivo"): quem anda pelo app desenha o mapa do Argus. Cada
    // toque novo conta de que tela foi, que botão, e aonde levou; o PC junta (work/stella/robos/argus/setor_app/mapa_do_app.py, junta). Só no
    // Teste, uma vez por versão, e só o que está escrito no próprio código do app: o nome de um cliente não está. Nada corre no toque: ele olha
    // de onde foi quando o dedo encosta, e aonde levou depois que a tela assentou. Sem internet, guarda e conta quando ela voltar
    function mapaLiga() {
      if (APP_CANAL !== 'teste') return;
      var ja = le('lf_mapa_ja'), novas = le('lf_mapa_novas') || [], antes = null, espera = 0, codigo = '';
      if (!ja || ja.v !== APP_BUILD) { ja = { v: APP_BUILD, k: {} }; novas = []; }
      function onde() { var A = window.__argus, j = A.janela(); return A.chaveNome(A.titulo() + (j && j.titulo ? ' | janela: ' + j.titulo : '')); }
      function textos(e) {   // cada pedaço escrito no botão
        var r = e.getAttribute('aria-label'), L = [], w = document.createTreeWalker(e, NodeFilter.SHOW_TEXT);
        if (r) return [r];
        while (w.nextNode()) L.push(w.currentNode.textContent);
        return L;
      }
      function doCodigo(T) {
        codigo = codigo || String(APP_FUNCAO);
        return T.every(function (t) { return t.split(/[\d#\u00b7\u203a\u2039\u2304:,.|()%+[\]]+|G\$|US\$|R\$/).every(function (p) { p = p.replace(/\s+/g, ' ').trim(); return !p || inteiro(p); }); });
      }
      function inteiro(p) {   // escrito assim, inteiro, entre aspas ou entre marcas: "Ana" dentro de outra palavra não conta
        var JUNTO = /[\s\d#\u00b7\u203a\u2039\u2304:,.|()%+[\]]/, i = -1, a, b;
        while ((i = codigo.indexOf(p, i + 1)) >= 0) {
          for (a = i - 1; JUNTO.test(codigo[a]); a--);
          for (b = i + p.length; JUNTO.test(codigo[b]); b++);
          if (/["'`>}]/.test(codigo[a]) && /["'`<$]/.test(codigo[b])) return true;
        }
        return false;
      }
      function encosta(e) {
        antes = null; tvArgus();
        var A = window.__argus, b = e.target && e.target.closest && e.target.closest(A.TOC), p;
        while (b && b.parentElement && (p = b.parentElement.closest('button,a[href],[data-act],[role=button]'))) b = p;   // um botão dentro de outro é um só
        if (!b || A.nav(b)) return;
        var n = A.chaveNome(A.nome(b)), a = b.getAttribute('data-act') || '', k = S.view + '|' + a + '|' + n;
        if (n && !ja.k[k]) antes = { b: b, k: k, de: onde(), nome: n, act: a, escrito: textos(b) };
      }
      document.addEventListener('pointerdown', encosta, { capture: true, passive: true });
      document.addEventListener('click', function (e) {
        if (!antes || !antes.b.contains(e.target)) encosta(e);
        var x = antes; antes = null;
        if (!x) return;
        ja.k[x.k] = 1;
        setTimeout(function () {
          try {
            var para = onde();
            if (doCodigo(x.escrito.concat(x.de, para))) { novas.push({ v: APP_BUILD, de: x.de, nome: x.nome, act: x.act, para: para }); guarda('lf_mapa_novas', novas); }
            guarda('lf_mapa_ja', ja); clearTimeout(espera); espera = setTimeout(conta, 15000);
          } catch (er) {}
        }, 1000);
      }, true);
      function conta() {
        codigo = '';
        if (!novas.length || navigator.onLine === false) return;
        var L = novas.slice(0, 100);
        R.fila = R.fila.then(relConta).then(function (c) {
          return commit(c, {
            update: { name: 'projects/' + P + '/databases/(default)/documents/mapaVivo/' + c.uid, fields: {} }, updateMask: { fieldPaths: [] },
            updateTransforms: [{ fieldPath: 'novas', appendMissingElements: { values: L.map(function (x) { return { stringValue: JSON.stringify(x) }; }) } }, { fieldPath: 'ts', setToServerValue: 'REQUEST_TIME' }]
          });
        }).then(function (r) { if (r && r.ok) { novas = novas.slice(L.length); guarda('lf_mapa_novas', novas); } }).catch(function () {});
      }
      setTimeout(tvArgus, 4000);   // as peças que dizem o nome da tela e do botão se abrem com o app parado, e não no primeiro toque
      window.addEventListener('online', conta);
      document.addEventListener('visibilitychange', function () { if (document.hidden) conta(); });
      if (/#test/.test(location.hash)) window.__mapa = { novas: function () { return novas.slice(); }, conta: conta };
    }
    mapaLiga();
    // ---- quadros/s: 1 s medido pelo navegador depois de cada toque e troca de tela (sem laço parado gastando bateria)
    function quadros() {
      if (R.medindo || document.hidden || !window.requestAnimationFrame) return;
      R.medindo = true; var n = 0, t0 = performance.now();
      var passo = function (t) { n++; if (t - t0 < 1000) return requestAnimationFrame(passo); R.medindo = false; grava('qps', { n: Math.round(n * 1000 / (t - t0)) }); };
      requestAnimationFrame(passo);
    }
    // ---- travadas: o navegador avisa cada quadro longo (> 50 ms) e o que rodava; > 2 s = erro grave
    function travou(ms, oQue) {
      grava('trava', { ms: Math.round(ms), o: corta(oQue, 80) });
      if (ms > 2000) envia('travada', 'travada de ' + Math.round(ms / 100) / 10 + ' s', oQue);
    }
    try {
      var tipos = (window.PerformanceObserver && PerformanceObserver.supportedEntryTypes) || [];
      if (tipos.indexOf('long-animation-frame') >= 0) {
        new PerformanceObserver(function (l) {
          l.getEntries().forEach(function (e) {
            var s = (e.scripts || []).slice().sort(function (a, b) { return b.duration - a.duration; })[0];
            travou(e.duration, s ? (s.invoker || s.sourceFunctionName || '') + ' ' + endereco(s.sourceURL) + (s.sourceCharPosition >= 0 ? ':' + s.sourceCharPosition : '') : 'desenho');
          });
        }).observe({ type: 'long-animation-frame' });
      } else if (tipos.indexOf('longtask') >= 0) {
        new PerformanceObserver(function (l) { l.getEntries().forEach(function (e) { travou(e.duration, (e.attribution && e.attribution[0] && e.attribution[0].containerType) || e.name); }); }).observe({ type: 'longtask' });
      }
    } catch (e) {}
    // ---- rede: cada pedido (fetch e XHR) com o endereço sem chaves, o tempo e a resposta — nunca o conteúdo
    function pedido(m, u, t0, r) { grava('rede', { m: m, u: endereco(u), ms: Math.round(performance.now() - t0), r: r }); }
    if (REL_FETCH) window.fetch = function (u, o) {
      var t0 = performance.now(), m = (o && o.method) || (u && u.method) || 'GET', end = typeof u === 'string' ? u : u && u.url;
      return REL_FETCH(u, o).then(function (r) { pedido(m, end, t0, r.status); return r; }, function (e) { pedido(m, end, t0, navigator.onLine === false ? 'sem internet' : 'falhou'); throw e; });
    };
    try {
      var XO = XMLHttpRequest.prototype.open, XS = XMLHttpRequest.prototype.send;
      XMLHttpRequest.prototype.open = function (m, u) { this.__gv = [m, u]; return XO.apply(this, arguments); };
      XMLHttpRequest.prototype.send = function () {
        var x = this, t0 = performance.now();
        if (x.__gv) x.addEventListener('loadend', function () { pedido(x.__gv[0], x.__gv[1], t0, x.status || (navigator.onLine === false ? 'sem internet' : 'falhou')); });
        return XS.apply(this, arguments);
      };
    } catch (e) {}
    // ---- sincronização: o que desceu, subiu e ficou na fila; 5 ciclos seguidos com erro e coisa esperando = PRESA (erro grave, uma vez)
    gravSync = function (info, desceu, subiu) {
      grava('sync', { e: info.estado, d: desceu || 0, s: subiu || 0, f: info.pend || 0, m: corta(info.msg, 60) });
      if (info.estado === 'erro' && info.pend > 0) R.syncRuim++; else if (info.estado === 'ok') { R.syncRuim = 0; R.syncAvisou = false; }
      if (R.syncRuim >= 5 && !R.syncAvisou) { R.syncAvisou = true; envia('sync', 'sincronização presa: ' + info.pend + ' na fila · ' + limpa(corta(info.msg, 80), segredos()), ''); }
    };
    // ---- erros: tudo vai ao anel; o que quebra o app vai também para a nuvem
    var CE = console.error;
    console.error = function () {
      try { grava('console', { m: corta([].map.call(arguments, function (a) { return a && a.message || String(a); }).join(' '), 200) }); } catch (e) {}
      return CE.apply(console, arguments);
    };
    window.addEventListener('error', function (e) {
      var m = e.message || (e.error && e.error.message), p = e.error && e.error.stack || (e.filename ? e.filename + ':' + e.lineno + ':' + e.colno : '');
      grava('erro', { m: corta(m, 200), p: corta(p, 600) }); envia('erro', m, p);
    });
    window.addEventListener('unhandledrejection', function (e) {
      var r = e.reason, m = 'promessa recusada: ' + (r && r.message || r);
      grava('erro', { m: corta(m, 200), p: corta(r && r.stack, 600) }); envia('erro', m, r && r.stack || '');
    });
    // ---- o aparelho (vai no pacote)
    try { if (navigator.getBattery) navigator.getBattery().then(function (b) { var v = function () { R.bat = !b.charging && b.level < 0.15; }; v(); b.addEventListener('levelchange', v); b.addEventListener('chargingchange', v); }).catch(function () {}); } catch (e) {}
    function aparelho() {
      var c = navigator.connection || {};
      // comodo = de qual cômodo da mesa é este gravador (cada cômodo é o app inteiro, com o SEU anel: o pacote de um nunca traz o do outro)
      return { v: APP_BUILD, canal: CANAL.diagnostico.canal, comodo: CANAL.comodo || '', mem: navigator.deviceMemory || 0, net: navigator.onLine === false ? 'sem' : (c.effectiveType || 'sim'), bat: R.bat ? 'baixa' : 'ok', tela: innerWidth + 'x' + innerHeight };
    }
    // o pacote dos últimos minutos: o aparelho + o anel limpo (a privacidade na saída), cortando até caber (o rotineiro sai primeiro)
    function pacote() {
      var sg = segredos(), a = ANEL.map(function (o) {
        var x = Object.assign({}, o);
        if (x.m) x.m = limpa(x.m, sg);
        if (x.p) x.p = limpaPilha(x.p, sg);
        return x;
      }), txt;
      for (;;) { txt = JSON.stringify({ aparelho: aparelho(), agora: Date.now(), anel: a }); if (txt.length <= 30000 || !a.length) return txt; solta(a, Math.ceil(a.length / 10)); }
    }
    relPacote = pacote;
    // até 20 por hora (o número 0–19 do id, contado no aparelho)
    function vaga(uid, h) {
      var c = le('lf_rel_hora') || {};
      if (c.h !== h) c = { h: h, n: 0 };
      if (c.n > 19) return null;
      var id = uid + '_' + h + '_' + c.n;
      c.n++; guarda('lf_rel_hora', c);
      return id;
    }
    function commit(c, w) {
      return REL_FETCH('https://firestore.googleapis.com/v1/projects/' + P + '/databases/(default)/documents:commit', {
        method: 'POST', headers: { 'Content-Type': 'application/json', Authorization: 'Bearer ' + c.tok }, body: JSON.stringify({ writes: [w] })
      });
    }
    // o CASO = o tipo + a mensagem + o começo da pilha: o mesmo caso na mesma hora só SOMA (vezes + 1 no documento que já foi)
    function envia(tipo, erro, pilha) {
      if (tipo === 'erro') { var sg = segredos(); erro = limpa(erro, sg); pilha = limpaPilha(pilha, sg); }   // a privacidade na saída (a travada é só técnica)
      var msg = corta(erro || 'erro sem mensagem', 500), h = Math.floor(Date.now() / 3600000);
      var chave = tipo + '|' + msg + '|' + String(pilha || '').split('\n').slice(0, 2).join(' ');
      if (R.casos.h !== h) R.casos = { h: h };
      var ja = R.casos[chave], meu = null;
      if (!ja) R.casos[chave] = new Promise(function (res) { meu = res; });
      var doc = 'projects/' + P + '/databases/(default)/documents/relatorios/';
      var tela = corta((S.view || '') + (S.nvP && S.nvP.length ? ' · ' + S.nvP[S.nvP.length - 1] : ''), 60), acao = R.acao, pac = ja ? '' : pacote();
      R.fila = R.fila.then(function () {
        return relConta().then(function (c) {
          if (ja) return ja.then(function (id) {
            if (id) return commit(c, { update: { name: doc + id, fields: {} }, updateMask: { fieldPaths: [] }, currentDocument: { exists: true }, updateTransforms: [{ fieldPath: 'vezes', increment: { integerValue: '1' } }] });
          });
          var id = vaga(c.uid, h); meu(id);
          if (!id) return;
          var s = function (v) { return { stringValue: v }; };
          return commit(c, {
            update: { name: doc + id, fields: { canal: s(CANAL.diagnostico.canal), v: s(corta(APP_BUILD, 20)), tipo: s(tipo), tela: s(tela), acao: s(acao), erro: s(msg), pilha: s(corta(pilha, 4000)), aparelho: s(corta(navigator.userAgent, 120)), registro: s(pac), vezes: { integerValue: '1' }, foto: { booleanValue: false } } },
            currentDocument: { exists: false },
            updateTransforms: [{ fieldPath: 'ts', setToServerValue: 'REQUEST_TIME' }]
          });
        });
      }).catch(function () { if (meu) meu(null); }); // o gravador nunca derruba o app
    }
    if (/#test/.test(location.hash)) window.__rel = { envia: envia, anel: function () { return ANEL.slice(); }, pacote: pacote, travou: travou, sync: function (i, d, s) { gravSync(i, d, s); } };
  }
  relLiga();
