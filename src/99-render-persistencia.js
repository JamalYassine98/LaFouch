  // ===== Render geral e persistência (localStorage + IndexedDB). =====
  // Redesenha o app e agenda o salvamento.
  var RENDER_TICK = 0;
  // Passos que cada família pendura no render (num lugar só, na ordem em que os arquivos entram): antesRender(f) e aposRender(f).
  // Um passo com erro não impede os outros nem o desenho da tela.
  function antesRender(f) {
    (render.antes = render.antes || []).push(f);
  }
  function aposRender(f) {
    (render.depois = render.depois || []).push(f);
  }
  function renderPassos(l) {
    (l || []).forEach(function (f) {
      try {
        f();
      } catch (e) {}
    });
  }
  function render() {
    renderPassos(render.antes);
    renderBase();
    renderPassos(render.depois);
  }
  function renderBase() {
    RENDER_TICK++;
    try {
      ppSync();
    } catch (e) {}
    try {
      refreshRefList();
    } catch (e) {}
    var sy = window.pageYOffset || 0,
      msc = ovScrollGet();
    syncBulk();
    try {
      identSync();
    } catch (e) {}
    renderEstoque();
    renderEstoqueAbas();
    renderAddExtras();
    renderVendas();
    if (S.view === 'vendas') cjDepois();
    if (S.ebSel || $('ebBar')) ebDecora();
    renderNav();
    try {
      notifVerifica();
    } catch (e) {}
    renderInicio();
    renderPedidos();
    renderLojaOnline();
    uniAbasFill();
    renderClientes();
    pagCliRender();
    renderNotif();
    renderMesa();
    renderRobo();
    renderCentral();
    renderStBib();
    renderStBol();
    renderStCad();
    renderStAula();
    renderElia();
    renderCaso();
    renderSalaArgus();
    chatConversa();
    renderArgCam();
    renderArgFotos();
    renderArgPend();
    renderReuCam();
    cmdPoe();
    renderDash();
    renderCaixa();
    renderDesp();
    renderFx();
    renderHist();
    renderAjustes();
    renderDay();
    saveSoon();
    // 'instant' porque o CSS tem scroll-behavior:smooth: sem isso a tela descia ao topo (render recria a página) e voltava rolando.
    if ((window.pageYOffset || 0) !== sy) window.scrollTo({ top: sy, left: 0, behavior: 'instant' });
    ovScrollSet(msc);
  }
  // Janelas e telas por cima (editar produto, carrinho, lote…) são recriadas a cada render: guarda e devolve a rolagem delas, para a tela não pular para o topo.
  var OVSEL = '.modal:not([hidden]),.catov:not([hidden]),[role=dialog]:not([hidden])';
  function ovChave(m) {
    return m.id || m.getAttribute('aria-label') || '';
  }
  function ovScrollGet() {
    var l = [];
    try {
      Array.prototype.forEach.call(document.querySelectorAll(OVSEL), function (m) {
        var b = m.querySelector('.modal-box'),
          k = ovChave(m);
        if (k && (m.scrollTop || (b && b.scrollTop))) l.push([k, m.scrollTop, b ? b.scrollTop : 0]);
      });
    } catch (e) {}
    return l;
  }
  function ovScrollSet(l) {
    if (!l || !l.length) return;
    try {
      var ms = document.querySelectorAll(OVSEL);
      l.forEach(function (x) {
        Array.prototype.forEach.call(ms, function (m) {
          if (ovChave(m) !== x[0]) return;
          var b = m.querySelector('.modal-box');
          if (x[1] && m.scrollTop !== x[1]) m.scrollTop = x[1];
          if (x[2] && b && b.scrollTop !== x[2]) b.scrollTop = x[2];
        });
      });
    } catch (e) {}
  }

  /* ---------- fotos: miniatura (catálogo) + original em alta (IndexedDB, bem mais espaço que o localStorage) */
  function thumbOf(cv) {
    var m = 900,
      sc = Math.min(1, m / Math.max(cv.width, cv.height)),
      c = mkCanvas(Math.round(cv.width * sc), Math.round(cv.height * sc)),
      g = c.getContext('2d');
    g.imageSmoothingQuality = 'high';
    g.fillStyle = '#fff';
    g.fillRect(0, 0, c.width, c.height);
    g.drawImage(cv, 0, 0, c.width, c.height);
    return c.toDataURL('image/jpeg', 0.88);
  }
  var IDBOK = false,
    FS = {},
    idbP = null;
  // Abre o IndexedDB das fotos.
  function idb() {
    if (idbP) return idbP;
    idbP = new Promise(function (ok, no) {
      try {
        var r = indexedDB.open('lafouch-fotos', 2);
        r.onupgradeneeded = function () {
          var d = r.result;
          // v437+: 'estado' guarda as listas grandes (vendas…), sem o limite de ~5 MB do localStorage
          ['fotos', 'hq', 'estado'].forEach(function (n) {
            if (!d.objectStoreNames.contains(n)) d.createObjectStore(n);
          });
        };
        r.onsuccess = function () {
          IDBOK = true;
          ok(r.result);
        };
        r.onerror = function () {
          no(r.error);
        };
        r.onblocked = function () {
          no('blocked');
        };
      } catch (e) {
        no(e);
      }
    });
    return idbP;
  }
  // Executa uma transação no IndexedDB.
  function idbDo(store, mode, fn) {
    return idb().then(function (d) {
      return new Promise(function (ok, no) {
        var t = d.transaction(store, mode),
          o = t.objectStore(store),
          res = fn(o);
        t.oncomplete = function () {
          ok(res && res.result);
        };
        t.onerror = function () {
          no(t.error);
        };
        t.onabort = function () {
          no(t.error);
        };
      });
    });
  }
  // Guarda a foto (miniatura + original).
  function setFoto(k, thumb, hq) {
    S.fotos[k] = thumb;
    if (S._pendLig && typeof pendDepoisDeSalvar === 'function') {
      try {
        pendDepoisDeSalvar(k);
      } catch (e) {}
    }
    if (hq && hq !== thumb)
      idbDo('hq', 'readwrite', function (o) {
        return o.put(hq, k);
      }).catch(function () {});
  }
  // Grava as fotos pendentes no IndexedDB.
  function saveFotos() {
    if (!IDBOK) return;
    var k;
    for (k in S.fotos)
      if (FS[k] !== S.fotos[k]) {
        (function (kk, v) {
          idbDo('fotos', 'readwrite', function (o) {
            return o.put(v, kk);
          })
            .then(function () {
              FS[kk] = v;
            })
            .catch(function () {});
        })(k, S.fotos[k]);
      }
    for (k in FS)
      if (!(k in S.fotos)) {
        (function (kk) {
          delete FS[kk];
          idbDo('fotos', 'readwrite', function (o) {
            return o.delete(kk);
          }).catch(function () {});
          idbDo('hq', 'readwrite', function (o) {
            return o.delete(kk);
          }).catch(function () {});
        })(k);
      }
  }
  // Carrega as fotos do IndexedDB.
  function loadFotos() {
    idb()
      .then(function (d) {
        return new Promise(function (ok, no) {
          var t = d.transaction('fotos', 'readonly'),
            o = t.objectStore('fotos'),
            c = o.openCursor(),
            got = {};
          c.onsuccess = function () {
            var cur = c.result;
            if (cur) {
              got[cur.key] = cur.value;
              cur.continue();
            }
          };
          t.oncomplete = function () {
            ok(got);
          };
          t.onerror = function () {
            no(t.error);
          };
        });
      })
      .then(function (got) {
        var k;
        for (k in got) {
          FS[k] = got[k];
          if (!S.fotos[k]) S.fotos[k] = got[k];
        }
        saveFotos();
        if (window.__DBG) window.__SF = Object.keys(S.fotos);
        render();
      })
      .catch(function () {});
  }
  var SK = 'lafouch_demo_v1',
    PERSIST = [
      'rascunho',
      'uniao1',
      'nuvem',
      'pprice',
      'pcanal',
      'vitrine',
      'vitDias',
      'esgDesde',
      'vitPend',
      'vitFoto',
      'vitErr',
      'excl',
      'nvHash',
      'cad',
      'memo',
      'cadInit',
      'rateio',
      'faixaAuto',
      'vModo',
      'novoEm',
      'novoBase',
      'cat2',
      'cvCfg',
      'grp',
      'clientes',
      'cliNext',
      'inicioCli',
      'inicioMkt',
      'inicioB9',
      'pnlRes',
      'inicioEst',
      'estMont',
      'estPerfil',
      'fotoNota',
      'estPend',
      'mkt',
      'inicioOnl',
      'notaCidade',
      'maxVar',
      'items',
      'sales',
      'saleSeq',
      'exp',
      'nextExp',
      'imprev',
      'dlog',
      'elog',
      'cambios',
      'compras',
      'melhUso',
      'cash',
      'ini',
      'palette',
      'formats',
      'matX',
      'brindes',
      'desc',
      'melhPeca',
      'fxHist',
      'lm',
      'objetivos',
      'metaHist',
      'cxAv',
      'siteOf',
      'siteFora',
      'pTeste',
      'pTeste16',
      'lcPed',
      'cpV',
      'fpOk',
      'siteAutoLote',
      'superEv',
      'saidaSite',
      'dstFraco',
      'dstGir',
      'dstVis',
      'siteAn',
      'semSiteX',
      'semSiteV',
      'devAviso',
      'cupFila',
      'cupTipos',
      'cupLista',
      'cupAvL',
      'encAv',
      'fxPer',
      'fxAvisos',
      'siteFx',
      'tabelas',
      'ataCalc', // 65b: colchão do atacado e quando o Titan calculou as margens
      'tabAtiva',
      'fxReal',
      'fxc',
      'colchUsd',
      'repQuitUsd',
      'colchUsos',
      'fxBaratoUlt',
      'sold',
      'lotes',
      'tiposX',
      'tiposDel',
      'tiposOrd',
      'pnome',
      'cpay',
      'faixas',
      'pfaixa',
      'linhaFix',
      'pAuto',
      'pTrava',
      'metaUsd',
      'appStart',
      'sugIgn',
      'backupTs',
      'contagens',
      'conf',
      'tolUsd',
      'retiradas',
      'descartes',
      'totM',
      'notifs',
      'pedidos',
      'pedNext',
      'baixaAuto', 'temaOf', 'temaRes', 'temaNao', 'temaOrc', 'temaMail', 'ataContas', 'ataPeds', 'ataLotes', 'cntFech', 'ataConvMax', 'fotoOk', 'fotoRev', 'ataPub', 'guardMudo', 'recentes', 'fnTab', 'fretes', 'ivaCompraPct', 'baixaAutoV', 'fechos', 'fechoAdia', 'espera',
      'resPend',
      'resLimpo1',
      'resOrfH',
      'resPendH',
      'resOrf',
      'syncOn',
      'syncPend',
      'atv',
      'atvPp',
      'fotosH',
      'fotosV',
      'fotosRest',
      'aparelho',
      'syncSnap',
      'syncSeq',
      'syncFeitos',
      'syncOut',
      'syncCur',
      'aparNome',
      'syncCfgTs',
      'syncPutTs',
      'fxMgUlt',
      'inicioT',
      'barra',
      'grupos',
      'famV', // 149r: número da tabela das famílias já aplicada neste aparelho (antes as marcas não eram guardadas e a tabela voltava a cada abertura)
      'famMex',
      'attr',
      'site',
      'num',
      'numNext',
      'pnAuto',
      'descAuto',
      'confCx',
      'ccLemb',
      'formas',
      'pinHash',
      'pinN',
      'pinSalt',
      'bioOn',
      'avisos',
      'lockMin',
      'lockSens',
      'arqRes',
      'arqAte',
      'arqVolta',
      'arqDia',
      'giros',
      'giroPend',
      'giroSite',
      'giroIni',
      'vistas',
      'vistasTs',
      'tvMesa',   // a mesa aberta volta depois de o app reiniciar (dono 06/12 22:06)
      'chat',   // AS CONVERSAS (dono 14/12 15:17: "Quando reinicio o app as mensagens bugam"): a conversa com os robôs e as sessões volta inteira
                // depois de o app reiniciar (até 14/12 ela morava só na memória: reiniciar apagava tudo e sobravam só as mensagens da mesa)
      'elia',   // as aulas da Bíblia que o dono fez e o caderno dele (familias/elia.js): só neste aparelho e na cópia de segurança
      'chatEnt',   // a hora da última fala que entrou na conversa sem ele ter perguntado (chat-unico: chatEntrada)
      'reuChama'
    ];
  // Carrega o estado salvo.
  function loadSaved() {
    try {
      var j = localStorage.getItem(SK);
      if (!j) return;
      var d = JSON.parse(j);
      LS_TS = +d._ts || 0;
      LS_BIGIDB = !!d._bigIdb;
      PERSIST.forEach(function (k) {
        if (d[k] !== undefined) S[k] = d[k];
      });
      if (d.grp === undefined) S.grp = [];
      try {
        dedupeItems();
      } catch (e) {}
      try {
        window.__cleanN = cleanDb();
      } catch (e) {
        window.__cleanErr = String(e);
      }
      if (d.fotos && typeof d.fotos === 'object') S.fotos = d.fotos;
      var lp = S.fxHist[S.fxHist.length - 1];
      if (lp) {
        S.fx.pyg = lp.pyg;
        S.fx.brl = lp.brl;
      }
    } catch (e) {}
  }
  var saveT = 0;
  // ===== Salvamento seguro (v438) =====
  // As listas grandes (vendas, base da sincronização, históricos) vão para o IndexedDB ('estado'/'big'), que não tem o
  // limite de ~5 MB do localStorage. O resto continua no localStorage. Se algum salvamento falhar, aparece um aviso grande
  // (antes o erro era engolido e o app parava de salvar sem avisar).
  var BIG = ['sales', 'syncSnap', 'elog', 'dlog', 'fechos', 'cpay'],
    LS_TS = 0,
    LS_BIGIDB = false,
    BIG_PRONTO = false, // só grava as listas grandes no IndexedDB depois de ter lido o que já estava lá
    BIG_IDB = false; // o IndexedDB está guardando as listas grandes
  function estadoCarrega() {
    return idbDo('estado', 'readonly', function (o) {
      return o.get('big');
    }).then(
      function (rec) {
        if (rec && rec.d && (LS_BIGIDB || (+rec.ts || 0) >= LS_TS)) {
          BIG.forEach(function (k) {
            if (rec.d[k] !== undefined) S[k] = rec.d[k];
          });
          BIG_IDB = true;
        }
        BIG_PRONTO = true;
      },
      function () {
        BIG_PRONTO = true;
      }
    );
  }
  function salvoAviso(ok) {
    var b = document.getElementById('lfSalvoErr');
    if (ok) {
      if (b) b.remove();
      return;
    }
    if (b) return;
    b = document.createElement('div');
    b.id = 'lfSalvoErr';
    b.className = 'lfSalvoErr';
    b.setAttribute('role', 'alert');
    b.innerHTML = '<b>Não consegui salvar os últimos dados neste aparelho</b><span>Não feche o app. Faça uma cópia em Ajustes › Cópias e nuvem e me avise.</span><button type="button" class="mini" id="lfSalvoTenta">Tentar de novo</button>';
    document.body.appendChild(b);
    b.querySelector('#lfSalvoTenta').onclick = function () {
      salvarAgora();
    };
  }
  function salvarAgora() {
    if (CANAL.comodo) return true;   // o cômodo de uma sessão guarda PELA CASA, pela ordem (src/nucleo/comodos.js, cmdOrdem): um escritor só
    var d = {},
      okLs = true,
      grandes = BIG_PRONTO && IDBOK;
    // ainda não leu o IndexedDB e as listas grandes estão lá: NUNCA grava listas grandes (vazias) por cima
    var semGrandes = grandes || (!BIG_PRONTO && LS_BIGIDB);
    PERSIST.forEach(function (k) {
      if (!(semGrandes && BIG.indexOf(k) >= 0)) d[k] = S[k];
    });
    if (!IDBOK) d.fotos = S.fotos;
    d._ts = Date.now();
    if (!grandes && semGrandes) d._bigIdb = 1;
    var falhou = function () {
      // IndexedDB falhou: tenta tudo no localStorage (como antes)
      if (!BIG_PRONTO) return salvoAviso(false);
      var d2 = {};
      PERSIST.forEach(function (k) {
        d2[k] = S[k];
      });
      d2._ts = Date.now();
      try {
        localStorage.setItem(SK, JSON.stringify(d2));
        BIG_IDB = false;
        salvoAviso(true);
      } catch (e) {
        salvoAviso(false);
      }
    };
    if (grandes) {
      var big = {};
      BIG.forEach(function (k) {
        if (PERSIST.indexOf(k) >= 0) big[k] = S[k];
      });
      d._bigIdb = 1;
      idbDo('estado', 'readwrite', function (o) {
        return o.put({ ts: d._ts, d: big }, 'big');
      }).then(function () {
        BIG_IDB = true;
        try {
          localStorage.setItem(SK, JSON.stringify(d));
          salvoAviso(true);
        } catch (e) {
          salvoAviso(false);
        }
      }, falhou);
    } else {
      try {
        localStorage.setItem(SK, JSON.stringify(d));
        salvoAviso(true);
      } catch (e) {
        okLs = false;
        salvoAviso(false);
      }
    }
    cmdEspalha();   // os cômodos abertos recebem os dados como ficaram
    return okLs;
  }
  // Agenda o salvamento (debounce).
  function saveSoon() {
    if (CANAL.comodo) return;   // o cômodo não escreve: o que a ordem da sessão mudou vai à casa (src/nucleo/comodos.js, cmdOrdem)
    clearTimeout(saveT);
    saveT = setTimeout(function () {
      salvarAgora();
      saveFotos();
      try {
        if (S.syncOn) syncAgenda();
      } catch (e) {}
      try {
        if (typeof vitAgora === 'function') vitAgora();
      } catch (e) {}
      try {
        if (typeof exclConfere === 'function') exclConfere();
      } catch (e) {}
      try {
        if (typeof leitMigra === 'function') leitMigra();
      } catch (e) {}
      try {
        pTesteMigra();
      } catch (e) {}
    }, 400);
  }
  var haviaSalvo = false;
  try {
    haviaSalvo = !!localStorage.getItem(SK);
  } catch (e) {}
  loadSaved();
  if (CANAL.comodo) cmdSoLe();   // o cômodo: a casa sem as chaves do dono (a nuvem, o PIN)
  // v438: espera o IndexedDB entregar as listas grandes antes de abrir o app (limite de 1,5 s; se demorar, abre assim mesmo
  // e NÃO grava as listas grandes até ler o que estava lá).
  function lfBoot() {
    if (lfBoot.f) return;
    lfBoot.f = 1;
  // app recém-instalado (nada salvo): abre limpo, com os modelos do catálogo. O modo de teste (#test) mantém o exemplo.
  if (!haviaSalvo && !/#test/.test(location.hash)) primeiroUso();
  iniciarLock();
  syncTipos();
  try {
    leitMigra();
  } catch (e) {}
  render();
  loadFotos();
  // Gancho de teste: expõe funções internas só quando a URL termina em #test (usado por tests/).
  if (/(^|[#&])test\b/.test(location.hash))
    window.__LF = {
      btol: btol, leitMigra: leitMigra, leitNome: leitNome, vitProduto: vitProduto, lfaFecha: lfaFecha, tipoTrocaAbre: tipoTrocaAbre,
      barMoedas: barMoedas, grpIcoPar: grpIcoPar, grpNomeSugerido: grpNomeSugerido, pnlFaixa: pnlFaixa, onlPainel: onlPainel, inicioGo: inicioGo, navOn: navOn,
      ofertaFim: ofertaFim, siteMaisVendidas: function () { MV_CACHE.ts = 0; return siteMaisVendidas(); }, compLeTexto: compLeTexto, fichaLinhas: fichaLinhas, impBytes: impBytes,
      loadMsg: loadMsg, animGraficos: animGraficos, progAnim: progAnim, obturadorVoa: obturadorVoa, leitorVisor: leitorVisor, siteFx: siteFx, saidaSiteAtiva: saidaSiteAtiva, siteCupMax: siteCupMax, cupSimula: cupSimula, cupCaixaAplica: cupCaixaAplica, cupValeuHtml: cupValeuHtml, dstFraca: dstFraca, nvDestaque: nvDestaque, lfToast: lfToast, brTotais: brTotais, linhaDe: linhaDe, atdDesceu: atdDesceu, cartLeve2: cartLeve2, paPlano: paPlano, paRevisa: paRevisa, paDesfaz: paDesfaz, paFraca: paFraca, paParado: paParado, atdViu: atdViu, atdFim: atdFim, parecidas: parecidas, lmLer: lmLer, lmAvisaParada: lmAvisaParada, metaCardHtml: metaCardHtml, metaMes: metaMes, metaCalc: metaCalc, objPlano: objPlano, objExtra: objExtra, melhPecaAuto: melhPecaAuto, fxVeredito: fxVeredito, fxSerie: fxSerie, fxAbaHtml: fxAbaHtml, fxRepo: fxRepo, siteOfRevisa: siteOfRevisa, siteOfPct: siteOfPct, sitePrecoOferta: sitePrecoOferta, encalhadas: encalhadas, lmUsdLoja: lmUsdLoja, siteFxConfere: siteFxConfere, fxDaCasa: fxDaCasa, siteQueda: siteQueda, lmGrava: lmGrava, gsDeUsd: gsDeUsd, fpProcessa: fpProcessa, camOpen: camOpen, fpResultado: fpResultado, fpChaves: fpChaves, lcLista: lcLista, estProcessa: estProcessa, estFila: estFila, estResultado: estResultado, estAbre: estAbre, estDepoisFoto: estDepoisFoto, estDestino: estDestino, estTutorial: estTutorial, mkLegenda: mkLegenda, mkFatos: mkFatos, mkPlano: mkPlano, mkDatas: mkDatas, mkPascoa: mkPascoa,
      nvPack: nvPack, nvUnpack: nvUnpack, nvToken: nvToken, fotoPend: fotoPend, fotoPendModelos: fotoPendModelos, fotosFila: fotosFila, fmSigDe: fmSigDe, fmScore: fmScore, fmRank: fmRank, cpMenu: cpMenu, cpNota: cpNota, cpCria: cpCria, cpEntrada: cpEntrada, fmAnalisa: fmAnalisa, fmPecas: fmPecas, fmParecido: fmParecido, fmNaoAchei: fmNaoAchei, fmLeEtiqueta: fmLeEtiqueta,
      S: S, vitDocBody: vitDocBody, giroSiteFila: giroSiteFila, lucroUnico: lucroUnico, lucroDesceAte: lucroDesceAte, ataMargem: ataMargem, ataConta: ataConta, deHonesto: deHonesto, deInfo: deInfo, ofertaJanela: ofertaJanela, titanEstado: titanEstado, lucroCustoGs: lucroCustoGs, lrVenda: lrVenda, lucroPecaHtml: lucroPecaHtml, cntPrecoHtml: cntPrecoHtml, estGiro: estGiro, estGiroAuto: estGiroAuto, giroGv: giroGv, giroGn: giroGn, giroPrepara: giroPrepara, giroComprime: giroComprime, resSolta: resSolta, resOrfas: resOrfas, resFlush: resFlush, resBusca: resBusca, resOrfasNuvem: resOrfasNuvem, resFlushH: resFlushH, resOtZera: function () { RES_OT = 0; }, resEstSet: function (o) { RES_EST = o; }, vistasNaoVendidas: vistasNaoVendidas, mcInicio: mcInicio, mcSair: mcSair, mcAplica: mcAplica, cfSelos: cfSelos, renderDeNovo: renderDeNovo, setFoto: setFoto, lcPedResumoHtml: lcPedResumoHtml, lcForn: lcForn, arqRoda: arqRoda, arqVolta: arqVolta, arqCorte: arqCorte, arqCopia: arqCopia, salvarAgora: salvarAgora, siteFxConfere: siteFxConfere, sitePreco: sitePreco, precoTab: precoTab, tabSugestao: tabSugestao, tabAplicaCarrinho: tabAplicaCarrinho, tabMensagem: tabMensagem, pedCliente: pedCliente, cliAchar: cliAchar, fxMargemInfo: fxMargemInfo, fxLoja: fxLoja, identSync: identSync, nomeAuto: nomeAuto, numOf: numOf, attrOf: attrOf, setAttr: setAttr, pubNome: pubNome, identTxt: identTxt, calcSale: calcSale, colchao: colchao, reservas: reservas, conv: conv, ratePyg: ratePyg,
      walletGs: walletGs, parseDec: parseDec, gUnit: gUnit, gOwn: gOwn, gTot: gTot, grpDet: grpDet,
      grpTot: grpTot, grpFalta: grpFalta, effCusto: effCusto, parseLote: parseLote, parsePedido: parsePedido, parseHaste: parseHaste,
      parseVote: parseVote, flatParse: flatParse, numAmt: numAmt, hKey: hKey, lev: lev, normRef: normRef,
      nrm: nrm, normGrau: normGrau, totalMensal: totalMensal, contasPeca: contasPeca, lotCharge: lotCharge,
      lotRefund: lotRefund, lotAdjust: lotAdjust, cleanDb: cleanDb, dedupeItems: dedupeItems, render: render,
      lotesHist: lotesHist, periodSales: periodSales, sumBy: sumBy, saveSoon: saveSoon, mkMatch: mkMatch,
      setView: setView, mkCanvas: mkCanvas, lancarCompra: lancarCompra,
      lancarMelhoria: lancarMelhoria, lancarImprevisto: lancarImprevisto, lancarPagamento: lancarPagamento,
      desfazerPagamento: desfazerPagamento, hashPinAntigo: hashPinAntigo, confereHash: confereHash, pisoPeca: pisoPeca, faixaOf: faixaOf, contasPeca: contasPeca, volTipos: volTipos, nvDestaque: nvDestaque, vitProduto: vitProduto, ofertaManut: ofertaManut, ofertaFim: ofertaFim, vitConfere: vitConfere, pixEmailCheca: pixEmailCheca, c149Trava: c149Trava, appLib: appLib, estFotoServe: estFotoServe, cntDecisoes: cntDecisoes, pixSemParItens: pixSemParItens, rowLabel: rowLabel, renderDetail: function (ref, opt) { return renderDetail(ref, opt); }, nDias: nDias, precosTelaHtml: precosTelaHtml, lkSolto: lkSolto, lkLinha: lkLinha, camNivelDe: camNivelDe, confereGiro: confereGiro, estTem: estTem, pn: pn, invPrecosAcorrigir: invPrecosAcorrigir, notifAgora: notifAgora, invResumo: invResumo, invParados: invParados, lfJanela: lfJanela, popErr: popErr, lcThumb: lcThumb, contVelhos: contVelhos, paginas: paginas, cpVagas: cpVagas, cpFluxo: cpFluxo, cpMensagem: cpMensagem, aprendeFator: aprendeFator, primeiraCompraTipos: primeiraCompraTipos, estGaleria: estGaleria, corNova: corNova, coresDaLoja: coresDaLoja, corProximaClasse: corProximaClasse, estGiroGuarda: estGiroGuarda, galQuadro: galQuadro, galGrausPorPx: galGrausPorPx, estCamTag: estCamTag, c149Cabe: c149Cabe, medeQuadro: medeQuadro, cupTemaProx: cupTemaProx, semanaTema: semanaTema, giroGrava: giroGrava, estGiroEscolhe: estGiroEscolhe, vistasBusca: vistasBusca, vitNuvemTira: vitNuvemTira, siteFaltaDados: siteFaltaDados, pTesteMigra: pTesteMigra, siteAviso: siteAviso, siteSet: siteSet, vitSync: vitSync, fillAdd: fillAdd, sazonFator: sazonFator, calcPacote: calcPacote, prodStats: prodStats, reposicao: reposicao, parados: parados, curvaAbc: curvaAbc, sugestoes: sugestoes, metaInfo: metaInfo, backupDados: backupDados, volumeEfetivo: volumeEfetivo, restaurarDados: restaurarDados, abaixoDoPiso: abaixoDoPiso, perdasPropositais: perdasPropositais, ACT: ACT, logDespesa: logDespesa, entradaEstoque: entradaEstoque, syncTipos: syncTipos, avisosVenc: avisosVenc, efeitoCambio: efeitoCambio, reservaCambioContas: reservaCambioContas, expOrig: expOrig, proxVenc: proxVenc, resultadoMes: resultadoMes, fluxoCaixa: fluxoCaixa, capitalEstoque: capitalEstoque, dolarFavoravel: dolarFavoravel, cotacaoPar: cotacaoPar, primeiroUso: primeiroUso, precoPerigoso: precoPerigoso, formaSel: formaSel, hashPin: hashPin, exigirAuth: exigirAuth, pinAtivo: pinAtivo, resultadoCsv: resultadoCsv, ccDias: ccDias, addSale: addSale, periodoAtual: periodoAtual, vendasPeriodo: vendasPeriodo, showSplit: showSplit, cartFinalizar: cartFinalizar, totFmt: totFmt, rFmt: rFmt, livre3: livre3, trocarPlano: trocarPlano, trocarRegistrar: trocarRegistrar, trocarDesfazer: trocarDesfazer, trocarLivre: trocarLivre, fonteDolar: fonteDolar, separacaoMoedas: separacaoMoedas, rateDe: rateDe, fxLoja: fxLoja, FX_MARGEM: FX_MARGEM, tFor: tFor, cartPrevia: cartPrevia, gs: gs, tipoOf: tipoOf, descartar: descartar, ajusteEstoque: ajusteEstoque, exclusaoEstoque: exclusaoEstoque, limpaRefExcluido: limpaRefExcluido, refAuto: refAuto, pisoDoRef: pisoDoRef, siteCheck: siteCheck, quickOpen: quickOpen, quickGo: quickGo, simRank: simRank, imgSig: imgSig, lfEntrada: lfEntrada, cloneDe: cloneDe, rascunhoGuardar: rascunhoGuardar, warpDoc: warpDoc
    };
  if (CANAL.comodo) cmdChegou();   // o cômodo aberto (o app inteiro de pé): avisa o app do dono (src/nucleo/comodos.js)
  }
  var lfBootT = setTimeout(lfBoot, 1500);
  estadoCarrega().then(function () {
    clearTimeout(lfBootT);
    try {
      arqLe().catch(function () {});
    } catch (e) {}
    if (lfBoot.f) {
      render();
      return;
    }
    lfBoot();
  });
