  // ===== RELATÓRIO DE ERRO do "LaFouch Teste" (28/11, canal de teste fatia 4; nuvem: docs/NUVEM-COMO-FUNCIONA.md) =====
  // Só no app de teste (CANAL.relatorio, src/nucleo/canal.js): todo erro do app (error, unhandledrejection) vira um documento em
  // relatorios/ da nuvem de teste (CANAL.nuvem) — versão, tela, último toque, mensagem, pilha e aparelho; a hora é a do servidor.
  // As sessões leem com `python3 tools/relatorios.py`. O app oficial nunca liga isto (nada sai do celular do dono).
  // Regras da nuvem (firestore.teste.rules): só cria, com login anônimo; id <uid>_<hora>_<0-19> → no máximo 20 por hora.
  // Foto da tela: ainda não (o campo foto vai false) — o app não tem como fotografar a própria tela sem um plugin.
  // o login anônimo do aparelho no projeto de teste (CANAL.nuvem), guardado no aparelho e renovado sozinho — UM lugar só:
  // o relatório de erro e o teste ao vivo (src/nucleo/teste-ao-vivo.js) entram com a mesma conta
  // UM lugar só para "o que deu errado com a nuvem de teste" (regra 17: estados honestos): sem rede de verdade × a nuvem recusou.
  // relResposta: a resposta da nuvem → o JSON, ou um erro com .recusa = { codigo: 400, motivo: 'ADMIN_ONLY_OPERATION' }
  function relResposta(r) {
    return r.json().catch(function () { return {}; }).then(function (j) {
      if (r.ok) return j;
      var m = j && j.error && (j.error.message || j.error.status) || j && j.motivo || ('HTTP ' + r.status);
      var e = new Error(String(m)); e.recusa = { codigo: r.status, motivo: String(m).split(':')[0].trim().slice(0, 60) }; throw e;
    });
  }
  // a frase que o dono vê (e manda à ESBOCO): sem rede → "Sem internet…"; recusa → "A nuvem de teste recusou: <motivo> (<código>)"
  function relMotivo(e, oQue) {
    if (e && e.recusa) return 'A nuvem de teste recusou: ' + e.recusa.motivo + ' (' + e.recusa.codigo + ').';
    return 'Sem internet: ' + oQue + '. Tente de novo.';
  }
  function relConta() {
    var K = CANAL.nuvem.k;
    var le = function (k) { try { return JSON.parse(localStorage.getItem(k) || 'null'); } catch (e) { return null; } };
    var c = le('lf_rel_conta');
    if (c && c.tok && c.exp > Date.now() + 60000) return Promise.resolve(c);
    var url = c && c.rt ? 'https://securetoken.googleapis.com/v1/token?key=' + K : 'https://identitytoolkit.googleapis.com/v1/accounts:signUp?key=' + K;
    var corpo = c && c.rt ? 'grant_type=refresh_token&refresh_token=' + encodeURIComponent(c.rt) : JSON.stringify({ returnSecureToken: true });
    return fetch(url, { method: 'POST', headers: { 'Content-Type': c && c.rt ? 'application/x-www-form-urlencoded' : 'application/json' }, body: corpo })
      .then(relResposta)
      .then(function (j) {
        var n = { uid: j.localId || j.user_id, tok: j.idToken || j.id_token, rt: j.refreshToken || j.refresh_token, exp: Date.now() + (+(j.expiresIn || j.expires_in) || 3600) * 1000 };
        if (!n.uid || !n.tok) throw new Error('sem login');
        try { localStorage.setItem('lf_rel_conta', JSON.stringify(n)); } catch (e) {}
        return n;
      });
  }
  function relLiga() {
    if (!CANAL.relatorio) return;
    var R = { acao: '', ult: '', ultT: 0, fila: Promise.resolve() };
    var P = CANAL.nuvem.p;
    var corta = function (t, n) { t = String(t == null ? '' : t); return t.length > n ? t.slice(0, n) : t; };
    var le = function (k) { try { return JSON.parse(localStorage.getItem(k) || 'null'); } catch (e) { return null; } };
    var grava = function (k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) {} };
    // o último toque (para saber "o que o dono fez" antes do erro)
    document.addEventListener('click', function (e) {
      var a = e.target && e.target.closest && e.target.closest('[data-act],button,a');
      if (a) R.acao = corta((a.getAttribute('data-act') || '') + ' ' + (a.textContent || '').trim().replace(/\s+/g, ' '), 80).trim();
    }, true);
    // até 20 por hora (o número 0–19 do id, contado no aparelho)
    function vaga(uid) {
      var h = Math.floor(Date.now() / 3600000), c = le('lf_rel_hora') || {};
      if (c.h !== h) c = { h: h, n: 0 };
      if (c.n > 19) return null;
      var id = uid + '_' + h + '_' + c.n;
      c.n++; grava('lf_rel_hora', c);
      return id;
    }
    function envia(erro, pilha) {
      var msg = corta(erro || 'erro sem mensagem', 500);
      if (msg === R.ult && Date.now() - R.ultT < 60000) return; // o mesmo erro repetido em seguida conta uma vez
      R.ult = msg; R.ultT = Date.now();
      var tela = corta((S.view || '') + (S.nvP && S.nvP.length ? ' · ' + S.nvP[S.nvP.length - 1] : ''), 60);
      R.fila = R.fila.then(function () {
        return relConta().then(function (c) {
          var id = vaga(c.uid);
          if (!id) return;
          var s = function (v) { return { stringValue: v }; };
          var doc = 'projects/' + P + '/databases/(default)/documents/relatorios/' + id;
          return fetch('https://firestore.googleapis.com/v1/projects/' + P + '/databases/(default)/documents:commit', {
            method: 'POST', headers: { 'Content-Type': 'application/json', Authorization: 'Bearer ' + c.tok },
            body: JSON.stringify({ writes: [{
              update: { name: doc, fields: { canal: s('teste'), v: s(corta(APP_BUILD, 20)), tela: s(tela), acao: s(R.acao), erro: s(msg), pilha: s(corta(pilha, 4000)), aparelho: s(corta(navigator.userAgent, 120)), foto: { booleanValue: false } } },
              currentDocument: { exists: false },
              updateTransforms: [{ fieldPath: 'ts', setToServerValue: 'REQUEST_TIME' }]
            }] })
          });
        });
      }).catch(function () {}); // o relatório nunca derruba o app
    }
    window.addEventListener('error', function (e) { envia(e.message || (e.error && e.error.message), e.error && e.error.stack || (e.filename ? e.filename + ':' + e.lineno + ':' + e.colno : '')); });
    window.addEventListener('unhandledrejection', function (e) { var r = e.reason; envia('promessa recusada: ' + (r && r.message || r), r && r.stack || ''); });
    if (/#test/.test(location.hash)) window.__rel = { envia: envia };
  }
  relLiga();
