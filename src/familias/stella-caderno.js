  // ===== O CADERNO DA STELLA, UM SÓ (aprovado 22/12 01:21: work/esbocos/caderno-unico), e as telas de dentro da Central: Biblioteca · Caderno · Boletim · Aula =====
  // Tudo o que ela escreveu e desenhou, em ordem: as provas, os erros revistos, os desenhos, o descanso — e, no fim, a prova que ela faz AGORA. O que
  // se mostra é o que ela escreveu: nenhuma frase daqui é nossa. O PC conta o ÍNDICE (escola/caderno: as partes, da mais velha para a mais nova) e as
  // páginas de cada parte (escola/paginas/<id>); o app busca só a parte que está à vista.
  // S.stella.indice = [{id, c: o caderno dela (a matéria, Desenhos ou Diário: quem diz é o PC), t: o título, d: quando, n: quantas páginas}] · .pags = {id: [as páginas]} · .ver = a página que o dono olha (null = onde ela está):
  // marcada pelo que ela é, {x: a parte, k: a página dentro dela} ou {e: a prova, k: a pergunta}, nunca pelo número: o caderno cresce e a página fica (dono 24/12 12:03) · .ix = a página guardada em que a caneta está (chegou página nova com a Central aberta: ela a escreve à vista)
  // .notas = [{n, v, d, aulas: [[nome, nota, dia]]}] (v null = ainda sem prova) · .material = {aulas: [{id, t, m: a matéria, estado: 'ler' | 'folha', de: 'stella' |
  // 'professor', n: as perguntas da prova}], frases: {cliente, dono}} · o texto de uma aula é uma página: pags['aula-' + id] = [{diz, regras: [{c: capítulo, x} | {t: a regra, x: o que diz}], prova}] · .aula = a que está aberta — tudo contado por work/stella/escola/aula_ao_vivo.conta_tela.
  var ST_QUIS = { rever: 'Reviu um erro da prova', estudar: 'Estudou uma aula', reler: 'Releu a conversa', perguntar: 'Deixou uma pergunta', pedir: 'Fez um pedido ao senhor', riscar: 'Riscou um pedido', anotar: 'Anotou a resposta do senhor', descansar: 'Descansou', desenhar: 'Desenhou', escrever: 'Escreveu no diário', falar: 'Falou com o senhor' };
  var CD_COR = { vermelho: '#cf4a3c', laranja: '#e08a3c', amarelo: '#eebf3f', verde: '#5da05a', azul: '#4d83bd', roxo: '#8a63b0', rosa: '#e08aa8', marrom: '#8d5b36', cinza: '#97938a', preto: '#3a3835' };   // os lápis de cor dela
  // UMA PÁGINA POR VEZ, SEMPRE INTEIRA (dono 22/12 00:32: "por que o caderno parece cortado? … parece cobrindo até o chat?"): o caderno acaba
  // acima da conversa; o texto comprido diminui a letra da página (cdCabe). O que ela ainda não escreveu já ocupa o seu lugar, escondido: a
  // página não se mexe enquanto a caneta anda. n = quantas letras ela já escreveu (sem n = a página pronta).
  function cdTexto(cls, t, n, de) {   // um trecho: o escrito, a ponta da caneta e o que falta (escondido)
    if (!t) return '';
    var k = Math.max(0, Math.min(t.length, n - de));
    return '<p class="' + cls + '"><span>' + esc(t.slice(0, k)) + (k > 0 && k < t.length ? '<b class="stPonta"></b>' : '') + '</span>' + (k < t.length ? '<span class="cdIn">' + esc(t.slice(k)) + '</span>' : '') + '</p>';
  }
  // A PERGUNTA ARRUMADA (dono 24/12 19:14: "Algumas perguntas podiam ficar melhores espaçadas"): cada linha do exercício na sua linha, as opções uma embaixo da
  // outra (na página pequena da Central não cabem: seguem lado a lado), e uma linha em branco entre o que se pede, a frase, as opções e a resposta (--v). A página comprida ganha linha mais fina, depois perde as
  // brancas e só então a letra desce (cdPronto)
  // ELA MARCA COM UM CÍRCULO (dono 26/12 03:15: "em vez dela escrever a opção ela marca com um circulo"): a resposta que é o número de uma opção da página não se escreve; a opção ganha o
  // círculo dela, feito à vista como um traço do desenho (CD_TRACO), e, se errou, a certa ganha o da correção. As opções vêm depois do que ela pensou, onde ela responde
  var CD_OP = /^(\[(\d+)\]|(\d+)\)) /;
  function cdMarca(u) {   // a página de uma prova → {q: a pergunta, op: as opções, r e g: [a opção marcada ou 0, o que se escreve]} da resposta dela e da certa
    var L = String(u.f || '').split(u.de ? / · (?=\d+\) )/ : ' · '), k = 0; while (k < L.length && !CD_OP.test(L[k])) k++;
    var N = L.slice(k).map(function (l) { var m = CD_OP.exec(l); return m ? m[2] || m[3] : ''; }), le = function (t) { var m = /^(\d+)( · |$)/.exec(t = t || ''); return m && N.indexOf(m[1]) >= 0 ? [m[1], t.slice(m[0].length)] : [0, t]; };
    return { q: L.slice(0, k), op: L.slice(k), r: le(u.r), g: le(u.pronta !== false && !u.c ? u.g : '') };
  }
  function cdAnda(m) { return (m[0] ? CD_TRACO : 0) + m[1].length; }   // quanto a mão anda para dar uma resposta: o círculo e as letras
  function cdLinhas(q, marcas) {   // marcas = {o número da opção: [quanto do círculo já está feito, de quem é]}
    q = stLista(q);
    return q.length ? '<p class="cdQ' + (marcas ? ' cdOp' : '') + '">' + q.map(function (l) {
      var m = CD_OP.exec(l), c = m && marcas && marcas[m[2] || m[3]];
      return m ? '<span class="op"><b>' + (m[2] || m[3]) + ')' + (c && c[0] ? '<svg class="cdMa ' + c[1] + '" viewBox="0 0 44 32" preserveAspectRatio="none"><path pathLength="1" stroke-dasharray="1 1" stroke-dashoffset="' + (1 - c[0]) + '" d="M29 4C17 0 3 5 2 16c-1 10 11 15 23 13 12-1 18-7 17-15C41 6 31 2 18 5"/></svg>' : '') + '</b>' + esc(l.slice(m[0].length)) + '</span>' : '<span>' + esc(l) + '</span>';
    }).join(' ') + '</p>' : '';
  }
  function cdFolha(d, n) {
    if (n === undefined) n = Infinity;
    var a = (d.lapis || '').length, r = a + (d.marca ? CD_TRACO : 0), b = r + (d.tinta || '').length, fim = n >= b, feito = function (de) { return Math.max(0, Math.min(1, (n - de) / CD_TRACO)); }, M = {};
    if (d.marca) M[d.marca] = [feito(a), d.mau && fim ? 'x' : '']; if (d.certa) M[d.certa] = [feito(b), 'ok'];
    return '<div class="cdPg"' + (d.branco ? '' : ' data-act="cdGrande"') + ' data-k="' + esc(d.k) + '" data-n="' + d.n + '"><div class="cdTx"><small>' + esc(d.topo) + '</small>' + (d.pede ? '<p class="cdPq">' + esc(d.pede) + '</p>' : '') + cdLinhas(d.q) + (d.vaga ? '<p class="cdLp cdIn">' + Array(26).join('o ') + '</p>' : cdTexto('cdLp', d.lapis, n, 0)) + cdLinhas(d.op, M) + cdTexto('cdTt' + (d.mau && fim ? ' x' : ''), d.tinta, n, r) +
      (d.desenho ? cdDesenho(d.desenho, n - b) : '') + (d.fez ? '<p class="cdFz ' + (d.mau ? 'mau' : 'ok') + (fim ? '' : ' cdIn') + '">' + esc(d.fez) + (d.mau ? '' : ' ✓') + '</p>' : '') + cdTexto('cdCt', d.certo, n, b + (d.certa ? CD_TRACO : 0)) + '</div></div>';
  }
  // O DESENHO DELA (dono 22/12 01:12 "desenhar e colorir"): as partes que ela fez, na ordem da mão — primeiro o lápis, traço por traço; depois a cor,
  // parte por parte, o vaivém do lápis de cor dentro do contorno. Nada é retocado. n = quanto a mão já andou (cdMao = o desenho inteiro)
  var CD_TRACO = 14, CD_PINTA = 16;
  function cdFecha(p) { return p.forma !== 'linha' && CD_COR[p.cor]; }
  function cdMao(D) { var P = stLista(D.partes); return P.length * CD_TRACO + P.filter(cdFecha).length * CD_PINTA; }
  function cdForma(p) {   // → o traço (d) e a caixa em volta
    var X = String(p.pontos || '').split(' ').map(function (q) { return q.split(',').map(Number); }), xs = X.map(function (q) { return q[0]; }), ys = X.map(function (q) { return q[1]; });
    if (p.forma === 'circulo') {
      var c = X[0], r = Math.max(2, Math.hypot(X[1][0] - c[0], X[1][1] - c[1]));
      return { d: 'M' + (c[0] - r) + ' ' + c[1] + 'a' + r + ' ' + r + ' 0 1 1 ' + 2 * r + ' 0a' + r + ' ' + r + ' 0 1 1 ' + -2 * r + ' 0Z', b: [c[0] - r, c[1] - r, c[0] + r, c[1] + r] };
    }
    var n = X.length, fecha = p.forma !== 'linha', curva = p.forma === 'redondo' || (!fecha && n > 2), em = function (k) { return fecha ? X[(k + n) % n] : X[Math.max(0, Math.min(n - 1, k))]; }, d = 'M' + X[0].join(' ');
    for (var k = 0; k < (fecha ? n : n - 1); k++) {
      var a = em(k - 1), b = em(k), e = em(k + 1), f = em(k + 2);
      d += curva ? 'C' + [b[0] + (e[0] - a[0]) / 6, b[1] + (e[1] - a[1]) / 6, e[0] - (f[0] - b[0]) / 6, e[1] - (f[1] - b[1]) / 6, e[0], e[1]].map(function (v) { return Math.round(v * 10) / 10; }).join(' ') : 'L' + e.join(' ');
    }
    return { d: d + (fecha ? 'Z' : ''), b: [Math.min.apply(null, xs) - 8, Math.min.apply(null, ys) - 8, Math.max.apply(null, xs) + 8, Math.max.apply(null, ys) + 8] };
  }
  function cdDesenho(D, n) {
    var P = stLista(D.partes), F = P.map(cdForma), i = 0, lapis = '', cor = '', anda = function (tam) { var k = Math.max(0, Math.min(1, (n - i) / tam)); i += tam; return k; };
    F.forEach(function (f) { var k = anda(CD_TRACO); if (k > 0) lapis += '<path d="' + f.d + '" pathLength="1" stroke-dasharray="1 1" stroke-dashoffset="' + (1 - k) + '"/>'; });
    P.forEach(function (p, j) {
      if (!cdFecha(p)) return; var k = anda(CD_PINTA); if (k <= 0) return;
      var b = F[j].b, z = 'M' + b[0] + ' ' + b[1], y = b[1], v = 0; while (y < b[3]) { y += 3.4; v = 1 - v; z += 'L' + (v ? b[2] : b[0]) + ' ' + Math.round(y * 10) / 10; }
      cor += '<clipPath id="cdC' + j + '"><path d="' + F[j].d + '"/></clipPath><path clip-path="url(#cdC' + j + ')" d="' + z + '" pathLength="1" stroke="' + CD_COR[p.cor] + '" stroke-dasharray="1 1" stroke-dashoffset="' + (1 - k) + '"/>';
    });
    return '<svg class="cdDs" viewBox="0 0 300 168" role="img" aria-label="' + esc(D.nome || 'Desenho') + '"><g fill="none" stroke-width="4.6" stroke-linecap="round" stroke-linejoin="round" opacity=".82">' + cor + '</g><g fill="none" stroke="#4d4a44" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">' + lapis + '</g></svg>';
  }
  function cdLivro(d, n, i, total, vivo, cor) {   // a página i (de total) à vista; vivo = ela escreve noutra e o dono olha esta
    var b = function (v, t, ok) { return '<button type="button" data-act="cdVira" data-id="' + v + '" aria-label="' + t + '"' + (ok ? '' : ' disabled') + '>' + (v < 0 ? '‹' : '›') + '</button>'; };
    return '<div class="cdL" style="--capa:' + cor + '"><i class="cdCapa"></i><i class="cdLado"></i><i class="cdFl a"></i><i class="cdFl b"></i>' + cdFolha(d, n) +
      (d.branco ? '</div>' : '<div class="cdPe">' + b(-1, 'Página anterior', d.antes || i > 0) + (vivo ? '<button type="button" class="cdVivo" data-act="cdVivo">voltar para agora</button>' : '<button type="button" class="cdIr" data-act="cdIr" aria-label="Ir para outra parte do caderno">' + (d.conta || 'página ' + (i + 1) + ' de ' + total) + ' ⌄</button>') + b(1, 'Próxima página', d.depois || i < total - 1) + '</div></div>');
  }
  // uma página, como o caderno a desenha: a da prova (a de agora e a guardada têm os mesmos campos) e a do tempo livre
  // (dono 24/12 10:50: "Devia ter a pergunta e a aula não?"): numa conversa, quem escreveu; num exercício (sem u.de), a aula, o que ela pergunta (u.p) e se acertou
  function cdDaProva(u, num, i, aula) { var m = cdMarca(u); return { n: i, conta: 'pergunta ' + num, topo: u.de ? (u.de === 'dono' ? 'O dono' : 'O cliente') + ' escreveu' : aula, pede: u.de ? '' : u.p, q: m.q, op: m.op, vaga: u.pronta === false && u.de && m.op.length, lapis: u.e, marca: m.r[0], tinta: m.r[1], fez: u.fez || (u.pronta === false ? '' : u.c ? 'Acertou' : 'Errou'), mau: u.pronta !== false && !u.c, certa: m.g[0], certo: m.g[1] }; }
  function cdNome(t) { return 'Prova: ' + t.charAt(0).toUpperCase() + t.slice(1); }   // como o índice do PC a chama
  function cdDoLivre(p, i, t) { return { n: i, topo: (p.faz === 'estudar' ? t : ST_QUIS[p.faz] || 'Tempo livre') + ' · ' + p.h, lapis: p.lapis || p.quero, tinta: p.desenho ? '' : p.tinta || p.porque, desenho: p.desenho }; }
  // O CADERNO INTEIRO: as partes guardadas e, depois delas, as páginas da prova que ela faz agora
  function cdTem(st) { return (st.indice || []).reduce(function (s, x) { return s + x.n; }, 0); }
  function cdPag(st, x, k) { var L = (st.pags || {})[x.id]; if (!L || L.length < x.n) cdBusca(x.id); return L && L[k]; }   // a página k da parte x (undefined enquanto não chega)
  function cdParte(st, i) { var I = st.indice || [], de = 0, m = 0; while (m < I.length && i >= de + I[m].n) { de += I[m].n; m++; } return I[m] ? { x: I[m], k: i - de } : null; }   // a página i do que está guardado
  function cdAcha(st, i) { var a = cdParte(st, i); if (a) a.p = cdPag(st, a.x, a.k); return a; }
  function cdConta(st, v) {   // o caminho de volta: a página marcada → o número dela hoje. A prova que já passou fica entre o guardado e o agora
    var T = cdTem(st), I = st.indice || [], de = 0, m = 0;
    if (v.e) return v.e === cdProvaAgora(st) ? T + v.k : T - 1 + (v.k + 1) / (v.e.pags.length + 1);
    while (m < I.length && I[m].id !== v.x.id) { de += I[m].n; m++; } return I[m] ? de + v.k : 0;
  }
  // A BIBLIOTECA (dono 24/12 12:09: "A bibliotequinha dela, em vários cadernos"): cada caderno é o MESMO estado, só com as partes dele: o índice é o dele, e a
  // prova e a caneta só aparecem nele quando ela está escrevendo nele. A página que o dono olha (ver) é de cada caderno.
  var CD_CADS = {}, CD_MESA = null;
  function cdCad(nome) {
    var b = stS(), o = CD_CADS[nome]; if (o && Object.getPrototypeOf(o) === b) return o;
    var meu = function () { return cdOndeEla(b) === nome; }, le = function (f) { return { get: f }; };
    return (CD_CADS[nome] = Object.create(b, { nome: { value: nome }, ver: { value: null, writable: true },
      indice: le(function () { return (b.indice || []).filter(function (x) { return x.c === nome; }); }),
      estudo: le(function () { return meu() ? b.estudo : null; }), mao: le(function () { return meu() ? b.mao : undefined; }),
      ix: le(function () { var a = meu() && !cdProvaAgora(b) && b.ix !== undefined && cdParte(b, b.ix); return a ? cdConta(this, a) : undefined; }) }));
  }
  function cdOndeEla(b) { var e = cdProvaAgora(b), a = e ? null : cdParte(b, cdAgora(b)); return e ? e.c : a ? a.x.c : ''; }   // o caderno em que ela está
  function cdMesa() { return CD_MESA && CD_MESA.ver && cdCad(CD_MESA.nome) === CD_MESA ? CD_MESA : (CD_MESA = cdCad(cdOndeEla(stS()))); }   // o da Central: o que ela usa agora; o que o dono revisa fica na mesa
  function cdLonge(st) { return st === CD_MESA && cdOndeEla(stS()) !== st.nome; }   // o dono revisa na mesa um caderno e ela já escreve em outro
  function cdSt() { return CD_GR && CD_GR.nome ? cdCad(CD_GR.nome) : S.view === 'stcad' ? cdCad(stS().cad) : cdMesa(); }   // o que está à vista
  // AS ESTANTES (dono 24/12 23:25: "juntar o material de estudo com a biblioteca de forma organizada"): [{e: a estante, c: os cadernos, na ordem}] — quem diz é o PC
  // (work/stella/escola/ESTANTES.txt), com o caderno que ainda está em branco também. Cada matéria tem UM lugar: o caderno em que ela escreve e, dentro dele, as aulas que esperam
  function cdEstantes() { return stMat().estantes; }
  function cdNomes() { return cdEstantes().reduce(function (N, x) { return N.concat(stLista(x.c)); }, []); }
  function cdEsperam(n) { return stMat().aulas.filter(function (x) { return x.estado !== 'ler' && (n === undefined || x.c === n); }); }   // as aulas para estudar (deste caderno, ou todas)
  var CD_CAPA = { 'Português': '#7a2f3d', 'Espanhol': '#b06a2c', 'Palavras': '#5d4a80', 'Interpretação de texto': '#3f6f73', 'Conversa': '#2f6650', 'Óptica': '#25527d', 'Contas da loja': '#8a4a36', 'Marketing': '#96782a', 'Ciências': '#2f7d74', 'Geografia': '#5f7a34',
    'História': '#8c6d45', 'O Paraguai e o mundo': '#a03a34', 'Cores e formas': '#8d5a94', 'Matemática': '#3b4f8f', 'Programação': '#2d3442', 'O computador e o celular': '#5c6b7c', 'Voz e ouvido': '#3e7ba0', 'Desenhos': '#a34f5f', 'Diário': '#6d5138' };   // o couro de cada um; a matéria nova pega um dos de reserva
  function cdCor(n) { var R = ['#3f6f73', '#7b6a2b', '#4c5a78', '#8a4a36'], s = 0; for (var i = 0; i < n.length; i++) s += n.charCodeAt(i); return CD_CAPA[n] || R[s % R.length]; }
  var CD_BUSCA = {};   // as partes que estão vindo da nuvem: a escuta fecha quando a parte chega inteira
  function cdBusca(id) {
    if (CD_BUSCA[id]) return;
    var larga = function () { vivoFecha(CD_BUSCA[id]); delete CD_BUSCA[id]; };
    CD_BUSCA[id] = vivoAbre('escola/paginas/' + id, function (d) {
      var st = stS(), L = stLista(d), x = (st.indice || []).filter(function (y) { return y.id === id; })[0]; if (!L.length) return;
      (st.pags = st.pags || {})[id] = L; if (!x || L.length >= x.n) larga(); stEscreve(); stPinta();
    }, larga);
  }
  function cdSolta() { Object.keys(CD_BUSCA).forEach(function (id) { vivoFecha(CD_BUSCA[id]); delete CD_BUSCA[id]; }); }   // saiu da Central
  function cdProvaAgora(st) { var e = st.estudo; return stFaz(st) && e && e.pags.length ? e : null; }
  function cdAgora(st) { var T = cdTem(st), e = cdProvaAgora(st); return e ? T + e.ix : Math.min(st.ix === undefined ? T - 1 : st.ix, T - 1); }   // onde a caneta dela está
  function cdHoje(st) { var a = cdAcha(st, cdAgora(st)); return cdProvaAgora(st) ? null : a && a.p || null; }   // a última página dela, no tempo livre: a cena e a frase da tela saem daqui
  function cdCaderno(st) {
    var v = st.ver, T = cdTem(st), e = cdProvaAgora(st), i = cdOnde(st), total = e ? T + e.ix + 1 : T, vivo = !!v && i !== cdAgora(st) && (!!e || !!v.e || st.mao !== undefined) || !!v && cdLonge(st), P = v ? v.e : e, cor = cdCor(st.nome), a, d;
    if (total < 1 && !v) return st.nome ? cdLivro({ n: 0, k: 'branco', branco: true, topo: '' }, undefined, 0, 1, false, cor) : '';   // ainda em branco: o caderno novo, à espera dela
    if (P) { a = P.pags[v ? v.k : P.ix]; d = cdDaProva(a, a.i + 1, i, cdNome(P.nome || P.aula)); d.k = P.aula + '.' + a.i; d.antes = v && v.k > 0; d.depois = !!v; return cdLivro(d, v ? undefined : e.letras, i, total, vivo, cor); }
    a = v ? { x: v.x, k: v.k, p: cdPag(st, v.x, v.k) } : cdAcha(st, i);
    d = !a.p ? { n: i, topo: 'Abrindo a página…' } : a.p.faz === 'prova' ? cdDaProva(a.p, a.k + 1, i, a.x.t) : cdDoLivre(a.p, i, a.x.t); d.k = a.x.id + '.' + a.k;
    return cdLivro(d, v || !a.p ? undefined : st.mao, i, total, vivo, cor);
  }
  function cdDaResposta(u) { var m = cdMarca(u), a = (u.e || '').length + cdAnda(m.r); return [a, a + cdAnda(m.g)]; }   // quanto a mão anda até ela acabar a resposta, e até a página acabar (com a correção)
  function cdAlvo(p) { return p.faz === 'prova' ? cdDaResposta(p)[1] : (p.lapis || p.quero || '').length + (p.desenho ? cdMao(p.desenho) : (p.tinta || p.porque || '').length); }
  // depois de cada desenho: a letra desce até a página caber, e a página que mudou VIRA (a de antes por cima da nova)
  function cdPronto(el, antes) {
    var L = el.querySelector('.cdL'); if (!L) return;
    var pg = L.querySelector('.cdPg'), tx = pg.firstChild, cabe = function () { var k = 1, cheia = function () { return tx.scrollHeight > tx.clientHeight + 1; }; pg.style.removeProperty('--k'); pg.classList.remove('cdFina', 'cdCheia'); ['cdFina', 'cdCheia'].forEach(function (c) { pg.classList.toggle(c, cheia()); }); while (cheia() && k > .6) { k -= .04; pg.style.setProperty('--k', k); } };
    cabe(); if (document.fonts && document.fonts.status !== 'loaded') document.fonts.ready.then(cabe);   // a letra dela ainda carrega: mede de novo com ela
    if (!antes || antes.dataset.k === pg.dataset.k) return;
    var volta = +antes.dataset.n > +pg.dataset.n, v = volta ? pg : antes; if (!volta) L.insertBefore(antes, L.querySelector('.cdPe'));
    v.classList.add('vira'); if (REDUCED) { if (!volta) antes.remove(); return; }
    if (volta) L.insertBefore(antes, pg);
    var q = [{ transform: 'rotateY(0deg)' }, { transform: 'rotateY(-178deg)' }], an = v.animate(volta ? q.reverse() : q, { duration: 280, easing: 'cubic-bezier(.45,.05,.3,1)' });
    an.onfinish = function () { antes.remove(); pg.classList.remove('vira'); };
  }
  // O CADERNO GRANDE (dono 24/12 11:58 e 12:03: "só o caderno" · "o tamanho original do caderno e uma forma de voltar"): o MESMO caderno (cdCaderno) na proporção de um
  // caderno de verdade (A5, 148 × 210), sozinho na tela, com o "‹ Central Stella" em cima. Volta por ele, tocando no caderno ou no voltar do celular (lfJanela). stDesenha pinta os dois.
  var CD_GR = null;
  function cdPagina(el) { var p = el.querySelector('.cdPg'); if (p) p = p.cloneNode(true); return p; }
  function cdOnde(st) { return st.ver ? cdConta(st, st.ver) : cdAgora(st); }
  function cdMuda(i) {   // olhar a página i (null = onde ela está)
    var st = cdSt(), T = cdTem(st), e = cdProvaAgora(st); if (i !== null) i = Math.max(0, i);
    st.ver = i === null || (i >= (cdLonge(st) ? T : cdAgora(st)) && (e || st.mao !== undefined || i >= T - 1)) ? null : i >= T ? { e: e, k: i - T } : cdParte(st, i); stDesenha();
  }
  function viraDedo(onde, vira) {   // virar com o dedo, um lugar só: o caderno dela e a aula da Elia. vira(1 | -1)
    var x0 = null, y0 = 0;
    document.addEventListener('touchstart', function (ev) { x0 = ev.target.closest && ev.target.closest(onde) ? ev.touches[0].clientX : null; y0 = ev.touches[0].clientY; }, { passive: true });
    document.addEventListener('touchend', function (ev) { if (x0 === null) return; var t = ev.changedTouches[0], dx = t.clientX - x0; x0 = null; if (Math.abs(dx) > 40 && Math.abs(dx) > 1.5 * Math.abs(t.clientY - y0)) vira(dx < 0 ? 1 : -1); }, { passive: true });
  }
  function cdPassa(n) {   // a página do lado (1 ou -1); na prova que já passou, as perguntas dela, e nas pontas o guardado ou o agora
    var st = cdSt(), v = st.ver, k = v && v.k + n; if (!v || !v.e || v.e === cdProvaAgora(st)) return cdMuda(cdOnde(st) + n);
    if (v.e.pags[k]) { st.ver = { e: v.e, k: k }; stDesenha(); } else cdMuda(k < 0 ? cdTem(st) - 1 : null);
  }
  document.addEventListener('DOMContentLoaded', function () {
    ACT.cdVira = function (v) { cdPassa(+v); };
    ACT.cdVivo = function () { cdMuda(null); };
    ACT.cdGrande = function () {   // da Central, o que está na mesa; da tela do caderno, ele
      if (CD_GR) return CD_GR.fecha();
      var nome = S.view === 'stcad' ? stS().cad : '', de = document.querySelector('#v-' + S.view + ' .cdL').getBoundingClientRect(), volta = nome || 'Central Stella', j = CD_GR = lfJanela({ cls: 'cdGr', aoFechar: function () { CD_GR = null; if (nome) renderStCad(); } }), L; j.nome = nome;
      j.corpo.insertAdjacentHTML('beforebegin', '<button type="button" class="nvVs" data-act="cdGrande" aria-label="Voltar para ' + volta + '"><i aria-hidden="true">‹</i>' + volta + '</button>'); stDesenha(); L = j.corpo.firstChild;
      if (REDUCED || !L) return;
      j.jn.style.transitionDuration = '0s'; L.style.visibility = 'hidden';   // não sobe de baixo: cresce do lugar em que estava
      requestAnimationFrame(function () { requestAnimationFrame(function () {
        L = j.corpo.firstChild; var a = L.getBoundingClientRect(); L.style.visibility = ''; L.style.transformOrigin = '0 0';
        L.animate([{ transform: 'translate(' + (de.left - a.left) + 'px,' + (de.top - a.top) + 'px) scale(' + de.width / a.width + ',' + de.height / a.height + ')' }, { transform: 'none' }], { duration: 280, easing: 'cubic-bezier(.45,.05,.3,1)' }).onfinish = function () { j.jn.style.transitionDuration = ''; };
      }); });
    };
    ACT.cdIr = function () {   // O ÍNDICE: as partes do caderno, da mais nova para a mais velha (uma prova tem 64 páginas); tocar abre a 1ª página dela
      var de = 0, L = (cdSt().indice || []).map(function (x) { var y = { x: x, i: de }; de += x.n; return y; }).reverse();
      lfJanela({ titulo: 'Ir para', cls: 'cdIrJn', monta: function (c, api) {
        api.corpo.innerHTML = '<section class="nvLista">' + L.map(function (y) { return '<button type="button" class="nvL" data-i="' + y.i + '"><span class="nvTx"><b>' + esc(y.x.t) + '</b><small>' + esc(y.x.d) + '</small></span></button>'; }).join('') + '</section>';
        [].forEach.call(api.corpo.querySelectorAll('.nvL'), function (b) { b.onclick = function () { api.fecha(true); cdMuda(+b.dataset.i); }; });
      } });
    };
    ACT.cdErradas = function () {   // tocar em "erradas": a errada anterior à página que está à vista (depois da primeira, volta à última)
      if (cdSt().nome !== cdOndeEla(stS())) cdMuda(null);   // o da mesa era outro: volta ao que ela usa
      var st = cdSt(), e = cdProvaAgora(st), T = cdTem(st), i = cdOnde(st); if (!e) return;
      var M = e.pags.map(function (u, k) { return u.pronta && !u.c && k < e.ix ? T + k : -1; }).filter(function (k) { return k >= 0; }), a = M.filter(function (k) { return k < i; });
      if (M.length) cdMuda(a.length ? a[a.length - 1] : M[M.length - 1]);
    };
    viraDedo('.cdL', cdPassa);
  });
  // as linhas de lugar embaixo do caderno (›)
  function cdLugares(st) {
    var N = (st.notas || []).filter(function (x) { return x.v !== null; }), M = stLer().length, Q = cdEsperam().length, B = cdNomes().length;
    var L = [['stbib', 'Biblioteca', M ? M + ' para o senhor ler' : B ? stNum(B, 'caderno', 'cadernos') + (Q ? ' · ' + stNum(Q, 'aula', 'aulas') + ' para estudar' : '') : 'Esperando o PC', M], ['stbol', 'Boletim', N.length ? N.length + ' matérias com nota' : 'Ainda sem prova']];
    return '<section class="nvLista cdLug">' + L.map(function (x) { return '<button type="button" class="nvL" data-act="view" data-id="' + x[0] + '"><span class="nvTx"><b>' + x[1] + '</b><small' + (x[3] ? ' class="cdAv"' : '') + '>' + x[2] + '</small></span><i aria-hidden="true">›</i></button>'; }).join('') + '</section>';
  }
  function cdTopo(t, s, cls) { return '<div class="top"><div><h1>' + t + '</h1><p class="' + (cls || 'saNums') + '">' + s + '</p></div></div>'; }
  // A BIBLIOTECA: as estantes dela, cada uma com o nome na madeira. Embaixo de cada caderno, quanto ela já escreveu e o que espera por ela. O que ela usa agora tem a
  // fita à vista; a grossura é a das páginas. Em cima, o estudo
  function cdPoe(el, h) {   // só desenha quando muda; o "‹" é da navegação: fica
    if (el._h === h && el.firstChild) return;
    [].slice.call(el.childNodes).forEach(function (x) { if (!x.classList || !x.classList.contains('nvVs')) x.remove(); }); el.insertAdjacentHTML('beforeend', h); el._h = h;
  }
  // O ESTUDO tem um botão só, e é este (dono 24/12 23:56: eram dois, o outro nos Controles), ao lado do que ela estuda: Começar · Pausar · Continuar; pausado, também se cancela
  // (pergunta antes). O estado vem do PC (stCtl): quem espera por ele diz que espera, e com ele desligado o botão fica apagado, com o motivo
  function bbEstudo(st, tem) {
    var c = stCtl(), e = c.estudo; if (!tem && e === 'parado') return '';
    var cima = st.pc === false ? 'O PC está desligado' : { pausado: 'Estudo pausado', estudando: 'Ela está estudando' }[e] || 'Estudo parado', baixo = st.pc === false ? '<small>O estudo espera por ele</small>' :
      e === 'pausado' ? '<button type="button" class="bbX" data-act="stCancela"' + (c.pede ? ' disabled' : '') + '>Cancelar estudo</button>' : e === 'parado' ? '<small>Ela estuda quando o senhor mandar</small>' :
      stFaz(st) ? '<small>' + stTit(st.estudo.nome || st.estudo.aula) + '</small>' : '';
    return '<div class="bbEs"><span><b>' + cima + '</b>' + baixo + '</span><button type="button" class="mini" data-act="stEstuda"' + (c.pede || !st.pc ? ' disabled' : '') + '>' + (ST_PEDE[c.pede] || { estudando: 'Pausar', pausado: 'Continuar' }[e] || 'Começar') + '</button></div>';
  }
  function renderStBib() {
    var el = $('v-stbib'); if (!el || S.view !== 'stbib') return;
    var st = stS(), F = stMat().frases, nF = (F.cliente || 0) + (F.dono || 0), Q = cdEsperam().length, ela = st.pc ? cdOndeEla(st) : '', E = cdEstantes(), h;
    h = cdTopo('Biblioteca', Q || nF ? stNum(Q, 'aula', 'aulas') + ' e ' + stNum(nF, 'conversa', 'conversas') + ' para estudar' : 'os cadernos da Stella');
    if (!E.length) { cdPoe(el, h + lfVazioHtml(ICO_D.notif, 'Esperando o PC', 'A biblioteca aparece quando o PC contar.')); return; }
    h += bbEstudo(st, Q || nF) +
      (stLer().length ? '<section class="nvLista cdLug">' + stLer().map(function (x) { return stLinha(x, 'para o senhor ler'); }).join('') + '</section>' : '') +
      '<section class="bbEst">' + E.map(function (x) {
        var N = stLista(x.c), fila = []; for (var i = 0; i < N.length; i += 3) fila.push(N.slice(i, i + 3));
        return fila.map(function (L, k) { return '<div class="bbPr"' + (k ? '' : ' data-e="' + esc(x.e) + '"') + '>' + L.map(function (n) {
          var p = cdTem(cdCad(n)), q = cdEsperam(n).length, agora = n === ela;
          return '<button type="button" class="bbL" data-act="stCad" data-id="' + esc(n) + '" style="--capa:' + cdCor(n) + ';--g:' + (p ? Math.max(3, Math.min(12, Math.round(p / 60) + 3)) : 2) + 'px"><span class="bbC">' + (agora ? '<i class="bbF"></i>' : '') + '<b>' + esc(n) + '</b></span>' +
            '<small' + (agora ? ' class="cdAv"' : '') + '>' + (agora ? 'usando agora' : p ? stNum(p, 'página', 'páginas') : 'em branco') + (q ? '<em>' + q.toLocaleString('pt-BR') + ' a estudar</em>' : '') + '</small></button>'; }).join('') + '</div>'; }).join('');
      }).join('') + '</section>';
    cdPoe(el, h);
  }
  // BOLETIM: todas as matérias; a nota é a da ÚLTIMA prova, com o dia. Tocar abre as aulas ali mesmo (⌄)
  function renderStBol() {
    var el = $('v-stbol'); if (!el || S.view !== 'stbol') return;
    var N = stS().notas || [];
    var h = cdTopo('Boletim', 'a nota da última prova de cada matéria') + (!N.length ? lfVazioHtml(ICO_D.notif, 'Sem notícia da escola', 'As notas aparecem quando o PC contar.') : '<section class="cdBol">' + N.map(function (x) {
      if (x.v === null) return '<div class="cdMt vz"><span>' + esc(x.n) + '</span><small>ainda sem prova</small></div>';
      var min = x.aulas.filter(function (a) { return a[1] !== null; }).sort(function (a, b) { return a[1] - b[1]; })[0];   // a aula mais fraca não se esconde atrás de uma nota alta
      return '<details class="cdMt"><summary><span>' + esc(x.n) + (min && min[1] <= x.v - 10 ? '<em>a aula mais baixa: ' + min[1] + '</em>' : '') + '</span><small>' + esc(x.d) + '</small><b class="' + (x.v >= 90 ? 'ok' : x.v < 75 ? 'mau' : '') + '">' + x.v + '</b>' + dobraSeta() + '</summary>' +
        x.aulas.map(function (a) { return '<div><span>' + esc(a[0]) + '</span><small>' + esc(a[2] || '') + '</small><b>' + (a[1] === null ? 'sem prova' : a[1]) + '</b></div>'; }).join('') + '</details>'; }).join('') + '</section>');
    if (el._h !== h || !el.firstChild) { el.innerHTML = h; el._h = h; }   // nada mudou: as dobras abertas ficam
  }
  // UM CADERNO DA BIBLIOTECA: em cima, ele aberto onde ela parou (tocar abre grande); embaixo, as aulas que esperam por ela nele. O caderno de várias matérias mostra
  // cada uma na sua dobra. O material = tudo o que espera: o rascunho para o senhor ler ('ler') e a FOLHA (as aulas e as conversas). A aula abre na tela dela
  function stMat() { return stS().material || { aulas: [], frases: {}, estantes: [] }; }
  function stLer() { return stMat().aulas.filter(function (x) { return x.estado === 'ler'; }); }
  function stTit(t) { return esc(t.charAt(0).toUpperCase() + t.slice(1)); }
  function stNum(n, um, varios) { return (n || 0).toLocaleString('pt-BR') + ' ' + (n === 1 ? um : varios); }
  function stLinha(x, av) {   // uma aula: o nome e, embaixo, o que vem nela (o título "a condição: if, elif, else"). No caderno de Espanhol não se repete que é de espanhol
    var t = x.c === 'Espanhol' ? x.t.replace(/( \(|, )espanhol\)$/, function (m, a) { return a === ', ' ? ')' : ''; }) : x.t, k = t.indexOf(': '), nome = k > 0 ? t.slice(0, k) : t, d = av || (k > 0 ? t.slice(k + 2) : '');
    return '<button type="button" class="nvL" data-act="stAula" data-id="' + esc(x.id) + '"><span class="nvTx"><b>' + stTit(nome) + '</b>' + (d ? '<small' + (av ? ' class="cdAv"' : '') + '>' + esc(d) + '</small>' : '') + '</span><i aria-hidden="true">›</i></button>';
  }
  function renderStCad() {
    var el = $('v-stcad'); if (!el || S.view !== 'stcad') return;
    var st = stS(), o = cdCad(st.cad), T = cdTem(o), A = cdEsperam(st.cad), F = stMat().frases, nF = F.c === st.cad ? (F.cliente || 0) + (F.dono || 0) : 0, G = {}, M, h;
    A.forEach(function (x) { (G[x.m] = G[x.m] || []).push(x); }); M = Object.keys(G);
    if (!el.querySelector('.cdAb')) el.innerHTML = '<div class="cdCb"></div><div class="cdAb"></div><div class="cdEs"></div>';
    cdPoe(el.querySelector('.cdCb'), cdTopo(esc(st.cad), (T ? stNum(T, 'página', 'páginas') : 'ainda em branco') + (A.length ? ' · ' + stNum(A.length, 'aula', 'aulas') + ' para estudar' : '')));
    stPoe(el.querySelector('.cdAb'), cdCaderno(o));
    h = !A.length && !nF ? '' : '<div class="cdMat"><h3>Para estudar</h3></div>' + (M.length === 1 && !nF ? '<section class="nvLista cdLug">' + A.map(function (x) { return stLinha(x); }).join('') + '</section>' :
      '<section class="cdBol">' + M.map(function (m) { var agora = stFaz(st) && st.estudo && G[m].some(function (x) { return x.t === st.estudo.nome; });
        return '<details class="cdMt" data-m="' + esc(m) + '"><summary><span>' + esc(m) + (agora ? '<em class="cdAv">estudando agora</em>' : '') + '</span><small>' + stNum(G[m].length, 'aula', 'aulas') + '</small>' + dobraSeta() + '</summary><section class="nvLista cdLug">' + G[m].map(function (x) { return stLinha(x); }).join('') + '</section></details>'; }).join('') +
      (nF ? '<details class="cdMt" data-m="Conversas"><summary><span>Conversas</span><small>' + nF.toLocaleString('pt-BR') + '</small>' + dobraSeta() + '</summary><div><span>Com os clientes</span><b>' + (F.cliente || 0).toLocaleString('pt-BR') + '</b></div><div><span>Com o senhor</span><b>' + (F.dono || 0).toLocaleString('pt-BR') + '</b></div></details>' : '') + '</section>');
    var es = el.querySelector('.cdEs'), abertas = [].map.call(es.querySelectorAll('details[open]'), function (d) { return d.dataset.m; });   // a conta anda enquanto ela estuda: a dobra que o senhor abriu continua aberta
    if (es._h !== h) { es.innerHTML = h; es._h = h; [].forEach.call(es.querySelectorAll('details'), function (d) { d.open = abertas.indexOf(d.dataset.m) >= 0; }); }
  }
  // A AULA: ler o que ela ensina. É tela (não janela) porque a barra da conversa fica embaixo: lê e fala com ela ao mesmo tempo. O texto vem quando se abre (a mesma busca das páginas do caderno)
  function renderStAula() {
    var el = $('v-staula'); if (!el || S.view !== 'staula') return;
    var st = stS(), m = stMat().aulas.filter(function (x) { return x.id === st.aula; })[0], T = m && ((st.pags || {})['aula-' + m.id] || [])[0], n = 0, h;
    if (!m) h = cdTopo('Aula', '') + lfVazioHtml(ICO_D.notif, 'Ela já estudou esta aula', 'A nota está no Boletim.');
    else {
      if (!T) cdBusca('aula-' + m.id);
      var p = function (x) { return String(x || '').split('\n').map(function (l) { return '<p>' + esc(l) + '</p>'; }).join(''); }, ler = m.estado === 'ler', indo = ST_APROVA === m.id;
      h = cdTopo(stTit(m.t), esc(m.m) + ' · ' + (m.de === 'professor' ? 'escrita pelo professor' : 'escrita pela Stella')) + '<section class="cdMat">' + (!T ? '<p class="hint">Abrindo a aula…</p>' : (T.diz ? p(T.diz) : '') + stLista(T.regras).map(function (r) {
        return r.c ? '<h3>' + esc(r.c) + '</h3>' + (r.x ? p(r.x) : '') : r.t ? '<div class="cdRg"><i>' + (++n) + '</i><div><b>' + esc(r.t) + '</b>' + p(r.x) + '</div></div>' : p(r.x); }).join('') +
        '<details class="cdMt"><summary><span>As perguntas da prova</span><small>' + m.n + '</small>' + dobraSeta() + '</summary>' + stLista(T.prova).map(function (q) { return '<div><span>' + esc(q) + '</span></div>'; }).join('') + '</details>') +
        (ler ? '<p class="hint">Para mudar algo, fale com ela aqui embaixo.</p><button type="button" class="go" data-act="stAprova"' + (indo || !st.pc ? ' disabled' : '') + '>' + (indo ? 'Aprovando…' : 'Aprovar o material') + '</button>' : '') + '</section>';
    }
    if (el._h !== h || !el.firstChild) { el.innerHTML = h; el._h = h; }
  }
  // APROVAR AQUI é a MESMA ordem do cartão da conversa (chatAulaManda + a espera única): a tela só muda quando o PC conta que foi para a folha
  var ST_APROVA = '';
  document.addEventListener('DOMContentLoaded', function () {
    ACT.stCad = function (n) { var st = stS(), el = $('v-stcad'); if (st.cad !== n && el) el.innerHTML = ''; st.cad = n; window.scrollTo(0, 0); setView('stcad'); };
    ACT.stAula = function (id) { stS().aula = id; window.scrollTo(0, 0); setView('staula'); };
    ACT.stAprova = function () {
      var m = stMat().aulas.filter(function (x) { return x.id === stS().aula; })[0]; if (!m || ST_APROVA) return;
      var fim = function (erro) { ST_APROVA = ''; renderStAula(); if (erro) lfToast(erro, 'erro'); };
      ST_APROVA = m.id; renderStAula();
      chatAulaManda(m.id).then(function (id) {
        if (!id) return fim('Não deu para mandar a ordem ao PC.');
        pedidoEspera(id, function (p) { if (p.est === 'feito') { fim(); lfToast('Aprovado: está na folha', 'ok'); } else if (p.est === 'falhou' || p.est === 'sumiu') fim('O PC não conseguiu guardar o material.'); });
      });
    };
  });
