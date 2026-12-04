  // ===== VOZ DOS ROBÔS (dono 03/12 23:05 + 04/12 00:08–00:12): a ferramenta de voz na CENTRAL STELLA › Máquinas =====
  // O motor é o PC do dono (o plantão: o Qwen clona a voz do robô em várias tomadas e a RÉGUA escolhe; ninguém corrige à mão).
  // Esta tela só PEDE e MOSTRA, pela CAIXA NA NUVEM de testes (caixa/{id}: o pedido, o estado e o resultado; o áudio no Storage):
  //   Gerar  → pedido {setor:'voz', gera:{frase, robo}} · o plantão grava, mede e devolve {audio, natural, problemas[], palavras[]}
  //   Ensinar → pedido {setor:'voz', ensina:{caixa, fala:'bom'|'ruim', palavras[], motivo}} · a ferramenta reaprende (regua/aprende.py)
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
        [['bom', 'Boa'], ['ruim', 'Robótica']].map(function (x) { return '<button type="button" class="seg' + (v.fala === x[0] ? ' on' : '') + '" role="tab" aria-selected="' + (v.fala === x[0]) + '" data-act="vozFala" data-id="' + x[0] + '">' + x[1] + '</button>'; }).join('') + '</div>';
      if (v.fala === 'ruim') {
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
    ACT.vozFala = function (k) { vozS().fala = k === 'ruim' ? 'ruim' : 'bom'; if (vozS().fala === 'bom') vozS().ruins = []; render(); };
    ACT.vozPal = function (p) { var L = vozS().ruins, i = L.indexOf(p); if (i >= 0) L.splice(i, 1); else L.push(p); render(); };
    ACT.vozGera = function () {
      var f = (vozS().frase || '').trim(); if (!f) return lfToast('Escreva a frase primeiro', 'atencao');
      vozS().estado = 'gerando'; vozS().res = null; vozS().fala = ''; vozS().ruins = []; vozS().motivo = ''; render();
      vozCaixa({ setor: 'voz', gera: { frase: f, robo: vozS().robo } });
    };
    ACT.vozEnsina = function () {
      var v = vozS(); if (!v.res || !v.fala) return;
      vozCaixa({ setor: 'voz', ensina: { caixa: v.res.caixa, fala: v.fala, palavras: v.ruins.slice(), motivo: v.motivo } });
      lfToast('Ensinado: a ferramenta reaprende no PC', 'ok'); v.fala = ''; v.ruins = []; v.motivo = ''; render();
    };
    ACT.vozToca = function () { if (vozS().res && vozS().res.audio) { try { new Audio(vozS().res.audio).play(); } catch (e) {} } };
    document.addEventListener('input', function (e) { var k = e.target && e.target.getAttribute && e.target.getAttribute('data-voz'); if (k) vozS()[k] = e.target.value; });
  });
  // A CAIXA NA NUVEM (aprovada 02/12 00:59; as regras são da NUVEM): o pedido entra em caixa/{id}; o plantão do PC pega, faz e escreve o
  // resultado no mesmo documento. Enquanto a caixa não existe, o pedido falha com o aviso de sempre e nada se perde da tela.
  function vozCaixa(p) {
    if (typeof CANAL === 'undefined' || !CANAL.nuvem || !CANAL.nuvem.caixa) { vozS().estado = 'livre'; render(); return lfToast('A caixa na nuvem ainda não existe: use o VOZ.bat no PC', 'atencao'); }
    return CANAL.nuvem.caixa(p).then(function (res) { if (p.gera) { vozS().estado = 'livre'; vozS().res = res; render(); } })
      .catch(function () { vozS().estado = 'livre'; render(); lfToast('O pedido não chegou ao PC', 'erro'); });
  }
  if (/#test/.test(location.hash)) window.__vozEsboco = function (o) { Object.assign(vozS(), o); render(); };
