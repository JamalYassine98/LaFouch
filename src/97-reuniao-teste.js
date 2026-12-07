  // ===== A REUNIÃO (só no LaFouch Teste) — o quadrado "Esboços" (aprovado 02/12 15:17 v3) virou a NOSSA MESA DE REUNIÃO =====
  // Dono 05/12 15:44–15:48: o dono, as sessões e o Argus em volta do esboço aberto no app de verdade; ele VÊ o trabalho de cada um
  // (a câmera = a tela do aparelho dele ao vivo); tocar numa câmera = ela cresce (lugar ›, "‹ Reunião"); "vejam a tela X" = cada um
  // abre a mesma tela no SEU aparelho. Quem está na mesa vem da SALA do teste ao vivo (o código do dono, 1 h): cada sessão que entrou
  // pela porta salaEntra é uma cadeira; a câmera é a última foto que o aparelho dela mandou para a sala. O Argus tem cadeira fixa.
  // Os esboços para aprovar continuam aqui (a lista do GitHub) — abrir um = o Teste vai para a cópia montável (MODO ESBOÇO, faixa
  // amarela + "Decidir"). O oficial nunca mostra nada disto (CANAL.aoVivo, decidido só no src/nucleo/canal.js).
  var REU_CADEIRAS = [['ARGUS', 'Argus'], ['APP', 'APP'], ['ESBOCO', 'ESBOÇO'], ['NUVEM', 'NUVEM'], ['SITE', 'SITE'], ['PC', 'PC']];
  var REU = { sala: null, lista: null, aberto: null };
  var REU_CHAMAVEIS = REU_CADEIRAS.map(function (c) { return c[0]; });   // quem o dono pode chamar ao abrir a mesa (todos marcados)   // sala = { quem: { APP: { faz, tela, foto } } } (da nuvem de testes)
  function reuTeste() { return typeof CANAL === 'object' && CANAL.aoVivo === true; }
  // A MESA VIVA vem da sala do laboratório (a mesma que a conversa usa): aberta = o código vale (esperando ou testando); na mesa =
  // quem entrou pela porta (TV.sessoes); chamados = quem o dono marcou ao abrir (S.reuChama). As fotos e o ponteiro de cada um
  // chegam por cima disso (parte 2). Fora do aparelho real, as fotos dos esboços põem a mesa inteira por __reuEsboco.
  function reuSala() {
    if (REU.esboco) return REU.esboco;
    if (typeof TV !== 'object' || !TV.codigo || (TV.estado !== 'esperando' && TV.estado !== 'testando')) return null;
    if (REU.vistosDe !== TV.codigo) { REU.vistos = {}; REU.vistosDe = TV.codigo; }   // o que as câmeras mostram é DESTA sala: sala nova, nada de antes
    var quem = {};
    (TV.sessoes || []).forEach(function (s) { quem[s] = REU.vistos[s] || { faz: 'na mesa' }; });
    return { quem: quem, chama: S.reuChama || [] };
  }
  // o que a câmera de cada um mostra (tvLeAqui, a cada 2 s com a Reunião à vista): redesenha só quando muda
  function reuVe(ses, v) {
    REU.vistos = REU.vistos || {};
    var era = JSON.stringify(REU.vistos[ses] || null); REU.vistos[ses] = v;
    if (era !== JSON.stringify(v) && (S.view === 'reuniao' || S.view === 'reucam')) render();
  }
  // a fala de cada um vira BALÃO em cima da câmera dele (como os robôs na Mesa da Stella); fica até a próxima fala dele
  function reuFala(ses, texto) {
    if (ses === null) { if (REU.fala && Object.keys(REU.fala).length) { REU.fala = {}; render(); } return true; }   // o dono falou: os balões saem
    if (!(S.view === 'reuniao' || (S.view === 'reucam' && S.reuVez === ses)) || !REU.sala || !(REU.sala.quem || {})[ses]) return false;   // sem a câmera dele à vista: a conversa mostra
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
  // a câmera de quem está na mesa: o MESMO monitor dos olhos do Argus (família .saMon), em grade
  function reuPonto(p) {   // o ponteiro dele por cima da câmera (x, y em % da tela dele; vem da sala junto com a foto) — nunca some
    var q = p.ponteiro || { x: 50, y: 50 };
    return '<span class="tvRato on' + (p.id === 'ARGUS' ? ' argus' : '') + (q.x > 55 ? ' esq' : '') + '" aria-hidden="true" style="left:' + (+q.x || 0) + '%;top:' + (+q.y || 0) + '%">' + tvRatoHtml(p.id) + '</span>';
  }
  // o que a câmera mostra (um lugar só para a grade e a visita): o VÍDEO ao vivo; sem vídeo, a foto; sem foto, o olho
  function reuImagem(p) {
    return vsTem(p.id) ? vsTela(p) : p.foto ?   // o vídeo ao vivo já traz o ponteiro que anda DENTRO da tela da pessoa: um ponteiro só (07/12 00:37)
      '<img alt="" src="' + esc(p.foto) + '">' + reuPonto(p) : '<span class="saLivre">' + ICO_OLHO + '<small>sem imagem ainda</small></span>';
  }
  function reuCamHtml(p) {
    // chamado e ainda não chegou: o DONO chama (dono 05/12 20:56 — acordar sozinho encerrado; 21:18 "gera MUITA eficiência"):
    // "Chamar ›" copia o chamado e abre a CONVERSA da sessão no Claude (o endereço mais novo dela, REU.ender); ele cola e envia; ela
    // entra sozinha com a PRÓPRIA chave (tools/mesa.py). Sem endereço conhecido: abre a lista de conversas do Claude e o dono escolhe
    // (dono 21:46: um botão só — mesma função, mesmo botão). O texto não leva código.
    if (p.vem)
      return '<div class="saMon reuCam vem" aria-label="' + esc(p.nome) + ' foi chamado"><span class="saTela"><span class="saLivre">' + ICO_OLHO + '<small>chamando…</small></span>' +
        '<button type="button" class="mini reuChama" data-act="reuChama" data-id="' + p.id + '">Chamar ›</button></span><span class="saEt"><i></i>' + esc(p.nome) + '</span></div>';
    return '<button type="button" class="saMon reuCam" data-act="reuCam" data-id="' + p.id + '" aria-label="Ver a tela de ' + esc(p.nome) + '">' +
      '<span class="saTela">' + reuImagem(p) +
      (REU.fala && REU.fala[p.id] ? '<span class="reuBal">' + esc(String(REU.fala[p.id]).replace(/```/g, '')) + '</span>' : '') + '</span>' +
      '<span class="saEt"><i></i>' + esc(p.nome) + (p.tela ? ' · ' + esc(p.tela) : '') + '</span></button>';
  }
  function renderReuniao() {
    var el = $('v-reuniao');
    if (!el || S.view !== 'reuniao') return;
    var M = reuNaMesa(), L = REU.lista || [], nA = M.filter(function (p) { return !p.vem; }).length;
    var h = '<div class="top saCab"><div><h1>Reunião</h1></div><div class="saDir"><span class="saNums">' +
      (REU.sala ? '<b>' + nA + '</b> na mesa' : 'mesa fechada') + '</span>' +
      (REU.sala && reuFaltam().length ? '<button type="button" class="pl78" data-act="reuMais" aria-label="Chamar mais para a mesa"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 5v14M5 12h14"/></svg></button>' : '') + '</div></div>';
    h += REU.sala
      ? '<div class="reuGrade">' + M.map(reuCamHtml).join('') + '</div>'
      : lfVazioHtml(ICO_D.reu, 'Mesa fechada', 'Abra a mesa e escolha quem vem: chame cada um pela câmera dele; quem chega senta aqui com a sua tela.') +
        '<div class="col reuPorta"><button type="button" class="go" data-act="reuAbre">Abrir mesa</button></div>';
    h += '<div class="lbl">Esboços na mesa</div>' + (L.length ? '<section class="nvLista">' + L.map(function (e) {
      return '<button type="button" class="nvL" data-act="esbAbre" data-id="' + esc(e.id) + '"><span class="nvTx"><b>' + esc(e.nome) + '</b><small>' + esc(e.desde + ' · ' + e.onde) + '</small></span><i aria-hidden="true">›</i></button>';
    }).join('') + '</section>' : '<p class="hint">Nenhum esboço esperando.</p>');
    if (REU.sala) h += '<button type="button" class="tvSes reuFecha" data-act="tvParar">Fechar mesa</button>';
    vsDesenha(el, h);
  }
  // A VISITA (aprovada 06/12 19:41; substitui a câmera aberta de 05/12): a tela da pessoa na tela inteira (html.visita, emVisita);
  // por cima só o que é do dono — o "‹ Reunião" da navegação (vira a pílula), a conversa redonda e a resposta dela em balão
  function renderReuCam() {
    var el = $('v-reucam');
    if (!el || S.view !== 'reucam') return;
    var p = reuNaMesa().filter(function (x) { return x.id === S.reuVez; })[0];
    if (!p) { el.innerHTML = '<div class="top saCab"><div><h1>Reunião</h1></div></div><div class="note n-ok">saiu da mesa</div>'; return; }
    var fala = REU.fala && REU.fala[p.id];
    vsDesenha(el, '<div class="saCam" aria-label="A tela de ' + esc(p.nome) + (p.tela ? ' · ' + esc(p.tela) : '') + '"><span class="saTela">' +
      reuImagem(p) + '</span></div>' +
      (fala ? '<p class="vsBal"><small>' + esc(p.nome) + '</small>' + esc(String(fala).replace(/```/g, '')) + '</p>' : ''));
  }
  ACT.reuniao = function () { return ACT.view('reuniao'); };   // o quadrado do Início
  // ABRIR MESA (dono 05/12 17:57–18:31): a porta única do laboratório. Uma tarefa → a janela de baixo: QUEM VEM (todos marcados, cada
  // linha liga/desliga) e Abrir. Abrir = o mesmo código de sempre (a sala, 1 h) + a lista dos marcados no pedido (a NUVEM só deixa
  // entrar quem foi marcado). Quem chama é o DONO ("Chamar ›" em cada câmera, 05/12 21:18); o dono não vê nem copia código nenhum.
  ACT.reuAbre = function () {
    reuQuemVem({ titulo: 'Abrir mesa', cadeiras: REU_CADEIRAS, marca: (S.reuQuem || REU_CHAMAVEIS).slice(), verbo: 'Abrir',
      faz: function (marca) { S.reuQuem = marca.slice(); saveSoon(); reuAbre(marca); } });
  };
  // CHAMAR MAIS (dono 06/12 21:53: "adicionar as sessões depois que a mesa já foi criada"): o "+" redondo ao lado do título, com a
  // mesa aberta — a MESMA janela "Quem vem", só com quem ainda não está nem foi chamado; Chamar = a lista da sala cresce (o mesmo
  // pedido da porta, com todos os chamados) e cada novo aparece na grade com "chamando…" e o "Chamar ›" de sempre.
  function reuFaltam() {
    var q = (REU.sala && REU.sala.quem) || {}, ch = S.reuChama || [];
    return REU_CADEIRAS.filter(function (c) { return !q[c[0]] && ch.indexOf(c[0]) < 0 && c[0] !== 'ARGUS'; });
  }
  ACT.reuMais = function () {
    var L = reuFaltam(); if (!L.length || !TV.codigo) return;
    reuQuemVem({ titulo: 'Chamar mais', cadeiras: L, marca: L.map(function (c) { return c[0]; }), verbo: 'Chamar',
      faz: function (marca) {
        S.reuChama = (S.reuChama || []).concat(marca.filter(function (m) { return (S.reuChama || []).indexOf(m) < 0; })); saveSoon();
        tvAvisaArgus(TV.codigo, TV.vence, S.reuChama); render();
      } });
  };
  // QUEM VEM (uma janela só, para abrir a mesa e para chamar mais): cada linha liga/desliga; o botão diz quantos
  function reuQuemVem(o) {
    var marca = o.marca;
    lfJanela({ titulo: o.titulo, cls: 'tvJn reuJn', monta: function (c, api) {
      var desenha = function () {
        c.innerHTML = '<div class="lbl">Quem vem</div><section class="nvLista reuQuem">' + o.cadeiras.map(function (x) {
          var on = marca.indexOf(x[0]) >= 0;
          return '<button type="button" class="nvL" role="checkbox" aria-checked="' + on + '" data-q="' + x[0] + '"><span class="nvTx"><b>' + esc(x[1]) + '</b></span><i class="reuCk' + (on ? ' on' : '') + '" aria-hidden="true"></i></button>';
        }).join('') + '</section><button type="button" class="go" id="reuAbrir"' + (marca.length ? '' : ' disabled') + '>' + o.verbo + (marca.length ? ' · ' + marca.length + (marca.length === 1 ? ' chamado' : ' chamados') : '') + '</button>';
        [].forEach.call(c.querySelectorAll('[data-q]'), function (b) { b.onclick = function () { var q = b.dataset.q, i = marca.indexOf(q); if (i >= 0) marca.splice(i, 1); else marca.push(q); desenha(); }; });
        c.querySelector('#reuAbrir').onclick = function () { if (!marca.length) return; api.fecha(); o.faz(marca.slice()); };
      };
      desenha();
    } });
  }
  function reuAbre(marca) {
    S.reuChama = marca.slice(); saveSoon();
    tvNovaSala(marca);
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
    if (!CU) { location.href = CANAL.atualiza + 'index.html#reuniao'; return; }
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
  // A CONVERSA é a do laboratório (src/nucleo/teste-ao-vivo.js, tvConversa — a mesma sala, as mesmas mensagens): nas telas da
  // Reunião ela fica PRESA embaixo (só a caixa, sempre à vista); em qualquer outra tela é o botão redondo no canto. Um componente só.
  // CHAMAR (dono 05/12 17:20): "ESBOCO, vem ver" na conversa → a sessão entra e APARECE como uma câmera pequena flutuando na tela do
  // dono, com a tela DELA ao vivo, sem tirá-lo de onde está. Tocar = ela cresce (a câmera aberta da Reunião); arrastar = muda de
  // canto; arrastar para fora da tela = dispensa (a sessão volta para a mesa). Vários chamados = câmeras empilhadas.
  // Quem está "aqui" vem da sala (quem.<SESSÃO>.aqui = true, escrito pela sessão quando atende); dispensar escreve aqui = false (parte 2).
  function reuChamados() { return reuNaMesa().filter(function (p) { return p.aqui; }); }
  function reuPip() {
    // a conversa da MESA: presa embaixo nas telas da Reunião; no escritório de um robô some (lá a conversa é com ele); nas outras, o botão
    if (typeof TV_CV === 'object' && TV_CV) { TV_CV.doca(S.view === 'reuniao'); TV_CV.el.hidden = S.view === 'argus'; }
    var c = document.getElementById('reuPip'), L = reuTeste() && S.view !== 'reuniao' && S.view !== 'reucam' ? reuChamados() : [];
    if (!L.length) { if (c) c.remove(); return; }
    if (!c) { c = document.createElement('div'); c.id = 'reuPip'; document.body.appendChild(c); reuArrasta(c); }
    c.innerHTML = L.map(function (p) {
      return '<button type="button" class="saMon reuMini" data-id="' + p.id + '" aria-label="' + esc(p.nome) + ' está vendo com o senhor — tocar para ampliar">' +
        '<span class="saTela">' + (p.foto ? '<img alt="" src="' + esc(p.foto) + '">' + reuPonto(p) : '') + '</span><span class="saEt"><i></i>' + esc(p.nome) + '</span></button>';
    }).join('');
  }
  function reuArrasta(c) {   // um dedo só: tocar = ampliar · arrastar = mudar de canto · para fora = dispensar
    var ini = null;
    c.addEventListener('pointerdown', function (ev) {
      var b = ev.target.closest('.reuMini'); if (!b) return;
      var r = b.getBoundingClientRect(); ini = { b: b, x: ev.clientX, y: ev.clientY, dx: 0, dy: 0, w: r.width };
      b.setPointerCapture(ev.pointerId);
    });
    c.addEventListener('pointermove', function (ev) {
      if (!ini) return; ini.dx = ev.clientX - ini.x; ini.dy = ev.clientY - ini.y;
      ini.b.style.transform = 'translate(' + ini.dx + 'px,' + ini.dy + 'px)';
    });
    c.addEventListener('pointerup', function () {
      if (!ini) return; var b = ini.b, id = b.dataset.id, m = Math.abs(ini.dx) + Math.abs(ini.dy), r = b.getBoundingClientRect(); ini = null;
      if (m < 8) { b.style.transform = ''; return ACT.reuCam(id); }
      if (r.right < 24 || r.left > innerWidth - 24) { var q = REU.sala && REU.sala.quem[id]; if (q) { q.aqui = false; REU.vistos = REU.vistos || {}; REU.vistos[id] = q; } return reuPip(); }   // para fora = dispensa
      b.style.transform = ''; c.classList.toggle('esq', r.left + r.width / 2 < innerWidth / 2);   // solta = gruda no canto mais perto
    });
  }
  if (/#test/.test(location.hash)) window.__reuEsboco = function (o) { REU.esboco = o; render(); };   // fotos dos esboços e provas
  reuCarrega();
