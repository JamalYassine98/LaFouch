  // ===== CENTRAL STELLA › MÁQUINAS (aprovado 03/12: central-pc/app/esboco_central_stella.jpg; dados = FATIA2-MAQUINAS.md) =====
  // De cima para baixo: as FERRAMENTAS DA STELLA (Vozes, dono 04/12 00:18: "não do Argus, e sim DOS ROBÔS, da STELLA") · os RETRATOS dos
  // seis com a bolinha (verde trabalhando bem · amarelo atenção · cinza sem notícia) · o PAINEL do escolhido (o que faz e onde; saúde e
  // pausar) · AGORA (o "fazendo" do PC) · ÚLTIMOS ESTUDOS (stella/estudos, etiqueta PC|Nuvem). Os dados chegam pela central da Stella
  // (S.maq = {pc:{vivo, fazendo, pausado}, estudos:[{robo, o_que, onde, estado, resumo}]}); sem notícia, cada parte diz isso.
  var MAQ_ORDEM = ['semp', 'titan', 'elia', 'lulinet', 'laulinet', 'argus'];
  function maqIco(d) { return '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">' + d + '</svg>'; }
  var MAQ_ONDA = maqIco('<path d="M4 10v4M8 7v10M12 4v16M16 7v10M20 10v4"/>'), MAQ_PULSO = maqIco('<path d="M3 12h4l2-5 4 10 2-5h6"/>'), MAQ_PAUSA = maqIco('<path d="M9 6v12M15 6v12"/>');
  function maqNome(k) { var r = MESA.filter(function (x) { return x[0] === k; })[0]; return r ? r[1] : k; }
  function maqRetratos(ativo, act) {   // os seis em fila (a mesma fila na Máquinas e na Vozes)
    var M = S.maq || {}, est = M.estado || {};
    return '<div class="mqRet" role="tablist">' + MAQ_ORDEM.map(function (k) {
      var e = est[k] || 'fora', on = ativo === k;
      return '<button type="button" class="mqR' + (on ? ' on' : '') + '" role="tab" aria-selected="' + on + '" data-act="' + act + '" data-id="' + k + '"><span class="mqF"><img src="' + FOTO[k] + '" alt=""><i class="mqB ' + e + '"></i></span><span>' + maqNome(k) + '</span></button>';
    }).join('') + '</div>';
  }
  function renderMaquinas() {
    var M = S.maq || {}, k = S.maqRobo || 'argus', est = (M.estudos || []).filter(function (x) { return x.robo === k; }), pc = M.pc || null;
    var fz = pc && pc.fazendo && pc.fazendo.robo === k ? pc.fazendo : null;
    var h = '<div class="lbl">Ferramentas da Stella</div><section class="nvLista"><button type="button" class="vzLinha" data-act="vozAbre"><span class="vzIc">' + MAQ_ONDA + '</span>' +
      '<span class="vzTx"><b>Vozes</b><small>gerar e ensinar a voz de cada robô</small></span><span class="vzSeta" aria-hidden="true">›</span></button></section>';
    h += '<div class="lbl">Robôs</div>' + maqRetratos(k, 'maqRobo');
    h += '<div class="mqPainel"><div><b>' + maqNome(k) + ' · ' + (fz ? 'estudando no PC' : pc ? 'parado' : 'sem notícia') + '</b><small>' + (fz ? esc(fz.o_que) + ' · desde ' + esc(fz.desde) : pc ? 'nada agora' : 'o plantão do PC ainda não contou') + '</small></div>' +
      '<button type="button" class="mqBt" data-act="maqSaude" aria-label="Saúde"' + (pc ? '' : ' disabled') + '>' + MAQ_PULSO + '</button><button type="button" class="mqBt" data-act="maqPausa" aria-label="Pausar"' + (pc ? '' : ' disabled') + '>' + MAQ_PAUSA + '</button></div>';
    if (fz) h += '<div class="lbl">Agora</div><div class="mqAgora">' + esc(fz.o_que) + '</div>';
    h += '<div class="lbl">Últimos estudos</div>' + (est.length ? '<section class="nvLista">' + est.map(function (x) {
      return '<div class="mqEst"><span class="mqEo">' + esc(x.o_que) + '</span><span class="mqOnde">' + (x.onde === 'nuvem' ? 'Nuvem' : 'PC') + '</span><span class="mqEe ' + (x.estado === 'pronto' ? '' : 'at') + '">' + esc(x.resumo || x.estado) + '</span></div>';
    }).join('') + '</section>' : '<p class="mqVz">Nenhum estudo de ' + maqNome(k) + ' ainda.</p>');
    return h;
  }
  document.addEventListener('DOMContentLoaded', function () {
    ACT.maqRobo = function (k) { S.maqRobo = k; render(); };
    ACT.maqSaude = function () { lfToast('A saúde chega com a central da Stella', 'atencao'); };
    ACT.maqPausa = function () { lfToast('Pausar chega com a central da Stella', 'atencao'); };
  });
  if (/#test/.test(location.hash)) window.__maqEsboco = function (o) { S.maq = o; render(); };
