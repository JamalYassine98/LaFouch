  // A SALA DO ARGUS · PARTE 2, AO VIVO (dono 03/12 14:37–15:17; caminho da NUVEM, ramo nuvem/argus-vivo): enquanto a sala ou a
  // câmera estão abertas, o app lê a rodada do Argus a cada 2 s — Firestore stellaArgus/{app|site|cam} (um documento por frente,
  // sempre substituído) — e as fotos de cada olho no Storage stellaArgus/{que}/{n}-agora.jpg e {n}-aprovado.jpg. Só existe no
  // LaFouch Teste (CANAL.nuvem = a nuvem de testes) e só o dono lê (o login dele em Ajustes › Cópias e nuvem). Nada é inventado: sem
  // rodada, a sala diz que não há conferência; sem login, diz como entrar. O mesmo caminho da nuvem do app (97-nuvem: nvApi, nvToken).
  var SA_FRENTES = ['app', 'site', 'cam'], SA_VIVO = { t: 0, docs: {}, fotos: {}, erro: '' }, SA_BUCKET = CANAL.nuvem.balde;   // o Storage do projeto que o canal escolheu (src/nucleo/canal.js)
  // o valor do Firestore (REST) → o valor do JavaScript
  function fsV(v) {
    if (!v) return null;
    if ('stringValue' in v) return v.stringValue;
    if ('integerValue' in v) return +v.integerValue;
    if ('doubleValue' in v) return +v.doubleValue;
    if ('booleanValue' in v) return !!v.booleanValue;
    if ('timestampValue' in v) return Date.parse(v.timestampValue);
    if ('mapValue' in v) return fsMapa(v.mapValue.fields);
    if ('arrayValue' in v) return (v.arrayValue.values || []).map(fsV);
    return null;
  }
  function fsMapa(f) { var o = {}; Object.keys(f || {}).forEach(function (k) { o[k] = fsV(f[k]); }); return o; }
  function saAberta() { return S.view === 'argus' || S.view === 'argcam' || S.view === 'argfotos' || S.view === 'argpend'; }
  // a frente que a sala mostra: a que está rodando agora; se nenhuma roda, a última que terminou
  function saEscolhe() {
    var L = SA_FRENTES.map(function (k) { return SA_VIVO.docs[k]; }).filter(Boolean);
    var vivas = L.filter(function (r) { return !r.selo && r.feitas < r.total; });
    return (vivas.length ? vivas : L).sort(function (a, b) { return (b.quando || 0) - (a.quando || 0); })[0] || null;
  }
  function saLe() {
    if (!saAberta() || !CANAL_NUVEM_TESTE || !S.nuvem.rt) return Promise.resolve();
    if (Date.now() - (SA_VIVO.tPC || 0) > 30000) {   // o que cada olho faz no PC (o olho–PC, aprovado 08/12): o PC conta em stellaMaquinas/pc
      SA_VIVO.tPC = Date.now();
      nvApi('GET', 'stellaMaquinas/pc').then(function (j) {
        var o = (fsMapa(j.fields) || {}).olhos || {}, antes = JSON.stringify(S.olhosPC || {});
        S.olhosPC = o; if (JSON.stringify(o) !== antes) { cmdSegue(); if (saAberta()) render(); }   // a obra de quem implementa abre/anda/fecha o cômodo dela
      }, function () {});
    }
    return Promise.all(SA_FRENTES.map(function (k) {
      return nvApi('GET', 'stellaArgus/' + k).then(function (j) { SA_VIVO.docs[k] = fsMapa(j.fields); }, function (e) { if (e && e.status === 404) delete SA_VIVO.docs[k]; else throw e; });
    })).then(function () {
      SA_VIVO.erro = '';
      var r = saEscolhe(), antes = JSON.stringify(S.argusRodada || null);
      S.argusRodada = r;
      if (JSON.stringify(r) !== antes) { saFotos(r); if (saAberta()) render(); }
    }, function () { SA_VIVO.erro = 'sem-nuvem'; });
  }
  // as fotos vêm com o login do dono (Storage do teste); cada caminho é baixado uma vez por versão da rodada (feitas + avisos)
  function saFoto(caminho, versao) {
    var k = caminho + '#' + versao, f = SA_VIVO.fotos[caminho];
    if (f && f.k === k) return;
    SA_VIVO.fotos[caminho] = { k: k, url: f ? f.url : '' };
    nvToken().then(function (t) {
      return fetch('https://firebasestorage.googleapis.com/v0/b/' + SA_BUCKET + '/o/' + encodeURIComponent(caminho) + '?alt=media', { headers: { Authorization: 'Firebase ' + t } });
    }).then(function (r) { if (!r.ok) throw new Error('http ' + r.status); return r.blob(); }).then(function (b) {
      var velho = SA_VIVO.fotos[caminho] && SA_VIVO.fotos[caminho].url;
      SA_VIVO.fotos[caminho] = { k: k, url: URL.createObjectURL(b) };
      if (velho) URL.revokeObjectURL(velho);
      if (saAberta()) render();
    }).catch(function () {});
  }
  // fotos dos esboços e provas (só com #test, como o __reuEsboco): a rodada e as fotos de cada olho vêm do roteiro, não da nuvem
  if (/#test/.test(location.hash)) window.__olhosPC = function (o) { S.olhosPC = o; cmdSegue(); render(); };   // o andamento do PC, nas fotos e provas
  if (/#test/.test(location.hash)) window.__saEsboco = function (r, fotos) { S.argusRodada = r; Object.keys(fotos || {}).forEach(function (k) { SA_VIVO.fotos[k] = { k: 'esboco', url: fotos[k] }; }); render(); };
  function saFotos(r) {
    if (!r) return;
    var v = r.rodada + ':' + r.feitas + ':' + r.avisos;
    (r.olhos || []).forEach(function (o) { if (o.tela) saFoto('stellaArgus/' + r.que + '/' + o.n + '-agora.jpg', v); });
    if (r.aviso && r.aviso.fotos) { saFoto(r.aviso.fotos.agora, v); saFoto(r.aviso.fotos.aprovado, v); }
  }
  function saUrl(caminho) { var f = SA_VIVO.fotos[caminho]; return f && f.url || ''; }
  function saFotoOlho(n) { var r = saRodada(); return r ? saUrl('stellaArgus/' + r.que + '/' + n + '-agora.jpg') : ''; }
  // ler a cada 2 s só com a sala aberta (AO_ABRIR liga, AO_SAIR desliga quando sai das três telas da sala)
  function saLiga() { if (!SA_VIVO.t) { SA_VIVO.t = setInterval(saLe, 2000); saLe(); } }
  function saDesliga() { if (SA_VIVO.t && !saAberta()) { clearInterval(SA_VIVO.t); SA_VIVO.t = 0; } }
  ['argus', 'argcam', 'argfotos', 'argpend'].forEach(function (v) { AO_ABRIR[v] = saLiga; AO_SAIR[v] = function () { setTimeout(saDesliga, 0); }; });
  // o que a sala diz quando não há rodada para mostrar (sempre a verdade)
  function saSemRodada() {
    if (!CANAL_NUVEM_TESTE) return 'o ao vivo do Argus é só do LaFouch Teste';
    if (!S.nuvem.rt) return 'entre na nuvem em Ajustes para ver o Argus';
    if (SA_VIVO.erro) return 'sem notícia da nuvem agora';
    return 'nenhuma conferência agora';
  }
