  // ===== A MESA DO LABORATÓRIO (só no LaFouch Teste) — UMA REUNIÃO SÓ (dono 08/12: "vocês sessões ficarão como parte do Argus, serão
  // os olhos dele, então vocês irão ficar no escritório dele" · "eu posso falar com vocês no escritório particular e também na sala de
  // reunião da Stella"). A tela "Reunião" saiu; as partes dela foram reaproveitadas:
  //   · (12/12 19:55, A MESA DENTRO DO ARGUS: a sala de reunião saiu da Stella — a mesa abre pelo pedido no chat, reuChamaNaTela; os
  //     esboços para aprovar estão nas Pendências do Argus, reuEsbocos);
  //   · o ESCRITÓRIO do Argus (89a): cada um dos 8 olhos é uma sessão; na mesa, o olho mostra a tela DELA ao vivo (reuOlho).
  // Quem está na mesa vem da SALA do teste ao vivo (o código do dono, 1 h): cada sessão que entrou pela porta salaEntra é uma cadeira;
  // a câmera é o CÔMODO dela ao vivo (src/nucleo/comodos.js — a reunião nova, Fila 144). O Argus tem cadeira fixa. Tocar numa câmera =
  // a visita (o cômodo dela na tela inteira).
  // Os esboços: abrir um = o Teste vai para a cópia montável (MODO ESBOÇO). O oficial nunca mostra nada disto (CANAL.aoVivo).
  // as cadeiras = o Argus + os olhos que a porta da sala aceita (a mesma lista do functions/sala.js; RETRATOS = a PLANTAS, o conferente)
  // + o CLAUDINHO (dono 15/12 03:58): a sessão do Claude de fora, a única com chave, na cadeira DELA — antes ela entrava como TRACO e
  // ocupava a do olho Traço ("tecnicamente traço é o Argus, você não é ele")
  var REU_CADEIRAS = ['ARGUS'].concat(saDaMesa(), ['CLAUDINHO']).map(function (id) { return [id, olhoNome(id)]; });   // o nome que se vê vem de um lugar só (SA_NOMES, 89a)
  var REU = { sala: null, lista: null, aberto: null };
  var REU_CHAMAVEIS = REU_CADEIRAS.map(function (c) { return c[0]; });   // quem pode ser chamado à mesa   // sala = { quem: { OBRA: { faz, tela, foto } } } (da nuvem de testes)
  function reuTeste() { return typeof CANAL === 'object' && CANAL.aoVivo === true; }
  // A MESA VIVA vem da sala do laboratório (a mesma que a conversa usa): aberta = o código vale (esperando ou testando); na mesa =
  // quem entrou pela porta (TV.sessoes); chamados = quem o dono marcou ao abrir (S.reuChama); a tela de cada um = a do cômodo dele.
  // Fora do aparelho real, as fotos dos esboços põem a mesa inteira por __reuEsboco.
  function reuSala() {
    if (REU.esboco) return REU.esboco;
    if (typeof TV !== 'object' || !TV.codigo || (TV.estado !== 'esperando' && TV.estado !== 'testando')) return null;
    var quem = {};
    (TV.sessoes || []).forEach(function (s) { quem[s] = { tela: cmdTela(s) }; });
    return { quem: quem, chama: S.reuChama || [] };
  }
  // a fala de cada um vira BALÃO em cima da câmera dele (como os robôs na Mesa da Stella); fica até a próxima fala dele
  function reuFala(ses, texto) {
    if (ses === null) { if (REU.fala && Object.keys(REU.fala).length) { REU.fala = {}; render(); } return true; }   // o dono falou: os balões saem
    if (!(S.view === 'mesa' || S.view === 'argus' || (S.view === 'reucam' && S.reuVez === ses)) || !REU.sala || !(REU.sala.quem || {})[ses]) return false;   // sem a câmera dele à vista: a conversa mostra
    REU.fala = REU.fala || {}; if (REU.fala[ses] !== texto) { REU.fala[ses] = texto; render(); } return true;   // só redesenha quando muda
  }
  function reuNaMesa() {   // as cadeiras de quem está na mesa ou foi CHAMADO e ainda vem, na ordem fixa (o Argus primeiro)
    REU.sala = reuSala();
    var q = (REU.sala && REU.sala.quem) || {}, ch = (REU.sala && REU.sala.chama) || [];
    return REU_CADEIRAS.filter(function (c) { return q[c[0]] || ch.indexOf(c[0]) >= 0; }).map(function (c) {
      return q[c[0]] ? Object.assign({ id: c[0], nome: c[1] }, q[c[0]]) : { id: c[0], nome: c[1], vem: true };
    });
  }
  function reuCarrega() {
    if (!reuTeste() || REU.lista) return;
    REU.lista = [];
    fetch(CANAL.atualiza + 'sessoes.json', { cache: 'no-store' }).then(function (r) { return r.ok ? r.json() : null; })
      .then(function (e) { if (e && typeof e === 'object') { REU.ender = e; render(); } }).catch(function () {});
    fetch(CANAL.atualiza + 'esbocos/lista.json', { cache: 'no-store' }).then(function (r) { return r.ok ? r.json() : []; })
      .then(function (l) { REU.lista = Array.isArray(l) ? l : []; render(); }).catch(function () {});
    // o próprio endereço é um esboço? (o GitHub põe esboco.json ao lado do app do esboço)
    fetch('esboco.json', { cache: 'no-store' }).then(function (r) { return r.ok ? r.json() : null; })
      .then(function (e) {
        if (e && e.id) { REU.aberto = e; reuModoEsboco(); return; }
        try { localStorage.removeItem(ESB_VOLTA); } catch (x) {}   // de volta ao Teste: a marca de volta já cumpriu
      }).catch(function () {});
  }
  function reuModoEsboco() {
    var f = $('canalFaixa');
    if (!f) return;
    f.classList.add('esb');
    f.innerHTML = '<span>ESBOÇO · ' + esc(REU.aberto.nome) + '</span><button type="button" data-act="esbDecide" aria-label="Decidir sobre o esboço">Decidir <svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M6 15l6-6 6 6"/></svg></button>';
  }
  // OS ESBOÇOS PARA APROVAR moram nas PENDÊNCIAS do Argus (aprovado 12/12 19:55; dono 19:52: "tecnicamente é uma pendência a ser
  // feita") — a lista e a linha de cada um num lugar só; a mesa não os mostra mais
  function reuEsbocos() { return reuTeste() ? (REU.lista || []) : []; }
  function reuEsbocoLinha(e) {
    return '<button type="button" class="nvL" data-act="esbAbre" data-id="' + esc(e.id) + '"><span class="nvTx"><b>' + esc(e.nome) + '</b><small>' + esc(e.desde + ' · ' + e.onde) + '</small></span><i aria-hidden="true">›</i></button>';
  }
  // A VISITA (aprovada 06/12 19:41; a reunião nova 08/12): o CÔMODO da pessoa na tela inteira (html.visita, emVisita) — a vaga da tela
  // inteira; o cômodo cresce da câmera até ela na curva do app (comodos.js, cmdTroca) e o dedo do dono entra nele. Por cima só o que é
  // do dono: o "‹" da navegação (diz de onde ele veio: "‹ Peças", e o devolve lá), a conversa e a resposta dela em balão.
  function renderReuCam() {
    var el = $('v-reucam');
    if (!el || S.view !== 'reucam') return;
    var p = reuNaMesa().filter(function (x) { return x.id === S.reuVez; })[0] || cmdObraP(S.reuVez);   // na mesa, ou na obra (a câmera de quem implementa)
    var fala = p && REU.fala && REU.fala[p.id], ob = p && p.obra;
    var h = !p ? '<div class="top saCab"><div><h1>Mesa</h1></div></div><div class="note n-ok">saiu da mesa</div>'
      : '<div class="saCam cmdVaga" data-cmd="' + p.id + '" role="img" aria-label="O cômodo de ' + esc(p.nome) + (ob ? ': ' + esc(olhoObraDiz(ob)) : p.tela ? ' · em ' + esc(p.tela) : '') + '"></div>' +
        (ob ? '<p class="obEt"><i></i><b>' + esc(p.nome) + ' · ' + esc(ob.estado === 'construindo' ? 'construindo ' + ob.nome : 'testando') + '</b>' + (ob.estado === 'construindo' ? '<span>passo ' + ob.passo + ' de ' + ob.de + '</span>' : '') + olhoObraLinha(ob) + '</p>' : '') +
        (fala ? '<p class="vsBal"><small>' + esc(p.nome) + '</small>' + esc(String(fala).replace(/```/g, '')) + '</p>' : '');
    if (el._h !== h) { [].slice.call(el.children).forEach(function (x) { if (!x.classList.contains('nvVs')) x.remove(); }); el.insertAdjacentHTML('beforeend', h); el._h = h; }   // o "‹" é da navegação: fica
  }
  AO_ABRIR.reucam = cmdTroca; AO_SAIR.reucam = cmdTroca;   // a visita entra e sai na curva do app
  // A MESA DENTRO DO ARGUS (aprovado 12/12 19:55; work/esbocos/mesa-no-argus): sem cartão "Mesa" e sem "Abrir mesa" — a mesa abre por
  // PEDIDO. O dono pede no chat ("Esboço, vem na minha tela") → o aviso do topo "<quem> · Posso ir até a sua tela? · Pode ›" (o mesmo do
  // 'puxa') → o toque dele abre a sala só com quem foi chamado (o mesmo código e a mesma porta de sempre; a NUVEM só deixa entrar quem
  // está no 'chama') — ou, com a sala já aberta, a lista cresce (o mesmo pedido da porta). As câmeras moram no escritório do Argus.
  function reuChamaNaTela(ses) {
    var nova = ses.filter(function (x) { return REU_CHAMAVEIS.indexOf(x) >= 0; });
    if (!nova.length) return;
    if (TV.codigo && (TV.estado === 'esperando' || TV.estado === 'testando')) {   // a mesa já está aberta: chama mais
      // SÓ NOMES QUE EXISTEM (19/12, achado no celular do dono: "Claudinho vem" dizia "a mesa abriu" e a porta não o deixava entrar): a
      // lista guardada trazia quem foi chamado em mesas ANTIGAS, com os nomes de antes de 16/12 (ESBOCO, APP…); a nuvem recusa o pedido
      // com um nome que não conhece, calada, e o chamado novo nunca chegava
      var ja = (S.reuChama || []).filter(function (m) { return REU_CHAMAVEIS.indexOf(m) >= 0; });
      S.reuChama = ja.concat(nova.filter(function (m) { return ja.indexOf(m) < 0; })); saveSoon();
      tvAvisaArgus(TV.codigo, TV.vence, S.reuChama); render(); return;
    }
    reuAbre(nova);
  }
  function reuAbre(marca) {
    tvNovaSala(marca);   // a lista de chamados nasce com a mesa (tvNovaSala), por qualquer porta que ela abra
    render();
  }
  function reuChamado(id) {   // o texto que o dono cola na conversa da sessão (sem código: a sessão tem a chave dela)
    var c = REU_CADEIRAS.filter(function (x) { return x[0] === id; })[0];
    return 'Mesa aberta — ' + (c ? c[1] : id) + ', entre na mesa.';
  }
  // o endereço mais novo da conversa de cada sessão: a lista que o status monta das assinaturas dos commits (a sessão que renasce
  // assina com o endereço novo no 1º commit — o dono não faz nada). Só endereços da conversa do Claude passam.
  function reuEndereco(id) { var u = REU.ender && REU.ender[id]; return typeof u === 'string' && /^https:\/\/claude\.ai\/code\/session_[A-Za-z0-9]+$/.test(u) ? u : ''; }
  ACT.reuChama = function (id) {
    if (!REU_CADEIRAS.some(function (c) { return c[0] === id; })) return;
    var u = reuEndereco(id);   // sem o endereço dela: a lista de conversas do Claude
    var ok = function () { lfToast(u ? 'Chamado copiado · cole e envie' : 'Chamado copiado · escolha a conversa do ' + id, 'ok'); window.open(u || 'https://claude.ai/code', '_blank'); };
    if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(reuChamado(id)).then(ok, ok); else ok();
  };
  ACT.olhoPC = function () { if (typeof CHAT === 'object' && CHAT) CHAT.abre(true); };   // o olho no PC: o que ele faz aparece na conversa
  ACT.reuCam = function (id) { if (!REU_CADEIRAS.some(function (c) { return c[0] === id; })) return; S.reuVez = id; return ACT.view('reucam'); };
  // ABRIR UM ESBOÇO DENTRO DO APP (dono 07/12 00:35: "abre o github em vez de abrir na tela do app"): no celular o esboço entra do
  // MESMO jeito que uma atualização — o app baixa o pacote dele (zip + soma, da lista) e troca para ele: mesmos dados, dentro do app.
  // Antes de trocar, guarda o pacote do Teste (ESB_VOLTA); "sair do esboço" troca de volta para ele. Fora do celular, o endereço.
  var ESB_VOLTA = 'lf_esbVolta';
  ACT.esbAbre = function (id) {
    var CU = typeof updCU === 'function' && updCU(), e = (REU.lista || []).filter(function (x) { return x.id === id; })[0];
    if (!CU) { location.href = CANAL.atualiza + 'esbocos/' + encodeURIComponent(id) + '/index.html'; return; }
    if (!e || String(e.zip || '').indexOf(CANAL.atualiza) !== 0 || !/^[0-9a-f]{64}$/.test(String(e.soma || ''))) { lfToast('Este esboço ainda não tem o pacote', 'erro'); return; }
    lfToast('Abrindo o esboço…', 'neutro');
    CU.current().then(function (c) {
      var ja = ''; try { ja = localStorage.getItem(ESB_VOLTA) || ''; } catch (x) {}
      if (!ja && c && c.bundle && c.bundle.id) try { localStorage.setItem(ESB_VOLTA, c.bundle.id); } catch (x) {}   // de esboço em esboço, a volta é sempre o Teste
      return CU.download({ url: e.zip, version: 'esb-' + id + '-' + Date.now(), checksum: e.soma });
    }).then(function (b) { return CU.set({ id: b.id }); })   // o plugin troca e reabre já no esboço
      .catch(function () { lfToast('Não deu para abrir o esboço', 'erro'); });
  };
  ACT.esbSair = function () {   // o voltar da 1ª tela do esboço (99c)
    var CU = typeof updCU === 'function' && updCU(), volta = ''; try { volta = localStorage.getItem(ESB_VOLTA) || ''; } catch (x) {}
    if (!CU) { location.href = CANAL.atualiza + 'index.html'; return; }
    (volta ? CU.set({ id: volta }) : Promise.reject()).catch(function () { lfToast('Não achei o Teste guardado: busque a atualização em Ajustes', 'erro'); });
  };
  // A DECISÃO (aprovada 02/12 v3, sem mudança): janela de baixo — Aprovar · Pedir ajuste (etapa "‹ Decidir"); Aprovar + "Desfazer"
  ACT.esbDecide = function () {
    var e = REU.aberto;
    lfJanela({ titulo: e.nome, mudou: function () { var t = document.getElementById('esbTx'); return !!(t && t.value.trim()); },
      monta: function (c, api) {
        var decidir = function () {
          c.innerHTML = '<div class="col esbJn"><div class="hint">' + esc(e.onde) + ' · desde ' + esc(e.desde) + '</div>' +
            '<button type="button" class="go" id="esbOk">Aprovar</button><button type="button" class="mini" id="esbAj">Pedir ajuste</button></div>';
          c.querySelector('#esbOk').onclick = function () { api.fecha(); reuAprova(e); };
          c.querySelector('#esbAj').onclick = ajuste;
        };
        var ajuste = function () {
          c.innerHTML = '<div class="col esbJn"><button type="button" class="esbVolta" id="esbVo">‹ Decidir</button>' +
            '<textarea class="in" id="esbTx" rows="4" placeholder="O que mudar? Ex.: o título mais perto da foto"></textarea><button type="button" class="go" id="esbEnvia">Enviar</button></div>';
          c.querySelector('#esbVo').onclick = decidir;
          c.querySelector('#esbEnvia').onclick = function () { var t = c.querySelector('#esbTx').value.trim(); if (!t) return; reuGrava({ id: e.id, ajuste: t, ts: Date.now() }); api.fecha(); lfToast('Pedido enviado', 'ok'); };
        };
        decidir();
      } });
  };
  function reuAprova(e) {
    reuGrava({ id: e.id, aprovado: Date.now() });
    lfToast('Esboço aprovado', 'ok', { t: 'Desfazer', fn: function () { reuGrava({ id: e.id, desfeito: Date.now() }); lfToast('Aprovação desfeita', 'ok'); } });
  }
  // a decisão vai para a nuvem de TESTES (esbocos/<id>); a sessão do esboço lê de lá — liga com a NUVEM
  function reuGrava(d) { (S.esbDecisoes = S.esbDecisoes || []).push(d); saveSoon(); }
  // A CONVERSA é o chat único (src/nucleo/chat-unico.js), presa embaixo em todas as telas; a mensagem das sessões vem da sala.
  // CHAMAR O DONO (a reunião nova, 08/12): a sessão manda a ordem "chama" → o aviso do topo com "Ir ›" (comodos.js, cmdChama) — sai a
  // câmera pequena flutuando de 05/12 (o "aqui" de quem atendia).
  if (/#test/.test(location.hash)) window.__reuEsboco = function (o) { REU.esboco = o; render(); };   // fotos dos esboços e provas
  reuCarrega();
