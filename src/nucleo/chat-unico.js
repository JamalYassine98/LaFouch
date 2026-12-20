  // ===== O CHAT ÚNICO (aprovado 08/12, work/esbocos/chat-todo-lugar; + as sessões no chat, aprovado 08/12) =====
  // UMA conversa para o app inteiro, a mesma em todas as telas (o componente: src/nucleo/conversa.js) — saem as três de antes (a do
  // laboratório, a do escritório do Argus e a da Mesa da Stella) e o azul próprio de cada uma. Fala-se com quem se chama pelo NOME no
  // começo (uma regra só):
  //   "Titan, …" (um robô)            → o robô (o pedido de conversa da Stella: stellaPedidos → a ponte do PC);
  //   "APP, …" / "Esboço, …" (sessão) → a sessão: com a mesa aberta, a mensagem vai à sala e ela responde ao vivo; com a mesa fechada,
  //                                     o pedido ao olho–PC dela (a ponte do PC; o resumo volta aqui — chatSessaoPC);
  //   sem nome                         → quem estava falando com o senhor (a regra da mesa, CLAUDE.md 1d); ninguém = o Argus.
  // As mensagens: as dos robôs moram no aparelho (S.chat); as da sala, na nuvem (TV_MSG) — a conversa mostra as duas, pela hora.
  var CHAT = null, CHAT_DESDE = Date.now(), CHAT_VIU = {}, CHAT_TELA = null;
  var CHAT_ROBOS = ['argus', 'titan', 'semp', 'elia', 'lulinet', 'laulinet'];
  // QUEM ESTÁ NA MESA DA CONVERSA (a conversa de mesa, parte 1, dono 20/12: "às vezes tô falando com a Stella e o Argus responde"): os seis
  // robôs e a STELLA, que conduz a mesa. Um lugar só diz DE QUEM é uma fala (chatDe) — o nome, a fala arrastada e "quem estava falando"
  // perguntam a ele; o que não é de ninguém é da Stella (dono: "Pode ser a Stella"). CHAT_ROBOS continua sendo só quem tem corpo na mesa.
  var CHAT_VOZES = CHAT_ROBOS.concat(['stella']);
  function chatDe(m) { return m && CHAT_VOZES.indexOf(m.de) >= 0 ? m.de : 'stella'; }
  var RB_NOME = { argus: 'O Argus', titan: 'O Titan', semp: 'O Semp', elia: 'A Elia', lulinet: 'A Lulinet', laulinet: 'A Laulinet', stella: 'A Stella' };
  // OS NOMES QUE CHAMAM UM OLHO VÊM DA LISTA ÚNICA (dono 15/12 03:51: "assim fica tudo em um único lugar"): SA_NOMES (89a-sala-argus.js) —
  // o nome de dentro e o que se vê chamam o mesmo olho; aqui só o que não é olho: "Claude" (a sala inteira), "Claudinho" (a sessão do Claude, na cadeira dela).
  // Montado na 1ª vez que se usa (a lista nasce depois deste arquivo).
  var CHAT_SESSAO = null;
  function chatSessoes() {
    if (!CHAT_SESSAO) {
      CHAT_SESSAO = { claude: '', claudinho: 'CLAUDINHO' };
      SA_NOMES.forEach(function (x) { var d = chatSemAcento(x[0]); if (!Object.prototype.hasOwnProperty.call(CHAT_SESSAO, d)) CHAT_SESSAO[d] = x[0]; CHAT_SESSAO[chatSemAcento(x[1])] = x[0]; });
    }
    return CHAT_SESSAO;
  }
  function chatSemAcento(s) { return String(s || '').normalize('NFD').replace(/[̀-ͯ]/g, '').toLowerCase(); }
  function chatMesa() { return typeof TV === 'object' && TV.estado === 'testando'; }
  // para quem vai a mensagem → {robos: [...], sessoes: [...]} (sessao '' = a sala inteira, como o "Claude, …"). VÁRIOS CHAMADOS (aprovado
  // 08/12, item 6): "Titan e Semp, …" / "APP, Esboço, …" — os nomes do começo; cada um responde a sua parte.
  function chatPara(t) {
    var n = chatSemAcento(t), virgula = n.indexOf(','), R = [], SS = [], todos = false;
    var um = function (p) {
      if (p === 'todos' && virgula >= 0) return (todos = true);   // "Todos, …": a mesa inteira responde, um de cada vez (só com a vírgula: "todos os dias…" é conversa)
      if (CHAT_VOZES.indexOf(p) >= 0) { if (R.indexOf(p) < 0) R.push(p); return true; }   // um robô, ou a Stella (ela responde por ela mesma, pelo circuito de toda fala)
      var N = chatSessoes(); if (Object.prototype.hasOwnProperty.call(N, p)) { if (SS.indexOf(N[p]) < 0) SS.push(N[p]); return true; }
      return false;
    };
    var partes = n.split(/\s*(?:,|\be\b|\by\b|&|\/)\s*/);   // "Titan e Semp, …" · "APP, Esboço, …": os nomes seguidos, até a 1ª palavra que não é nome
    for (var i = 0; i < partes.length; i++) {   // sem vírgula, só o primeiro nome conta ("Argus me diz…")
      var w = (partes[i].match(/^[^a-z]*([a-z]+)/) || [])[1] || '';
      if (!um(w) || virgula < 0) break;
    }
    if (todos && !SS.length) return { robos: ['stella'], sessoes: [], chamou: true, todos: true };   // o "pensando…" nasce com quem conduz a mesa; o balão passa a quem responder
    if (R.length || SS.length) return { robos: R, sessoes: SS, chamou: true };   // CHAMOU pelo nome: só ele responde
    // SEM NOME: QUEM ESTAVA FALANDO com ele HOJE (a conversa de hoje — o mesmo "Hoje" da lista, cvDia) — inclusive quem ainda está pensando
    // (mandou outra mensagem em seguida: é com o mesmo); ninguém falou hoje = a Stella (chatDe)
    var u = chatLista().filter(function (m) { return m.de !== 'dono' && (m.pensando || cvDia(m.em) === cvDia()); }).pop();
    if (u && u.de === 'claude' && chatMesa()) return { robos: [], sessoes: [u.sessao || ''] };
    return { robos: [chatDe(u)], sessoes: [] };   // sem chamar: é só quem estava falando — o ASSUNTO pode dizer outro da mesa (o PC decide lendo a frase uma vez; o balão segue quem responder)
  }
  function chatLista() {   // as duas fontes, pela hora (o "pensando…" de quem ainda não respondeu fica no fim)
    var L = (S.chat || []).concat(chatMesa() && typeof TV_MSG === 'object' ? TV_MSG : []);
    var t = function (m) { var x = m.em ? Date.parse(m.em) : NaN; return isNaN(x) ? Infinity : x; };
    return L.map(function (m, i) { return [t(m), i, m]; }).sort(function (a, b) { return a[0] - b[0] || a[1] - b[1]; }).map(function (x) { return x[2]; });
  }
  function chatDesenha() { if (CHAT) CHAT.desenha(chatLista()); }
  // A IMAGEM QUE A STELLA MANDA (parte D, 20/12): a fala guarda só o endereço na nuvem (m.fotoNuvem); a imagem é baixada UMA vez por abertura do
  // app, pelo jeito único (bfBaixa), e o balão a mostra quando chega → o endereço para o <img>, '' enquanto baixa, null se não veio
  var CHAT_FOTOS = {};
  function chatFotoDe(m) {
    var c = m.fotoNuvem, f = CHAT_FOTOS[c];
    if (f) return f.url;
    f = CHAT_FOTOS[c] = { url: '' };
    bfBaixa(c).then(function (u) { f.url = u; chatDesenha(); }, function () { f.url = null; chatDesenha(); });
    return '';
  }
  // A AULA DA STELLA: LER E APROVAR (esboço 20/12) — uma tarefa: a janela de baixo, com UM botão. Mudar = pedir a ela na conversa (ela manda o
  // rascunho novo); aprovada, a aula entra na memória com o carimbo do dono (o fio "entra NA HORA" do fluxograma da escola).
  function chatAula(m) {
    var a = m.aula, li = function (L) { return '<ul>' + L.map(function (x) { return '<li>' + esc(x) + '</li>'; }).join('') + '</ul>'; };
    CHAT.abre(false);   // a ordem das camadas é uma só: a conversa sai, a janela de baixo abre; fechou a janela, a conversa volta ao mesmo ponto
    lfJanela({ titulo: 'Aula da Stella', cls: 'cvAulaJn', aoFechar: function () { CHAT_AULA_JN = null; CHAT.abre(true); chatDesenha(); }, monta: function (c, api) {
      api.corpo.innerHTML = '<div class="cvAulaC"><b>' + esc(a.titulo) + '</b><p class="hint">' + esc(a.situacao) + '</p><p class="hint">Quem responde: ' + esc(a.quem) + '</p><b>Jeitos de dizer</b>' + li(a.jeitos) + '<b>Respostas</b>' + li(a.respostas) +
        (a.estado === 'aprovada' ? '<p class="hint">Aprovada. Está na memória.</p>' : '<button type="button" class="go" data-aprova>Aprovar aula</button><p class="hint">Para mudar algo, feche e peça à Stella na conversa.</p>') + '</div>';
      var b = api.corpo.querySelector('[data-aprova]');
      // APROVAR = a ordem vai ao PC (a caixa da Stella: acao 'controle', {que: 'aula', faz: o id do rascunho}) e a tela só muda quando ELE confirma
      // que a aula entrou na memória (o pedido "feito" — chatAulaEspera); a nuvem recusou ou o PC falhou = o aviso de erro e o cartão fica rascunho
      CHAT_AULA_JN = { a: a, api: api, b: b };
      if (b && a.pedido) { b.disabled = true; b.textContent = 'Aprovando…'; }   // a ordem já foi (a janela reaberta enquanto o PC não confirmou)
      if (b) b.onclick = function () {
        if (!a.id) return lfToast('Este rascunho não tem como ser aprovado: peça a aula de novo à Stella.', 'erro');
        var id = 'aula' + Date.now() + Math.floor(Math.random() * 1e6);
        b.disabled = true; b.textContent = 'Aprovando…';
        stellaPede(id, { para: { stringValue: 'argus' }, de: { stringValue: 'dono' }, acao: { stringValue: 'controle' }, ordem: { stringValue: 'aprovar a aula da Stella' },
          estado: { stringValue: 'novo' }, dados: { mapValue: { fields: { que: { stringValue: 'aula' }, faz: { stringValue: String(a.id) } } } } })
          .then(function (ok) {
            if (!ok) { b.disabled = false; b.textContent = 'Aprovar aula'; return lfToast('Não deu para mandar a ordem ao PC.', 'erro'); }
            a.pedido = id; saveSoon(); chatAulaEspera(a);   // a aula guarda o pedido dela: fechar a janela ou o app não perde a confirmação
          });
      };
    } });
  }
  // a confirmação do PC para a aula aprovada — pela espera única (pedidoEspera): ao aprovar e ao reabrir o app
  var CHAT_AULA_JN = null;
  function chatAulaEspera(a) {
    var disse = false, jn = function () { return CHAT_AULA_JN && CHAT_AULA_JN.a === a ? CHAT_AULA_JN : null; };
    pedidoEspera(a.pedido, function (p) {
      var J = jn();
      if (p.est === 'feito') { a.estado = 'aprovada'; delete a.pedido; saveSoon(); if (J) J.api.fecha(true); else chatDesenha(); return lfToast('Aula aprovada: está na memória', 'ok'); }
      if (p.est === 'falhou' || p.est === 'sumiu') { delete a.pedido; saveSoon(); if (J && J.b) { J.b.disabled = false; J.b.textContent = 'Aprovar aula'; } return lfToast('O PC não conseguiu guardar a aula.', 'erro'); }
      if (p.est === 'novo' && p.pc === false && !disse) { disse = true; lfToast('O PC está desligado: a aula entra quando ele ligar.'); }
    });
  }
  if (/#test/.test(location.hash)) window.__chatEsboco = function (L) { S.chat = L; chatConversa(); CHAT.abre(true); chatDesenha(); };   // só para fotografar o esboço
  function chatQuem(m) { return m.de === 'dono' ? '' : m.de === 'claude' ? tvOlhoNome(m.sessao) : (RB_NOME[m.de] || '').replace(/^[OA] /, ''); }
  function chatConversa() {
    // NA RÉPLICA (o cômodo de uma sessão, v677: igual à tela do dono) a barra existe, no mesmo lugar e com a mesma conversa guardada, mas
    // a conversa é do DONO: o Enviar de lá não manda nada (senão um olho falaria com o Argus em nome dele sem ele ver) e ela não
    // acompanha pedido nenhum. Falar de verdade é só na tela dele (a vez) — e na visita a barra que se vê e se usa é a da casa.
    var rep = !!CANAL.comodo;
    if (!CHAT) CHAT = cvCria({ id: 'chatUnico', ph: 'Chame pelo nome…', vazio: 'Chame pelo nome: "Argus, …", "Titan, …" ou "APP, …".',
      quem: chatQuem,
      rosto: function (m) { return CHAT_ROBOS.indexOf(m.de) >= 0 ? 'img/stella/' + m.de + '.jpg' : m.sessao === 'ARGUS' ? 'img/stella/argus.jpg' : ''; },
      fala: chatFala, aula: chatAula, fotoDe: chatFotoDe,
      voz: bfEstado, vozToque: bfToque, som: bfLigada, somMuda: bfChave,   // a voz dos robôs: o banco de falas (falas.js)
      lingua: function () {   // o microfone ouve na língua da conversa = a da última resposta que disse a sua (o cérebro manda `lingua`)
        var u = chatLista().filter(function (m) { return m.de !== 'dono' && m.lingua; }).pop();
        return u && u.lingua === 'es' ? 'es-US' : 'pt-BR';
      },
      nomes: function () { return CHAT_ROBOS.concat(['Stella', 'Claude'], SA_NOMES.map(function (x) { return x[1]; })); },
      ouve: function (n, ligado) { var cena = typeof ML === 'object' && ML.cena; if (S.view === 'mesa' && cena && cena.ouve) cena.ouve(n, ligado); },   // na Stella, o globo pulsa
      responde: !rep, foto: !rep,   // arrastar a fala de alguém = responder a ele (07/12 04:16); o ícone da foto na caixa (proposta 13/12)   // arrastar a fala de alguém = responder a ele (conversa de grupo, 07/12 04:16)
      envia: rep ? function () {} : chatEnvia });
    if (S.view !== 'mesa' && typeof msFala === 'function') msFala(null);
    // FECHAR O APP NÃO PERDE A RESPOSTA (dono 14/12 15:31): cada fala guarda o pedido dela — a do PC (m.pc) e a do robô (m.pedido) — e a
    // conversa volta a olhar a nuvem quando o app abre, pelo MESMO caminho de quando a mensagem foi enviada (chatAcompanha · chatOuveRobo · chatAulaEspera — as três pela espera única, pedidoEspera)
    if (!rep) (S.chat || []).forEach(function (m) {
      if (m.pc) chatAcompanha(m.pc);
      if (m.aula && m.aula.pedido) chatAulaEspera(m.aula);
      if (m.pedido && m.pensando && m.de !== 'dono') chatOuveRobo(m, (S.chat || []).filter(function (x) { return x.de === 'dono' && x.pedido === m.pedido; })[0] || {});
    });
    chatDesenha();
  }
  // A RESPOSTA SAI DE ONDE QUEM FALA ESTÁ (aprovado 08/12, item 5 — uma regra só): na tela (a Mesa: o robô; a Reunião: a câmera da
  // sessão) → do lugar dele (na Stella, desde 12/12 21:34: só quem fala cresce — a fala fica no cartão); com o ponteiro dele na tela → do ponteiro. UMA VEZ (o chat novo, aprovado 12/12 20:52 — dono 20:32: "toda vez
  // que ele responde a última mensagem ele spama essa mensagem na bolha", e o mesmo no ponteiro): a fala nasce animada quando CHEGA;
  // enquanto o dono fica na mesma tela ela fica (a tela redesenhada a põe de volta parada, sem nascer de novo); saiu da tela, ela acabou —
  // mora no cartão e nas Conversas. Sai o aviso do topo (o cartão da conversa mostra a fala nova e o não lido); com o app no FUNDO, a
  // notificação do celular. A conversa de antes de o app abrir nunca volta à tela.
  function chatFala(m) {
    if (S.view !== CHAT_TELA) { CHAT_TELA = S.view; Object.keys(CHAT_VIU).forEach(function (k) { CHAT_VIU[k] = 'saiu'; }); }
    if (!m) { if (typeof msFala === 'function') msFala(null); if (typeof reuFala === 'function') reuFala(null); chatPerto(null); return true; }
    var k = m.de + '|' + (m.em || '') + '|' + m.texto, st = CHAT_VIU[k];
    if (st === 'saiu' || !(Date.parse(m.em) >= CHAT_DESDE - 5000)) { chatPerto(null); return true; }
    var nova = !st; CHAT_VIU[k] = 'na';
    if (nova && document.hidden && typeof avisoSistema === 'function') avisoSistema(chatQuem(m), m.texto, function () { if (CHAT) CHAT.abre(true); });   // o app no fundo
    if (S.view === 'mesa' && CHAT_ROBOS.indexOf(m.de) >= 0) { if (nova) msFala(m); return true; }   // na Stella: quem fala cresce (a fala fica no cartão)
    if ((S.view === 'mesa' || S.view === 'argus') && m.de === 'claude' && typeof reuFala === 'function' && reuFala(m.sessao, m.texto)) return true;   // a câmera / o olho dela
    var p = chatPonteiro(m); if (p) { chatPerto(m, p); return true; }
    chatPerto(null);
    return true;
  }
  function chatPonteiro(m) {   // o olho de quem falou, se está na tela: o dele mora no cômodo dele — à vista só na visita (comodos.js)
    var s = m.de === 'claude' ? m.sessao : m.de === 'argus' ? 'ARGUS' : null, r = s && cmdOlho(s);
    return r && r.isConnected ? r : null;
  }
  function chatPerto(m, el) {   // a fala ao lado do ponteiro (fica até o dono falar de novo)
    var b = document.getElementById('cvPerto');
    if (!m) { if (b) b.remove(); return; }
    if (!b) { b = document.createElement('p'); b.id = 'cvPerto'; b.className = 'cvPerto'; b.setAttribute('role', 'status'); document.body.appendChild(b); }
    var h = '<small>' + esc(chatQuem(m)) + ' · agora</small>' + esc(m.texto);
    if (b.innerHTML !== h) b.innerHTML = h;
    var q = el.getBoundingClientRect(), x = Math.max(16, Math.min(innerWidth - b.offsetWidth - 16, q.left + 16)), y = q.top + 40;
    if (y + b.offsetHeight > innerHeight - 160) y = Math.max(16, q.top - b.offsetHeight - 8);   // perto do pé: a fala vai para cima do ponteiro
    b.style.left = x + 'px'; b.style.top = y + 'px';
  }
  // r = a fala que o dono arrastou para responder ({de, sessao, em}): a mensagem vai SÓ a quem falou (o robô, ou a sessão), sem precisar
  // do nome; a citação viaja junto (na sala: responde {sessao, em} — a regra única de quem responde, work/stella/central/quem.py)
  function chatEnvia(t, cv, r, foto) {
    var d = r ? (r.de === 'claude' ? { robos: [], sessoes: [r.sessao || ''] } : { robos: [chatDe(r)], sessoes: [], chamou: true }) : chatPara(t);   // a fala arrastada também CHAMA: só o dono dela responde
    var agora = new Date().toISOString(), eu = null, cit = r ? { de: r.de, sessao: r.sessao || '', em: r.em } : null;
    bfAbre();   // o toque de Enviar abre o tocador (o aparelho só toca som depois de um toque)
    // A MESA SÓ PARA QUEM ESTÁ NELA (dono 15/12 02:43: "Retratos aperta ajustes…" com a mesa que o Traço abriu — o Retratos não estava na
    // sala e ninguém recebeu): quem está na sala recebe ao vivo; quem não está recebe o pedido no PC, como com a mesa fechada
    var naSala = chatMesa() && typeof reuNaMesa === 'function' ? reuNaMesa().filter(function (x) { return !x.vem; }).map(function (x) { return x.id; }) : [];
    var aMesa = chatMesa() ? d.sessoes.filter(function (x) { return !x || naSala.indexOf(x) >= 0; }) : [], fora = d.sessoes.filter(function (x) { return aMesa.indexOf(x) < 0; });
    if (aMesa.length) {   // as sessões estão na sala: a mensagem vai à mesa (elas respondem ao vivo; cada uma lê o nome dela)
      var m = eu = { de: 'dono', texto: t, em: agora, indo: 1 }, dd = { de: 'dono', texto: t, em: m.em }; TV_MSG.push(m);
      if (cit && cit.de === 'claude' && cit.sessao) m.responde = dd.responde = { sessao: cit.sessao, em: cit.em };
      var cam = foto ? 'salas/' + TV.codigo + '/fotos/dono-' + Date.now() + '.jpg' : '';   // a foto sobe antes; a mensagem leva o endereço
      (foto ? relConta().then(function (k) { return chatSobe(cam, foto.url, k.tok); }).then(function () { dd.foto = cam; }) : Promise.resolve())
        .then(function () { return tvPede('POST', TV_DOC() + '/salas/' + TV.codigo + '/mensagens', { fields: tvCampos(dd) }); })
        .then(function () { delete m.indo; chatDesenha(); }, function () { delete m.indo; m.erro = 1; chatDesenha(); });
    }
    if (fora.length && chatQuerTela(t) && typeof reuChamaNaTela === 'function') eu = eu || chatPedeTela(fora, t);   // "Esboço, vem na minha tela"
    else if (fora.length) eu = eu || chatSessaoPC(fora, t, foto);   // fora da sala: o pedido ao olho–PC de cada sessão (P4)
    if (cit && eu && eu !== true && !eu.responde) eu.responde = cit;
    // A FOTO (esboço 13/12): na conversa, a miniatura (até 480 px) fica no aparelho; a foto inteira sobe à nuvem e o pedido leva o endereço
    if (foto) { var alvo = eu && eu !== true ? eu : null; if (alvo) alvo.foto = chatMini(foto); }
    d.robos.forEach(function (x) { var e = chatRobo(x, t, eu, cit, foto, d.chamou, d.todos); eu = eu || e || true; });   // a sua mensagem aparece UMA vez; cada um responde a sua parte
    chatDesenha();
  }
  // A MESA PELO PEDIDO (aprovado 12/12 19:55): o dono chama uma sessão À TELA dele ("Esboço, vem na minha tela", "APP, entra na mesa") →
  // o aviso do topo, o mesmo do 'puxa': "<quem> · Posso ir até a sua tela? · Pode ›"; o Pode dele abre a mesa com ela (reuChamaNaTela).
  function chatQuerTela(t) { return /\b(vem|venha|vir|entra|entre|tela|mesa)\b/.test(chatSemAcento(t)); }
  function chatPedeTela(ses, t) {
    var L = S.chat = (S.chat || []).slice(-96), eu = { de: 'dono', texto: t, em: new Date().toISOString() }, quem = ses.filter(Boolean);
    L.push(eu);
    if (!quem.length) { L.push({ de: 'argus', em: eu.em, texto: 'Para qual sessão, senhor? Chame pelo nome: "APP, …", "Esboço, …".' }); saveSoon(); return eu; }
    var nomes = quem.map(function (x) { return tvOlhoNome(x); }).join(' e '), sis = { de: 'sistema', em: eu.em, texto: 'Você chamou ' + nomes + ' à sua tela · Pode ›' };
    L.push(sis); saveSoon();
    lfAvisoTopo(quem.map(tvOlhoNome).join(' e '), 'Posso ir até a sua tela?', function () {
      reuChamaNaTela(quem); sis.texto = 'Você chamou ' + nomes + ' à sua tela · a mesa abriu às ' + cvHora(new Date().toISOString()); saveSoon(); chatDesenha();
    }, { rosto: 'img/stella/argus.jpg', verbo: 'Pode ›', fica: true });
    return eu;
  }
  // A SESSÃO FORA DA MESA (aprovado 08/12, P4): a mensagem vai ao Argus (o mesmo pedido de conversa); a ponte do PC vê que é para uma
  // sessão e abre o olho–PC dela (o Claude Code do plano, central/trabalho.py). Aqui, uma fala por sessão: "pensando…" → o PC pegou
  // ("a OBRA está trabalhando nisso") → o resumo de cada uma (e "esperando a OBRA conferir" quando mexeu em código: só entra no projeto
  // quando a sessão confere). PC desligado = diz isso e continua esperando (a mensagem fica com ela). Fechar o app não perde: a fala
  // guarda o pedido (m.pc) e a conversa volta a olhar quando o app abre.
  // CHAT_INDO (15/12, a foto dada como perdida): os pedidos que ESTE app está enviando agora (só na memória). A espera da resposta só
  // começa quando o envio acaba — com foto ele leva segundos (a foto sobe antes do pedido), e a conversa aberta de novo nesse meio
  // perguntava pelo pedido que ainda não existia (404) e dizia "não chegou à nuvem" de uma mensagem que chegou.
  var CHAT_INDO = {};
  function chatSessaoPC(ses, t, foto) {
    var L = S.chat = (S.chat || []).slice(-96), eu = { de: 'dono', texto: t, em: new Date().toISOString(), indo: 1 };
    var falas = ses.filter(Boolean).map(function (x) { return { de: 'claude', sessao: x, texto: '', pensando: 1 }; });
    L.push(eu);
    if (!falas.length) { delete eu.indo; L.push({ de: 'argus', em: eu.em, texto: 'Para qual sessão, senhor? Chame pelo nome: "APP, …", "Esboço, …".' }); saveSoon(); return eu; }
    falas.forEach(function (f) { L.push(f); });
    chatPede(t, 'sala', foto).then(function (id) {
      delete eu.indo;
      if (!id) { falas.forEach(function (f) { delete f.pensando; f.erro = 1; f.em = new Date().toISOString(); f.texto = 'Não consegui mandar agora: entre na nuvem em Ajustes.'; }); saveSoon(); return chatDesenha(); }
      falas.forEach(function (f) { f.pc = id; }); saveSoon(); chatDesenha(); chatAcompanha(id);
    });
    return eu;
  }
  function chatAcompanha(id) {   // o pedido às sessões até a resposta do PC — pela espera única (pedidoEspera): o estado manda, sem relógio
    var minhas = function () { return (S.chat || []).filter(function (m) { return m.pc === id; }); };
    var diz = function (txt, fim, erro) {
      minhas().forEach(function (m) { if (m.texto === txt && !fim) return; delete m.pensando; m.texto = txt; m.em = new Date().toISOString(); if (fim) { delete m.pc; delete m.aguarda; } else m.aguarda = 1; if (erro) m.erro = 1; });
      saveSoon(); chatDesenha();
    };
    pedidoEspera(id, function (p) {
      var M = minhas(), f = p.f; if (!M.length) return pedidoSolta(id);
      var quem = M.map(function (m) { return m.sessao; }).join(' e ');
      if (p.est === 'sumiu') return diz('A mensagem não chegou à nuvem (o app fechou enquanto enviava). Mande de novo, senhor.', true, true);
      if (p.est === 'feito') {
        var r = {}; try { r = JSON.parse((f.resposta || {}).stringValue || '{}'); } catch (e) {}
        var F = {}; (r.falas || []).forEach(function (x) { F[x.sessao] = x.texto; });
        M.forEach(function (m) { delete m.pensando; delete m.aguarda; delete m.pc; m.em = new Date().toISOString(); m.texto = F[m.sessao] || r.texto || 'Pronto, senhor.'; });
        saveSoon(); return chatDesenha();
      }
      if (p.est === 'falhou') return diz(quem + ' não conseguiu agora, senhor.', true, true);
      // O AVISO DIZ O QUE ESTÁ ACONTECENDO (dono 15/12 03:13): o passo de verdade é o que a ponte escreve no pedido (andamento, só quando virou
      // trabalho de uma sessão); sem ele, quem foi chamado continua "pensando…". O PC DESLIGADO é a PRESENÇA quem diz, na hora (20/12) — a
      // mensagem fica guardada e a espera continua: o sinal chega quando ele ligar
      var pa = (f.andamento || {}).stringValue || '';
      if (p.est === 'recebido' && pa) diz(pa);
      else if (p.est === 'novo' && p.pc === false) diz('O PC está desligado agora, senhor: a mensagem fica comigo e leio quando ele ligar.');
    });
  }
  // UMA fala para um robô: a sua mensagem, o "pensando…" dele e a resposta que a ponte do PC grava no pedido (o app lê quando o sinal avisa:
  // chatOuveRobo). O mesmo caminho para todos os robôs; o lugar diz onde ele está (a Mesa da Stella ou o escritório dele).
  function chatRobo(para, t, jaDisse, cit, foto, chamou, todos) {   // jaDisse = a sua mensagem já está na conversa (vários chamados, ou foi à sala); cit = a citação; chamou = pelo nome ou pela fala arrastada; todos = "Todos, …"
    var L = S.chat = (S.chat || []).slice(-96), eu = jaDisse ? {} : { de: 'dono', texto: t, em: new Date().toISOString(), indo: 1 }, ele = { de: para, texto: '', pensando: 1 };
    if (cit && !jaDisse) eu.responde = cit;
    if (foto && !jaDisse) eu.foto = chatMini(foto);
    if (!jaDisse) L.push(eu); L.push(ele);
    if (para !== 'argus' && para !== 'stella') { chatDesenha(); return chatOuveRobo(ele, eu, RB_NOME[para] + ' ainda não conversa: só o Argus e a Stella.'); }   // a 112b; a regra da NUVEM só aceita o Argus — a fala para a Stella vai pela MESMA caixa (o pedido "para: argus"): a ponte do PC lê o nome e entrega a ela (20/12)
    // o pedido nasce com o nome ANTES de ir à nuvem e fica guardado nas duas falas: o app que fechar no meio sabe o que esperar
    var meu = ele.pedido = eu.pedido = chatNovoId(); CHAT_INDO[meu] = 1; saveSoon(); chatDesenha();
    chatPede(t, S.view === 'mesa' ? 'mesa' : 'sala', foto, jaDisse ? null : cit, meu, todos ? 'todos' : para, chamou).then(function (id) {
      delete CHAT_INDO[meu];
      if (!id) return chatOuveRobo(ele, eu, 'Não consegui mandar agora: entre na nuvem em Ajustes.');
      delete eu.indo; saveSoon(); chatOuveRobo(ele, eu);
    });
  }
  // A ESPERA DE UM PEDIDO AO PC — UMA SÓ, POR LÓGICA (dono 15/12 18:01: "Pq cada tanto tempo e não somente quando recebe a mensagem?" · 20/12:
  // "todas as 3 têm um defeito grave… é por tempo e não por lógica"): a conversa com um robô (chatOuveRobo), o pedido às sessões
  // (chatAcompanha) e o Aprovar aula (chatAulaEspera) esperam por AQUI. O app lê o pedido UMA vez ao começar e depois SÓ quando algo
  // acontece — o SINAL chegou (quem atende marca conversas/<robô> no canal ao vivo a cada mudança de qualquer pedido: pegou, o passo,
  // escrevendo, respondeu), o app voltou à frente ou a internet voltou. Não há prazo: acaba pelo ESTADO (feito · falhou · sumiu = o pedido
  // não existe na nuvem). O PC ligado ou não é a PRESENÇA quem diz (presenca/argus/pc, ao vivo). As duas escutas são as da casa (vivoAbre,
  // 89-notificacoes.js), abertas só enquanto alguém espera.
  // muda({est, f, pc}) — est = o estado · f = os campos do pedido · pc = true/false (null = ainda não se sabe); chamada a cada leitura e
  // quando a presença do PC muda (com o último estado lido).
  var PED = { quem: {}, sinal: null, pres: null, pc: null };
  function pedidoEspera(id, muda) {
    if (!id || PED.quem[id]) return;
    var o = PED.quem[id] = { lendo: false, denovo: false, ult: null };
    o.conta = function () { if (PED.quem[id] === o && o.ult) muda({ est: o.ult.est, f: o.ult.f, pc: PED.pc }); };
    o.olha = function () {   // UMA leitura do pedido; chegou outro sinal no meio = mais uma ao terminar (nunca duas ao mesmo tempo)
      if (PED.quem[id] !== o) return;
      if (o.lendo) { o.denovo = true; return; }
      o.lendo = true;
      nvApi('GET', 'stellaPedidos/' + id).then(function (d) {
        o.lendo = false; if (PED.quem[id] !== o) return;
        var f = (d && d.fields) || {}, est = (f.estado || {}).stringValue;
        o.ult = { est: est, f: f };
        if (est === 'feito' || est === 'falhou') pedidoSolta(id);
        muda({ est: est, f: f, pc: PED.pc });
        if (o.denovo) { o.denovo = false; o.olha(); }
      }, function (e) {   // sem internet: a leitura volta quando ela voltar ('online') ou com o próximo sinal
        o.lendo = false; o.denovo = false;
        if (e && e.status === 404 && PED.quem[id] === o) { pedidoSolta(id); muda({ est: 'sumiu', f: {}, pc: PED.pc }); }
      });
    };
    o.olha(); pedidoVivo();
  }
  function pedidoSolta(id) { delete PED.quem[id]; pedidoVivo(); }
  function pedidoTodos(k) { Object.keys(PED.quem).forEach(function (i) { PED.quem[i][k || 'olha'](); }); }
  function pedidoVivo() {   // as escutas abertas enquanto alguém espera; ninguém espera, fecham
    if (!Object.keys(PED.quem).length) { vivoFecha(PED.sinal); vivoFecha(PED.pres); PED.sinal = PED.pres = null; return; }
    var caiu = function (k) { return function (revogado) { vivoFecha(PED[k]); PED[k] = null; if (revogado) pedidoVivo(); }; };   // o crachá venceu: abre de novo
    if (!PED.sinal) PED.sinal = vivoAbre('conversas', function () { pedidoTodos(); }, caiu('sinal'));
    if (!PED.pres) PED.pres = vivoAbre('presenca/argus/pc', function (p) { var on = !!(p && p.on); if (on !== PED.pc) { PED.pc = on; pedidoTodos('conta'); } }, caiu('pres'));
  }
  document.addEventListener('visibilitychange', function () { if (!document.hidden) { pedidoVivo(); pedidoTodos(); } });
  window.addEventListener('online', function () { pedidoVivo(); pedidoTodos(); });
  // A ESPERA DA RESPOSTA DE UM ROBÔ — um caminho só, ao enviar e ao reabrir o app. erro = acabou antes de começar (o texto do aviso).
  function chatOuveRobo(ele, eu, erro) {
    var para = ele.de, id = ele.pedido;
    if (!erro && CHAT_INDO[id]) return;   // ainda enviando: quem envia (chatRobo) começa a espera quando o envio acabar
    if (!erro && PED.quem[id]) return;
    // AS CENAS (dono 12/12 21:20): ao receber, ele OUVE e depois PENSA até responder; respondeu = CONTENTE e os outros OUVEM (regras 29/11)
    var cena = typeof mesaCena === 'function' && CHAT_ROBOS.indexOf(para) >= 0 ? mesaCena : function () {};   // as cenas são dos robôs da mesa (a Stella não tem corpo nela)
    cena(para, 'pensando', ['ouvindo']);
    // ESCREVENDO RAPIDÃO (dono 14/12 13:35: "não faz do jeito que você e outras ias fazem de escrever rapidão"): o pedaço novo chega da
    // nuvem aos saltos (a cada ~0,5 s); aqui ele é DIGITADO letra a letra até alcançar o que já chegou — só o texto do balão muda (.cvEscr)
    var alvo = '', mostra = 0, tic = null;
    var digita = function () {
      if (mostra >= alvo.length) { clearInterval(tic); tic = null; return; }
      mostra = Math.min(alvo.length, mostra + Math.max(2, Math.ceil((alvo.length - mostra) / 10))); ele.escrevendo = alvo.slice(0, mostra);
      var E = document.querySelectorAll('.cvEscr'), el = E[E.length - 1];
      if (el) el.textContent = ele.escrevendo; else chatDesenha();
    };
    var chega = function (es) {   // o que a nuvem diz que ele escreveu até aqui (recomeçou = a escada subiu: digita de novo do começo)
      if (es.indexOf(alvo.slice(0, mostra)) !== 0) mostra = 0;
      alvo = es; if (!ele.escrevendo) { ele.escrevendo = es.slice(0, 1); chatDesenha(); }
      if (!tic) tic = setInterval(digita, 40);
    };
    var fim = function (texto, erro, falas, lingua) {   // falas = as etiquetas das frases no banco: o texto aparece JÁ; a voz chega depois e toca sozinha
      if (tic) { clearInterval(tic); tic = null; }
      pedidoSolta(id);
      cena(para, 'parado', erro ? [] : ['contente']); if (!erro) CHAT_ROBOS.forEach(function (o) { if (o !== para) cena(o, 'parado', ['ouvindo']); });
      delete eu.indo; delete ele.pensando; delete ele.passo; delete ele.escrevendo; delete ele.pedido; delete eu.pedido;
      ele.texto = texto; ele.em = new Date().toISOString(); if (erro) ele.erro = 1;
      if (Array.isArray(falas) && falas.length) ele.falas = falas;
      if (lingua) ele.lingua = lingua;
      saveSoon(); chatDesenha(); if (ele.falas) bfNova(ele);
    };
    if (erro) return fim(erro, true);
    pedidoEspera(id, function (p) {
      var f = p.f, est = p.est;
      delete eu.indo;   // o pedido existe na nuvem: a mensagem foi (o app que fechou no meio do envio fica sabendo aqui)
      if (est === 'sumiu') { eu.erro = 1; return fim('A mensagem não chegou à nuvem (o app fechou enquanto enviava). Mande de novo, senhor.', true); }
      if (est === 'feito') {
        var r = {}; try { r = JSON.parse((f.resposta || {}).stringValue || '{}'); } catch (e) {}
        // AS MENSAGENS SEGUIDAS (aprovado 14/12 13:46): esta mensagem foi juntada numa mais nova — o balão dela sai; a resposta vem no da última
        if (r.junto) { if (tic) clearInterval(tic); delete eu.pedido; var k = (S.chat || []).indexOf(ele); if (k >= 0) S.chat.splice(k, 1); saveSoon(); chatDesenha(); return; }
        if (/^stellaFotos\/r-[a-z0-9][a-z0-9-]{3,60}\.jpg$/.test(r.foto || '')) ele.fotoNuvem = r.foto;   // a imagem que ela mandou (o PC subiu: ponte_stella.imagem_da_fala): o balão a mostra (chatFotoDe)
        if (r.aula && Array.isArray(r.aula.jeitos) && Array.isArray(r.aula.respostas)) ele.aula = r.aula;   // a aula que a Stella preparou: o cartão no balão dela (o rascunho mora no PC; r.aula.id = o nome dele)
        // A CONVERSA DE MESA (v754): `de` = QUEM RESPONDEU — o assunto pode ter dito outro da mesa: o balão passa a ser dele; `mais` = quem
        // MAIS respondeu à mesma fala (por vontade, ou no "Todos, …"): um balão de cada, logo depois, na ordem em que falaram
        if (CHAT_VOZES.indexOf(r.de) >= 0 && r.de !== para) { cena(para, 'parado', []); para = ele.de = r.de; cena = typeof mesaCena === 'function' && CHAT_ROBOS.indexOf(para) >= 0 ? mesaCena : function () {}; }
        fim(r.texto || '…', false, r.falas, r.lingua);
        var k2 = (S.chat || []).indexOf(ele), agora2 = Date.now();
        (Array.isArray(r.mais) ? r.mais : []).filter(function (x) { return x && CHAT_VOZES.indexOf(x.de) >= 0 && x.texto; }).forEach(function (x, i) {
          var m2 = { de: x.de, texto: String(x.texto), em: new Date(agora2 + i + 1).toISOString() };
          if (Array.isArray(x.falas) && x.falas.length) m2.falas = x.falas;   // a voz dele fica no alto-falante do balão (sozinha só toca a de quem respondeu primeiro)
          if (k2 >= 0) S.chat.splice(k2 + 1 + i, 0, m2); else S.chat.push(m2);
        });
        if (r.mais) { saveSoon(); chatDesenha(); }
        return;
      }
      if (est === 'falhou') return fim(RB_NOME[para] + ' não respondeu agora.', true);
      var pa = (f.andamento || {}).stringValue || '';   // o passo em que o pedido está (dono 12/12 18:30: ver os olhos trabalhando)
      if (pa !== (ele.passo || '')) { ele.passo = pa; chatDesenha(); }
      // ESCREVENDO (dono 14/12 13:22): a resposta enquanto o motor escreve — cada pedaço novo traz o sinal; o app digita o que chegou (chega)
      var es = (f.escrevendo || {}).stringValue || '';
      if (es && es !== alvo) chega(es);
    });
  }
  // a miniatura que mora na conversa (localStorage é pequeno): a foto reduzida a 480 px; a grande vai só à nuvem
  function chatMini(f) {
    if (f.w <= 480 && f.h <= 480) return f.url;
    var k = 480 / Math.max(f.w, f.h), cv = document.createElement('canvas'), im = new Image(); cv.width = Math.round(f.w * k); cv.height = Math.round(f.h * k);
    im.src = f.url; try { cv.getContext('2d').drawImage(im, 0, 0, cv.width, cv.height); return cv.toDataURL('image/jpeg', 0.8); } catch (e) { return f.url; }
  }
  // SUBIR UMA FOTO (mandar fotos no chat, aprovado 13/12 01:42): o mesmo jeito multipart do Firebase que as fotos da sala já usam
  // (teste-ao-vivo.js; a regra pede image/jpeg no corpo). url = a foto já reduzida no aparelho (data:image/jpeg), tok = o login de quem sobe
  function chatSobe(cam, url, tok) {
    var bin = atob(url.split(',')[1]), u = new Uint8Array(bin.length); for (var i = 0; i < bin.length; i++) u[i] = bin.charCodeAt(i);
    var f = 'lffoto' + Date.now(), corpo = new Blob(['--' + f + '\r\nContent-Type: application/json; charset=utf-8\r\n\r\n' + JSON.stringify({ name: cam, contentType: 'image/jpeg' }) +
      '\r\n--' + f + '\r\nContent-Type: image/jpeg\r\n\r\n', u, '\r\n--' + f + '--']);
    return fetch('https://firebasestorage.googleapis.com/v0/b/' + CANAL.nuvem.balde + '/o?name=' + encodeURIComponent(cam), {
      method: 'POST', headers: { 'Content-Type': 'multipart/related; boundary=' + f, 'X-Goog-Upload-Protocol': 'multipart', Authorization: 'Firebase ' + tok }, body: corpo })
      .then(function (r) { if (!r.ok) throw new Error('foto ' + r.status); });
  }
  // UM PEDIDO NA CAIXA DA STELLA (stellaPedidos/<id>; a regra da NUVEM confere tudo) → se a nuvem aceitou. Um lugar só: a conversa, a Mesa
  // (tvAvisaArgus) e os Controles da Stella (stCtlPede) pedem por aqui. tk = o crachá que quem chama já tem (a foto do chat sobe antes).
  function stellaPede(id, f, tk) {
    if (!S.nuvem || !S.nuvem.rt || typeof nvToken !== 'function') return Promise.resolve(false);
    var nome = 'projects/' + CANAL.nuvem.p + '/databases/(default)/documents/stellaPedidos/' + id;
    return (tk ? Promise.resolve(tk) : nvToken()).then(function (t) {
      return fetch(nvDb().replace(/\/$/, '') + ':commit', { method: 'POST', headers: { 'Content-Type': 'application/json', Authorization: 'Bearer ' + t },
        body: JSON.stringify({ writes: [{ update: { name: nome, fields: f }, currentDocument: { exists: false }, updateTransforms: [{ fieldPath: 'quando', setToServerValue: 'REQUEST_TIME' }] }] }) });
    }).then(function (r) { return !!(r && r.ok); }, function () { return false; });
  }
  function chatNovoId() { return 'conv' + Date.now() + Math.floor(Math.random() * 1e6); }   // o nome do pedido nasce no celular (fica guardado na fala antes de enviar)
  function chatPede(t, lugar, foto, cit, id, com, chamou) {   // o pedido de conversa (a mesma caixa de pedidos da Stella; a regra da NUVEM confere tudo); foto = a do chat (vai junto); cit = a fala citada; id = o nome já guardado na fala; com = PARA QUEM É (o app decide uma vez — chatPara/chatDe — e diz: quem atende obedece) · chamou = foi pelo nome ou pela fala arrastada (só ele responde); sem isso, com é quem estava falando e o assunto pode dizer outro da mesa
    if (!S.nuvem || !S.nuvem.rt || typeof nvToken !== 'function') return Promise.resolve(null);
    id = id || chatNovoId();
    var f = { para: { stringValue: 'argus' }, de: { stringValue: 'dono' }, acao: { stringValue: 'conversa' }, ordem: { stringValue: 'conversa no escritório' },
      estado: { stringValue: 'novo' }, dados: { mapValue: { fields: { texto: { stringValue: t }, lugar: { stringValue: lugar || 'sala' } } } } };
    // O FUSO DO DONO (dono 12/12 10:09: "se algum dia eu viajo, ele acompanha"): o celular sabe onde ele está; vai junto e o cérebro fala nessa hora
    var fz = ''; try { fz = Intl.DateTimeFormat().resolvedOptions().timeZone || ''; } catch (e) {}
    if (/^[A-Za-z_]+(\/[A-Za-z0-9_+-]+){0,2}$/.test(fz) && fz.length <= 40) f.dados.mapValue.fields.fuso = { stringValue: fz };
    // A CITAÇÃO CHEGA À STELLA (dono 14/12 09:12): a hora da fala dele que o dono arrastou para responder — o veredito vai a ELA, não à última
    if (com) f.dados.mapValue.fields.com = { stringValue: com };
    if (com && chamou) f.dados.mapValue.fields.chamou = { booleanValue: true };
    if (cit && cit.de === (com || 'argus') && /^\d{4}-\d{2}-\d{2}T[\d:.]+Z$/.test(cit.em || '') && cit.em.length <= 30) f.dados.mapValue.fields.responde = { stringValue: cit.em };
    var tok = null, cam = 'stellaFotos/' + id + '.jpg';   // a foto mora com o nome do pedido: quem atende o pedido acha a foto dele
    return nvToken().then(function (tk) { tok = tk; return foto ? chatSobe(cam, foto.url, tk).then(function () { f.dados.mapValue.fields.foto = { stringValue: cam }; }) : null; }).then(function () { return stellaPede(id, f, tok); })
      .then(function (ok) { return ok ? id : null; }, function () { return null; });
  }
