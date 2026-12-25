  // ===== A ELIA, A PROFESSORA DA BÍBLIA (aprovada 25/12/2026 05:11 · "pode implementar tudo" 14:53: work/esbocos/elia) — só do dono =====
  // Quatro telas da família da Stella: a PÁGINA dela (elia) · a AULA (elaula: Ler · Entender · Conversar) · as AULAS do livro (ellivro) · O MEU CADERNO (elcad).
  // Conversar é no chat único. As aulas vêm prontas em www/elia/<livro>.json (work/stella/robos/elia/para_o_app.py): o texto da Bíblia Livre, palavra por palavra,
  // com cada endereço conferido. Vai junto com o app: abre sem internet e com o PC desligado.
  // O QUE É DELE mora em S.elia = {feitas: {a aula: quando}, caderno: [{a: a aula, em, r: a resposta, com as palavras dele}], hora: a de chamar, biblia: 'es' quando ele pediu os versículos em espanhol} — guardado e na cópia de segurança.
  var EL = { livro: null, erro: false, id: '', passo: 0, peca: 0, telas: [0], desde: '' };   // o livro e onde ele está na aula aberta (peca = a primeira à vista · telas = a primeira de cada tela · desde = a hora em que a abriu): só na memória
  var EL_TELA = { elia: elPagina, elaula: elAula, ellivro: elLista, elcad: elCaderno }, EL_PASSOS = ['Ler', 'Entender', 'Conversar'];
  var EL_ABERTO = '<path d="M12 6.5C10 5 7 4.5 3.5 5v13c3.5-.5 6.5 0 8.5 1.5 2-1.5 5-2 8.5-1.5V5C17 4.5 14 5 12 6.5z"/><path d="M12 6.5v13"/>';   // o livro aberto (as telas vazias dela)
  var EL_NOME = cdTopo('Elia', 'Eterno Legado de Inspiração e Amor', 'msSub stLema'), EL_RETRATO = '<div class="elCam"><img src="img/stella/elia-lendo.webp" alt="A Elia lendo a Bíblia"></div>';
  function elS() { return S.elia || (S.elia = { feitas: {}, caderno: [] }); }
  function elNaTela() { return !!EL_TELA[S.view]; }   // numa tela dela é com ela que se fala (chat-unico.js: chatPara e o que a caixa diz)
  function elBusca() {   // o livro, uma vez por abertura do app; se não veio, tenta de novo na próxima tela dela
    if (EL.livro) return elMarca();
    EL.erro = false;
    fetch('elia/romanos.json').then(function (r) { if (!r.ok) throw new Error('http ' + r.status); return r.json(); })
      .then(function (d) { EL.livro = d; elMarca(); }, function () { EL.erro = true; }).then(renderElia);
  }
  function elAulas() { return EL.livro.aulas; }
  // A BÍBLIA EM ESPANHOL (dono 25/12 20:10): ele pede a ela, na conversa, e ela troca (o PC manda `biblia` com a fala); as aulas continuam em português, os versículos mudam
  function elNaLingua(a) { return elS().biblia === 'es' && a.es || a; }   // de uma aula, o que é da Bíblia (hoje, versos, liga), na língua que ele escolheu
  function elBiblia(l) { if (l === 'es') elS().biblia = l; else delete elS().biblia; saveSoon(); renderElia(); }
  function elDe(id) { return elAulas().filter(function (a) { return a.id === id; })[0]; }
  function elProxima() { return elAulas().filter(function (a) { return !elS().feitas[a.id]; })[0]; }   // a primeira que ele ainda não fez
  function elUltima() { var f = elS().feitas; return Object.keys(f).sort(function (a, b) { return f[a] < f[b] ? 1 : -1; })[0]; }   // a última que ele fez
  function elAberta() { return elDe(EL.id) || elProxima() || elAulas()[0]; }
  function elDisse(a) { return elS().caderno.filter(function (x) { return x.a === a.id && x.em >= EL.desde; }).pop(); }   // o que ele respondeu desta vez
  function elCap(a) { return a.hoje.r.split(':')[0]; }   // "Romanos 3"
  function elOnde() {   // até que capítulo os dois já foram (o começo da carta ficou para o fim: ali o número não volta para trás)
    var p = elProxima(); return Math.max.apply(null, elAulas().filter(function (a) { return a === p || elS().feitas[a.id]; }).map(function (a) { return +elCap(a).split(' ').pop(); }));
  }
  // O VERSÍCULO: o texto exato, o endereço e o nome da tradução, sempre juntos (na tela e dentro do balão dela: conversa.js)
  function elVers(x) { return '<span class="elV"><span class="elVt">' + esc(x.t) + '</span><span class="elVr">' + esc(x.r + ' · ' + (x.de || 'Bíblia Livre')) + '</span></span>'; }
  function elLinha(t, s, act, id) {
    return '<button type="button" class="nvL" data-act="' + act + '" data-id="' + id + '"><span class="nvTx"><b>' + esc(t) + '</b><small>' + esc(s) + '</small></span><i aria-hidden="true">›</i></button>';
  }
  function elBt(t, s, act, id, bar) {   // os três botões do pé da página: o nome e, embaixo, como está
    return '<button type="button" data-act="' + act + '"' + (id ? ' data-id="' + id + '"' : '') + '><b>' + esc(t) + '</b><small>' + esc(s) + '</small><span class="elBar">' + (bar ? '<i style="width:' + bar + '%"></i>' : '') + '</span></button>';
  }
  function elPagina() {
    var a = elProxima(), u = elUltima(), v = a || elAulas()[elAulas().length - 1], hoje = u && cvDia(elS().feitas[u]) === cvDia();
    return '<div class="elCb">' + EL_NOME + EL_RETRATO + '<p class="elOi">' + rbSauda() + ', senhor. ' + (!a ? 'Já fizemos todas as aulas prontas.' : hoje ? 'A próxima aula é sobre este.' : 'A aula de hoje é sobre este.') + '</p></div>' + elVers(elNaLingua(v).hoje) +
      '<div class="elAc">' + (a ? '<button type="button" class="elB" data-act="elAbre" data-id="' + a.id + '">' + CV_ICO(CV_TOCA) + 'Começar a aula</button>' : '') + '<button type="button" class="elLk" data-act="elNvi" data-id="' + esc(v.hoje.r) + '">Ver na NVI ›</button></div>' +
      '<div class="elPe">' + elBt(EL.livro.livro, 'capítulo ' + elOnde() + ' de ' + EL.livro.capitulos, 'view', 'ellivro', Math.round(elOnde() / EL.livro.capitulos * 100)) +
      elBt('Caderno', elS().caderno.length ? elS().caderno.length + (elS().caderno.length > 1 ? ' respostas' : ' resposta') : 'em branco', 'view', 'elcad') + elBt('Me chamar', elS().hora ? 'às ' + elS().hora.replace(/^0/, '') : 'escolha a hora', 'elHora') + '</div>';
  }
  // ME CHAMAR PARA A AULA: ele escolhe a hora, e a nuvem deixa UM aviso marcado, o próximo (functions: horaMarca) — chega com o app fechado e o PC desligado. Ela só precisa saber
  // a hora, quando ele fez a última aula (a de hoje já feita = amanhã) e o que dizer. Vai quando muda (S.elia.foi = o que já foi); sem internet, quando ela volta ou ele abre a página
  function elMarca(diz) {
    var E = elS(), a, u = elUltima(), v, k;
    if (E.hora == null || !S.nuvem || !S.nuvem.rt) return;
    if (!EL.livro) return elBusca();
    a = elProxima(); a = a && '“' + a.titulo + '”, ' + a.trecho + '.';
    v = { hora: a ? E.hora : '', feita: u ? E.feitas[u] : '', textos: a ? ['Está na nossa hora, senhor. Hoje é ' + a, 'A Bíblia está aberta, senhor. Hoje a gente lê ' + a, 'Vamos, senhor? São uns cinco minutos: ' + a] : [] };
    k = JSON.stringify(v); if (k === E.foi) return;
    nvApi('PATCH', 'stellaHora/elia', vBody(v)).then(function () { E.foi = k; saveSoon(); }, function () { if (diz) lfToast('Salvo. O aviso é marcado quando houver internet', 'atencao'); });
  }
  function elLista() {
    var f = elS().feitas;
    return cdTopo(esc(EL.livro.livro), 'Capítulo ' + elOnde() + ' de ' + EL.livro.capitulos, 'msSub stLema') +
      '<section class="nvLista">' + elAulas().map(function (a) { return elLinha(a.titulo, a.trecho + (f[a.id] ? ' · feita em ' + fd(f[a.id]) : ''), 'elAbre', a.id); }).join('') + '</section><p class="hint">' + esc(elNaLingua(EL.livro).credito) + '</p>';
  }
  function elCaderno() {   // a resposta mais nova em cima
    var N = elS().caderno.slice().reverse();
    return cdTopo('O meu caderno', 'O que eu já entendi, com as minhas palavras', 'msSub stLema') + (N.length ? '<section>' + N.map(function (x) {
      var a = elDe(x.a);
      return '<article class="elNt"><span class="elVr">' + fd(x.em) + (a ? ' · ' + esc(a.trecho) : '') + '</span>' + (a ? '<p>' + esc(a.pergunta) + '</p>' : '') + '<p class="eu">' + esc(x.r) + '</p></article>';
    }).join('') + '</section>' : lfVazioHtml(EL_ABERTO, 'Ainda em branco', 'As suas respostas das aulas ficam guardadas aqui.'));
  }
  // A AULA. Ler: o trecho inteiro, com os números (tocar num versículo pede a explicação dele) · Entender: o versículo de hoje e as partes, uma acesa de cada vez, no toque
  // dele (a voz dela ainda não existe) · Conversar: a pergunta e, respondida, a resposta dele e o versículo que liga; a conversa abre por cima e a caixa dela fica embaixo
  function elLembra(a) {   // ela começa pela frase da aula de antes, se foi a última que ele fez
    var p = elAulas()[elAulas().indexOf(a) - 1], o = new Date(); o.setDate(o.getDate() - 1);
    return !a.lembra || !p || elUltima() !== p.id ? '' : (cvDia(elS().feitas[p.id]) === cvDia(o) ? 'Ontem: ' : 'Na última aula: ') + a.lembra;
  }
  function elPartes(a) {   // cada assunto → o título e as peças dele, que não se cortam: as frases inteiras, ou uma palavra do dia com o que ela quer dizer
    var d = elDisse(a);
    if (EL.passo === 2) return [['A pergunta', [esc(a.pergunta)]]].concat(d ? [['A sua resposta, guardada no caderno', [esc(d.r)]], ['Outro versículo que ajuda', [elVers(elNaLingua(a).liga) + esc(a.depois || '')]]] : []);
    return a.explica.map(function (x) { return [esc(x[0]), x[1].split(/(?<=[.!?][”")]*)\s+(?=[“"(]?[A-ZÀ-Ý])/).map(esc)]; }).concat([[a.palavras.length > 1 ? 'As palavras do dia' : 'A palavra do dia', a.palavras.map(function (x) { return '<em>' + esc(x[0]) + '</em>: ' + esc(x[1]) + '.<br>'; })]]);
  }
  function elAula() {
    var a = elAberta(), f = elS().feitas[a.id], n = EL.passo, lb = elLembra(a), L = elNaLingua(a);
    return cdTopo(esc(elCap(a)), f ? 'Feita em ' + fd(f) : 'A aula de hoje · cerca de 5 minutos', 'msSub stLema') +
      '<div class="elPs">' + EL_PASSOS.map(function (p, i) { return '<button type="button"' + (i === n ? ' class="on" aria-current="step"' : i < n ? ' class="foi"' : '') + ' data-act="elPasso" data-id="' + i + '"><i></i>' + p + '</button>'; }).join('') + '</div>' +
      (n ? elVers(L.hoje) + '<div class="elEx"><img src="' + FOTO.elia + '" alt=""><div>' + elPartes(a).map(function (x) { return '<p><b>' + x[0] + '</b><span>' + x[1].join(' </span><span>') + '</span></p>'; }).join('') + '</div></div>' :
        '<div class="elCap">' + (lb ? '<p class="elOi">' + esc(lb) + '</p>' : '') + L.versos.map(function (v) {
          return '<button type="button" data-act="elExplica" data-id="' + esc(EL.livro.livro + ' ' + v[0]) + '"><sup>' + v[0].split(':')[1] + '</sup>' + esc(v[1]) + '</button>'; }).join('') + '<span class="elVr">' + esc(a.trecho + ' · ' + (L.hoje.de || 'Bíblia Livre')) + '</span></div>');
  }
  function renderElia() {
    elBarra(); if (!elNaTela()) return;
    cdPoe($('v-' + S.view), EL.livro ? EL_TELA[S.view]() : EL_NOME + (EL.erro ? EL_RETRATO + lfVazioHtml(EL_ABERTO, 'As aulas não abriram', 'Abra uma vez com internet; depois elas abrem sempre.') : ''));
    elCabe(); requestAnimationFrame(elCabe);   // (outra vez quando a tela assenta: a barra dela acabou de entrar)
  }
  // UMA COISA POR TELA, EM QUALQUER TAMANHO DE TELA. Na página dela, o retrato leva a altura que sobra (sobrando pouco, dá o lugar). Na aula, as peças (em Ler, os versículos; em
  // Entender, as frases de cada assunto) entram uma a uma enquanto cabem até a barra dela; a que não cabe abre a tela seguinte, e um assunto novo também (só "quem fala" vai
  // com o que vem depois). Nada rola nem se corta; a linha dourada do passo mostra quanto falta
  function elTela() { return EL.telas.filter(function (i) { return i <= EL.peca; }).length - 1; }   // a tela em que ele está
  function elCabe() {
    var r = S.view === 'elia' && document.querySelector('#v-elia .elCam');
    if (r) { r.hidden = false; r.hidden = r.offsetHeight < 72; }
    if (S.view !== 'elaula' || !EL.livro) return;
    var C = document.querySelector('#v-elaula .elCap, #v-elaula .elEx'); if (!C) return;
    var V = [].slice.call(C.querySelectorAll(':scope > :not(.elVr):not(img):not(div), p > span')), b = $('elToca'), T = [0], t;
    var pe = function (e) { var y = e.offsetHeight; for (; e; e = e.offsetParent) y += e.offsetTop; return y; }, as = function (e) { return EL.passo ? [].indexOf.call(e.parentNode.parentNode.children, e.parentNode) : 0; };
    var poe = function (de, ate) { V.forEach(function (e, i) { e.hidden = i < de || i > ate; }); [].forEach.call(C.querySelectorAll('p:has(> span)'), function (p) { p.hidden = !p.querySelector(':scope > span:not([hidden])'); }); };
    if (b) V.forEach(function (e, i) { if (i) { poe(T[T.length - 1], i); if (as(e) > 1 && as(e) !== as(V[i - 1]) || pe(C) + 8 > b.offsetTop) T.push(i); } });
    EL.telas = T; t = elTela(); poe(T[t], t + 1 < T.length ? T[t + 1] - 1 : V.length);
    document.querySelector('#v-elaula .elPs .on i').style.width = (t + 1) / T.length * 100 + '%';
    if (b) b.querySelector('small').textContent = !EL.passo ? 'toque num versículo e ela explica' : t + 1 < T.length ? 'toque para a próxima parte' : 'toque para conversar com ela';
  }
  function elPassa(n) {   // a tela do lado (1 ou -1): a seta da barra, ou o dedo; nas pontas, o passo do lado
    var t = elTela() + n, C;
    if (t < 0 || t >= EL.telas.length) return EL.passo + n >= 0 && EL.passo + n < 3 && elVai(EL.passo + n, n < 0 ? 1e6 : 0);
    EL.peca = EL.telas[t]; elCabe(); C = document.querySelector('#v-elaula .elCap, #v-elaula .elEx');
    if (!REDUCED) C.animate([{ opacity: 0, transform: 'translateX(' + n * 24 + 'px)' }, { opacity: 1, transform: 'none' }], { duration: 280, easing: 'cubic-bezier(.45,.05,.3,1)' });
  }
  // A BARRA DELA (Ler e Entender): diz o que fazer agora e leva adiante. Mora no corpo da página, no lugar da caixa da conversa (dentro da tela ela andaria com a passagem)
  function elBarra() {
    var b = $('elToca'), a = S.view === 'elaula' && EL.livro && EL.passo < 2 && elAberta();
    if (!a) { if (b) b.remove(); return; }
    if (!b) {
      b = document.createElement('div'); b.id = 'elToca'; document.body.appendChild(b);
      b.innerHTML = '<button type="button" data-act="elAvanca"><img src="' + FOTO.elia + '" alt=""><span><b></b><small></small></span><i>' + CV_ICO(CV_SETA) + '</i></button>';
    }
    b.querySelector('b').textContent = EL.passo ? 'A Elia está explicando' : 'Leia com calma';
  }
  function elVai(i, peca) {   // o passo da aula (peca = onde ele começa); ao chegar em Conversar ela pergunta
    EL.passo = i; EL.peca = peca || 0; renderElia(); window.scrollTo({ top: 0, left: 0, behavior: 'instant' });
    if (i === 2 && !elDisse(elAberta())) elPergunta(elAberta());
  }
  // A PERGUNTA NO AR: a de uma aula depois da qual ele ainda não falou (o que ela disse depois, como a explicação de um versículo que demorou, não conta)
  function elNoAr() { var u = (S.chat || []).filter(function (m) { return m.el || m.em && m.de === 'dono'; }).pop(); return u && u.el ? u : null; }
  function elPergunta(a) {   // a pergunta entra na conversa como fala dela, e guarda de que aula é (el); se a de hoje ainda está no ar, só abre
    var q = elNoAr();
    if (!(q && q.el.id === a.id && cvDia(q.em) === cvDia())) {
      (S.chat = S.chat || []).push({ de: 'elia', texto: 'Agora me conte com as suas palavras: ' + a.pergunta.charAt(0).toLowerCase() + a.pergunta.slice(1), em: new Date().toISOString(), el: { id: a.id, trecho: a.trecho } }); saveSoon();
    }
    CHAT.abre(true); chatDesenha();
  }
  // ELE FALOU COM ELA (chatEnvia): com uma pergunta no ar, isto é a RESPOSTA — vai na hora para o caderno e a aula está feita, também com o PC desligado. Vale na aula
  // aberta ou, fora dela, no mesmo dia. → a aula de que se fala (vai no pedido: chatPede), ou null
  function elResposta(t) {
    var q = elNoAr(), na = S.view === 'elaula' && !!EL.livro, em = new Date().toISOString();
    if (!t || !q || !(na || cvDia(q.em) === cvDia())) return na ? elAberta() : null;
    elS().caderno.push({ a: q.el.id, em: em, r: t }); elS().feitas[q.el.id] = em; saveSoon(); renderElia(); elMarca();
    return q.el;
  }
  // NÃO FOI RESPOSTA ("não entendi", outra pergunta): quem sabe é ela, e a fala dela volta com a aula (el). O que tinha entrado sai do caderno, a aula volta a como estava
  // e a pergunta continua no ar (elNoAr). → se havia o que tirar
  function elDeNovo(id, t) {
    var C = elS().caderno, n = C.map(function (x) { return x.a === id && x.r === t; }).lastIndexOf(true), u;
    if (n < 0) return false;
    C.splice(n, 1); u = C.filter(function (x) { return x.a === id; }).pop();
    if (u) elS().feitas[id] = u.em; else delete elS().feitas[id];
    renderElia(); elMarca(); return true;
  }
  document.addEventListener('DOMContentLoaded', function () {
    Object.keys(EL_TELA).forEach(function (v) { AO_ABRIR[v] = elBusca; });
    window.addEventListener('online', function () { elMarca(); });
    ACT.elHora = function () {
      var antes = elS().hora || '', vem = antes || '07:00';
      lfJanela({ titulo: 'Me chamar para a aula', mudou: function () { return $('elHr').value !== vem; }, monta: function (c, j) {
        var poe = function (h) { elS().hora = h; saveSoon(); renderElia(); elMarca(true); j.fecha(true); };
        c.innerHTML = '<div class="elHj"><input class="in" type="time" id="elHr" value="' + vem + '" aria-label="A hora da aula"><p class="hint">Todo dia nesta hora, se a aula do dia ainda não foi feita.' +
          (PUSH.tok ? '' : ' Neste aparelho os avisos estão desligados: ela chama no celular que recebe os avisos dos pedidos.') + '</p><button type="button" class="go">Salvar</button>' + (antes ? '<button type="button" class="elLk">Não me chamar mais</button>' : '') + '</div>';
        c.querySelector('.go').onclick = function () { if ($('elHr').value) poe($('elHr').value); };
        if (antes) c.querySelector('.elLk').onclick = function () { poe(''); };
      } });
    };
    ACT.elAbre = function (id) { EL.id = id; EL.passo = EL.peca = 0; EL.desde = new Date().toISOString(); setView('elaula'); };
    ACT.elPasso = function (i) { elVai(+i); };
    ACT.elAvanca = function () { elPassa(1); };
    window.addEventListener('resize', elCabe); viraDedo('#v-elaula', elPassa);
    ACT.elExplica = function (r) { bfAbre(); chatRobo('elia', 'Explica ' + r, null, null, elAberta()); CHAT.abre(true); };
    ACT.elNvi = function (r) { var v = /(\d+):(\d+)/.exec(r); window.open('https://www.bibliaonline.com.br/nvi/' + EL.livro.nvi + '/' + v[1] + '/' + v[2] + '+', '_blank', 'noopener'); };
  });
