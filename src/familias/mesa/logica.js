  // ===== Mesa da S.T.E.L.L.A + escritório de cada robô (112a, aprovado pelo dono 29/11 20:11; work/argus/esbocos/mesa-112a) =====
  // As PENDÊNCIAS moram na Mesa (tela `mesa`, título "Stella"): os seis da colmeia em volta da mesa, cada um com os assuntos dele.
  // O sino ficou só com o que aconteceu (src/89-notificacoes.js). A lista é UMA (notifAgora); cada aviso já nasce dizendo de quem é
  // (campo `robo`). Tocar num retrato = o ESCRITÓRIO dele (tela `robo`, lugar ›, "‹ Stella" pela família Voltar).
  // A conversa, as cenas, as lições e a voz são a 112b: só quando a S.T.E.L.L.A virar IA — nada disso aparece antes.
  // Uma regra para os seis: [id, nome, papel, ângulo na mesa (graus; -90 = cabeceira, 90 = ao pé, do lado do dono)].
  var MESA = [
    ['argus', 'Argus', 'confere cada versão', -90],
    ['titan', 'Titan', 'preços e contas', 210],
    ['semp', 'Semp', 'marketing', 150],
    ['luna', 'Lulinet', 'loja e clientes', 330],
    ['mochi', 'Laulinet', 'teste de leitura', 30],
    ['elia', 'Elia', 'só sua', 90]
  ];
  var MESA_ORDEM = ['titan', 'semp', 'luna', 'mochi', 'argus', 'elia']; // ordem das pendências em "Todas as pendências"
  function mesaRobo(k) { return MESA.filter(function (r) { return r[0] === k; })[0]; }
  function mesaFoto(k) { return 'stella/' + k + '.jpg'; } // retratos aprovados (29/11 18:39), 216 px em www/stella/
  // o que o Argus tem para a mesa hoje: só dado de verdade do app (nada inventado)
  function mesaExtra(k) {
    if (k === 'argus') return [{ t: 'No seu celular · ' + APP_NOME + ' (' + APP_BUILD + ')', s: 'a próxima versão só chega com o selo do Argus', c: 'var(--accent-fg)', act: 'view', id: 'ajustes', robo: 'argus' }];
    return [];
  }
  // as pendências de cada um: o urgente primeiro
  function itensMesa() {
    var it = notifAgora().filter(function (i) { return !i.aviso; }), por = {};
    MESA.forEach(function (r) {
      por[r[0]] = it.filter(function (i) { return i.robo === r[0]; }).sort(function (a, b) { return (b.urg ? 1 : 0) - (a.urg ? 1 : 0); }).concat(mesaExtra(r[0]));
    });
    return por;
  }
  ACT.msVer = function (k) {
    if (!mesaRobo(k)) return;
    S.rbK = k;
    return ACT.view('robo');
  };
