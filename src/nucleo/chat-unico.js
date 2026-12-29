  // ===== O CHAT ÚNICO (aprovado 08/12, work/esbocos/chat-todo-lugar; + as sessões no chat, aprovado 08/12) =====
  // UMA conversa para o app inteiro, a mesma em todas as telas (o componente: src/nucleo/conversa.js) — saem as três de antes (a do
  // laboratório, a do escritório do Argus e a da Mesa da Stella) e o azul próprio de cada uma.
  // COM OS ROBÔS E A STELLA NÃO HÁ COMANDO POR PALAVRA (v755, dono 20/12: "esses comandos no estilo hey siri ou ok google são PÉSSIMOS, o
  // intelecto é mais que suficiente para entender com quem eu estou falando"): o app só ENTREGA a frase, com quem estava falando na tela
  // (chatDe: é dele o "pensando…") — para quem ela é, quem diz é o Intelecto, no PC, na leitura que ele já faz (work/stella: aprende.
  // pela_mesa); o balão passa a quem responder. O único gesto que escolhe é ARRASTAR uma fala para responder: só o dono dela responde.
  // A MESA ABERTA É SÓ PARA O CLAUDINHO ENTRAR (dono 21/12 16:41–16:50, work/esbocos/vigia): toda fala vai ao PC, aberta ou fechada a mesa —
  // a leitura dele diz quem responde, e com o Claudinho na sala ele está nessa leitura (o PC lhe passa a fala que é dele). Saíram a fala
  // mandada à sala pelo nome, o "<nome>, vem na minha tela" (chatPedeTela) e "quem falou por último na sala". As mensagens: as dos robôs
  // moram no aparelho (S.chat); as respostas do Claudinho, na sala (TV_MSG) — a conversa mostra as duas, pela hora.
  var CHAT = null, CHAT_DESDE = Date.now(), CHAT_VIU = {}, CHAT_TELA = null;
  var CHAT_ROBOS = ['argus', 'titan', 'semp', 'elia', 'lulinet', 'laulinet'];
  // QUEM ESTÁ NA MESA DA CONVERSA (a conversa de mesa, parte 1, dono 20/12: "às vezes tô falando com a Stella e o Argus responde"): os seis
  // robôs e a STELLA, que conduz a mesa. Um lugar só diz DE QUEM é uma fala (chatDe) — a fala arrastada, "quem estava falando" e o balão de
  // quem respondeu perguntam a ele; o que não é de ninguém é da Stella (dono: "Pode ser a Stella"). CHAT_ROBOS continua sendo só quem tem corpo na mesa.
  var CHAT_VOZES = CHAT_ROBOS.concat(['stella']);
  function chatDe(m) { return m && CHAT_VOZES.indexOf(m.de) >= 0 ? m.de : 'stella'; }
  var RB_NOME = { argus: 'O Argus', titan: 'O Titan', semp: 'O Semp', elia: 'A Elia', lulinet: 'A Lulinet', laulinet: 'A Laulinet', stella: 'A Stella' };
  var CHAT_FALAM = ['argus', 'stella', 'elia'];   // quem já conversa: o PC responde por eles (e a regra da NUVEM os aceita)
  // O CUMPRIMENTO DE TODOS OS ROBÔS (dono 25/12 14:59): pelo relógio do celular dele — Bom dia até o meio-dia, Boa tarde até as 18h, Boa noite até as 5h
  function rbSauda() { var h = new Date().getHours(); return h >= 5 && h < 12 ? 'Bom dia' : h >= 12 && h < 18 ? 'Boa tarde' : 'Boa noite'; }
  // A MESA ABERTA, PARA A CONVERSA: o Claudinho está na sala (as respostas dele aparecem aqui)
  function chatMesa() { return typeof tvMesa === 'function' && tvMesa() && (TV.sessoes || []).indexOf('CLAUDINHO') >= 0; }
  // para quem vai a mensagem → o robô (quem estava falando HOJE — a conversa de hoje, o mesmo "Hoje" da lista, cvDia — inclusive quem ainda
  // está pensando; ninguém = a Stella, chatDe); nas telas da Elia, com ela (elNaTela). É só de quem nasce o "pensando…": o PC lê a frase uma vez e diz quem responde
  function chatPara() { return elNaTela() ? 'elia' : chatDe(chatFalando()); }
  function chatFalando() { return chatLista().filter(function (m) { return m.de && m.de !== 'dono' && (m.pensando || cvDia(m.em) === cvDia()); }).pop(); }   // (o balão ainda sem dono não é ninguém falando)
  function chatLista() {   // as duas fontes, pela hora (o "pensando…" de quem ainda não respondeu fica no fim)
    var L = (S.chat || []).concat(chatMesa() && typeof TV_MSG === 'object' ? TV_MSG.filter(function (m) { return m.de === 'claude' && m.sessao === 'CLAUDINHO'; }) : []);   // da sala, só o que o Claudinho diz (a fala que o PC lhe passa é a sua, já aqui)
    var t = function (m) { var x = m.em ? Date.parse(m.em) : NaN; return isNaN(x) ? Infinity : x; };
    return L.map(function (m, i) { return [t(m), i, m]; }).sort(function (a, b) { return a[0] - b[0] || a[1] - b[1]; }).map(function (x) { return x[2]; });
  }
  function chatDesenha() { if (CHAT) CHAT.desenha(chatLista()); }
  // O ARQUIVO QUE QUEM RESPONDE MANDA — A ENTREGA ÚNICA (a imagem, o vídeo, o PDF, a planilha, a página, o texto longo: a fala guarda só o
  // endereço na nuvem, m.arquivo.cam). A IMAGEM é baixada sozinha, UMA vez por abertura do app, e o balão a mostra (bfBaixa); os OUTROS só
  // quando o dono toca (podem ser grandes): o app pede o endereço de abrir (bfLink) — o vídeo toca dali, o documento abre no aparelho. → o endereço local, '' (a imagem baixando), 0 (o arquivo baixando), null (não veio),
  // undefined (ainda não pedido)
  var CHAT_ARQS = {};
  function chatArquivoDe(m) {
    var a = m.arquivo, f = CHAT_ARQS[a.cam];
    if (f || a.tipo !== 'imagem') return f ? f.url : undefined;
    chatArquivoPede(a, '', bfBaixa); return '';
  }
  function chatArquivoPede(a, esperando, como) {   // como = bfBaixa (a imagem: o arquivo inteiro, para o balão) ou bfLink (o endereço de abrir)
    var f = CHAT_ARQS[a.cam] = { url: esperando };
    return como(a.cam).then(function (u) { f.url = u; chatDesenha(); return u; }, function () { f.url = null; chatDesenha(); return null; });
  }
  // tocar no cartão: pede o arquivo (se ainda não tem) e ABRE onde a foto amplia (zoomFoto) — o vídeo toca ali; o TEXTO PURO (CV_LE: .txt,
  // .md, .csv) é baixado inteiro (bfBaixa, como a imagem) e lido ali, na letra do app; o outro documento vai ao aparelho, que o abre com o
  // programa dele ou guarda (o mesmo jeito dos outros links de fora do app)
  function chatArquivoAbre(m) {
    var a = m.arquivo, le = a.tipo !== 'video' && CV_LE[cvArqExt(a)], f = CHAT_ARQS[a.cam], abre = function (u) {
      if (!u) return;
      if (a.tipo === 'video') zoomFoto(u, 'video');
      else if (le) fetch(u).then(function (x) { return x.text(); }).then(function (t) { zoomFoto(t, 'texto'); }, function () { CHAT_ARQS[a.cam].url = null; chatDesenha(); });
      else window.open(u, '_blank', 'noopener');
    };
    if (f && f.url) return abre(f.url);
    if (f && f.url === 0) return;   // já está pedindo
    chatArquivoPede(a, 0, le ? bfBaixa : bfLink).then(abre); chatDesenha();   // o cartão mostra "Baixando…" até chegar
  }
  // A AULA DA STELLA: LER E APROVAR (esboço 20/12) — uma tarefa: a janela de baixo, com UM botão. Mudar = pedir a ela na conversa (ela manda o
  // rascunho novo); aprovada, a aula entra na memória com o carimbo do dono (o fio "entra NA HORA" do fluxograma da escola).
  function chatAulaManda(aula) {   // a ordem "aprovar" vai ao PC → o pedido, ou '' (a nuvem recusou). Do cartão e da tela da aula (stella-caderno.js)
    var id = 'aula' + Date.now() + Math.floor(Math.random() * 1e6);
    return stellaPede(id, { para: { stringValue: 'argus' }, de: { stringValue: 'dono' }, acao: { stringValue: 'controle' }, ordem: { stringValue: 'aprovar a aula da Stella' },
      estado: { stringValue: 'novo' }, dados: { mapValue: { fields: { que: { stringValue: 'aula' }, faz: { stringValue: String(aula) } } } } }).then(function (ok) { return ok ? id : ''; });
  }
  function chatAula(m) {
    var a = m.aula, li = function (L) { return '<ul>' + L.map(function (x) { return '<li>' + esc(x) + '</li>'; }).join('') + '</ul>'; };
    CHAT.abre(false);   // a ordem das camadas é uma só: a conversa sai, a janela de baixo abre; fechou a janela, a conversa volta ao mesmo ponto
    lfJanela({ titulo: 'Aula da Stella', cls: 'cvAulaJn', aoFechar: function () { CHAT_AULA_JN = null; CHAT.abre(true); chatDesenha(); }, monta: function (c, api) {
      api.corpo.innerHTML = '<div class="cvAulaC"><b>' + esc(a.titulo) + '</b><p class="hint">' + esc(a.situacao) + '</p><p class="hint">Quem responde: ' + esc(a.quem) + '</p><b>' + (a.material ? 'As perguntas novas da prova' : 'Jeitos de dizer') + '</b>' + li(a.jeitos) + '<b>' + (a.material ? 'O que ela ensina' : 'Respostas') + '</b>' + li(a.respostas) +
        (a.estado === 'aprovada' ? '<p class="hint">' + (a.material ? 'Aprovado. Foi para a folha: ela estuda quando o senhor mandar.' : 'Aprovada. Está na memória.') + '</p>' : '<button type="button" class="go" data-aprova>Aprovar aula</button><p class="hint">Para mudar algo, feche e peça à Stella na conversa.</p>') + '</div>';
      var b = api.corpo.querySelector('[data-aprova]');
      // APROVAR = a ordem vai ao PC (a caixa da Stella: acao 'controle', {que: 'aula', faz: o id do rascunho}) e a tela só muda quando ELE confirma
      // que a aula entrou na memória (o pedido "feito" — chatAulaEspera); a nuvem recusou ou o PC falhou = o aviso de erro e o cartão fica rascunho
      CHAT_AULA_JN = { a: a, api: api, b: b };
      if (b && a.pedido) { b.disabled = true; b.textContent = 'Aprovando…'; }   // a ordem já foi (a janela reaberta enquanto o PC não confirmou)
      if (b) b.onclick = function () {
        if (!a.id) return lfToast('Este rascunho não tem como ser aprovado: peça a aula de novo à Stella.', 'erro');
        b.disabled = true; b.textContent = 'Aprovando…';
        chatAulaManda(a.id)
          .then(function (id) {
            if (!id) { b.disabled = false; b.textContent = 'Aprovar aula'; return lfToast('Não deu para mandar a ordem ao PC.', 'erro'); }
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
      if (p.est === 'feito') { a.estado = 'aprovada'; delete a.pedido; saveSoon(); if (J) J.api.fecha(true); else chatDesenha(); return lfToast(a.material ? 'Aprovado: está na folha' : 'Aula aprovada: está na memória', 'ok'); }
      if (p.est === 'falhou' || p.est === 'sumiu') { delete a.pedido; saveSoon(); if (J && J.b) { J.b.disabled = false; J.b.textContent = 'Aprovar aula'; } return lfToast('O PC não conseguiu guardar a aula.', 'erro'); }
      if (p.est === 'novo' && p.pc === false && !disse) { disse = true; lfToast('O PC está desligado: a aula entra quando ele ligar.'); }
    });
  }
  if (/#test/.test(location.hash)) window.__chatEsboco = function (L) { S.chat = L; chatConversa(); CHAT.abre(true); chatDesenha(); };   // só para fotografar o esboço
  if (/#test/.test(location.hash)) window.__chatArqEsboco = function (c, u) { CHAT_ARQS[c] = { url: u }; chatDesenha(); };   // só no esboço: o arquivo que viria da nuvem
  function chatQuem(m) { return m.de === 'dono' ? '' : m.de === 'claude' ? tvOlhoNome(m.sessao) : (RB_NOME[m.de] || '').replace(/^[OA] /, ''); }
  function chatConversa() {
    // NA RÉPLICA (o cômodo de uma sessão, v677: igual à tela do dono) a barra existe, no mesmo lugar e com a mesma conversa guardada, mas
    // a conversa é do DONO: o Enviar de lá não manda nada (senão um olho falaria com o Argus em nome dele sem ele ver) e ela não
    // acompanha pedido nenhum. Falar de verdade é só na tela dele (a vez) — e na visita a barra que se vê e se usa é a da casa.
    var rep = !!CANAL.comodo;
    var nasce = !CHAT;
    if (nasce) CHAT = cvCria({ id: 'chatUnico', ph: function () { return elNaTela() ? 'Fale com a Elia…' : 'Chame pelo nome…'; }, vazio: 'Chame pelo nome: "Argus, …", "Titan, …" ou "APP, …".',
      quem: chatQuem, camera: cmdCamera,   // a câmera de quem trabalha com as mãos, dentro do balão dele (comodos.js)
      rosto: function (m) { return !m.de || m.de === 'dono' ? '' : CHAT_ROBOS.indexOf(m.de) >= 0 ? 'img/stella/' + m.de + '.jpg' : m.sessao === 'ARGUS' ? 'img/stella/argus.jpg' : m.de === 'claude' ? '' : 'globo'; },   // quem não tem foto e não é uma sessão é a Stella: o ícone dela (o globo)
      fala: chatFala, aula: chatAula, arquivoDe: chatArquivoDe, arquivoAbre: chatArquivoAbre,
      voz: bfEstado, vozToque: bfToque, som: bfLigada, somMuda: bfChave,   // a voz dos robôs: o banco de falas (falas.js)
      lingua: function () {   // o microfone ouve na língua da conversa = a da última resposta que disse a sua (o cérebro manda `lingua`)
        var u = chatLista().filter(function (m) { return m.de !== 'dono' && m.lingua; }).pop();
        return u && u.lingua === 'es' ? 'es-US' : 'pt-BR';
      },
      nomes: function () { return CHAT_ROBOS.concat(['Stella', 'Claude']); },   // os olhos do Argus não têm nome de chamar (28/12)
      ouve: function (n, ligado) { var cena = typeof ML === 'object' && ML.cena; if (S.view === 'mesa' && cena && cena.ouve) cena.ouve(n, ligado); },   // na Stella, o globo pulsa
      responde: !rep, foto: !rep,   // arrastar a fala de alguém = responder a ele (07/12 04:16); o ícone da foto na caixa (proposta 13/12)   // arrastar a fala de alguém = responder a ele (conversa de grupo, 07/12 04:16)
      envia: rep ? function () {} : chatEnvia });
    if (S.view !== 'mesa' && typeof msFala === 'function') msFala(null);
    // FECHAR O APP NÃO PERDE A RESPOSTA (dono 14/12 15:31): cada fala guarda o pedido dela (m.pedido) — e a
    // conversa volta a olhar a nuvem quando o app abre, pelo MESMO caminho de quando a mensagem foi enviada (chatOuveRobo · chatAulaEspera — as duas pela espera única, pedidoEspera)
    if (!rep) (S.chat || []).forEach(function (m) {
      if (m.fotoNuvem) { m.arquivo = { cam: m.fotoNuvem, tipo: 'imagem', nome: 'imagem.jpg', tam: 0, seg: 0 }; delete m.fotoNuvem; }   // as imagens guardadas antes da entrega única (v751–v756) passam ao formato de agora, uma vez
      if (m.aula && m.aula.pedido) chatAulaEspera(m.aula);
      if (m.pedido && m.pensando) { m.pedidos = [m.pedido]; delete m.pedido; }   // o balão guardado até a v760 (um por fala) passa ao formato de agora, uma vez
      if (m.pensando && m.de !== 'dono') (m.pedidos || []).slice().forEach(function (id) { chatOuveRobo(m, (S.chat || []).filter(function (x) { return x.de === 'dono' && x.pedido === id; })[0] || {}, id); });
    });
    chatDesenha(); if (nasce) chatEntrada();
  }
  // ELA CHAMA (aprovado 25/12 04:22 — dono 04:15: "ela poderia simplesmente me pedir no chat não?"): a fala que alguém da mesa deixa para o dono sem ele ter
  // perguntado (stellaEntrada, na nuvem; o assunto é o nome de quem fala: ponte_stella.chama) entra na conversa como qualquer outra. Quem diz que chegou é a
  // notificação (97-push.js); fora isso o app olha UMA vez ao abrir, ao voltar à frente e quando a internet volta. S.chatEnt = a hora da última que entrou (sem ela, as de 7 dias)
  var CHAT_ENT = null;
  function chatEntrada() {
    if (CANAL.comodo || !S.nuvem || !S.nuvem.rt) return Promise.resolve();
    return CHAT_ENT = CHAT_ENT || syncQuery({ structuredQuery: { from: [{ collectionId: 'stellaEntrada' }], orderBy: [{ field: { fieldPath: 'quando' }, direction: 'ASCENDING' }], limit: 30,
      where: { fieldFilter: { field: { fieldPath: 'quando' }, op: 'GREATER_THAN', value: { timestampValue: S.chatEnt || new Date(Date.now() - 6048e5).toISOString() } } } } }).then(function (R) {
      var n = 0;
      (R || []).forEach(function (r) {
        var f = (r.document || {}).fields, de = f && f.assunto.stringValue; if (!f) return;
        S.chatEnt = f.quando.timestampValue;
        if (CHAT_VOZES.indexOf(de) >= 0) n = (S.chat = S.chat || []).push({ de: de, texto: f.texto.stringValue, em: S.chatEnt });
      });
      if (n) { saveSoon(); chatDesenha(); }
    }).catch(function () {}).then(function () { CHAT_ENT = null; });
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
    if (nova && document.hidden && typeof avisoSistema === 'function') avisoSistema(chatQuem(m), cvFrase(m), function () { if (CHAT) CHAT.abre(true); });   // o app no fundo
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
  // r = a fala que o dono arrastou para responder ({de, em}): a mensagem vai SÓ a quem falou, sem precisar do nome; a citação viaja junto.
  // A fala do Claudinho arrastada vai como conversa (a leitura diz se é para ele: a mesa)
  function chatEnvia(t, cv, r, foto) {
    var rb = r && r.de !== 'claude' ? r : null;
    var para = rb ? chatDe(rb) : chatPara();   // a fala arrastada: só o dono dela responde (a citação vai no pedido: o PC sabe pelo gesto)
    bfAbre();   // o toque de Enviar abre o tocador (o aparelho só toca som depois de um toque)
    if (typeof tvRonda === 'function') tvRonda();   // a sala do corpo ainda vive? (uma leitura: se acabou, abre outra antes de ele precisar das mãos)
    chatRobo(para, t, rb ? { de: rb.de, sessao: '', em: rb.em } : null, foto, para === 'elia' ? elResposta(t) : null);   // à Elia vai junto a aula de que se fala; a resposta à pergunta dela fica no caderno (elia.js)
    chatDesenha();
  }
  // CHAT_INDO (15/12, a foto dada como perdida): os pedidos que ESTE app está enviando agora (só na memória). A espera da resposta só
  // começa quando o envio acaba — com foto ele leva segundos (a foto sobe antes do pedido), e a conversa aberta de novo nesse meio
  // perguntava pelo pedido que ainda não existia (404) e dizia "não chegou à nuvem" de uma mensagem que chegou.
  var CHAT_INDO = {};
  // UMA fala para um robô: a sua mensagem, o "pensando…" dele e a resposta que a ponte do PC grava no pedido (o app lê quando o sinal avisa:
  // chatOuveRobo). O mesmo caminho para todos os robôs; o lugar diz onde ele está (a Mesa da Stella ou o escritório dele).
  // O BALÃO "PENSANDO…" É DE QUEM PENSA — UM POR PESSOA (dono 21/12: "ele fica criando um balão de pensamento PARA CADA conversa que eu faço" ·
  // "só mostra o robô correto na hora que vai responder"): o balão guarda os PEDIDOS que ele espera (b.pedidos) e o passo de cada um
  // (b.passos); a fala seguinte para quem já pensa entra no MESMO balão. De quem ele é, quem diz é o PC, assim que a leitura decide (o campo
  // `quem` do pedido — chatOuveRobo: passa). ATÉ LÁ ELE NÃO É DE NINGUÉM (dono 21/12 07:15: "não é legal ele retornar como 'stella' e de
  // repente é o Argus que responde"): nasce sem dono (de: '') — só os pontinhos, sem rosto e sem nome — e o app não chuta mais quem estava
  // falando (isso segue indo ao PC, como fato: chatPara → `com`). O título e o cartão seguem o balão (conversa.js).
  // FALOU COM MAIS DE UM ("Stella e Argus, …" — dono 21/12 01:09: "Cadê os balões?"): `quem` traz todos os que vão responder, e o mesmo
  // pedido fica no balão de cada um. id = o pedido que o balão passa a esperar.
  function chatBalao(L, quem, id) {
    var b = L.filter(function (m) { return m.pensando && m.de === quem; }).pop();
    if (!b) { b = { de: quem, texto: '', pensando: 1, pedidos: [] }; L.push(b); }
    if (id && b.pedidos.indexOf(id) < 0) b.pedidos.push(id);
    return b;
  }
  function chatPasso(b, id, pa) {   // o passo que o balão mostra = o do pedido mais antigo dele que tem um · sem pa = este pedido não tem (ou saiu) → mudou?
    b.passos = b.passos || {}; if (pa) b.passos[id] = pa; else delete b.passos[id];
    var p = (b.pedidos || []).map(function (i) { return b.passos[i]; }).filter(Boolean)[0] || '';
    if (p === (b.passo || '')) return false;
    b.passo = p; return true;
  }
  function chatRobo(para, t, cit, foto, aula) {   // cit = a citação (a fala arrastada); foto = a do chat; aula = a da Elia de que se fala ({id, trecho})
    var L = S.chat = (S.chat || []).slice(-96), eu = { de: 'dono', texto: t, em: new Date().toISOString(), indo: 1 };
    if (cit) eu.responde = cit;
    if (foto) eu.foto = chatMini(foto);   // a miniatura (até 480 px) fica no aparelho; a foto inteira sobe à nuvem e o pedido leva o endereço
    L.push(eu);
    var conversa = CHAT_FALAM.indexOf(para) >= 0, ele = chatBalao(L, conversa && !cit ? '' : para);   // quem responde, o PC dirá: até lá o pedido espera sem aparecer (conversa.js: pensa) · arrastou a fala de alguém = é ele, e o balão já nasce dele (dono 29/12: "não tem mistério")
    if (!conversa) { chatDesenha(); return chatOuveRobo(ele, eu, null, RB_NOME[para] + ' ainda não conversa: só o Argus, a Stella e a Elia.'); }   // a 112b; a fala para a Stella e para a Elia vai pela MESMA caixa (o pedido "para: argus"): a ponte do PC lê e entrega a quem é (20/12)
    // o pedido nasce com o nome ANTES de ir à nuvem e fica guardado nas duas falas: o app que fechar no meio sabe o que esperar
    var meu = eu.pedido = chatNovoId(); ele.pedidos.push(meu); CHAT_INDO[meu] = 1; saveSoon(); chatDesenha();
    chatPede(t, S.view === 'mesa' ? 'mesa' : 'sala', foto, cit, meu, para, aula).then(function (id) {
      delete CHAT_INDO[meu];
      if (!id) return chatOuveRobo(ele, eu, meu, 'Não consegui mandar agora: entre na nuvem em Ajustes.');
      delete eu.indo; saveSoon(); chatOuveRobo(ele, eu, meu);
    });
    return meu;   // o pedido desta fala: quem espera a resposta fora do chat (o jogo: stella-jogo.js) a reconhece por ele
  }
  // A ESPERA DE UM PEDIDO AO PC — UMA SÓ, POR LÓGICA (dono 15/12 18:01: "Pq cada tanto tempo e não somente quando recebe a mensagem?" · 20/12:
  // "todas as 3 têm um defeito grave… é por tempo e não por lógica"): a conversa com um robô (chatOuveRobo) e o Aprovar aula
  // (chatAulaEspera) esperam por AQUI. O app lê o pedido UMA vez ao começar e depois SÓ quando algo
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
  function pedidoVivo() {   // as escutas abertas enquanto alguém espera — ou a mesa está aberta (as ordens do Claudinho chegam pelo sinal), ou a sala dos olhos (as câmeras); senão fecham
    if (!Object.keys(PED.quem).length && !(typeof tvMesa === 'function' && tvMesa()) && !(typeof saAberta === 'function' && saAberta())) { vivoFecha(PED.sinal); vivoFecha(PED.pres); PED.sinal = PED.pres = null; return; }
    var caiu = function (k) { return function (revogado) { vivoFecha(PED[k]); PED[k] = null; if (revogado) pedidoVivo(); }; };   // o crachá venceu: abre de novo
    // o sinal também traz as ORDENS da sala (a escuta ao vivo do PC vê cada uma, a do Argus e a do Claudinho) — o app lê a sala junto (tvRonda)
    if (!PED.sinal) PED.sinal = vivoAbre('conversas', function () { pedidoTodos(); if (typeof tvRonda === 'function') tvRonda(); if (typeof saLePC === 'function') { saLePC(); saLe(); } }, caiu('sinal'));   // e a sala dos olhos: o que fazem, a rodada, o vídeo (as câmeras)
    if (!PED.pres) PED.pres = vivoAbre('presenca/argus/pc', function (p) { var on = !!(p && p.on); if (on !== PED.pc) { PED.pc = on; pedidoTodos('conta'); } }, caiu('pres'));
  }
  document.addEventListener('visibilitychange', function () { if (!document.hidden) { pedidoVivo(); pedidoTodos(); chatEntrada(); } });
  window.addEventListener('online', function () { pedidoVivo(); pedidoTodos(); chatEntrada(); });
  // A ESPERA DA RESPOSTA DE UM ROBÔ — um caminho só, ao enviar e ao reabrir o app. erro = acabou antes de começar (o texto do aviso).
  // id = o pedido desta fala (um dos que o balão `ele` espera).
  function chatOuveRobo(ele, eu, id, erro) {
    var para = ele.de;
    if (!erro && CHAT_INDO[id]) return;   // ainda enviando: quem envia (chatRobo) começa a espera quando o envio acabar
    if (!erro && PED.quem[id]) return;
    // AS CENAS (dono 12/12 21:20): ao receber, ele OUVE e depois PENSA até responder; respondeu = CONTENTE e os outros OUVEM (regras 29/11)
    var cenaDe = function (q) { return typeof mesaCena === 'function' && CHAT_ROBOS.indexOf(q) >= 0 ? mesaCena : function () {}; };   // as cenas são dos robôs da mesa (a Stella não tem corpo nela)
    var cena = cenaDe(para);
    cena(para, 'pensando', ['ouvindo']);
    // A ESCRITA DA FALA (aprovada pelo dono 29/12 02:21, esboço work/esbocos/escrita-suave; antes, 14/12: "não faz do jeito que você e outras
    // ias fazem de escrever rapidão"): o pedaço novo chega da nuvem aos saltos; aqui ele é ESCRITO no tempo de uma fala, num relógio só (o do
    // desenho da tela) e sem batidas — a velocidade sobe macia, diminui depois da vírgula e do ponto e volta, sem parar; cada letra nasce do
    // desfoque, subindo (.cvLt); a palavra guarda o lugar antes de aparecer (.cvPl/.cvV: já nasce na linha certa); dois enters = o respiro do
    // parágrafo (.cvPar). Se o texto atrasar muito (mais de 120 letras), anda mais depressa, sem pular. Só o texto do balão muda (.cvEscr)
    var alvo = '', mostra = 0, tic = null, pos = 0, vel = 0, freio = 0, ant = 0, pal = null, onde = null;
    var solta = function (el) {   // a letra seguinte entra no balão
      var c = alvo[mostra], x;
      if (c === '\n') { if (alvo[mostra + 1] === '\n' && alvo[mostra - 1] !== '\n') { x = document.createElement('span'); x.className = 'cvPar'; el.appendChild(x); } else if (alvo[mostra - 1] !== '\n') el.appendChild(document.createTextNode(c)); pal = null; }
      else if (c === ' ') { el.appendChild(document.createTextNode(c)); pal = null; }
      else {
        if (!pal || !pal.querySelector('.cvV')) {
          var fim = mostra; while (fim < alvo.length && alvo[fim] !== ' ' && alvo[fim] !== '\n') fim++;
          if (!pal) { pal = document.createElement('span'); if (fim - mostra <= 24) pal.className = 'cvPl'; el.appendChild(pal); }   // (a palavra comprida demais pode quebrar: não sai do balão)
          for (var k = mostra; k < fim; k++) { x = document.createElement('span'); x.className = 'cvV'; x.textContent = alvo[k]; pal.appendChild(x); }
        }
        pal.querySelector('.cvV').className = 'cvLt';
        if (',;'.indexOf(c) >= 0) freio = .7; else if ('.:?!'.indexOf(c) >= 0) freio = .92;
      }
      mostra++;
    };
    var digita = function (t) {
      var dt = Math.min(.05, (t - (ant || t)) / 1000); ant = t;
      if (mostra >= alvo.length) { tic = null; vel = 0; return; }   // alcançou o que chegou: espera o pedaço seguinte
      if (pos < mostra || pos > mostra + 1) pos = mostra;
      freio *= Math.exp(-dt / .22); vel += (34 * (1 - freio) * (alvo.length - mostra > 120 ? 3 : 1) - vel) * Math.min(1, dt / .12); pos += vel * dt;
      var E = document.querySelectorAll('.cvEscr'), el = E[E.length - 1];
      if (!el) { mostra = Math.max(mostra, 1); ele.escrevendo = alvo.slice(0, mostra); chatDesenha(); }   // o balão ainda mostrava os pontinhos: nasce com a 1ª letra
      else { if (el !== onde) { onde = el; pal = null; } while (mostra < alvo.length && mostra < pos) solta(el); ele.escrevendo = alvo.slice(0, mostra); CHAT.segue(); }
      tic = requestAnimationFrame(digita);
    };
    var chega = function (es) {   // o que a nuvem diz que ele escreveu até aqui (recomeçou = a escada subiu: escreve de novo do começo)
      if (es.indexOf(alvo.slice(0, mostra)) !== 0) { mostra = 0; if (ele.escrevendo) { delete ele.escrevendo; chatDesenha(); } }
      alvo = es;
      if (!tic) { ant = 0; tic = requestAnimationFrame(digita); }
    };
    var sai = function (b) {   // este pedido deixa o balão b (a fala dele chegou, foi juntado, passou a outro) → o balão ainda pensa outra fala? · sem mais nada a esperar ele sai da conversa
      if (b === ele) { if (tic) { cancelAnimationFrame(tic); tic = null; } if (alvo) delete ele.escrevendo; }
      var k = (b.pedidos || []).indexOf(id); if (k >= 0) b.pedidos.splice(k, 1);
      chatPasso(b, id, '');
      var pensa = (b.pedidos || []).length > 0, n = (S.chat || []).indexOf(b);
      if (!pensa && b.de === 'argus') cmdCameraFecha();   // a fala chegou: a câmera do balão fecha
      if (!pensa && n >= 0) S.chat.splice(n, 1);
      return pensa;
    };
    // QUEM RESPONDE (o PC disse: `quem` enquanto pensa — um nome, ou vários com vírgula, o primeiro na frente; `de` na resposta) — um lugar
    // só: este pedido vai ao balão do primeiro (ele) e fica também no de cada um dos outros (tb)
    var visto = '', tb = [];
    var passa = function (q) {
      q = String(q || ''); if (q === visto) return;
      var Q = q.split(',').filter(function (x, i, A) { return CHAT_VOZES.indexOf(x) >= 0 && A.indexOf(x) === i && (eu.ja || []).indexOf(x) < 0; }), L = S.chat = S.chat || [];   // (a fala de quem já veio não volta a pensar: o app reaberto no meio)
      if (!Q.length) return;
      visto = q; tb.forEach(function (b) { sai(b); });
      if (Q[0] !== para) {
        cena(para, 'parado', []);
        var pa = (ele.passos || {})[id]; sai(ele);
        ele = chatBalao(L, Q[0], id); chatPasso(ele, id, pa); alvo = ''; mostra = 0;
        para = Q[0]; cena = cenaDe(para); cena(para, 'pensando', ['ouvindo']);
      }
      tb = Q.slice(1).map(function (x) { return chatBalao(L, x, id); });
      saveSoon(); chatDesenha();
    };
    // A FALA DE ALGUÉM CHEGOU (um lugar só: a resposta, a de quem mais respondeu, o aviso do que não deu): ela entra na conversa e o balão
    // dele que esperava este pedido deixa de esperar; se era o da frente, o seguinte passa à frente (o passo e o "escrevendo" são dele)
    var chegou = function (x) {
      var res = { de: x.de, texto: String(x.texto), em: new Date(Date.now() + (eu.ja || []).length).toISOString() };
      ['erro', 'falas', 'lingua', 'arquivo', 'aula', 'versiculo', 'el'].forEach(function (k) { if (x[k]) res[k] = x[k]; });
      (S.chat = S.chat || []).push(res);
      [ele].concat(tb).forEach(function (b) { if (b.de === x.de) sai(b); });
      tb = tb.filter(function (b) { return b.de !== x.de; });
      if (x.de === para && tb.length) { cena(para, 'parado', ['contente']); ele = tb.shift(); para = ele.de; cena = cenaDe(para); cena(para, 'pensando', ['ouvindo']); alvo = ''; mostra = 0; }
      return res;
    };
    var fecha = function (erro) {   // o pedido acabou: ninguém mais o espera
      pedidoSolta(id);
      cena(para, 'parado', erro ? [] : ['contente']); if (!erro) CHAT_ROBOS.forEach(function (o) { if (o !== para) cena(o, 'parado', ['ouvindo']); });
      delete eu.indo; delete eu.pedido; delete eu.ja;
      [ele].concat(tb).forEach(function (b) { sai(b); }); tb = [];
      saveSoon(); chatDesenha();
    };
    var fim = function (texto) { jgOuviu(id, null); chegou({ de: para || 'sistema', texto: texto, erro: 1 }); fecha(true); };   // o que não deu: o aviso é de quem ia responder; sem ninguém dito, do sistema (a pílula)
    // AS FALAS EM SEQUÊNCIA (a conversa de mesa, aprovada 20/12: "3 balões chegando em sequência"; dono 21/12 07:34 "Concordo"): r = a
    // resposta COMO ESTÁ — o campo `ja` do pedido enquanto os outros da mesa ainda montam a fala deles, e `resposta` no fim, no mesmo formato:
    // `de`/`texto` = quem respondeu; `mais` = quem mais respondeu, na ordem. Cada fala aparece UMA vez, quando chega (eu.ja = de quem já veio)
    var entrega = function (r) {
      // o arquivo que ela mandou (o PC subiu: ponte_stella.arquivo_da_fala): {cam, tipo, nome, tam, seg} — o balão o mostra conforme o tipo (conversa.js cvArq)
      var um = { de: CHAT_VOZES.indexOf(r.de) >= 0 ? r.de : para || chatDe(), texto: r.texto || (r.versiculo ? '' : '…') }, qa = r.arquivo;
      if (qa && /^stellaFotos\/r-[a-z0-9][a-z0-9-]{3,60}\.[a-z0-9]{2,5}$/.test(qa.cam || '') && ['imagem', 'video', 'doc'].indexOf(qa.tipo) >= 0) um.arquivo = { cam: qa.cam, tipo: qa.tipo, nome: String(qa.nome || '').slice(0, 80), tam: +qa.tam || 0, seg: +qa.seg || 0 };
      if (r.aula && Array.isArray(r.aula.jeitos) && Array.isArray(r.aula.respostas)) um.aula = r.aula;   // a aula que a Stella preparou: o cartão no balão dela (o rascunho mora no PC; r.aula.id = o nome dele)
      if (r.lingua) um.lingua = r.lingua;
      var F = [traz(um, r)].concat((Array.isArray(r.mais) ? r.mais : []).filter(function (x) { return x && CHAT_VOZES.indexOf(x.de) >= 0 && (x.texto || x.versiculo); }).map(function (x) { return traz({ de: x.de, texto: x.texto || '' }, x); }));
      if (!visto) passa(r.de);   // o PC não chegou a dizer quem responde: o balão que esperava é dele
      F.slice((eu.ja || []).length).forEach(function (x) {
        var res = chegou(x); eu.ja = (eu.ja || []).concat([x.de]); jgOuviu(id, res);
        if (eu.ja.length === 1 && res.falas) bfNova(res);   // a voz: sozinha só toca a de quem respondeu primeiro; a dos outros fica no alto-falante do balão
      });
      saveSoon(); chatDesenha();
    };
    var traz = function (m, x) {   // o que a fala de cada um traz além do texto: as etiquetas das frases no banco (o texto aparece JÁ, a voz chega depois), o versículo da Elia ({r: o endereço, t: o texto}) e a pergunta dela que continua no ar ({id, trecho})
      if (Array.isArray(x.falas) && x.falas.length) m.falas = x.falas;
      if (x.versiculo && x.versiculo.r && x.versiculo.t) m.versiculo = { r: String(x.versiculo.r).slice(0, 60), t: String(x.versiculo.t).slice(0, 2000), de: String(x.versiculo.de || '').slice(0, 40) };   // de = a tradução, quando não é a Bíblia Livre (a fala em espanhol)
      if (x.biblia) elBiblia(x.biblia);   // ele pediu a ela os versículos noutra língua: a escolha fica guardada (S.elia.biblia) e vai em cada pedido (chatPede)
      if (x.el && x.el.id && elDeNovo(x.el.id, eu.texto)) m.el = { id: x.el.id, trecho: String(x.el.trecho || '').slice(0, 60) };
      return m;
    };
    if (erro) return fim(erro);
    pedidoEspera(id, function (p) {
      var f = p.f, est = p.est;
      delete eu.indo;   // o pedido existe na nuvem: a mensagem foi (o app que fechou no meio do envio fica sabendo aqui)
      if (est === 'sumiu') { eu.erro = 1; return fim('A mensagem não chegou à nuvem (o app fechou enquanto enviava). Mande de novo, senhor.'); }
      if (est === 'feito') {
        var r = {}; try { r = JSON.parse((f.resposta || {}).stringValue || '{}'); } catch (e) {}
        // AS MENSAGENS SEGUIDAS (aprovado 14/12 13:46): esta mensagem foi juntada numa mais nova — o balão dela sai; a resposta vem no da última
        // (o balão é de quem pensa: ele continua, com o pedido da última; só sai se não espera mais nada)
        // A FALA ERA SÓ PARA O CLAUDINHO (r.mesa, 21/12): o PC a passou a ele na mesa — o balão sai; ele responde da sala (TV_MSG)
        if (r.junto || r.mesa) { jgOuviu(id, null); delete eu.pedido; tb.concat([ele]).forEach(function (b) { sai(b); }); tb = []; saveSoon(); chatDesenha(); return; }
        entrega(r); fecha();
        return;
      }
      if (est === 'falhou') return fim(para ? RB_NOME[para] + ' não respondeu agora.' : 'Ninguém respondeu agora.');
      passa((f.quem || {}).stringValue);   // a leitura do PC já disse quem responde: o balão é dele desde já
      var ja = (f.ja || {}).stringValue;   // as falas que já ficaram prontas (os outros da mesa ainda montam a deles)
      if (ja) { try { entrega(JSON.parse(ja)); } catch (e) {} }
      if (chatPasso(ele, id, (f.andamento || {}).stringValue || '')) chatDesenha();   // o passo em que o pedido está (dono 12/12 18:30: ver os olhos trabalhando)
      // ESCREVENDO (dono 14/12 13:22): a resposta enquanto o motor escreve — cada pedaço novo traz o sinal; o app digita o que chegou (chega)
      var es = (f.escrevendo || {}).stringValue || '';
      if (es && !es.trim()) { if (alvo) { cancelAnimationFrame(tic); tic = null; alvo = ''; mostra = 0; delete ele.escrevendo; chatDesenha(); } }   // só um espaço: o que ela escrevia não vai sair (a fala subiu à cabeça) — volta a pensar
      else if (es && es !== alvo) chega(es);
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
  function chatPede(t, lugar, foto, cit, id, com, aula) {   // o pedido de conversa (a mesma caixa de pedidos da Stella; a regra da NUVEM confere tudo); foto = a do chat (vai junto); cit = a fala citada; id = o nome já guardado na fala; com = QUEM ESTAVA FALANDO na tela (chatDe) — quem a frase chama, quem diz é o Intelecto no PC; com a citação (a fala arrastada), só ele responde; aula = a da Elia de que se fala
    if (!S.nuvem || !S.nuvem.rt || typeof nvToken !== 'function') return Promise.resolve(null);
    id = id || chatNovoId();
    var f = { para: { stringValue: 'argus' }, de: { stringValue: 'dono' }, acao: { stringValue: 'conversa' }, ordem: { stringValue: 'conversa no escritório' },
      estado: { stringValue: 'novo' }, dados: { mapValue: { fields: { texto: { stringValue: t }, lugar: { stringValue: lugar || 'sala' } } } } };
    // O FUSO DO DONO (dono 12/12 10:09: "se algum dia eu viajo, ele acompanha"): o celular sabe onde ele está; vai junto e o cérebro fala nessa hora
    var fz = ''; try { fz = Intl.DateTimeFormat().resolvedOptions().timeZone || ''; } catch (e) {}
    if (/^[A-Za-z_]+(\/[A-Za-z0-9_+-]+){0,2}$/.test(fz) && fz.length <= 40) f.dados.mapValue.fields.fuso = { stringValue: fz };
    // A CITAÇÃO CHEGA À STELLA (dono 14/12 09:12): a hora da fala dele que o dono arrastou para responder — o veredito vai a ELA, não à última
    if (com) f.dados.mapValue.fields.com = { stringValue: com };
    if (aula) { f.dados.mapValue.fields.aula = { stringValue: aula.id }; f.dados.mapValue.fields.trecho = { stringValue: aula.trecho }; }
    if (S.elia && S.elia.biblia) f.dados.mapValue.fields.biblia = { stringValue: S.elia.biblia };   // a língua dos versículos que ele pediu à Elia
    if (cit && cit.de === (com || 'argus') && /^\d{4}-\d{2}-\d{2}T[\d:.]+Z$/.test(cit.em || '') && cit.em.length <= 30) f.dados.mapValue.fields.responde = { stringValue: cit.em };
    var tok = null, cam = 'stellaFotos/' + id + '.jpg';   // a foto mora com o nome do pedido: quem atende o pedido acha a foto dele
    return nvToken().then(function (tk) { tok = tk; return foto ? chatSobe(cam, foto.url, tk).then(function () { f.dados.mapValue.fields.foto = { stringValue: cam }; }) : null; }).then(function () { return stellaPede(id, f, tok); })
      .then(function (ok) { return ok ? id : null; }, function () { return null; });
  }
