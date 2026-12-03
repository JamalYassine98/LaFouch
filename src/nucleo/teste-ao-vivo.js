  // ===== TESTE AO VIVO NO CELULAR (esboço ESBOCO 30/11, Fila 123; conceito work/s429/teste-ao-vivo/CONCEITO.md) =====
  // SÓ no "LaFouch Teste" (CANAL.aoVivo, decidido no src/nucleo/canal.js): o oficial nunca mostra a linha nem liga a sala.
  // O dono toca em Ajustes › "Testar com o Claude": nasce um código de 6 números que vale 1 hora; ele manda o código na conversa,
  // a sessão entra na SALA da nuvem de teste com ele e manda roteiros; o app executa e devolve só o resumo e a foto do que deu
  // diferente. Um estado só (TV), uma janela só e a MESMA faixa do canal ("TESTE · vNNN") mostrando o que está acontecendo.
  // Esboço: a sala (NUVEM) e o condutor dos roteiros (Argus) ainda não existem — os estados são mostrados para o dono ver.
  var TV = { estado: 'desligado', codigo: '', vence: 0, passo: 0, total: 0, agora: '', difs: 0 }; // desligado · esperando · testando · terminado
  var TV_HORA = 3600000;
  function tvLigado() { return typeof CANAL !== 'undefined' && CANAL.aoVivo === true; }
  function tvMin() { return Math.max(0, Math.ceil((TV.vence - Date.now()) / 60000)); }
  function tvCodigo() { // 6 números de verdade aleatórios (o código é a chave da sala: nunca Math.random)
    var a = new Uint32Array(1); crypto.getRandomValues(a); return ('00000' + (a[0] % 1000000)).slice(-6);
  }
  function tvResumo() { // o resumo da linha em Ajustes
    if (TV.estado === 'esperando') return 'Código · ' + tvMin() + ' min';
    if (TV.estado === 'testando') return 'Testando · ' + TV.passo + ' de ' + TV.total;
    if (TV.estado === 'terminado') return TV.difs ? TV.difs + (TV.difs === 1 ? ' diferença' : ' diferenças') : 'Tudo igual';
    return 'Desligado';
  }
  function tvCorpo() {
    var cod = TV.codigo.slice(0, 3) + ' ' + TV.codigo.slice(3);
    if (TV.estado === 'esperando') return '<p class="tvTx">Mande este número na conversa com o Claude.</p><div class="tvCod">' + cod + '</div>' +
      '<p class="tvSub">Vale por ' + tvMin() + ' min · só este aparelho de teste</p><div class="tvEst"><i class="tvPt"></i>Esperando a conversa</div>' +
      '<button type="button" class="go" data-act="tvNovo">Novo código</button>';
    if (TV.estado === 'testando') return '<div class="tvEst on"><i class="tvPt"></i>O Claude está testando</div>' +
      '<div class="tvCod tvPasso">' + TV.passo + '<small> de ' + TV.total + '</small></div><p class="tvSub">Agora: ' + esc(TV.agora) + '</p>' +
      '<button type="button" class="go pri" data-act="tvParar">Parar o teste</button>';
    return '<div class="tvEst fim"><i class="tvPt"></i>Teste terminado</div><p class="tvTx">' +
      (TV.difs ? TV.difs + (TV.difs === 1 ? ' diferença foi' : ' diferenças foram') + ' para a conversa, com a foto.' : 'Tudo igual ao aprovado.') + '</p>' +
      '<button type="button" class="go pri" data-act="tvNovo">Novo teste</button>';
  }
  var tvJn = null;
  function tvJanela() {
    if (tvJn) { tvJn.corpo.innerHTML = tvCorpo(); return; }
    tvJn = lfJanela({ titulo: 'Testar com o Claude', cls: 'tvJn', monta: function (c) { c.innerHTML = tvCorpo(); }, aoFechar: function () { tvJn = null; } });
  }
  // a MESMA faixa do canal (canal.js) diz o que está acontecendo; tocar nela, durante o teste, abre a janela (para parar)
  function tvFaixa() {
    var f = document.getElementById('canalFaixa'); if (!f) return;
    var b = 'TESTE · v' + APP_BUILD;
    f.textContent = TV.estado === 'testando' ? b + ' · CLAUDE TESTANDO ' + TV.passo + '/' + TV.total : TV.estado === 'terminado' ? b + ' · TESTE TERMINADO' : b;
    f.classList.toggle('tvOn', TV.estado === 'testando'); f.classList.toggle('tvFim', TV.estado === 'terminado');
    f.setAttribute('aria-hidden', TV.estado === 'testando' ? 'false' : 'true');
    if (TV.estado === 'testando') { f.setAttribute('role', 'button'); f.setAttribute('data-act', 'tvTeste'); } else { f.removeAttribute('role'); f.removeAttribute('data-act'); }
  }
  function tvMuda(e) { Object.assign(TV, e); tvFaixa(); if (tvJn) tvJanela(); if (S.view === 'ajustes' && typeof renderAjustes === 'function') renderAjustes(); }
  document.addEventListener('DOMContentLoaded', function () {
    if (!tvLigado()) return;
    ACT.tvTeste = function () { if (TV.estado === 'desligado' || TV.estado === 'terminado' || tvMin() === 0) tvMuda({ estado: 'esperando', codigo: tvCodigo(), vence: Date.now() + TV_HORA }); tvJanela(); };
    ACT.tvNovo = function () { tvMuda({ estado: 'esperando', codigo: tvCodigo(), vence: Date.now() + TV_HORA, passo: 0, total: 0, difs: 0 }); };
    ACT.tvParar = function () { tvMuda({ estado: 'terminado' }); }; // (NUVEM) a sala recebe "parar" e a sessão para no passo em que está
    window.__tvEsboco = tvMuda; // só no esboço: o fotógrafo mostra cada estado
  });
