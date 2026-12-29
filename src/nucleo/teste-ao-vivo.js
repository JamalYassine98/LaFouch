  // ===== TESTE AO VIVO NO CELULAR (esboço de 30/11, Fila 123; conceito work/s429/teste-ao-vivo/CONCEITO.md) =====
  // SÓ no "LaFouch Teste" (CANAL.aoVivo, decidido no src/nucleo/canal.js): o oficial nunca mostra a linha nem liga a sala.
  // O dono toca em Ajustes › "Ligar laboratório" (antes "Testar com o Claude"; dono 05/12 12:00): nasce um código de 6 números que vale 1 hora; ele manda o código na conversa,
  // a sessão entra na SALA da nuvem de teste com ele e manda roteiros; o app executa e devolve só o resumo e a foto do que deu
  // diferente. Um estado só (TV), uma janela só e a MESMA faixa do canal ("TESTE · vNNN") mostrando o que está acontecendo.
  // A SALA (contrato: work/esbocos/teste-ao-vivo/COMO-FAZER.md, "O CONTRATO DA SALA"): salas/{código} no Firestore de teste,
  // ordens/0001… (a sessão escreve, uma ação do VOCABULÁRIO fechado cada), respostas/0001… (o aparelho escreve). Login = o mesmo do
  // relatório (relConta). Nada vindo da nuvem é código: só o vocabulário abaixo.
  // O CORPO DO ARGUS, SEMPRE (dono 21/12 16:47–16:50: "o vigia tem que estar por padrão, sem a necessidade de uma mesa aberta" · "a mesa aberta
  // SÓ PARA VOCÊ ENTRAR"; o fluxograma aprovado: work/esbocos/vigia): o app do Teste abre a sala SOZINHO e a mantém (tvCorpoLiga) — por ela o
  // Argus tem mãos e olhos aqui (o vigia do PC: só o corpo, não conversa). A MESA ABERTA é só o Claudinho chamado ou na sala (tvMesa): só
  // então a faixa fica verde, o serviço do Android segura o app acordado e as ordens são lidas a cada 2 s; sem ele, o app lê as ordens
  // quando o PC o acorda pelo SINAL (o mesmo do chat: chat-unico.js, pedidoVivo) ou quando volta à frente.
  var TV = { estado: 'desligado', codigo: '', vence: 0, passo: 0, total: 0, agora: '', difs: 0, erro: '' }; // desligado · esperando · testando (a sala viva, com alguém dentro)
  var TV_HORA = 3600000;
  function tvLigado() { return typeof CANAL !== 'undefined' && CANAL.aoVivo === true; }
  function tvCodigo() { // 6 números de verdade aleatórios (o código é a chave da sala: nunca Math.random)
    var a = new Uint32Array(1); crypto.getRandomValues(a); return ('00000' + (a[0] % 1000000)).slice(-6);
  }
  function tvMesa() { return !!TV.codigo && ((S.reuChama || []).indexOf('CLAUDINHO') >= 0 || (TV.sessoes || []).indexOf('CLAUDINHO') >= 0); }   // a mesa aberta = o Claudinho chamado ou na sala
  function tvCorpo() {
    // SEM O CÓDIGO NA TELA (dono 19/12: "Remova o sistema de código, ele está obsoleto e não devia ter aqui"): a janela só diz que a mesa
    // abriu e espera. CHAMAR alguém continua onde já existia — o "Chamar ›" do cartão de cada olho na sala do Argus, o pedido no chat
    // ("fulano, vem na minha tela") e, com a pessoa na mesa, o "Chamar … à minha tela" daqui (abaixo). (A v743 pôs aqui uma segunda lista
    // de "Chamar": era repetição do que já existe e saiu na v744.)
    var na = (TV.sessoes || []).indexOf('CLAUDINHO') >= 0;
    if (!tvMesa()) return '<p class="tvTx">' + esc(TV.erro || 'A mesa está fechada.') + '</p>' +   // fechada: o mesmo verbo de chamar (a sala sem corpo também abre aqui)
      '<button type="button" class="go" data-act="tvChama">Chamar o Claudinho</button>';
    if (!na) return '<p class="tvTx">A mesa está aberta.</p><div class="tvEst"><i class="tvPt"></i>Esperando o Claudinho</div>' +
      '<button type="button" class="go pri" data-act="tvParar">Fechar a mesa</button>';
    return '<div class="tvEst on"><i class="tvPt"></i>O Claude está testando</div>' +
      '<div class="tvCod tvPasso">' + TV.passo + '<small> de ' + TV.total + '</small></div><p class="tvSub">Agora: ' + esc(TV.agora) + '</p>' +
      // QUEM ESTÁ NA MESA, e a tela do dono (dono 15/12 15:15: "eu te chamo ali mesmo"): cada um com o seu botão — "Chamar" traz à tela
      // dele NA HORA (é ele quem manda: o sim é esse toque, e vale o teste inteiro); quem está nela tem o "Tirar da minha tela"
      (TV.sessoes || []).map(function (s) {
        return TV_VEZ.de === s ? '<p class="tvSub">' + esc(tvOlhoNome(s)) + ' está na sua tela</p><button type="button" class="go" data-act="tvVezTira">Tirar da minha tela</button>'
          : '<button type="button" class="go" data-act="tvVezChama" data-id="' + esc(s) + '">Chamar ' + esc(tvOlhoNome(s)) + ' à minha tela</button>';
      }).join('') +
      '<button type="button" class="go pri" data-act="tvParar">Fechar a mesa</button>';
  }
  var TV_VEZ = { de: '', em: 0, fila: [], sim: {}, pediu: {}, quer: {} };   // quer = quem espera a vez (a ordem puxa que ainda não respondeu)   // a vez da tela do dono (tvCumpre, "OS DOIS LUGARES")
  var TV_OLHAR = { quem: '', indo: null, denovo: false, laco: null };   // quem olha a tela do dono (TV_FAZ.olhar)
  // quem pode mandar ordens à tela: os olhos da mesa (da lista única, SA_NOMES — 89a-sala-argus.js, que nasce depois deste arquivo: por isso
  // a lista é montada na 1ª vez que se usa), a sessão do Claude de fora e o Argus. As funções têm a mesma (functions/nomes.json, da casa da Stella).
  var TV_SES = null;
  function tvSessoes() { return TV_SES || (TV_SES = saDaMesa().concat(['CLAUDINHO', 'ARGUS'])); }
  function tvHora(ms) { var d = new Date(ms); return ('0' + d.getHours()).slice(-2) + ':' + ('0' + d.getMinutes()).slice(-2); }
  var tvJn = null;
  function tvJanela() {
    if (tvJn) { tvJn.corpo.innerHTML = tvCorpo(); return; }
    tvJn = lfJanela({ titulo: 'Mesa', cls: 'tvJn', monta: function (c) { c.innerHTML = tvCorpo(); }, aoFechar: function () { tvJn = null; } });
  }
  // a MESMA faixa do canal (canal.js) diz o que está acontecendo; tocar nela abre a janela da Mesa (fechada: abre a sala; em teste: para parar)
  function tvFaixa() {
    var f = document.getElementById('canalFaixa'); if (!f) return;
    if (CANAL.comodo) {   // a réplica mostra a faixa da casa como ela está (o mesmo texto e a mesma cor); tocar nela é só na tela de verdade
      var c = window.parent.document.getElementById('canalFaixa'); if (c) { f.textContent = c.textContent; f.className = c.className; }
      return;
    }
    var b = 'TESTE · v' + APP_BUILD;
    if (TV_OLHAR.laco) {   // A SUA TELA AO VIVO: a faixa de sempre fica verde e para na hora (o mesmo verde da mesa ligada — regra 17)
      f.textContent = (TV_OLHAR.quem || 'ARGUS') + ' VENDO A SUA TELA · PARAR'; f.classList.add('tvOn', 'tvBt'); f.classList.remove('tvFim');
      f.setAttribute('aria-hidden', 'false'); f.setAttribute('role', 'button'); f.setAttribute('data-act', 'tvParaVer'); cmdFaixa(); return;
    }
    var m = tvMesa();   // a faixa só fica verde com a mesa aberta (o Claudinho) ou com alguém na tela do dono; o corpo sozinho não muda a faixa
    f.textContent = b + (TV_VEZ.de ? ' · ' + tvOlhoNome(TV_VEZ.de).toUpperCase() + ' NA SUA TELA' : m ? ' · ' + ((TV.sessoes || []).indexOf('CLAUDINHO') >= 0 ? 'CLAUDINHO NA MESA' : 'CHAMANDO O CLAUDINHO') : '');
    f.classList.toggle('tvOn', m || !!TV_VEZ.de);
    // A FAIXA É O BOTÃO DO LABORATÓRIO, SEMPRE (dono 19/12: "não consigo abrir a sala de testes, ou chamar ninguém no app ao apertar a faixa
    // de teste" · "Pode"): até a v741 ela só era botão DURANTE o teste; os outros lugares de abrir a sala saíram ("Ligar laboratório" em
    // Ajustes; o cartão "Abrir mesa", 12/12) e sobrou só o pedido no chat. O toque chama o mesmo tvTeste de sempre: sala fechada ou
    // terminada → abre a sala e a janela da Mesa; esperando ou testando → a janela. (21/12: a sala é do corpo e abre sozinha; a janela chama o Claudinho)
    f.setAttribute('aria-hidden', 'false'); f.setAttribute('role', 'button'); f.setAttribute('data-act', 'tvTeste'); f.classList.add('tvBt');
    cmdFaixa();
  }
  // A MESA SOBREVIVE AO REINÍCIO (dono 06/12 22:06: "toda vez que meu celular reinicia o app, a mesa fecha, isso não pode acontecer"):
  // a mesa aberta fica guardada (S.tvMesa: o código, até quando vale e o estado) a cada mudança; ao abrir de novo, o app volta para ela
  // sozinho (tvVolta) — a sala continua viva na nuvem e as sessões nunca saíram. Fechada, vencida ou terminada: nada guardado.
  // A MESA EM SEGUNDO PLANO (dono 15/12 15:15 e 17:14): enquanto a mesa vive, o serviço "Mesa aberta" do Android (LfMesa, android-extra)
  // mantém o app acordado — fora da frente ou com a tela apagada a ronda segue lendo as ordens; acabou a mesa (Parar o teste, fechada,
  // terminada), o serviço sai. Um lugar só: quem diz se a mesa vive é o tvGuarda. APK sem o LfMesa (o de antes): não faz nada.
  var tvServ = null;
  var tvServEst = 'não pedido';   // o que o serviço respondeu ao ligar/desligar: vai no diagnóstico que as sessões leem pela sala (o erro não some mais calado)
  function tvServico(liga) {
    if (tvServ === liga) return; tvServ = liga;
    var C = window.Capacitor, M = C && C.Plugins && C.Plugins.LfMesa;
    if (!(M && M.liga)) { tvServEst = 'este APK não tem o serviço'; return; }
    (liga ? M.liga() : M.desliga()).then(function (r) { tvServEst = r && r.ligada ? 'ligado' : 'desligado'; }, function (e) { tvServEst = 'erro: ' + String((e && e.message) || e).slice(0, 160); });
  }
  function tvGuarda() {
    var viva = (TV.estado === 'esperando' || TV.estado === 'testando') && TV.codigo;
    tvServico(!!viva && tvMesa());   // o app acordado em segundo plano só com a mesa aberta (o corpo sozinho não segura o celular)
    // as ordens JÁ CUMPRIDAS fazem parte da mesa que sobrevive (15/12, achado na mesa ao atualizar para a v724: o "lido" morava só na
    // memória — o app reiniciava e REFAZIA todas as ordens da sala, uma a uma, inclusive na tela do dono)
    var novo = viva ? { codigo: TV.codigo, vence: TV.vence, estado: TV.estado, lidas: Object.keys(tvLido || {}) } : null;
    if (JSON.stringify(S.tvMesa || null) !== JSON.stringify(novo)) { S.tvMesa = novo; saveSoon(); }
  }
  function tvVolta() {
    var m = S.tvMesa;
    if (!m || !m.codigo || TV.codigo) return false;   // a sala diz se ainda vive (a ronda): nenhum relógio daqui
    // volta sabendo o que já cumpriu; mesa guardada por uma versão de antes (sem a lista) = não sabe: nada do que já está na sala é refeito
    if (m.lidas) { tvLido = {}; m.lidas.forEach(function (k) { tvLido[k] = 1; }); } else tvLido = null;
    Object.assign(TV, { codigo: m.codigo, vence: m.vence, estado: m.estado }); tvGuarda(); tvFaixa(); chatDesenha();
    tvRonda();   // o celular do dono confere a sala de novo (viva? quem está, mensagens, câmeras)
    return true;
  }
  function tvMuda(e) { var era = TV.estado; Object.assign(TV, e); tvGuarda(); tvFaixa(); if (era !== 'testando' && TV.estado === 'testando' && tvJn && tvMesa()) tvJn.fecha(true); if (TV.estado !== 'testando') { tvOlhoSai(); (function (q) { Object.keys(q).forEach(function (s) { q[s].forEach(function (p) { p[1](new Error('a sala acabou')); }); }); })(TV_VEZ.quer); TV_VEZ = { de: '', em: 0, fila: [], sim: {}, pediu: {}, quer: {} }; } cmdSegue(); chatDesenha(); if (tvJn) tvJanela(); if (S.view === 'ajustes' && typeof renderAjustes === 'function') renderAjustes();
    // a mesa mudou de estado (abriu, fechou, terminou): as telas que mostram a mesa se redesenham na hora (dono 06/12 22:46:
    // "Fechar mesa" deixava a Reunião com as câmeras e o botão, como se ela continuasse aberta)
    if (era !== TV.estado && (S.view === 'mesa' || S.view === 'argus' || S.view === 'reucam' || S.view === 'inicio')) render(); }
  // ---------- a sala na nuvem de teste (Firestore REST, como o resto do app) ----------
  var TV_DOC = function () { return 'projects/' + CANAL.nuvem.p + '/databases/(default)/documents'; };
  var TV_URL = 'https://firestore.googleapis.com/v1/';
  function tvFs(v) { // valor → Firestore
    if (v === null || v === undefined) return { nullValue: null };
    if (typeof v === 'boolean') return { booleanValue: v };
    if (typeof v === 'number') return Number.isInteger(v) ? { integerValue: String(v) } : { doubleValue: v };
    if (typeof v === 'string') return { stringValue: v };
    if (Array.isArray(v)) return { arrayValue: { values: v.map(tvFs) } };
    var f = {}; Object.keys(v).forEach(function (k) { f[k] = tvFs(v[k]); }); return { mapValue: { fields: f } };
  }
  function tvJs(v) { // Firestore → valor
    var k = Object.keys(v)[0], x = v[k];
    if (k === 'integerValue') return +x;
    if (k === 'arrayValue') return (x.values || []).map(tvJs);
    if (k === 'mapValue') { var o = {}; Object.keys(x.fields || {}).forEach(function (a) { o[a] = tvJs(x.fields[a]); }); return o; }
    if (k === 'nullValue') return null;
    return x;
  }
  function tvCom(tok, metodo, cam, corpo) {
    return fetch(TV_URL + cam, { method: metodo, headers: { 'Content-Type': 'application/json', Authorization: 'Bearer ' + tok }, body: corpo ? JSON.stringify(corpo) : undefined })
      .then(function (r) { return r.status === 404 ? null : relResposta(r); });
  }
  function tvPede(metodo, cam, corpo) { return relConta().then(function (c) { return tvCom(c.tok, metodo, cam, corpo); }); }   // o APARELHO (o login anônimo que abriu a sala): a ronda, as ordens, as fotos
  function tvCampos(o) { var f = {}; Object.keys(o).forEach(function (k) { f[k] = tvFs(o[k]); }); return f; }
  // LER SÓ O QUE É NOVO (dono 15/12 16:38 "Concordo"): a ronda roda a cada 2 s e a nuvem cobra por documento lido — reler todas as ordens e
  // todas as mensagens a cada volta estourava a cota do dia em menos de uma hora de mesa aberta. A 1ª leitura de cada mesa traz tudo; as
  // seguintes pedem só o que veio depois do último visto (as ordens pela 'criada', a hora do servidor; as mensagens pelo 'em', a hora de
  // quem escreveu — por isso com 10 min de folga) e juntam pelo NOME do documento. Quem usa recebe a lista inteira, como antes.
  var TV_JA = { cod: '', ord: null, msg: null };
  function tvJa(cod) { if (TV_JA.cod !== cod) TV_JA = { cod: cod, ord: null, msg: null }; return TV_JA; }
  function tvDoc(x) { var o = {}; Object.keys(x.fields || {}).forEach(function (k) { o[k] = tvJs(x.fields[k]); }); return o; }
  function tvMaior(m, campo) { return Object.keys(m || {}).reduce(function (a, k) { var v = String(m[k][campo] || ''); return v > a ? v : a; }, ''); }
  function tvNovos(cod, col, campo, valor, tudo) {   // → os documentos novos da coleção (todos, na 1ª vez)
    if (tudo) return tvPede('GET', TV_DOC() + '/salas/' + cod + '/' + col + '?pageSize=300').then(function (j) { return (j && j.documents) || []; });
    return tvPede('POST', TV_DOC() + '/salas/' + cod + ':runQuery', { structuredQuery: { from: [{ collectionId: col }],
      where: { fieldFilter: { field: { fieldPath: campo }, op: 'GREATER_THAN_OR_EQUAL', value: valor } }, orderBy: [{ field: { fieldPath: campo } }] } })
      .then(function (r) { return (r || []).filter(function (x) { return x.document; }).map(function (x) { return x.document; }); });
  }
  var tvN4 = function (n) { return ('000' + n).slice(-4); };
  // nasce a sala (criada = hora do servidor; vence = agora + 55 min, a folga do relógio que a regra pede)
  function tvCriaSala(cod) {
    return relConta().then(function (c) {
      var nome = TV_DOC() + '/salas/' + cod;
      return tvPede('POST', TV_DOC() + ':commit', { writes: [{
        update: { name: nome, fields: Object.assign(tvCampos({ uid: c.uid, estado: 'esperando', versao: String(APP_BUILD), passo: 0, total: 0, agora: '', difs: 0 }),
          { vence: { timestampValue: new Date(Date.now() + 55 * 60000).toISOString() } }) },
        currentDocument: { exists: false },
        updateTransforms: [{ fieldPath: 'criada', setToServerValue: 'REQUEST_TIME' }]
      }] });
    });
  }
  function tvPainel(o) { // a faixa da sala (o que a sessão vê): estado, passo, total, agora, difs
    if (!TV.codigo) return Promise.resolve();
    var mask = Object.keys(o).map(function (k) { return 'updateMask.fieldPaths=' + k; }).join('&');
    return tvPede('PATCH', TV_DOC() + '/salas/' + TV.codigo + '?' + mask + '&currentDocument.exists=true', { fields: tvCampos(o) }).catch(function () {});
  }
  // FECHAR A MESA (dono 21/12 17:24: "Você fala sala nova como se não fosse a mesma sala"): a sala é UMA só, a do corpo do Argus — fechar a
  // mesa é tirar o Claudinho DELA: sai do chamado (a porta não o deixa voltar: tvAvisaArgus) e da própria sala (o crachá dele deixa de valer
  // na hora: a regra só reconhece quem está em sessoes). Sala nova só quando a velha some de verdade (tvRonda)
  function tvTira(ses) {
    S.reuChama = (S.reuChama || []).filter(function (x) { return x !== ses; }); saveSoon();
    if (!TV.codigo) return tvFaixa();
    tvAvisaArgus(TV.codigo, TV.vence, S.reuChama);
    tvPede('PATCH', TV_DOC() + '/salas/' + TV.codigo + '?updateMask.fieldPaths=sessoes.' + ses + '&currentDocument.exists=true', { fields: {} })
      .catch(function () {}).then(function () { tvRonda(); });
    tvFaixa(); chatDesenha();
  }
  function tvApaga(cod) { if (cod) tvPede('DELETE', TV_DOC() + '/salas/' + cod).catch(function () {}); }
  // ---------- o CONDUTOR: só o vocabulário fechado (nunca código da nuvem) ----------
  var TV_A = null;
  function tvArgus() { // as peças do Argus (as mesmas do simulador e do Android: work/stella/robos/argus/motor/js, embutidas pelo build.js)
    if (!TV_A) { new Function(ARGUS_JS.base)(); TV_A = { retrato: new Function('return (' + ARGUS_JS.retrato.replace(/^\s*\/\/.*$/mg, '').trim() + ')')() }; }
    return TV_A;
  }
  // O OLHO DE CADA UM (Fila 145, aprovada 08/12 noite — work/esbocos/camera-construindo, v2 + v3.1; antes o ponteiro redondo de 04/12):
  // cada sessão na tela é um OLHO, na cor dos olhos do aro do Argus (o contorno prata-azulado, a íris de luz), com o nome ao lado. Os três
  // jeitos dele são UM elemento só, que se transforma na curva do app: OLHANDO = o olho (a íris olha para onde ele vai e o que lê; ele
  // pisca) · TOCANDO = a SETA do navegador, a ponta no ponto exato, a onda no toque, e volta a ser olho · ESCREVENDO = a barrinha I,
  // firme, andando com as letras. Nasce na 1ª ação e FICA enquanto a sala vive — parado, mais apagado (dono 04/12 01:43). Ele anda onde a
  // sessão trabalha: no CÔMODO dela (a réplica), ou na TELA DO DONO quando ela tem a vez (os dois lugares, tvCumpre) — na tela dele, um olho
  // só de cada vez. Soltou, perdeu a vez ou a sala terminou = sai da tela dele. "Reduzir movimento" = troca de jeito e de lugar sem animar.
  var TV_OLHOS = {}, TV_QUEM = '';
  function tvOlhoNome(s) { return olhoNome(s || 'ARGUS'); }   // o nome ao lado do cursor = só o nome do olho (dono 15/12 02:22; saiu o "Claude ·", de quando eram as sessões na mesa; os olhos não têm nome — 28/12: é "Argus")
  var TV_SETA = '<svg class="st" viewBox="0 0 22 26" aria-hidden="true"><path d="M2 2 L2 21 L7 16.5 L10.5 24 L13.8 22.6 L10.4 15.2 L17 15.2 Z"/></svg>';   // a seta do navegador: a ponta em (2,2)
  function tvOlho(s) {
    s = s || TV_QUEM;
    var r = TV_OLHOS[s];
    if (!r) {
      r = TV_OLHOS[s] = document.createElement('div'); r.className = 'tvOlho on'; r.setAttribute('aria-hidden', 'true');
      r.innerHTML = '<span class="w"></span><span class="o"></span><span class="ib"></span>' + TV_SETA + '<em>' + esc(tvOlhoNome(s)) + '</em>';
      r._x = innerWidth / 2; r._y = innerHeight / 2; r.style.transform = 'translate(' + r._x + 'px,' + r._y + 'px)'; document.body.appendChild(r);
      void r.offsetWidth;   // nasce no meio JÁ desenhado: o primeiro caminho anda daqui (sem isto, o 1º movimento saltava direto ao botão)
    }
    return r;
  }
  function tvOlhoSai() { Object.keys(TV_OLHOS).forEach(function (s) { TV_OLHOS[s].remove(); }); TV_OLHOS = {}; }   // a sala terminou: cada um sai da tela
  function tvPausa(ms) { return new Promise(function (ok) { setTimeout(ok, REDUCED ? 0 : ms); }); }
  // o jeito: '' = o olho · 'seta' = tocando · 'texto' = a barrinha I. A troca leva o tempo da curva (só quando muda)
  function tvOlhoJeito(j, s) {
    var r = tvOlho(s), era = r.classList.contains('seta') ? 'seta' : r.classList.contains('texto') ? 'texto' : '';
    if (era === j) return Promise.resolve(r);
    r.classList.remove('seta', 'texto'); if (j) r.classList.add(j);
    return tvPausa(300).then(function () { return r; });
  }
  // anda até (x, y) — o centro do olho, a ponta da seta ou o meio da barrinha: o mesmo ponto. A íris olha para onde ele vai. Perto da
  // borda o nome passa para a esquerda (L4: cabe — a medida é a do nome de verdade, não um número fixo)
  function tvOlhoVai(x, y, s, ms) {
    var r = tvOlho(s), dx = x - r._x, dy = y - r._y, d = Math.sqrt(dx * dx + dy * dy) || 1;
    r.style.setProperty('--ix', (3 * dx / d).toFixed(1) + 'px'); r.style.setProperty('--iy', (2 * dy / d).toFixed(1) + 'px');
    r.classList.add('anda'); clearTimeout(r._t); r._t = setTimeout(function () { r.classList.remove('anda'); }, REDUCED ? 0 : 900);
    r.classList.toggle('esq', x + 24 + r.querySelector('em').offsetWidth > innerWidth - 8);
    r._x = x; r._y = y; r.style.transitionDuration = REDUCED ? '' : (ms || 460) + 'ms';
    r.style.transform = 'translate(' + Math.round(x) + 'px,' + Math.round(y) + 'px)';
    return tvPausa(ms || 460);
  }
  function tvOlhoPisca(s) { var r = tvOlho(s); r.classList.remove('pisca'); void r.offsetWidth; r.classList.add('pisca'); return tvPausa(240).then(function () { r.classList.remove('pisca'); }); }
  function tvOlhoOnda(s) { var r = tvOlho(s); r.classList.remove('toque'); void r.offsetWidth; r.classList.add('toque'); return tvPausa(200); }
  // TOCAR (um lugar só para a aba, o toca e tudo o que é dedo): o olho anda até o alvo, vira a SETA com a ponta no centro dele, faz a
  // onda, SÓ ENTÃO toca, e volta a ser olho (dono 07/12 00:46: "parece que o seu botão vai direto")
  function tvOlhoToca(e) {
    e.scrollIntoView({ block: 'nearest' }); var q = e.getBoundingClientRect(), x = q.left + q.width / 2, y = q.top + q.height / 2;
    // o alvo sem lugar na tela (a aba de baixo numa tela sem a barra, ex.: a mesa da Stella): o olho toca de onde está — antes ia ao
    // canto de cima (0,0) e ficava lá (visto nas fotos de 09/12)
    return (q.width || q.height ? tvOlhoVai(x, y) : Promise.resolve()).then(function () { return tvOlhoJeito('seta'); }).then(function () { return tvOlhoOnda(); })
      .then(function () { tvDedo(e, x, y); return tvOlhoJeito(''); });
  }
  // O DEDO DE VERDADE (dono 15/12 02:25, o print: "toquei no botão de atualização e nada aconteceu"): um dedo na tela é encostar
  // (pointerdown) → soltar (pointerup) → o clique; o olho dava só o clique, e o que abre ao soltar o dedo (as dobras de Ajustes, que
  // também se arrastam: 97-ajustes-lista.js) não sabia que foi tocado. O olho toca como o dedo: a mesma sequência, no mesmo ponto.
  function tvDedo(e, x, y) {
    var o = { bubbles: true, cancelable: true, composed: true, clientX: x, clientY: y, pointerId: 1, pointerType: 'touch', isPrimary: true, button: 0, buttons: 1 };
    e.dispatchEvent(new PointerEvent('pointerdown', o));
    e.dispatchEvent(new PointerEvent('pointerup', Object.assign({}, o, { buttons: 0 })));
    e.click();
  }
  // LER (a coleta): o olho passa pelo título e pelas peças à vista, de cima para baixo, a íris acompanhando, e pisca no fim
  function tvOlhoLe() {
    var vis = function (e) { var q = e.getBoundingClientRect(); return q.width > 40 && q.height > 0 && q.top >= 0 && q.bottom <= innerHeight; };
    var v = document.getElementById('v-' + S.view), L = v ? [].filter.call(v.querySelectorAll('h1, .lbl, button, .nvL'), vis).slice(0, 4) : [];
    var vai = Promise.resolve();
    L.forEach(function (e) { vai = vai.then(function () { var q = e.getBoundingClientRect(); return tvOlhoVai(q.left + Math.min(q.width / 2, 120), q.top + q.height / 2, null, 380); }); });
    return vai.then(function () { return tvOlhoPisca(); });
  }
  // O OLHO NA CONFERÊNCIA (dono 14/12 10:34: "agora só falta o ponteiro dele"): na aba que o PC confere e a câmera do escritório filma,
  // o olho de quem confere (quem: a câmera dele, OLHO1…OLHO8) LÊ a tela (tvOlhoLe) e para em cada diferença achada (caixas = [x, y, l, a] da coleta, em px da
  // página), piscando em cada uma. Só desenha: nada toca. Chamado pelo PC (work/stella/robos/argus/motor/aovivo.olha: __tvOlho.confere) depois de coletar.
  function argusOlhoConfere(quem, caixas) {
    var era = TV_QUEM; TV_QUEM = quem || 'ARGUS';
    var vai = tvOlhoLe();
    (caixas || []).slice(0, 6).forEach(function (c) {
      vai = vai.then(function () {
        if (c[1] < scrollY || c[1] + c[3] > scrollY + innerHeight) scrollTo(0, Math.max(0, c[1] - innerHeight / 2));   // a diferença fora da vista: rola até ela
        return tvOlhoVai(c[0] - scrollX + Math.min(c[2] / 2, 120), c[1] - scrollY + c[3] / 2, null, 460);
      }).then(function () { return tvOlhoPisca(); });
    });
    var fim = function () { TV_QUEM = era; };
    return vai.then(fim, fim);
  }
  // ESCREVER: a barrinha I no campo, firme (o dono: não pisca), andando com as letras — cada letra entra como o dedo a escreveria
  function tvOlhoEscreve(e, txt) {
    var q = e.getBoundingClientRect(), cs = getComputedStyle(e), pl = parseFloat(cs.paddingLeft) || 0, y = q.top + q.height / 2;
    var cv = tvOlhoEscreve.cv || (tvOlhoEscreve.cv = document.createElement('canvas').getContext('2d')); cv.font = cs.font;
    var ate = function (t) { return Math.min(q.right - pl, q.left + pl + cv.measureText(t).width); };
    e.focus(); e.value = '';
    return tvOlhoVai(ate(''), y).then(function () { return tvOlhoJeito('texto'); }).then(function () {
      var passo = Math.max(1, Math.ceil(txt.length / 24)), i = 0, vai = Promise.resolve();   // texto longo: em pedaços (no máximo ~24 passos)
      while (i < txt.length) { (function (j) { vai = vai.then(function () { e.value = txt.slice(0, j); e.dispatchEvent(new Event('input', { bubbles: true })); return tvOlhoVai(ate(e.value), y, null, 60); }); })(i = Math.min(txt.length, i + passo)); }
      return vai;
    }).then(function () {
      if (e.value !== txt) { e.value = txt; e.dispatchEvent(new Event('input', { bubbles: true })); }   // sem nada para escrever: o campo fica vazio, como pedido
      e.dispatchEvent(new Event('change', { bubbles: true })); return tvPausa(300);
    }).then(function () { e.blur(); return tvOlhoJeito(''); });   // escreveu, solta o campo: com o cursor lá o teclado do dono subia a cada fala que chegava (09/12)
  }
  // SOBE UMA FOTO DA SALA (a ordem 'foto' e o quadro do 'olhar'): do jeito do próprio Firebase (multipart: os dados da foto + a foto) —
  // só o cabeçalho não leva o tipo, e a regra pede image/jpeg (o mesmo jeito do Argus no PC, motor/aovivo.py, já provado na nuvem de teste)
  function tvSobeFoto(cam, b64, tipo) {   // tipo: image/jpeg (sem dizer) · video/mp4 (os 20 s da tela)
    tipo = tipo || 'image/jpeg';
    var bin = atob(b64), u = new Uint8Array(bin.length); for (var i = 0; i < bin.length; i++) u[i] = bin.charCodeAt(i);
    var f = 'lffoto' + Date.now(), corpo = new Blob(['--' + f + '\r\nContent-Type: application/json; charset=utf-8\r\n\r\n' + JSON.stringify({ name: cam, contentType: tipo }) +
      '\r\n--' + f + '\r\nContent-Type: ' + tipo + '\r\n\r\n', u, '\r\n--' + f + '--']);
    return relConta().then(function (c) {
      return fetch('https://firebasestorage.googleapis.com/v0/b/' + CANAL.nuvem.balde + '/o?name=' + encodeURIComponent(cam), {
        method: 'POST', headers: { 'Content-Type': 'multipart/related; boundary=' + f, 'X-Goog-Upload-Protocol': 'multipart', Authorization: 'Firebase ' + c.tok }, body: corpo });
    }).then(relResposta);
  }
  var TV_FAZ = {
    // a aba de baixo é um botão como os outros: o mesmo tocar (o olho anda, vira seta, a onda, e só então toca)
    aba: function (o) {
      // qual aba = o.aba (não o.n: 'n' é o número da ordem, que a regra da nuvem exige igual ao nome — os dois no mesmo campo, a
      // aba pedida era sempre o número da ordem: "aba não existe" no celular, achado na mesa em 09/12)
      if (typeof o.aba !== 'number') throw new Error('falta aba');
      var e = document.querySelectorAll('#mainnav .mn')[o.aba]; if (!e) throw new Error('aba não existe');
      return tvOlhoToca(e);
    },
    view: function (o) { if (!document.getElementById('v-' + o.id)) throw new Error('tela não existe'); setView(o.id); return tvOlhoPisca(); },
    toca: function (o) {
      var e = tvAchaNome(String(o.nome || ''), o.k || 0);
      if (!e) throw new Error('não achei "' + String(o.nome || '').slice(0, 40) + '"');
      return tvOlhoToca(e);
    },
    rola: function (o) { // o arrasto é dedo: a seta desce ou sobe no meio da tela, e a tela rola junto
      var y = +o.y || 0, sobe = y > scrollY, x = innerWidth / 2;
      return tvOlhoVai(x, innerHeight * (sobe ? 0.7 : 0.3)).then(function () { return tvOlhoJeito('seta'); }).then(function () {
        window.scrollTo({ top: y, left: 0, behavior: REDUCED ? 'instant' : 'smooth' }); return tvOlhoVai(x, innerHeight * (sobe ? 0.3 : 0.7));
      }).then(function () { return tvOlhoJeito(''); });
    },
    digita: function (o) {
      // o campo À VISTA com esse nome (a mesma busca mora em telas escondidas também: escrever nela não escreve em nada que se vê)
      var c = String(o.campo || ''), L = [].filter.call(document.querySelectorAll('input,textarea'), function (x) { return x.name === c || x.placeholder === c || x.getAttribute('aria-label') === c || x.id === c; });
      var e = L.filter(function (x) { return x.getClientRects().length; })[0] || L[0];
      if (!e) throw new Error('não achei o campo');
      return tvOlhoEscreve(e, String(o.texto || ''));
    },
    espera: function (o) { return new Promise(function (r) { setTimeout(r, Math.min(10000, Math.max(0, +o.ms || 0))); }); },
    coleta: function (o) { if (o.modo !== 'retrato') throw new Error('coleta só "retrato"'); return tvOlhoLe().then(function () { return { coleta: { titulo: (tvArgus(), window.__argus.titulo()), pecas: tvArgus().retrato() } }; }); },
    // O DIAGNÓSTICO (o gravador de bordo, parte 2 — dono 08/12: "a ferramenta da Stella → Argus + sessões"): o pacote dos últimos
    // minutos do gravador (src/nucleo/relatorio.js: erros com a pilha, travadas, rede sem chaves, sincronização, o caminho, o
    // aparelho), já limpo (a privacidade da parte 1). Cumprida onde a sessão está, como as ordens de tela (os dois lugares): sem a vez, o pacote é
    // o do gravador do cômodo dela; com a vez, o do app do dono — o técnico lê o aparelho que foi consertar. O mesmo texto que o erro grave leva sozinho (relatorios/)
    diagnostico: function () { return { diagnostico: 'serviço da mesa em segundo plano: ' + tvServEst + '\n' + relPacote() }; },
    // a FOTO = a do lugar onde a sessão está: sem a vez, a do CÔMODO dela, tirada por ele mesmo (comodos.js, cmdRetrata) — a tela do
    // dono nem fica sabendo; com a vez, a TELA DO DONO como ela está — no aparelho o plugin nativo LfFoto (android-extra/
    // LfFotoPlugin.java, PixelCopy); sem o plugin (o navegador, um APK antigo), a mesma tela pelo motor da WebView (cmdRetrata).
    // → Storage de teste salas/{código}/fotos/{n}.jpg (a regra: o aparelho dono da sala, viva, image/jpeg < 400 KB)
    foto: function (o) {
      var C = window.Capacitor, F = C && C.Plugins && C.Plugins.LfFoto, p = tvSozinha(o.sessao) ? cmdFoto(o.sessao) : F && F.tela ? F.tela() : cmdRetrata();
      var cam = 'salas/' + TV.codigo + '/fotos/' + (o.doc || tvN4(o.n)) + '.jpg';   // o mesmo nome da ordem ({SESSÃO}-{nnnn})
      return p.then(function (r) { return tvSobeFoto(cam, r.jpg); }).then(function () { return { foto: cam }; });
    },
    // A SUA TELA AO VIVO (esboço aprovado pelo dono 13/12 15:25/16:16, work/esbocos/tela-ao-vivo): o dono pede no chat ("Argus, olha a
    // minha tela") e o pedido já é o "Pode"; o Argus manda 'olhar' e o ANDROID pede a permissão dele (a janela do sistema, a cada vez).
    // Enquanto vê: o vídeo da tela grava no celular (LfTela: só os últimos 20 s, num anel), um quadro sobe a cada mudança (no máximo 1/s,
    // sempre dono-tela.jpg) para a câmera ao vivo, e a faixa fica verde: "<QUEM> VENDO A SUA TELA · PARAR". Para sozinho: PARAR, o app
    // fechado, ou 10 min sem o pedido de novo. Sem o app novo (o APK com o LfTela) nada muda: o dono vê "precisa do app novo".
    olhar: function (o) {
      var C = window.Capacitor, T = C && C.Plugins && C.Plugins.LfTela;
      if (!T || !T.comeca) { lfToast('Para o ' + tvOlhoNome(o.sessao || 'ARGUS') + ' ver a sua tela, precisa do app novo', 'atencao'); throw new Error('precisa do app novo'); }
      return T.comeca().then(function () {
        TV_OLHAR.quem = o.sessao || TV_OLHAR.quem; tvOlharAnda(); tvFaixa();
        return tvOlharFoto();   // a resposta vai DEPOIS de a 1ª foto subir: quem pediu baixa a foto uma vez, sem esperar de tempo em tempo
      }).then(function () { return { foto: 'salas/' + TV.codigo + '/fotos/dono-tela.jpg' }; });
    },
    // os últimos 20 s em vídeo (o bug que pisca entre duas fotos): só enquanto a tela está sendo vista
    video: function () {
      var C = window.Capacitor, T = C && C.Plugins && C.Plugins.LfTela, cam = 'salas/' + TV.codigo + '/fotos/dono-video.mp4';
      if (!T || !T.video || !TV_OLHAR.laco) throw new Error('a tela não está sendo vista');
      return T.video().then(function (r) { return tvSobeFoto(cam, r.mp4, 'video/mp4'); }).then(function () { return { foto: cam }; });
    },
    // PUXA · SOLTA (a vez da tela do dono, acima): 'puxa' = pegar a vez (ou entrar na fila); 'solta' = devolvê-la — a sessão volta
    // ao cômodo dela, o olho dela sai da tela dele e o primeiro da fila entra
    puxa: function (o) {
      if (tvSessoes().indexOf(o.sessao) < 0) throw new Error('a ordem não diz de quem é ({SESSÃO}-nnnn)');
      if (TV_VEZ.de === o.sessao) return;
      // POR LÓGICA (dono 21/12 18:08: "as ordens disparadas POR LÓGICA não por TEMPO"): ainda não é a vez dela — entra na fila, o dono recebe
      // o pedido ("Pode ›") e a ordem RESPONDE QUANDO ELA ENTRA (o Pode dele e a tela livre: tvVezPassa) ou quando o dono a tira — antes ela
      // respondia na hora e a sessão mandava puxa de novo de tempo em tempo
      if (TV_VEZ.fila.indexOf(o.sessao) < 0) TV_VEZ.fila.push(o.sessao);
      tvVezPede(o.sessao);
      return new Promise(function (ok, nao) { (TV_VEZ.quer[o.sessao] = TV_VEZ.quer[o.sessao] || []).push([ok, nao]); });
    },
    solta: function (o) { TV_VEZ.fila = TV_VEZ.fila.filter(function (x) { return x !== o.sessao; }); if (TV_VEZ.de === o.sessao) tvVezPassa(); else delete TV_VEZ.pediu[o.sessao]; },
    // FECHA (28/12): o trabalho do olho acabou — o cômodo dele (uma cópia inteira do app) sai do celular; o próximo trabalho abre outro
    fecha: function (o) { cmdFecha(o.sessao); if (S.view === 'mesa' || S.view === 'argus' || S.view === 'reucam') render(); },
    fim: function (o) { return { fim: { difs: +o.difs || 0, total: +o.total || TV.total } }; }, // a sala só termina DEPOIS da resposta (a regra aceita resposta só com a sala ligada)
    // CHAMAR O DONO (Fila 144): a única ordem que chega a ele — e nem ela muda a tela dele: vira o aviso do topo "Senhor, venha ver:
    // <tela> › <botão> · Ir ›"; quem vai é ele (Ir › = a visita ao cômodo de quem chamou; o "‹" o devolve de onde estava)
    chama: function (o) { var t = String(o.tela || '').slice(0, 40); if (!t) throw new Error('falta tela'); cmdChama(o.sessao, t, String(o.nome || '').slice(0, 40)); },
    // O PONTO (dono 09/12 00:0x: "DESFAZER e REFAZER quantas vezes for necessário"): ponto = marca os dados antes do teste · desfaz =
    // volta a eles · refaz = repete o que foi feito desde o ponto (comodos.js, cmdPonto: o que entra e por que não briga com a nuvem)
    ponto: function (o) { return cmdPonto(o.sessao, 'ponto'); },
    desfaz: function (o) { return cmdPonto(o.sessao, 'desfaz'); },
    refaz: function (o) { return cmdPonto(o.sessao, 'refaz'); }
  };
  // ACHAR UM BOTÃO PELO NOME (um lugar só: a ordem 'toca' das sessões e do Argus — o Argus é um olho como elas, 14/12): o mesmo "o que se pode
  // tocar" e o mesmo nome que o Argus usa (motor/js/base.js: tocaveis, nome, chaveNome). O nome igual primeiro; sem os números (eles
  // mudam com os dados: "Vendido hoje · 5 vendas"); e, por último, o botão que COMEÇA com ele (o mapa dos retratos guarda a parte fixa)
  function tvAchaNome(nome, k) {
    tvArgus(); var A = window.__argus, L = A.tocaveis(), c = A.chaveNome(nome).replace(/\s*›$/, ''), ch = function (e) { return A.chaveNome(A.nome(e)).replace(/\s*›$/, ''); };
    var por = [function (e) { return A.nome(e) === nome; }, function (e) { return ch(e) === c; }, function (e) { return c && ch(e).indexOf(c) === 0; }];
    for (var i = 0; i < por.length; i++) { var x = L.filter(por[i])[k || 0]; if (x) return x; }
    return null;
  }
  // OS DOIS LUGARES (dono 09/12 18:35: os olhos testam à vontade na réplica — o cômodo de cada um, comodos.js — "e para testes que
  // requerem o app de verdade (minha tela) só fica 1 por vez"). Sem a vez, as ordens de tela da sessão são cumpridas no cômodo dela e
  // a tela do dono não muda. A VEZ da tela do dono é de UM olho, e quem a dá é o DONO (v680): 'puxa' PEDE — a sessão entra na fila, o
  // dono vê no topo "<quem> · Posso ir até a sua tela? · Pode ›" e a ordem responde na hora; com o sim dele e a tela livre ela tem a vez, e aí as
  // ordens dela são cumpridas NA TELA DELE (16:39: "no sentido LITERAL a minha tela") — o olho dela anda lá, a resposta diz a tela
  // dele e a faixa diz "<SESSÃO> NA SUA TELA" — até 'solta', o dono tirar (a janela Mesa: "Tirar da minha tela"), ela sair da mesa ou
  // (até 21/12: ou ficar 2 min sem ordem com alguém esperando). O sim vale o TESTE INTEIRO (dono 15/12 15:15): só o dono o tira ("Tirar da minha tela", "Parar o teste"). TV_VEZ = { de, em, fila, sim, pediu } (declarada em cima).
  var TV_DE_TELA = { aba: 1, view: 1, toca: 1, rola: 1, digita: 1, coleta: 1, diagnostico: 1 };
  // o quadro da câmera ao vivo (TV_FAZ.olhar) — POR LÓGICA (dono 21/12 18:08–18:10: "elimine tudo"; até aqui um relógio de 1 s conferia se a
  // tela mudou e 10 min sem pedido a paravam): a tela MUDOU (o que se vê muda ou rola) = uma foto nova sobe por cima da anterior; mudou de novo
  // enquanto uma sobe = mais uma ao terminar (nunca duas ao mesmo tempo). Para com o PARAR da faixa, a sala que acaba ou o app saindo da frente.
  function tvOlharPara() {
    if (TV_OLHAR.laco) { TV_OLHAR.laco.disconnect(); removeEventListener('scroll', tvOlharFoto); }
    TV_OLHAR.laco = null; TV_OLHAR.denovo = false;
    var C = window.Capacitor, T = C && C.Plugins && C.Plugins.LfTela; if (T && T.para) T.para().catch(function () {});
    tvFaixa();
  }
  function tvOlharFoto() {
    if (!TV.codigo) return Promise.resolve();
    if (TV_OLHAR.indo) { TV_OLHAR.denovo = true; return TV_OLHAR.indo; }
    var C = window.Capacitor, F = C && C.Plugins && C.Plugins.LfFoto;
    TV_OLHAR.indo = (F && F.tela ? F.tela() : cmdRetrata()).then(function (r) { return tvSobeFoto('salas/' + TV.codigo + '/fotos/dono-tela.jpg', r.jpg); })
      .then(function () { TV_OLHAR.indo = null; if (TV_OLHAR.denovo && TV_OLHAR.laco) { TV_OLHAR.denovo = false; tvOlharFoto(); } }, function () { TV_OLHAR.indo = null; });
    return TV_OLHAR.indo;
  }
  function tvOlharAnda() {
    if (TV_OLHAR.laco) return;
    TV_OLHAR.laco = new MutationObserver(function () { tvOlharFoto(); });
    TV_OLHAR.laco.observe(document.body, { subtree: true, childList: true, attributes: true, characterData: true });
    addEventListener('scroll', tvOlharFoto, { passive: true });
  }
  function tvSozinha(ses) { return cmdLiga() && TV_VEZ.de !== ses; }   // a sessão trabalha no cômodo dela (o dono fica onde está)
  // quem tinha a vez sai da tela do dono (o olho dele também; o "sim" do dono valia para aquela vez só) e entra o primeiro da fila a
  // quem o dono JÁ DEU a vez — sem o "Pode ›" dele ninguém entra (dono 09/12 19:51: a vez não pode depender só da palavra na mesa)
  function tvVezPassa() {
    var s = TV_VEZ.de; if (TV_OLHOS[s]) { TV_OLHOS[s].remove(); delete TV_OLHOS[s]; }
    delete TV_VEZ.pediu[s];
    var prox = TV_VEZ.fila.filter(function (x) { return TV_VEZ.sim[x]; })[0] || '';
    TV_VEZ.fila = TV_VEZ.fila.filter(function (x) { return x !== prox; });
    TV_VEZ.de = prox; TV_VEZ.em = Date.now(); tvFaixa(); if (tvJn) tvJanela();
    if (prox) { (TV_VEZ.quer[prox] || []).forEach(function (p) { p[0](); }); delete TV_VEZ.quer[prox]; }   // a ordem puxa de quem entrou responde agora
    if (prox) { var r = tvOlho(prox); r.classList.add('anda'); clearTimeout(r._t); r._t = setTimeout(function () { r.classList.remove('anda'); }, REDUCED ? 0 : 2000); tvOlhoPisca(prox); }   // quem entrou aparece NA HORA na tela do dono (o olho nasce e pisca) — sem isso o "Pode ›" parecia não fazer nada (dono 09/12 20:00)
  }
  // O PEDIDO: o aviso do topo (o mesmo do "venha ver") "<quem> · Posso ir até a sua tela? · Pode ›"; fica até o dono tocar. Dar › = o sim dele
  function tvVezPede(ses) {
    if (TV_VEZ.pediu[ses]) return; TV_VEZ.pediu[ses] = 1;
    lfAvisoTopo(tvOlhoNome(ses), 'Posso ir até a sua tela?', function () { tvVezDa(ses); }, { rosto: 'img/stella/argus.jpg', verbo: 'Pode ›', fica: true });   // quem vai é a sessão; o dono fica onde está (dono 09/12 20:00: "é para eu ir até sua tela ou você vir até minha tela?")
  }
  function tvVezDa(ses) { if (TV_VEZ.fila.indexOf(ses) < 0) return; TV_VEZ.sim[ses] = 1; if (!TV_VEZ.de) tvVezPassa(); }
  function tvVezTira() { if (TV_VEZ.de) { delete TV_VEZ.sim[TV_VEZ.de]; tvVezPassa(); } }
  // O DONO CHAMA (a janela Mesa, dono 15/12 15:15): a sessão vem à tela dele agora — quem estava nela volta ao cômodo (a tela é de UM por vez)
  function tvVezChama(ses) {
    if ((TV.sessoes || []).indexOf(ses) < 0 || TV_VEZ.de === ses) return;
    TV_VEZ.sim[ses] = 1; TV_VEZ.fila = [ses].concat(TV_VEZ.fila.filter(function (x) { return x !== ses; }));
    tvVezPassa(); if (tvJn) tvJn.fecha(true);   // a janela sai da frente: o dono vê a tela dele com o olho de quem chegou no meio (a faixa diz quem é)
  }   // o dono tira da tela dele quem está nela (a janela Mesa: "Tirar da minha tela")
  function tvVezConfere() {   // a cada ronda: só quem está na mesa espera ou tem a vez (POR LÓGICA, 21/12: saiu o "2 min sem ordem" — a vez volta
    // quando quem a tem a devolve ('solta'), sai da mesa ou o dono a tira)
    var na = TV.sessoes || [];
    TV_VEZ.fila = TV_VEZ.fila.filter(function (x) { return na.indexOf(x) >= 0; });
    Object.keys(TV_VEZ.quer).forEach(function (x) { if (na.indexOf(x) < 0) { TV_VEZ.quer[x].forEach(function (p) { p[1](new Error('saiu da mesa')); }); delete TV_VEZ.quer[x]; } });
    if (TV_VEZ.de && na.indexOf(TV_VEZ.de) < 0) tvVezPassa();
    else if (!TV_VEZ.de && TV_VEZ.fila.some(function (x) { return TV_VEZ.sim[x]; })) tvVezPassa();
  }
  function tvCumpre(o) { // uma ordem → a resposta (o mesmo n)
    var t0 = Date.now(), f = TV_FAZ[o.faz];
    // QUEM NÃO ESTÁ NA MESA NÃO SEGURA A FILA (15/12 17:23, achado na mesa: a faxina trouxe 3 ordens de uma sessão para uma sala em que ela não
    // entrou; cada uma esperava 20 s por um cômodo que nunca abriria, e a ordem do Argus venceu o prazo atrás delas): a ordem de tela de
    // uma sessão fora da mesa é respondida NA HORA com o motivo — a sessão a refaz quando entrar
    if (f && TV_DE_TELA[o.faz] && tvSozinha(o.sessao) && (TV.sessoes || []).indexOf(o.sessao) < 0)
      return Promise.resolve({ n: o.n, ok: false, erro: 'a sessão ' + o.sessao + ' não está nesta mesa: entre e mande de novo', tela: '', ms: 0 });
    if (f && TV_DE_TELA[o.faz] && tvSozinha(o.sessao)) return cmdFaz(o).catch(function (e) { return { n: o.n, ok: false, erro: String(e && e.message || e).slice(0, 200), tela: cmdTela(o.sessao), ms: Date.now() - t0 }; });
    if (f) TV_QUEM = o.sessao || TV_QUEM;   // o ponteiro que anda é o de quem mandou a ordem
    if (o.sessao && o.sessao === TV_VEZ.de) TV_VEZ.em = Date.now();
    var p = f ? Promise.resolve().then(function () { return f(o); }) : Promise.reject(new Error('fora do vocabulário'));
    return p.then(function (r) { return Object.assign({ n: o.n, ok: true }, r && r.coleta ? { coleta: r.coleta } : {}, r && r.foto ? { foto: r.foto } : {}, r && r.fim ? { fim: r.fim } : {}, r && r.diagnostico ? { diagnostico: r.diagnostico } : {}); },
      function (e) { return { n: o.n, ok: false, erro: String(e && e.message || e).slice(0, 200) }; })
      .then(function (res) { return new Promise(function (ok) { requestAnimationFrame(function () { requestAnimationFrame(ok); }); }).then(function () { res.tela = S.view || ''; res.ms = Date.now() - t0; return res; }); });   // a tela já desenhou o que a ordem mudou (dois quadros), sem relógio
  }
  // "Agora: …" = o nome da tela, do mesmo jeito que o Argus a chama (o título visível; sem título, o nome interno)
  function tvTela() { tvArgus(); return window.__argus.titulo().replace(/ \[[^\]]*\]$/, '').trim() || S.view || ''; }
  // LABORATÓRIO PARA TODAS AS SESSÕES (Fila 125, dono 04/12 01:12–01:14): o mesmo código vale para todas; cada sessão escreve as suas
  // ordens como ordens/{SESSÃO}-{nnnn} (o prefixo é a sessão do login dela). O celular junta todas, por 'criada' (hora do servidor),
  // e cumpre UMA por vez; a resposta leva o MESMO nome da ordem. Ordem antiga sem prefixo (0001…) continua valendo (sessão '').
  // O NOME da ordem (o documento) mora em o.doc — nunca num campo do vocabulário: como o.id ele apagava o 'id' da ordem view, que
  // respondia "tela não existe" no celular (achado na mesa em 09/12, v671; as provas chamavam o tvCumpre direto e não viam)
  var tvLido = {}, tvOcupado = false, tvDenovo = false;
  function tvSessao(id) { var m = /^([A-Z]+[1-8]?)-\d{4,9}$/.exec(id); return m ? m[1] : ''; }   // o número passa de 9999 (21/12: a sala é uma só e dura)
  function tvResponde(res) {
    var id = res.id; delete res.id;
    return tvPede('POST', TV_DOC() + ':commit', { writes: [{ update: { name: TV_DOC() + '/salas/' + TV.codigo + '/respostas/' + id, fields: tvCampos(res) }, currentDocument: { exists: false } }] });
  }
  function tvRonda() { // a sala: viva? quem está, as mensagens do Claudinho, as ordens novas — quando algo acontece (nunca por relógio)
    if (!TV.codigo) return;
    if (tvOcupado) { tvDenovo = true; return; }   // chegou outro motivo no meio: mais uma ronda ao terminar (nunca duas ao mesmo tempo)
    tvOcupado = true;
    var cod = TV.codigo;
    tvPede('GET', TV_DOC() + '/salas/' + cod).then(function (d) {
      if (cod !== TV.codigo) return;
      var est = d && d.fields && d.fields.estado ? tvJs(d.fields.estado) : '';
      if (!d) return tvNovaSala();   // a sala sumiu: o corpo abre outra (o Claudinho, se estava, saiu com ela)
      // quem está na mesa = quem entrou pela porta da sala (sessoes: {CLAUDINHO: geração, ARGUS: …}); a Reunião desenha as cadeiras daqui
      var ses = d.fields.sessoes ? Object.keys(tvJs(d.fields.sessoes)).sort().join(',') : '';
      if (ses !== (TV.sessoes || []).join(',')) { TV.sessoes = ses ? ses.split(',') : []; if (S.view === 'mesa' || S.view === 'argus' || S.view === 'inicio') render(); }
      cmdSegue();   // um cômodo por quem está na mesa; a câmera de cada um é o cômodo dele, ao vivo
      tvVezConfere();
      if (est === 'esperando') return;
      if (est !== 'ligada') return tvNovaSala();   // parada ou terminada: o corpo abre outra
      if (TV.estado !== 'testando') tvMuda({ estado: 'testando' });
      tvLeMensagens(cod);
      var ja = tvJa(cod), ultO = tvMaior(ja.ord, 'criada');
      return tvNovos(cod, 'ordens', 'criada', { timestampValue: ultO }, !ultO).then(function (D) {
        if (!ja.ord || !ultO) ja.ord = {};
        D.forEach(function (x) { var o = tvDoc(x); o.doc = x.name.split('/').pop(); o.sessao = tvSessao(o.doc); ja.ord[o.doc] = o; });
        var todas = Object.keys(ja.ord).map(function (k) { return ja.ord[k]; });
        if (!tvLido) { tvLido = {}; todas.forEach(function (o) { tvLido[o.doc] = 1; }); tvGuarda(); }   // (tvVolta: mesa de antes da lista)
        var ords = todas.filter(function (o) { return !tvLido[o.doc]; })
          .sort(function (a, b) { return String(a.criada || '') < String(b.criada || '') ? -1 : String(a.criada || '') > String(b.criada || '') ? 1 : a.doc < b.doc ? -1 : 1; });
        var vai = Promise.resolve();
        ords.forEach(function (o) {
          vai = vai.then(function () {
            if (cod !== TV.codigo || TV.estado !== 'testando') return;
            var feitas = Object.keys(tvLido).length;
            tvMuda({ passo: feitas + 1, total: Math.max(todas.length, o.faz === 'fim' && o.total ? o.total : 0), agora: tvSozinha(o.sessao) ? cmdTela(o.sessao) : tvTela() });
            var feita = tvCumpre(o).then(function (res) {
              var fim = res.fim; delete res.fim; tvLido[o.doc] = 1; tvGuarda(); res.id = o.doc;   // cumprida = guardada na hora (o reinício não a refaz)
              return tvResponde(res).then(function () {
                if (fim) {   // o teste do Claudinho terminou: o resultado no aviso (a sala é a mesma: a mesa fecha quando o senhor a fechar)
                  lfToast(fim.difs ? fim.difs + (fim.difs === 1 ? ' diferença foi' : ' diferenças foram') + ' para a conversa, com a foto' : 'Teste terminado: tudo igual ao aprovado', fim.difs ? 'atencao' : 'ok');
                  return tvPainel({ passo: TV.passo, difs: +fim.difs || 0, total: +fim.total || TV.total });
                }
                if (TV.estado === 'testando') return tvPainel({ passo: TV.passo, total: TV.total, agora: String(TV.agora).slice(0, 80) });
              });
            });
            // O PEDIDO DE VEZ NÃO SEGURA A FILA (29/12 00:50, visto pelo dono: o Argus pediu para ir à tela dele, ele não deu o "Pode" e TODAS as
            // ordens seguintes — as do Argus, as dos olhos, as do Claudinho — ficaram sem resposta, com o robô "pensando" sem fim): a ordem
            // puxa só responde quando o dono dá a vez (TV_FAZ.puxa); enquanto ela espera, as ordens dos outros seguem
            if (o.faz === 'puxa') { feita.catch(function () {}); return; }
            return feita;
          });
        });
        return vai;
      });
    }).catch(function (e) {   // a sala acabou (parada há 1 h: a regra não deixa mais ler) — o celular fecha a mesa; outro erro: tenta na próxima ronda
      if (cod === TV.codigo && e && e.recusa && e.recusa.codigo === 403) return tvNovaSala();
    }).then(function () { tvOcupado = false; if (typeof pedidoVivo === 'function') pedidoVivo(); if (tvDenovo) { tvDenovo = false; tvRonda(); } });   // a mesa abriu ou fechou: a escuta do sinal segue (pedidoVivo)
  }
  // A RONDA, POR LÓGICA (dono 21/12 18:08–18:10: "as ordens disparadas POR LÓGICA não por TEMPO" · "elimine tudo"): nunca de tempo em tempo —
  // o SINAL do PC (a escuta ao vivo vê cada ordem nova na sala, a do Argus e a do Claudinho, e marca conversas/argus: chat-unico.js ouve
  // enquanto espera uma resposta ou a mesa está aberta), o app de volta à frente, uma fala enviada e a sala aberta agora
  // AS MENSAGENS DA SALA: salas/{código}/mensagens {de 'dono'|'claude', sessao, texto ≤ 500, em}; o app lê TODAS (as suas e as das
  // sessões) a cada ronda — uma fonte só, nada de cópia local que se perde. Quem as mostra é o chat único (src/nucleo/chat-unico.js).
  var TV_MSG = [];
  function tvLeMensagens(cod) { // a lista inteira da nuvem é a verdade (as do dono e as de todas as sessões, por hora)
    var ja = tvJa(cod), tU = Date.parse(tvMaior(ja.msg, 'em')), tudo = !ja.msg || isNaN(tU);   // 'em' que não é hora: lê tudo, como antes
    return tvNovos(cod, 'mensagens', 'em', { stringValue: tudo ? '' : new Date(tU - 600000).toISOString() }, tudo).then(function (D) {
      if (tudo) ja.msg = {};
      D.forEach(function (x) { ja.msg[x.name] = tvDoc(x); });
      var L = Object.keys(ja.msg).map(function (k) { return ja.msg[k]; }).sort(function (a, b) { return String(a.em) < String(b.em) ? -1 : String(a.em) > String(b.em) ? 1 : 0; });
      var indo = TV_MSG.filter(function (m) { return m.indo || m.erro; }).filter(function (m) { return !L.some(function (x) { return x.de === m.de && x.em === m.em; }); });
      var novo = L.concat(indo);
      if (novo.length !== TV_MSG.length || JSON.stringify(novo.map(function (m) { return m.em + m.texto; })) !== JSON.stringify(TV_MSG.map(function (m) { return m.em + m.texto; }))) { TV_MSG = novo; chatDesenha(); }
    }).catch(function () {});
  }
  function tvNovaSala(chama) {
    var velho = TV.codigo, cod = tvCodigo(), vence = Date.now() + 55 * 60000;
    tvOlharPara(); tvLido = {}; tvApaga(velho); // abrir de novo apaga a sala velha: o código de dentro antigo morre na hora
    // OS CHAMADOS SÃO DESTA MESA (19/12): a lista nasce com quem a abriu — vazia pela faixa. Até a v744 só o pedido do chat a escrevia
    // (reuAbre) e ninguém a limpava: a mesa aberta pela faixa herdava os chamados de mesas de dias atrás
    S.reuChama = (chama || []).slice(); saveSoon();
    tvMuda({ estado: 'esperando', codigo: cod, vence: vence, passo: 0, total: 0, agora: '', difs: 0, erro: '' });
    return tvCriaSala(cod).then(function () { tvAvisaArgus(cod, vence, chama); tvRonda(); }, function (e) {
      var m = relMotivo(e, 'a mesa não abriu');
      if (cod === TV.codigo) tvMuda({ estado: 'desligado', codigo: '', erro: m });
      lfToast(m, 'erro');
    });
  }
  // STELLA PASSO 3 (dono 05/12 12:00; 21/12: só o CORPO): a sala aberta, o app avisa o ARGUS — o PC — pela caixa de pedidos da Stella
  // (stellaPedidos, o mesmo caminho do chat), com o código e quem foi chamado; o PC entra como o corpo dele (vigia: mãos e olhos, sem
  // conversa) e a nuvem deixa entrar quem está no 'chama' (functions/mesa.js: o Claudinho). Sem o login da nuvem do app, o corpo não vem.
  function tvAvisaArgus(cod, vence, chama) {
    var id = 'sala' + Date.now() + Math.floor(Math.random() * 1e6);
    var f = { para: { stringValue: 'argus' }, de: { stringValue: 'dono' }, acao: { stringValue: 'sala_entra' }, ordem: { stringValue: 'o laboratório ligou: entre na sala' },
      estado: { stringValue: 'novo' }, dados: { mapValue: { fields: { codigo: { stringValue: cod }, vence: { timestampValue: new Date(vence).toISOString() }, chama: { arrayValue: { values: (chama || []).map(function (s) { return { stringValue: s }; }) } } } } } };   // chama: as sessões que o Argus acorda com uma mensagem (Mesa, dono 05/12 18:31)
    return stellaPede(id, f);   // a caixa de pedidos da Stella, pelo jeito único (nucleo/chat-unico.js)
  }
  document.addEventListener('DOMContentLoaded', function () {
    if (!tvLigado()) return;
    ACT.tvParaVer = function () { tvOlharPara(); lfToast('Pronto: ninguém vê mais a sua tela', 'ok'); };
    ACT.tvTeste = function () { if (!TV.codigo) tvNovaSala(); tvJanela(); };   // a faixa: a janela da Mesa (a sala do corpo que caiu abre de novo)
    // CHAMAR O CLAUDINHO (a mesa aberta = só ele entrar): o chamado da sala (a nuvem deixa entrar quem está no 'chama') e o recado copiado
    // para a conversa dele — os dois que já existiam (reuChamaNaTela, ACT.reuChama), num toque
    ACT.tvChama = function () { reuChamaNaTela(['CLAUDINHO']); ACT.reuChama('CLAUDINHO'); if (tvJn) tvJanela(); if (typeof pedidoVivo === 'function') pedidoVivo(); };   // a mesa abriu: a escuta do sinal abre (as ordens dele)
    if (!tvVolta()) tvNovaSala([]);   // O CORPO, SEMPRE: reiniciou com a sala → volta para ela (dono 06/12 22:06); sem sala → abre uma
    document.addEventListener('visibilitychange', function () { if (!document.hidden) tvRonda(); else tvOlharPara(); });   // de volta à frente: a sala ainda vive? · saiu da frente: ninguém vê mais a tela   // de volta à frente: a sala ainda vive? (e as ordens que chegaram)
    tvFaixa();   // a faixa nasce botão (19/12): com a sala fechada é por ela que o dono abre a Mesa
    ACT.tvVezTira = function () { tvVezTira(); };
    ACT.tvVezChama = function (id) { tvVezChama(id); };
    ACT.tvParar = function () { tvTira('CLAUDINHO'); if (tvJn) tvJn.fecha(true); };
    if (/#test/.test(location.hash)) { window.__tvEsboco = tvMuda; window.__tvFaz = TV_FAZ; window.__tvMsg = function (m) { TV_MSG.push(m); chatDesenha(); }; window.__tvAbre = function (sim) { if (CHAT) CHAT.abre(sim); }; window.__tvOlho = { vai: tvOlhoVai, jeito: tvOlhoJeito, toca: function (e, s) { if (s) TV_QUEM = s; return tvOlhoToca(e); }, confere: argusOlhoConfere }; window.__tvCumpre = tvCumpre; } // provas e fotos: mostram cada estado sem a nuvem
  });
