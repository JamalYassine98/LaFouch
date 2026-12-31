  // ===== OS CÔMODOS (Fila 144 · A REUNIÃO NOVA, aprovada pelo dono 08/12 23:1x — work/esbocos/reuniao-nova/ESBOCO.md) =====
  // "Trabalhar sem puxar o dono": NENHUMA ordem de sessão mexe na tela do DONO. Cada sessão da mesa ganha o SEU CÔMODO = o MESMO app
  // (o mesmo index.html, a mesma origem = os mesmos dados) aberto escondido dentro do app do dono, um por sessão; as ordens dela (aba,
  // view, toca, rola, digita, coleta, diagnostico) são cumpridas LÁ, pelo mesmo TV_FAZ, com o ponteiro dela lá dentro (teste-ao-vivo.js, tvCumpre).
  // A tela do dono só muda pelo dedo dele. A CÂMERA de cada sessão (o cartão do olho: o escritório do Argus e a mesa da sala de reunião)
  // é o próprio cômodo em miniatura, ao vivo; tocar = a VISITA (o cômodo cresce para a tela inteira; o "‹" da navegação diz de onde o
  // dono veio e o devolve lá). Só a ordem "chama" chega ao dono — e nem ela mexe na tela: vira o aviso do topo (Ir › = a visita).
  // OS DADOS (dono 09/12 00:0x: "podemos DESFAZER e REFAZER quantas vezes for necessário"): o cômodo GUARDA de verdade — os dados do
  // Teste são um só, e quem escreve no aparelho e sincroniza é só a CASA (o app do dono): o cômodo entrega à casa o que a ORDEM da
  // sessão mudou (nos termos da cópia de segurança do app, backupDados, sem as chaves deste aparelho) e a casa guarda, sincroniza e
  // passa aos outros cômodos (restaurarDados, o mesmo caminho de restaurar uma cópia). Sem
  // mesa e sem conversa no cômodo; sem as chaves da nuvem nem o PIN do dono. O PONTO de cada sessão (ponto · desfaz · refaz) mora aqui.
  // UMA camada (#comodos), fixa: o iframe NUNCA muda de lugar no DOM (mudar recarrega o app de dentro) — quem anda é o transform, até a
  // VAGA (.cmdVaga) da câmera ou da visita, medida a cada quadro.
  var CMD = { por: {}, laco: 0, volta: 0, visto: '' };   // por sessão: { f: o iframe, w: a janela de dentro quando chegou, espera: [], tela: '' } · visto = os últimos dados que o cômodo tem
  function cmdLiga() { return !CANAL.comodo && CANAL.aoVivo === true; }
  function cmdSoLe() { S.nuvem = {}; S.pinHash = ''; }   // dentro do cômodo: a casa sem as chaves do dono (só na memória; a tela é a mesma)
  function cmdCamada() {
    var c = document.getElementById('comodos');
    if (!c) { c = document.createElement('div'); c.id = 'comodos'; c.setAttribute('aria-hidden', 'true'); document.body.appendChild(c); }
    return c;
  }
  // a tela de um cômodo = a TELA DO DONO, inteira (v677, a réplica igual à tela dele — 09/12 18:35): a mesma largura e a mesma altura,
  // com a barra da conversa dentro dele. A medida é a TELA CHEIA (telaCheia: sem o teclado, que no Android encolhe a janela) e o cômodo
  // a ACOMPANHA sempre (v734: medida uma vez só ao nascer, o cômodo que nascia com o teclado aberto ficava cortado para sempre)
  function cmdMede() {
    var t = telaCheia();
    Object.keys(CMD.por).forEach(function (s) { var f = CMD.por[s].f; f.style.width = t.w + 'px'; f.style.height = t.h + 'px'; });
  }
  if (cmdLiga()) addEventListener('resize', cmdMede);
  function cmdAbre(ses) {
    var c = CMD.por[ses];
    if (c) return c;
    var f = document.createElement('iframe');
    f.className = 'cmdF'; f.title = 'O cômodo de ' + olhoNome(ses); f.setAttribute('tabindex', '-1');
    f.style.visibility = 'hidden';
    f.src = location.pathname + '?comodo=' + ses + (window.__LF ? '#test' : '');   // o modo de teste (provas e fotos) passa ao cômodo
    c = CMD.por[ses] = { f: f, w: null, espera: [], tela: '' };
    cmdMede(); cmdCamada().appendChild(f);
    return c;
  }
  // o app de dentro avisa que chegou (teste-ao-vivo.js, ao abrir com CANAL.comodo) — só o iframe que ESTE app abriu é aceito
  function cmdDeles(ses, w) { var c = CMD.por[ses]; return c && c.f.contentWindow === w ? c : null; }
  if (cmdLiga()) window.__lfComodos = {
    chegou: function (ses, w) {
      var c = cmdDeles(ses, w); if (!c) return;
      // o cômodo nasce do que está guardado no aparelho; a casa pode ter na memória algo mais novo (ainda por guardar): ele começa dos
      // dados DELA — senão a primeira gravação dele levaria o velho de volta para a casa
      c.w = w; w.__lfComodo.recebe(backupDados());
      c.espera.splice(0).forEach(function (ok) { ok(w); }); cmdSegue();
    },
    // uma ordem da sessão mudou dados no cômodo: a casa põe SÓ o que mudou por cima dos dados dela (o que a casa tem de mais novo
    // fica), guarda e sincroniza pelo caminho de sempre (salvarAgora passa aos outros cômodos)
    guarda: function (ses, w, muda) {
      if (!cmdDeles(ses, w)) return;
      var o = JSON.parse(backupDados()); Object.assign(o.d, muda); cmdVolta(JSON.stringify(o));
    }
  };
  // DENTRO DO CÔMODO: a porta que só o app do dono usa — cumprir a ordem (o mesmo tvCumpre, com o ponteiro desta sessão), dizer a tela
  // e o ponteiro, receber os dados da casa, tirar a foto de si — e o aviso de que chegou, com o app já aberto (o fim do lfBoot)
  function cmdChegou() {
    TV_QUEM = CANAL.comodo; CMD.visto = cmdSemHora(backupDados());
    tvFaixa();
    window.__lfComodo = { faixa: tvFaixa, faz: cmdOrdem, tela: tvTela, olho: function () { return TV_OLHOS[CANAL.comodo] || null; }, recebe: cmdRecebe, retrata: cmdRetrata, obra: cmdObra };
    try { window.parent.__lfComodos.chegou(CANAL.comodo, window); } catch (e) {}
  }
  // ---------- OS DADOS: um escritor só (a casa) ----------
  // a cópia sem a hora em que foi tirada: duas cópias dos mesmos dados = o mesmo texto
  function cmdSemHora(txt) { return String(txt).replace(/^\{"app":"lafouch","v":1,"ts":\d+,/, '{'); }
  // no cômodo, quem leva dados à casa é a ORDEM da sessão: o que ela mudou (os dados antes × depois dela) vai para a casa guardar. O
  // relógio do app (o câmbio, os avisos, a nuvem) é da casa: o que muda sozinho no cômodo fica só na memória dele e a casa o cobre
  // (por isso salvarAgora/saveSoon não escrevem no cômodo — dois relógios nos mesmos dados brigariam)
  function cmdOrdem(o) {
    var antes = JSON.parse(backupDados()).d;
    return tvCumpre(o).then(function (r) {
      var d = JSON.parse(backupDados()).d, muda = {};
      Object.keys(d).forEach(function (k) { if (JSON.stringify(d[k]) !== JSON.stringify(antes[k])) muda[k] = d[k]; });
      if (Object.keys(muda).length) { CMD.visto = cmdSemHora(backupDados()); window.parent.__lfComodos.guarda(CANAL.comodo, window, muda); }
      return r;
    });
  }
  // no cômodo: os dados novos da casa (o dono, outra sessão, o desfaz) entram como a restauração de uma cópia — a tela se redesenha
  function cmdRecebe(txt) { var k = cmdSemHora(txt); if (k === CMD.visto) return; CMD.visto = k; restaurarDados(txt, true); }
  // na casa: aplicar uma cópia (de um cômodo, do ponto) e guardar como qualquer mudança (saveSoon: o aparelho, a nuvem, os cômodos)
  function cmdVolta(txt) { var e = restaurarDados(txt, true); if (e) throw new Error(e); saveSoon(); }
  // na casa, ao guardar (salvarAgora, o único lugar que escreve no aparelho): cada cômodo aberto recebe os dados como estão agora
  function cmdEspalha() {
    if (!cmdLiga()) return;
    var ks = Object.keys(CMD.por).filter(function (s) { return CMD.por[s].w; });
    if (!ks.length) return;
    var t = backupDados();
    ks.forEach(function (s) { try { CMD.por[s].w.__lfComodo.recebe(t); } catch (e) {} });
  }
  // O PONTO (ponto · desfaz · refaz): a sessão marca os dados ANTES do teste; desfaz volta a eles; refaz repete o depois — quantas
  // vezes precisar. Um ponto por sessão, guardado no aparelho (IndexedDB 'estado', ao lado das listas grandes): sobrevive a fechar o
  // app. O que entra = a cópia de segurança do app (backupDados: os dados da loja — localStorage e as listas grandes do IndexedDB — e
  // as fotos); fica de fora o que é DESTE aparelho (SEM_BACKUP: a nuvem, a sincronização, o PIN) e as preferências de tela. Por isso o
  // desfaz não briga com a sincronização: ele é uma mudança NOVA (como a restauração de uma cópia), que vai à nuvem de teste pelo
  // caminho de sempre — a sincronização nunca volta no tempo.
  function cmdPonto(ses, faz) {
    var k = 'ponto:' + ses;
    return idbDo('estado', 'readonly', function (o) { return o.get(k); }).then(function (p) {
      var agora = backupDados();
      if (faz === 'ponto') p = { antes: agora, depois: '' };
      else if (!p) throw new Error('sem ponto: marque um antes (ponto)');
      else if (faz === 'desfaz') { if (cmdSemHora(agora) !== cmdSemHora(p.antes)) p.depois = agora; cmdVolta(p.antes); }
      else if (!p.depois) throw new Error('nada para refazer: desfaça antes (desfaz)');
      else cmdVolta(p.depois);
      return idbDo('estado', 'readwrite', function (o) { return o.put(p, k); });
    });
  }
  function cmdPronto(ses) {
    var c = cmdAbre(ses);
    if (c.w) return Promise.resolve(c.w);
    return new Promise(function (ok, nao) { c.espera.push(ok); setTimeout(function () { nao(new Error('o cômodo não abriu')); }, 20000); });
  }
  // a faixa do canal mudou na casa: cada cômodo aberto a copia (a réplica igual à tela do dono)
  function cmdFaixa() { Object.keys(CMD.por).forEach(function (s) { try { CMD.por[s].w.__lfComodo.faixa(); } catch (e) {} }); }
  function cmdTela(ses) { var c = CMD.por[ses]; try { return c && c.w ? c.w.__lfComodo.tela() : ''; } catch (e) { return ''; } }
  function cmdNaMesa() {   // quem está na mesa (a sala viva)
    return TV.codigo && (TV.estado === 'esperando' || TV.estado === 'testando') ? (TV.sessoes || []).filter(function (s) { return tvSessoes().indexOf(s) >= 0; }) : [];
  }
  // A OBRA (Fila 145, a câmera de quem IMPLEMENTA — aprovada 08/12 noite, work/esbocos/camera-construindo v2): a sessão que trabalha no
  // PC conta o andamento de verdade (o plantão, em stellaMaquinas/pc → olhos.<SESSÃO> = { faz, tela, nome, passo, de, estado }; lido por
  // 89b-sala-argus-vivo.js em S.olhosPC). Com a tela e o estado, a câmera dela é um CÔMODO também: a tela se construindo com as peças de
  // verdade, na ordem do desenho, até onde o andamento chegou (passo N de M) → "testando" → "pronto" = o aviso "Senhor, venha ver".
  var CMD_OBRA = { construindo: 1, testando: 1, pronto: 1 };
  function cmdObraDe(ses) {
    var o = (S.olhosPC || {})[ses];
    if (!o || !CMD_OBRA[o.estado] || !/^[a-z0-9]+$/.test(String(o.tela || '')) || tvSessoes().indexOf(ses) < 0 || cmdNaMesa().indexOf(ses) >= 0) return null;   // na mesa, a câmera é a da mesa
    var de = Math.max(1, Math.min(99, +o.de || 1));
    return { tela: o.tela, nome: String(o.nome || o.tela).slice(0, 40), de: de, passo: Math.max(0, Math.min(de, +o.passo || 0)), estado: o.estado };
  }
  function cmdObras() { return tvSessoes().filter(cmdObraDe); }
  // um cômodo por sessão NA MESA ou NA OBRA; saiu (ou a mesa fechou, ou a obra acabou) = o cômodo fecha e a memória dele volta. A tela de
  // cada um muda a câmera ("Esboço · em Ajustes") — chamado a cada ronda da sala, a cada ordem cumprida, quando um cômodo chega e
  // quando o andamento do PC muda.
  function cmdSegue() {
    if (!cmdLiga()) return;
    var vivos = cmdNaMesa().concat(cmdObras()), mudou = false;
    Object.keys(CMD.por).forEach(function (s) { if (vivos.indexOf(s) < 0) { cmdFecha(s); mudou = true; } });
    vivos.forEach(function (s) {
      // O CÔMODO NASCE NA 1ª ORDEM (21/12: o corpo do Argus fica na sala o tempo todo — uma cópia inteira do app aberta para sempre pesaria no
      // celular): quem está na mesa ganha o cômodo quando manda a 1ª ordem de tela (cmdPronto); a obra, que é só câmera, ganha já
      var ob = cmdObraDe(s); if (!CMD.por[s] && !ob) return;
      var c = cmdAbre(s), t = cmdTela(s), k = ob ? JSON.stringify(ob) : '';
      if (t !== c.tela) { c.tela = t; mudou = true; }
      if (k !== (c.obra || '') && c.w) { c.obra = k; mudou = true; try { c.w.__lfComodo.obra(ob); } catch (e) {} if (ob && ob.estado === 'pronto') cmdChama(s, ob.nome, ''); }
    });
    if (mudou && (S.view === 'mesa' || S.view === 'argus' || S.view === 'reucam')) render();
  }
  // DENTRO DO CÔMODO DA OBRA: a tela nasce com as PEÇAS DE VERDADE, nos lugares delas, na ordem do desenho (a marca → o título → cada
  // bloco: o rótulo, a linha que se desenha da esquerda, o ícone, o texto, o valor). Até onde o andamento chegou, elas estão; as que
  // chegam agora entram na curva do app, uma depois da outra; o resto ainda não. "testando"/"pronto" = a tela inteira. Um redesenho do
  // app no meio (os dados mudaram) refaz a marcação sem animar (o observador). Sem obra = a tela como é.
  function cmdPecas() {
    var v = document.getElementById('v-' + S.view), L = [], m = document.querySelector('.brand');
    if (!v) return L;
    if (m && m.getClientRects().length) L.push([m, 'obEsc']);
    (function anda(e) {
      [].forEach.call(e.children, function (x) {
        if (!x.getClientRects().length || x.classList.contains('tvOlho')) return;
        var cs = getComputedStyle(x), folha = !x.children.length || /^(svg|img|input|textarea|select|canvas|video)$/i.test(x.tagName) || [].some.call(x.childNodes, function (n) { return n.nodeType === 3 && n.textContent.trim(); });
        if (folha) L.push([x, 'obEsc']);
        else { if (parseFloat(cs.borderBottomWidth) > 0 || parseFloat(cs.borderTopWidth) > 0) L.push([x, 'obLin']); anda(x); }   // a linha se desenha, depois o que mora nela
      });
    })(v);
    return L;
  }
  function cmdObra(o) {
    var ob = CMD.obraEu || (CMD.obraEu = { n: 0, vis: null });
    if (ob.vis) { ob.vis.disconnect(); ob.vis = null; }
    if (!o) { [].forEach.call(document.querySelectorAll('.obEsc,.obLin'), function (e) { e.classList.remove('obEsc', 'obLin', 'obOn'); }); ob.n = 0; return; }
    if (S.view !== o.tela && document.getElementById('v-' + o.tela)) { setView(o.tela); ob.n = 0; }
    var marca = function (anima) {
      var P = cmdPecas(), n = o.estado === 'construindo' ? Math.max(1, Math.round(P.length * o.passo / o.de)) : P.length, novas = [];
      P.forEach(function (p, i) {
        var e = p[0]; e.classList.add(p[1]);
        if (i >= n) e.classList.remove('obOn');
        else if (!e.classList.contains('obOn')) { if (anima && !REDUCED && i >= ob.n) novas.push(e); else e.classList.add('obOn'); }   // o que já estava fica, sem animar
      });
      void document.body.offsetWidth;   // as novas desenhadas apagadas antes de entrar (senão não há caminho para animar)
      var cada = Math.min(110, 1400 / Math.max(1, novas.length));   // uma depois da outra; o passo inteiro entra em até ~1,4 s (muitas peças = mais juntas)
      novas.forEach(function (e, i) { setTimeout(function () { e.classList.add('obOn'); }, cada * i); });
      ob.n = n;
    };
    requestAnimationFrame(function () { marca(true); });   // a tela da obra desenhada primeiro: as peças começam apagadas e entram
    var v = document.getElementById('v-' + o.tela);
    if (v && window.MutationObserver) { ob.vis = new MutationObserver(function () { marca(false); }); ob.vis.observe(v, { childList: true, subtree: true }); }
  }
  // o cômodo de uma sessão fecha (a ordem fecha: o trabalho do olho acabou) — o mesmo fim de quem sai da mesa (cmdSegue)
  function cmdFecha(ses) { var c = CMD.por[ses]; if (c) { c.f.remove(); delete CMD.por[ses]; } }
  function cmdObraP(ses) { var ob = cmdObraDe(ses); return ob && CMD.por[ses] ? { id: ses, nome: olhoNome(ses), tela: ob.nome, obra: ob } : null; }
  // a ORDEM de uma sessão → o cômodo dela (o mesmo TV_FAZ lá dentro; a resposta é a de lá: a tela do cômodo)
  function cmdDe(ses) { return tvSessoes().indexOf(ses) < 0 ? Promise.reject(new Error('a ordem não diz de quem é ({SESSÃO}-nnnn)')) : cmdPronto(ses); }
  function cmdFaz(o) {
    return cmdDe(o.sessao).then(function (w) {
      var c = CMD.por[o.sessao]; if (c && !c.usou) { c.usou = 1; if (typeof chatDesenha === 'function') chatDesenha(); }   // começou a mexer: a câmera abre no balão de quem trabalha (cmdCamera)
      return w.__lfComodo.faz(o);
    }).then(function (r) { cmdSegue(); return r; });
  }
  // A CÂMERA DENTRO DO BALÃO (aprovada pelo dono 28/12 22:46, o vídeo work/esbocos/camera-no-chat): enquanto o Argus trabalha com as mãos, o
  // balão dele na conversa mostra a câmera em que ele mexe — o cômodo dele, ao vivo, em miniatura (a mesma vaga das câmeras do escritório).
  // Abre quando a 1ª ordem de tela do pedido chega (cmdFaz) e fecha quando a fala dele chega (cmdCameraFecha, do chat único). A câmera do
  // Argus é a 1ª (casa.DO_ARGUS no PC = SA_NOMES[0] aqui).
  function cmdCamera(m) {
    // A CÂMERA DO PC (29/12; o roteiro aprovado 28/12: avisa → a câmera abre no balão → ele vê ao vivo → fecha → a resposta): quem trabalha FORA do app (a Stella pesquisando no navegador do PC) é filmado pelo PC — o
    // balão mostra o vídeo de verdade (89b: saVsBalao), e o toque do dono na câmera vai ao PC (a prova de "não sou um robô" é ele quem toca)
    if (m.pensando && m.camera) {
      saVsBalao(m.camera, m); var tem = saVsTem(m.camera), nv = !m.camAberta; m.camAberta = 1;
      return '<span class="cvCam cvCamPC' + (nv && !REDUCED ? ' abre' : '') + '" aria-label="A câmera do PC, ao vivo">' + (tem ? '<video data-vs="' + m.camera + '" autoplay muted playsinline></video>' : '<small class="cvCamLig">ligando a câmera…</small>') + '</span>' +
        '<small class="cvCamVivo"><i></i>AO VIVO · navegador do PC</small>';
    }
    var id = SA_NOMES[0][0], c = CMD.por[id];
    if (!m.pensando || m.de !== 'argus' || !c || !c.usou) return '';
    var nova = !c.aberta; c.aberta = 1;   // a entrada (a grade, as lâminas) toca uma vez; os redesenhos do balão não a repetem
    return '<span class="cvCam' + (nova && !REDUCED ? ' abre' : '') + '" aria-label="A câmera do Argus, ao vivo"><span class="cmdVaga" data-cmd="' + id + '"></span></span>' +
      '<small class="cvCamVivo"><i></i>AO VIVO' + (c.tela ? ' · ' + esc(c.tela) : '') + '</small>';
  }
  function cmdCameraFecha() { var c = CMD.por[SA_NOMES[0][0]]; if (c) { c.usou = 0; c.aberta = 0; } }
  // a foto da sessão = a do cômodo dela, tirada lá dentro (cmdRetrata) — a tela do dono não muda
  function cmdFoto(ses) { return cmdDe(ses).then(function (w) { return w.__lfComodo.retrata(); }); }
  // o cômodo que o dono está visitando ('' = nenhum): a foto DO APARELHO só vale aí — ela é do que o senhor vê
  function cmdVisita() { return S.view === 'reucam' && CMD.por[S.reuVez] ? S.reuVez : ''; }
  function cmdVisitado() { var c = CMD.por[cmdVisita()]; return c && c.w || null; }   // a janela do cômodo que o dono está visitando
  function cmdOlho(ses) { var c = CMD.por[ses]; try { return cmdVisita() === ses && c.w ? c.w.__lfComodo.olho() : null; } catch (e) { return null; } }
  // O CHAMADO: o aviso do topo (o do chat único, lfAvisoTopo) "Senhor, venha ver: <tela> › <botão>" com "Ir ›"; fica até o senhor tocar
  function cmdChama(ses, tela, nome) {
    if (!CMD.por[ses]) throw new Error('sem cômodo: a sessão não está na mesa');
    lfAvisoTopo(tvOlhoNome(ses), 'Senhor, venha ver: ' + tela + (nome ? ' › ' + nome : ''), function () { ACT.reuCam(ses); },
      { rosto: 'img/stella/argus.jpg', verbo: 'Ir ›', fica: true });
  }
  // A CÂMERA E A VISITA no mesmo desenho: cada iframe vai até a vaga dele que está à vista (o cartão do olho ou a tela da visita),
  // inteiro dentro dela (sem cortar a tela da sessão), cortado só pelo que a cobre (a fila que desliza, a borda da tela). Sem vaga à
  // vista = escondido. Na visita o dedo do dono entra no cômodo; na câmera o toque passa para o cartão (tocar = a visita).
  function cmdPoe() {
    if (!cmdLiga()) return;
    var ab = cmdVisita(), algum = false, noChat = false;
    Object.keys(CMD.por).forEach(function (s) {
      // a vaga à vista: a do balão da conversa primeiro (a janela das Conversas fica por cima da tela, e a câmera do escritório atrás dela)
      var f = CMD.por[s].f, vs = [].filter.call(document.querySelectorAll('.cmdVaga[data-cmd="' + s + '"]'), function (x) { return x.getClientRects().length; }), v = vs.filter(function (x) { return x.closest('.cvCam'); })[0] || vs[0];
      if (v && v.closest('.cvCam')) noChat = true;
      f.classList.toggle('dentro', s === ab);
      // visitado, o cômodo não pinta a própria conversa (o lugar dela fica): a que se vê e se usa é a da casa, por cima — nunca duas
      try { CMD.por[s].w.document.documentElement.classList.toggle('visitado', s === ab); } catch (e) {}
      if (!v) { f.style.visibility = 'hidden'; return; }
      algum = true;
      // a câmera: inteiro dentro da vaga, em miniatura. A VISITA: a tela inteira na medida real, presa em cima — o teclado do dono cobre
      // o pé dela (como cobre o do app), não a encolhe (v678: com o teclado aberto ela virava miniatura no meio da tela)
      var r = v.getBoundingClientRect(), W = parseFloat(f.style.width), H = parseFloat(f.style.height), k = s === ab ? 1 : Math.min(r.width / W, r.height / H);
      var x = s === ab ? 0 : r.left + (r.width - W * k) / 2, y = s === ab ? 0 : r.top + (r.height - H * k) / 2, q = v.closest('.saFila,.tvLista'), Q = q ? q.getBoundingClientRect() : { left: 0, top: 0, right: innerWidth, bottom: innerHeight };
      var L = Math.max(x, Q.left, 0), T = Math.max(y, Q.top, 0), R = Math.min(x + W * k, Q.right, innerWidth), B = Math.min(y + H * k, Q.bottom, innerHeight);
      if (R <= L || B <= T) { f.style.visibility = 'hidden'; return; }
      f.style.visibility = '';
      f.style.transform = 'translate(' + x.toFixed(1) + 'px,' + y.toFixed(1) + 'px) scale(' + k.toFixed(4) + ')';
      f.style.clipPath = 'inset(' + [T - y, x + W * k - R, y + H * k - B, L - x].map(function (d) { return Math.max(0, d / k).toFixed(1) + 'px'; }).join(' ') + (s === ab ? ')' : ' round ' + (12 / k).toFixed(1) + 'px)');
    });
    document.documentElement.classList.toggle('camChat', noChat);   // a camada dos cômodos sobe para a frente da janela das Conversas só enquanto a câmera está num balão
    // enquanto há câmera à vista, a camada acompanha a tela a cada quadro (rolar, deslizar a fila, a entrada da tela); sem câmera, para
    if (algum && !CMD.laco) CMD.laco = requestAnimationFrame(function () { CMD.laco = 0; cmdPoe(); });
  }
  // a visita entra e sai NA CURVA do app (o mesmo tempo das telas ›; "reduzir movimento" = sem animar): só no momento da troca
  function cmdTroca() {
    var c = cmdCamada(); clearTimeout(CMD.volta);
    if (REDUCED) return c.classList.remove('anda');
    c.classList.add('anda'); CMD.volta = setTimeout(function () { c.classList.remove('anda'); }, 420);
  }
  // A FOTO DO CÔMODO, tirada por ele mesmo (dono 09/12 00:0x: "vocês não conseguem tirar suas fotos?"): quem desenha é o próprio motor
  // da WebView — o documento do cômodo como está agora (o DOM, o CSS inteiro do app, a rolagem) vira uma imagem SVG do tamanho da tela
  // dele e a WebView a pinta num canvas → JPEG (< 400 KB, a regra da foto). Nada passa pela tela do dono. O que uma imagem SVG não
  // busca sozinha vai por dentro: as imagens e os url() do CSS como data:, os canvas como imagem, o valor dos campos, a rolagem das
  // listas; o que está no meio de uma animação vai como está NESTE instante. A resposta é a mesma do LfFoto ({jpg}): o resto é um só.
  function cmdDado(u, cache) {
    return cache[u] || (cache[u] = fetch(u).then(function (r) { return r.blob(); }).then(function (b) {
      return new Promise(function (ok) { var f = new FileReader(); f.onload = function () { ok(f.result); }; f.onerror = function () { ok(u); }; f.readAsDataURL(b); });
    }).catch(function () { return u; }));
  }
  var CMD_URL = /url\((["']?)([^"')]+)\1\)/g;
  function cmdFora(u) { return u.indexOf('data:') !== 0 && u.charAt(0) !== '#'; }   // o que a imagem SVG não alcança sozinha
  function cmdUrls(txt, base, cache) {   // os url() de um texto de CSS → data: (relativos ao endereço de quem os escreveu)
    var us = [];
    txt.replace(CMD_URL, function (x, q, u) { if (cmdFora(u)) us.push(u); return x; });
    return Promise.all(us.map(function (u) { return cmdDado(new URL(u, base).href, cache); })).then(function (ds) {
      var i = 0; return txt.replace(CMD_URL, function (x, q, u) { return cmdFora(u) ? 'url("' + ds[i++] + '")' : x; });
    });
  }
  function cmdRetrata() {
    var W = innerWidth, H = innerHeight, k = Math.min(devicePixelRatio || 1, 3), raiz = document.documentElement, copia = raiz.cloneNode(true), cache = {}, vai = [];
    var de = raiz.querySelectorAll('*'), pa = copia.querySelectorAll('*'), vivos = new Set();
    (document.getAnimations ? document.getAnimations() : []).forEach(function (a) { if (a.effect && a.effect.target) vivos.add(a.effect.target); });
    [].forEach.call(de, function (a, i) {
      var b = pa[i], t = a.tagName;
      if (t === 'SCRIPT' || t === 'NOSCRIPT' || t === 'LINK' || t === 'STYLE' || t === 'IFRAME') return b.remove();   // o CSS vai inteiro numa folha só
      if (vivos.has(a)) { var cs = getComputedStyle(a); b.style.animation = 'none'; b.style.transition = 'none'; b.style.opacity = cs.opacity; b.style.transform = cs.transform; }
      if (t === 'INPUT') { if (a.type === 'checkbox' || a.type === 'radio') b.toggleAttribute('checked', a.checked); else b.setAttribute('value', a.value); }
      else if (t === 'TEXTAREA') b.textContent = a.value;
      else if (t === 'SELECT') [].forEach.call(b.options, function (op, j) { op.toggleAttribute('selected', a.options[j].selected); });
      else if (t === 'CANVAS') { try { var im = document.createElement('img'); [].forEach.call(a.attributes, function (x) { im.setAttribute(x.name, x.value); }); im.setAttribute('src', a.toDataURL()); b.replaceWith(im); } catch (e) {} }
      else if (t === 'IMG' && a.currentSrc && cmdFora(a.currentSrc)) { b.removeAttribute('srcset'); vai.push(cmdDado(a.currentSrc, cache).then(function (d) { b.setAttribute('src', d); })); }
      var st = b.getAttribute('style');
      if (st && st.indexOf('url(') >= 0) vai.push(cmdUrls(st, location.href, cache).then(function (s) { b.setAttribute('style', s); }));
      if ((a.scrollTop || a.scrollLeft) && a !== raiz && a !== document.body)   // a lista rolada: o conteúdo anda o que ela rolou
        [].forEach.call(b.children, function (c) { c.style.translate = -a.scrollLeft + 'px ' + -a.scrollTop + 'px'; });
    });
    copia.style.marginTop = -scrollY + 'px';   // a rolagem da tela (o fixo continua fixo: ele é da janela da imagem)
    var folhas = [].map.call(document.styleSheets, function (s) {
      var txt = ''; try { txt = [].map.call(s.cssRules, function (r) { return r.cssText; }).join('\n'); } catch (e) {}
      return cmdUrls(txt, s.href || location.href, cache);
    });
    return Promise.all(vai.concat(folhas)).then(function (r) {
      var css = document.createElement('style'); css.textContent = r.slice(vai.length).join('\n');
      (copia.querySelector('head') || copia).appendChild(css);
      var svg = '<svg xmlns="http://www.w3.org/2000/svg" width="' + W + '" height="' + H + '"><foreignObject x="0" y="0" width="100%" height="100%">' +
        new XMLSerializer().serializeToString(copia) + '</foreignObject></svg>';
      return new Promise(function (ok, nao) {
        var im = new Image(); im.onload = function () { ok(im); }; im.onerror = function () { nao(new Error('a foto do cômodo não saiu')); };
        im.src = 'data:image/svg+xml;charset=utf-8,' + encodeURIComponent(svg);
      });
    }).then(function (im) {
      var cv = document.createElement('canvas'), c = cv.getContext('2d'); cv.width = Math.round(W * k); cv.height = Math.round(H * k);
      c.fillStyle = getComputedStyle(document.body).backgroundColor || '#000'; c.fillRect(0, 0, cv.width, cv.height);
      c.drawImage(im, 0, 0, cv.width, cv.height);
      var q = 0.86, u; do { u = cv.toDataURL('image/jpeg', q); q -= 0.08; } while (u.length * 0.75 > 390 * 1024 && q > 0.3);
      return { jpg: u.slice(u.indexOf(',') + 1) };
    });
  }
