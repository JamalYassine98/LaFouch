  // ===== TESTE AO VIVO NO CELULAR (esboço ESBOCO 30/11, Fila 123; conceito work/s429/teste-ao-vivo/CONCEITO.md) =====
  // SÓ no "LaFouch Teste" (CANAL.aoVivo, decidido no src/nucleo/canal.js): o oficial nunca mostra a linha nem liga a sala.
  // O dono toca em Ajustes › "Ligar laboratório" (antes "Testar com o Claude"; dono 05/12 12:00): nasce um código de 6 números que vale 1 hora; ele manda o código na conversa,
  // a sessão entra na SALA da nuvem de teste com ele e manda roteiros; o app executa e devolve só o resumo e a foto do que deu
  // diferente. Um estado só (TV), uma janela só e a MESMA faixa do canal ("TESTE · vNNN") mostrando o que está acontecendo.
  // A SALA (contrato: work/esbocos/teste-ao-vivo/COMO-FAZER.md, "O CONTRATO DA SALA"): salas/{código} no Firestore de teste,
  // ordens/0001… (a sessão escreve, uma ação do VOCABULÁRIO fechado cada), respostas/0001… (o aparelho escreve). Login = o mesmo do
  // relatório (relConta). Lê as ordens a cada 2 s só enquanto a sala vive; nada vindo da nuvem é código: só o vocabulário abaixo.
  var TV = { estado: 'desligado', codigo: '', vence: 0, passo: 0, total: 0, agora: '', difs: 0, erro: '', quem: '' }; // desligado · esperando · testando · terminado · sessao (este aparelho é uma sessão na Mesa)
  var TV_HORA = 3600000;
  function tvLigado() { return typeof CANAL !== 'undefined' && CANAL.aoVivo === true; }
  function tvCodigo() { // 6 números de verdade aleatórios (o código é a chave da sala: nunca Math.random)
    var a = new Uint32Array(1); crypto.getRandomValues(a); return ('00000' + (a[0] % 1000000)).slice(-6);
  }
  function tvResumo() { // o resumo da linha em Ajustes
    if (TV.estado === 'esperando') return 'Código';
    if (TV.estado === 'testando') return 'Testando · ' + TV.passo + ' de ' + TV.total;
    if (TV.estado === 'sessao') return TV.quem + ' na mesa';
    if (TV.estado === 'terminado') return TV.difs ? TV.difs + (TV.difs === 1 ? ' diferença' : ' diferenças') : 'Tudo igual';
    return 'Desligado';
  }
  // o ícone de COPIAR (dono 03/12 21:46): ao lado do número; copia a mensagem pronta para o Claude (traço 1,6, a família dos ícones)
  var TV_COPIA = '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="9" y="9" width="11" height="11" rx="2"/><path d="M5 15V6a2 2 0 0 1 2-2h9"/></svg>';
  function tvCorpo() {
    var cod = TV.codigo.slice(0, 3) + ' ' + TV.codigo.slice(3);
    if (TV.estado === 'esperando') return '<p class="tvTx">Mande este número na conversa com o Claude.</p><div class="tvCodL"><div class="tvCod">' + cod + '</div>' +
      '<button type="button" class="tvCp" data-act="tvCopia" aria-label="Copiar para o Claude">' + TV_COPIA + '</button></div>' +
      '<p class="tvSub">Só este aparelho de teste</p><div class="tvEst"><i class="tvPt"></i>Esperando a conversa</div>' +
      '<button type="button" class="go" data-act="tvNovo">Novo código</button>';
    if (TV.estado === 'testando') return '<div class="tvEst on"><i class="tvPt"></i>O Claude está testando</div>' +
      '<div class="tvCod tvPasso">' + TV.passo + '<small> de ' + TV.total + '</small></div><p class="tvSub">Agora: ' + esc(TV.agora) + '</p>' +
      '<button type="button" class="go pri" data-act="tvParar">Parar o teste</button>';
    if (TV.estado === 'desligado') return '<p class="tvTx">' + esc(TV.erro || 'O código ainda não nasceu.') + '</p>' + // o código não nasceu: diz o porquê e o mesmo verbo
      '<button type="button" class="go" data-act="tvNovo">Novo código</button>';
    return '<div class="tvEst fim"><i class="tvPt"></i>Teste terminado</div><p class="tvTx">' +
      (TV.difs ? TV.difs + (TV.difs === 1 ? ' diferença foi' : ' diferenças foram') + ' para a conversa, com a foto.' : 'Tudo igual ao aprovado.') + '</p>' +
      '<button type="button" class="go pri" data-act="tvNovo">Novo teste</button>';
  }
  // A PORTA DA SESSÃO (Mesa; dono 05/12 18:41: "ferramenta interna"): SEM TELA. O aparelho de uma sessão (ou do Argus no PC) entra
  // chamando window.__lfMesa.entra(código, quem) — só no LaFouch Teste. A porta é a salaEntra (o crachá da sala, 1 h, uma geração por
  // sessão — regra já no ar); o app troca o crachá pelo login (signInWithCustomToken) e guarda só a chave curta, nunca senha. Depois,
  // o mesmo pedido de entrada na sincronização de sempre: chega no celular do dono e ELE aprova.
  var TV_SESSOES = ['ESBOCO', 'APP', 'NUVEM', 'SITE', 'PC', 'IDEIAS', 'RETRATOS', 'ARGUS'];   // a mesma lista da porta (functions/sala.js)
  function tvHora(ms) { var d = new Date(ms); return ('0' + d.getHours()).slice(-2) + ':' + ('0' + d.getMinutes()).slice(-2); }
  function tvSessaoEntra(cod, quem) {
    if (!/^[0-9]{6}$/.test(String(cod)) || TV_SESSOES.indexOf(quem) < 0) return Promise.reject(new Error('código ou sessão inválidos'));
    var fn = 'https://southamerica-east1-' + CANAL.nuvem.p + '.cloudfunctions.net/salaEntra';
    return fetch(fn, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ codigo: String(cod), sessao: quem }) })
      .then(function (r) { return r.json().then(function (j) { if (!r.ok) throw new Error((j && j.motivo) || 'porta'); return j; }); })
      .then(function (j) {
        return fetch('https://identitytoolkit.googleapis.com/v1/accounts:signInWithCustomToken?key=' + CANAL.nuvem.k, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ token: j.token, returnSecureToken: true }) })
          .then(function (r) { return r.json(); }).then(function (t) {
            S.nuvem.rt = t.refreshToken; S.nuvem.email = ''; S.nuvem.equipe = quem; nvGuardaTok(t.idToken); saveSoon();   // a conta da sessão: sem e-mail, só o crachá
            tvPara(); tvMuda({ estado: 'sessao', codigo: String(cod), quem: quem, vence: +j.vence || Date.now() + TV_HORA });
            return { ok: true, quem: quem, ate: tvHora(TV.vence) };
          });
      });
  }
  var tvJn = null;
  function tvJanela() {
    if (tvJn) { tvJn.corpo.innerHTML = tvCorpo(); return; }
    tvJn = lfJanela({ titulo: 'Mesa', cls: 'tvJn', monta: function (c) { c.innerHTML = tvCorpo(); }, aoFechar: function () { tvJn = null; } });
  }
  // a MESMA faixa do canal (canal.js) diz o que está acontecendo; tocar nela, durante o teste, abre a janela (para parar)
  function tvFaixa() {
    var f = document.getElementById('canalFaixa'); if (!f) return;
    var b = 'TESTE · v' + APP_BUILD;
    f.textContent = TV.estado === 'testando' ? b + ' · CLAUDE TESTANDO ' + TV.passo + '/' + TV.total : TV.estado === 'terminado' ? b + ' · TESTE TERMINADO' : TV.estado === 'sessao' ? b + ' · ' + TV.quem + ' NA MESA' : b;
    f.classList.toggle('tvSesOn', TV.estado === 'sessao');
    f.classList.toggle('tvOn', TV.estado === 'testando'); f.classList.toggle('tvFim', TV.estado === 'terminado');
    f.setAttribute('aria-hidden', TV.estado === 'testando' ? 'false' : 'true');
    if (TV.estado === 'testando') { f.setAttribute('role', 'button'); f.setAttribute('data-act', 'tvTeste'); } else { f.removeAttribute('role'); f.removeAttribute('data-act'); }
  }
  // A MESA SOBREVIVE AO REINÍCIO (dono 06/12 22:06: "toda vez que meu celular reinicia o app, a mesa fecha, isso não pode acontecer"):
  // a mesa aberta fica guardada (S.tvMesa: o código, até quando vale e o estado) a cada mudança; ao abrir de novo, o app volta para ela
  // sozinho (tvVolta) — a sala continua viva na nuvem e as sessões nunca saíram. Fechada, vencida ou terminada: nada guardado.
  function tvGuarda() {
    var viva = (TV.estado === 'esperando' || TV.estado === 'testando' || TV.estado === 'sessao') && TV.codigo;
    var novo = viva ? { codigo: TV.codigo, vence: TV.vence, estado: TV.estado, quem: TV.quem || '' } : null;
    if (JSON.stringify(S.tvMesa || null) !== JSON.stringify(novo)) { S.tvMesa = novo; saveSoon(); }
  }
  function tvVolta() {
    var m = S.tvMesa;
    if (!m || !m.codigo || TV.codigo) return;   // a sala diz se ainda vive (a ronda): nenhum relógio daqui
    Object.assign(TV, { codigo: m.codigo, vence: m.vence, estado: m.estado, quem: m.quem || '' }); tvFaixa(); tvConversa();
    if (m.estado !== 'sessao') tvAnda();   // o celular do dono volta a fazer a ronda da sala (quem está, mensagens, câmeras)
  }
  function tvMuda(e) { var era = TV.estado; Object.assign(TV, e); tvGuarda(); tvFaixa(); if (era !== 'testando' && TV.estado === 'testando' && tvJn) tvJn.fecha(true); if (TV.estado !== 'testando') tvRatoSai(); tvConversa(); if (tvJn) tvJanela(); if (S.view === 'ajustes' && typeof renderAjustes === 'function') renderAjustes();
    // a mesa mudou de estado (abriu, fechou, terminou): as telas que mostram a mesa se redesenham na hora (dono 06/12 22:46:
    // "Fechar mesa" deixava a Reunião com as câmeras e o botão, como se ela continuasse aberta)
    if (era !== TV.estado && (S.view === 'reuniao' || S.view === 'reucam' || S.view === 'inicio')) render(); }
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
  function tvPede(metodo, cam, corpo) {
    return relConta().then(function (c) {
      return fetch(TV_URL + cam, { method: metodo, headers: { 'Content-Type': 'application/json', Authorization: 'Bearer ' + c.tok }, body: corpo ? JSON.stringify(corpo) : undefined })
        .then(function (r) { return r.status === 404 ? null : relResposta(r); });
    });
  }
  function tvCampos(o) { var f = {}; Object.keys(o).forEach(function (k) { f[k] = tvFs(o[k]); }); return f; }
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
  function tvApaga(cod) { if (cod) tvPede('DELETE', TV_DOC() + '/salas/' + cod).catch(function () {}); }
  // ---------- o CONDUTOR: só o vocabulário fechado (nunca código da nuvem) ----------
  var TV_A = null;
  function tvArgus() { // as peças do Argus (as mesmas do simulador e do Android: work/stella/robos/argus/motor/js, embutidas pelo build.js)
    if (!TV_A) { new Function(ARGUS_JS.base)(); TV_A = { retrato: new Function('return (' + ARGUS_JS.retrato.replace(/^\s*\/\/.*$/mg, '').trim() + ')')() }; }
    return TV_A;
  }
  // O PONTEIRO DE CADA UM (dono 04/12 00:07 "um mouse seu"; 05/12 17:26: "eu poder ver o ponteiro de cada um, e ele não deve
  // desaparecer, já que estou vendo sua tela — inclui o Argus e todas as sessões"): UM ponteiro por sessão, com o nome dela. Nasce na
  // 1ª ação (ou quando ela atende um chamado) e FICA na tela enquanto a sala vive — parado, mais apagado (dono 04/12 01:43); só sai
  // quando a sala termina. Antes de cada toque ele desliza até o botão, faz a onda e SÓ ENTÃO toca. Mesma curva do app.
  // O mesmo desenho (.tvRato) vai por cima das câmeras da Reunião, no ponto em que cada um está na tela DELE (97-reuniao-teste.js).
  var TV_RATOS = {}, TV_QUEM = '';
  function tvRatoNomeDe(s) { return s === 'ARGUS' ? 'Argus' : 'Claude' + (s ? ' · ' + s : ''); }
  function tvRatoHtml(s) { return '<i></i><b>' + esc(tvRatoNomeDe(s)) + '</b>'; }
  function tvRato(s) {
    s = s || TV_QUEM;
    var r = TV_RATOS[s];
    if (!r) {
      r = TV_RATOS[s] = document.createElement('div'); r.className = 'tvRato on' + (s === 'ARGUS' ? ' argus' : ''); r.setAttribute('aria-hidden', 'true'); r.innerHTML = tvRatoHtml(s);
      r.style.transform = 'translate(' + innerWidth / 2 + 'px,' + innerHeight / 2 + 'px)'; document.body.appendChild(r);
      void r.offsetWidth;   // nasce no meio JÁ desenhado: o primeiro caminho anda daqui (sem isto, o 1º movimento saltava direto ao botão)
    }
    return r;
  }
  function tvRatoVai(x, y, s) { var r = tvRato(s); r.classList.add('anda'); clearTimeout(r._t); r._t = setTimeout(function () { r.classList.remove('anda'); }, REDUCED ? 0 : 900); r.classList.toggle('esq', x > innerWidth - 96); /* a etiqueta passa para a esquerda perto da borda (L4: cabe) */ r.style.transform = 'translate(' + Math.round(x) + 'px,' + Math.round(y) + 'px)'; return tvPausa(REDUCED ? 0 : 460); }
  function tvRatoToque() { var r = tvRato(); r.classList.remove('toque'); void r.offsetWidth; r.classList.add('toque'); return tvPausa(REDUCED ? 0 : 200); }
  function tvRatoSai() { Object.keys(TV_RATOS).forEach(function (s) { TV_RATOS[s].remove(); }); TV_RATOS = {}; }   // a sala terminou: cada um sai da tela
  function tvPausa(ms) { return new Promise(function (ok) { setTimeout(ok, ms); }); }
  var TV_FAZ = {
    // a aba de baixo é um botão como os outros: o ponteiro ANDA até ela, faz a onda e só então toca (dono 07/12 00:46: "parece que o
    // seu botão vai direto") — o mesmo caminho do toca
    aba: function (o) {
      if (typeof o.n !== 'number') throw new Error('falta n');
      var e = document.querySelectorAll('#mainnav .mn')[o.n]; if (!e) throw new Error('aba não existe');
      var q = e.getBoundingClientRect();
      return tvRatoVai(q.left + q.width / 2, q.top + q.height / 2).then(tvRatoToque).then(function () { e.click(); });
    },
    view: function (o) { if (!document.getElementById('v-' + o.id)) throw new Error('tela não existe'); setView(o.id); },
    toca: function (o) {
      // o mesmo "o que se pode tocar" e o mesmo nome que o Argus usa (work/stella/robos/argus/motor/js/base.js: tocaveis, nome)
      tvArgus(); var k = o.k || 0, nome = String(o.nome || ''), achados = window.__argus.tocaveis().filter(function (e) { return window.__argus.nome(e) === nome; });
      if (!achados[k]) throw new Error('não achei "' + nome.slice(0, 40) + '"');
      var e = achados[k]; e.scrollIntoView({ block: 'nearest' }); var q = e.getBoundingClientRect();
      return tvRatoVai(q.left + q.width / 2, q.top + q.height / 2).then(tvRatoToque).then(function () { e.click(); });
    },
    rola: function (o) { // o arrasto: o dedo desce ou sobe no meio da tela, e a tela rola junto
      var y = +o.y || 0, sobe = y > scrollY, x = innerWidth / 2;
      return tvRatoVai(x, innerHeight * (sobe ? 0.7 : 0.3)).then(function () {
        window.scrollTo({ top: y, left: 0, behavior: REDUCED ? 'instant' : 'smooth' }); return tvRatoVai(x, innerHeight * (sobe ? 0.3 : 0.7));
      });
    },
    digita: function (o) {
      var c = String(o.campo || ''), e = [].slice.call(document.querySelectorAll('input,textarea')).find(function (x) { return x.name === c || x.placeholder === c || x.getAttribute('aria-label') === c || x.id === c; });
      if (!e) throw new Error('não achei o campo'); e.focus(); e.value = String(o.texto || ''); e.dispatchEvent(new Event('input', { bubbles: true })); e.dispatchEvent(new Event('change', { bubbles: true }));
    },
    espera: function (o) { return new Promise(function (r) { setTimeout(r, Math.min(10000, Math.max(0, +o.ms || 0))); }); },
    coleta: function (o) { if (o.modo !== 'retrato') throw new Error('coleta só "retrato"'); return { coleta: { titulo: (tvArgus(), window.__argus.titulo()), pecas: tvArgus().retrato() } }; },
    // a foto da tela: o plugin nativo LfFoto (android-extra/LfFotoPlugin.java, PixelCopy, JPEG < 400 KB) → Storage de teste
    // salas/{código}/fotos/{n}.jpg (a regra só aceita o aparelho dono da sala, viva, image/jpeg); a resposta leva o caminho
    foto: function (o) {
      var C = window.Capacitor, F = C && C.Plugins && C.Plugins.LfFoto;
      if (!F || !F.tela) throw new Error('foto ainda não: precisa do APK novo do Teste');
      var cam = 'salas/' + TV.codigo + '/fotos/' + (o.id || tvN4(o.n)) + '.jpg';   // o mesmo nome da ordem ({SESSÃO}-{nnnn})
      return F.tela().then(function (r) {
        var bin = atob(r.jpg), u = new Uint8Array(bin.length); for (var i = 0; i < bin.length; i++) u[i] = bin.charCodeAt(i);
        // do jeito do próprio Firebase (multipart: os dados da foto + a foto) — só o cabeçalho não leva o tipo, e a regra pede image/jpeg
        // (o mesmo jeito do Argus no PC, work/stella/robos/argus/motor/aovivo.py, já provado na nuvem de teste)
        var f = 'lffoto' + Date.now(), corpo = new Blob(['--' + f + '\r\nContent-Type: application/json; charset=utf-8\r\n\r\n' + JSON.stringify({ name: cam, contentType: 'image/jpeg' }) +
          '\r\n--' + f + '\r\nContent-Type: image/jpeg\r\n\r\n', u, '\r\n--' + f + '--']);
        return relConta().then(function (c) {
          return fetch('https://firebasestorage.googleapis.com/v0/b/' + CANAL.nuvem.balde + '/o?name=' + encodeURIComponent(cam), {
            method: 'POST', headers: { 'Content-Type': 'multipart/related; boundary=' + f, 'X-Goog-Upload-Protocol': 'multipart', Authorization: 'Firebase ' + c.tok }, body: corpo });
        }).then(relResposta).then(function () { return { foto: cam }; });
      });
    },
    fim: function (o) { return { fim: { difs: +o.difs || 0, total: +o.total || TV.total } }; } // a sala só termina DEPOIS da resposta (a regra aceita resposta só com a sala ligada)
  };
  function tvCumpre(o) { // uma ordem → a resposta (o mesmo n)
    var t0 = Date.now(), f = TV_FAZ[o.faz];
    if (f) TV_QUEM = o.sessao || TV_QUEM;   // o ponteiro que anda é o de quem mandou a ordem
    var p = f ? Promise.resolve().then(function () { return f(o); }) : Promise.reject(new Error('fora do vocabulário'));
    return p.then(function (r) { return Object.assign({ n: o.n, ok: true }, r && r.coleta ? { coleta: r.coleta } : {}, r && r.foto ? { foto: r.foto } : {}, r && r.fim ? { fim: r.fim } : {}); },
      function (e) { return { n: o.n, ok: false, erro: String(e && e.message || e).slice(0, 200) }; })
      .then(function (res) { return new Promise(function (ok) { setTimeout(ok, 300); }).then(function () { res.tela = S.view || ''; res.ms = Date.now() - t0; return res; }); });
  }
  // "Agora: …" = o nome da tela, do mesmo jeito que o Argus a chama (o título visível; sem título, o nome interno)
  function tvTela() { tvArgus(); return window.__argus.titulo().replace(/ \[[^\]]*\]$/, '').trim() || S.view || ''; }
  // LABORATÓRIO PARA TODAS AS SESSÕES (Fila 125, dono 04/12 01:12–01:14): o mesmo código vale para todas; cada sessão escreve as suas
  // ordens como ordens/{SESSÃO}-{nnnn} (o prefixo é a sessão do login dela). O celular junta todas, por 'criada' (hora do servidor),
  // e cumpre UMA por vez; a resposta leva o MESMO nome da ordem. Ordem antiga sem prefixo (0001…) continua valendo (sessão '').
  var tvLido = {}, tvVez = null, tvOcupado = false;
  function tvSessao(id) { var m = /^([A-Z]+)-\d{4}$/.exec(id); return m ? m[1] : ''; }
  function tvResponde(res) {
    var id = res.id; delete res.id;
    return tvPede('POST', TV_DOC() + ':commit', { writes: [{ update: { name: TV_DOC() + '/salas/' + TV.codigo + '/respostas/' + id, fields: tvCampos(res) }, currentDocument: { exists: false } }] });
  }
  function tvRonda() { // a cada 2 s, só enquanto a sala vive
    if (tvOcupado || !TV.codigo) return;
    tvOcupado = true;
    var cod = TV.codigo;
    tvPede('GET', TV_DOC() + '/salas/' + cod).then(function (d) {
      if (cod !== TV.codigo) return;
      var est = d && d.fields && d.fields.estado ? tvJs(d.fields.estado) : '';
      if (!d) { tvPara(); return tvMuda({ estado: 'desligado', codigo: '' }); }
      // quem está na mesa = quem entrou pela porta da sala (sessoes: {ESBOCO: geração, ARGUS: …}); a Reunião desenha as cadeiras daqui
      var ses = d.fields.sessoes ? Object.keys(tvJs(d.fields.sessoes)).sort().join(',') : '';
      if (ses !== (TV.sessoes || []).join(',')) { TV.sessoes = ses ? ses.split(',') : []; if (S.view === 'reuniao' || S.view === 'inicio') render(); }
      if (TV.sessoes && TV.sessoes.length && (S.view === 'reuniao' || S.view === 'reucam') && typeof reuVe === 'function') tvLeAqui(cod);
      else vsFecha();   // ninguém olhando: o vídeo fecha (o PC para de filmar)
      if (est === 'esperando') return;
      if (est !== 'ligada') { tvPara(); if (TV.estado === 'testando') tvMuda({ estado: 'terminado' }); return; }
      if (TV.estado !== 'testando') tvMuda({ estado: 'testando' });
      tvLeMensagens(cod);
      return tvPede('GET', TV_DOC() + '/salas/' + cod + '/ordens?pageSize=300').then(function (j) {
        var todas = ((j && j.documents) || []).map(function (x) { var o = {}; Object.keys(x.fields || {}).forEach(function (k) { o[k] = tvJs(x.fields[k]); }); o.id = x.name.split('/').pop(); o.sessao = tvSessao(o.id); return o; });
        var ords = todas.filter(function (o) { return !tvLido[o.id]; })
          .sort(function (a, b) { return String(a.criada || '') < String(b.criada || '') ? -1 : String(a.criada || '') > String(b.criada || '') ? 1 : a.id < b.id ? -1 : 1; });
        var vai = Promise.resolve();
        ords.forEach(function (o) {
          vai = vai.then(function () {
            if (cod !== TV.codigo || TV.estado !== 'testando') return;
            var feitas = Object.keys(tvLido).length;
            tvMuda({ passo: feitas + 1, total: Math.max(todas.length, o.faz === 'fim' && o.total ? o.total : 0), agora: tvTela() });
            TV_QUEM = o.sessao;   // o mouse e o balão dizem QUEM está mexendo
            return tvCumpre(o).then(function (res) {
              var fim = res.fim; delete res.fim; tvLido[o.id] = 1; res.id = o.id;
              return tvResponde(res).then(function () {
                if (fim) { tvPara(); tvMuda({ estado: 'terminado', difs: fim.difs, total: fim.total }); return tvPainel({ estado: 'terminada', passo: TV.passo, difs: TV.difs, total: TV.total }); }
                if (TV.estado === 'testando') return tvPainel({ passo: TV.passo, total: TV.total, agora: String(TV.agora).slice(0, 80) });
              });
            });
          });
        });
        return vai;
      });
    }).catch(function (e) {   // a sala acabou (parada há 1 h: a regra não deixa mais ler) — o celular fecha a mesa; outro erro: tenta na próxima ronda
      if (cod === TV.codigo && e && e.recusa && e.recusa.codigo === 403) { tvPara(); tvMuda({ estado: 'desligado', codigo: '' }); }
    }).then(function () { tvOcupado = false; });
  }
  // as câmeras: o documento "aqui" de cada um; a foto só é baixada quando mudou (em) — com o login do dono (a imagem precisa dele)
  // As fotos são DA SALA (ESBOCO 06/12 19:15: a câmera mostrava a foto da mesa anterior como se fosse ao vivo): guardadas pelo código;
  // sala nova = todas as velhas saem (e a memória delas é solta). Quem está na mesa sem o documento "aqui" fica com a câmera apagada.
  var TV_FOTOS = { cod: '', por: {} };
  function tvFotosDa(cod) {
    if (TV_FOTOS.cod !== cod) {
      Object.keys(TV_FOTOS.por).forEach(function (s) { if (TV_FOTOS.por[s].url) URL.revokeObjectURL(TV_FOTOS.por[s].url); });
      TV_FOTOS = { cod: cod, por: {} };
    }
    return TV_FOTOS.por;
  }
  function tvLeAqui(cod) {
    tvPede('GET', TV_DOC() + '/salas/' + cod + '/aqui?pageSize=20').then(function (j) {
      if (cod !== TV.codigo) return;
      var FOTOS = tvFotosDa(cod), com = {};
      vsGarante(cod, ((j && j.documents) || []).map(function (x) { return x.name.split('/').pop(); }).filter(function (s) { return TV_SESSOES.indexOf(s) >= 0; }));
      ((j && j.documents) || []).forEach(function (x) {
        var o = {}; Object.keys(x.fields || {}).forEach(function (k) { o[k] = tvJs(x.fields[k]); });
        var ses = x.name.split('/').pop(); if (TV_SESSOES.indexOf(ses) < 0) return;
        com[ses] = true;
        var v = { faz: o.faz || 'na mesa', tela: o.tela || '', ponteiro: { x: +o.x || 50, y: +o.y || 50 } }, ja = FOTOS[ses];
        if (ja && ja.em === o.em) { v.foto = ja.url; return reuVe(ses, v); }
        if (!o.foto || o.foto !== 'salas/' + cod + '/aqui/' + ses + '.jpg') return reuVe(ses, v);
        relConta().then(function (c) {
          return fetch('https://firebasestorage.googleapis.com/v0/b/' + CANAL.nuvem.balde + '/o/' + encodeURIComponent(o.foto) + '?alt=media', { headers: { Authorization: 'Firebase ' + c.tok } });
        }).then(function (r) { if (!r.ok) throw new Error('foto'); return r.blob(); }).then(function (b) {
          if (cod !== TV.codigo) return;   // a sala trocou enquanto a foto vinha: ela é da sala velha
          if (ja && ja.url) URL.revokeObjectURL(ja.url);
          FOTOS[ses] = { em: o.em, url: URL.createObjectURL(b) }; v.foto = FOTOS[ses].url; reuVe(ses, v);
        }).catch(function () { reuVe(ses, v); });
      });
      // na mesa, mas sem o "aqui" nesta sala: câmera apagada (nunca a foto de antes)
      (TV.sessoes || []).forEach(function (ses) {
        if (com[ses]) return;
        if (FOTOS[ses]) { URL.revokeObjectURL(FOTOS[ses].url); delete FOTOS[ses]; }
        reuVe(ses, { faz: 'na mesa' });
      });
    }).catch(function () {});
  }
  function tvAnda() { if (!tvVez) tvVez = setInterval(tvRonda, 2000); }
  // A CONVERSA DO LABORATÓRIO, refeita do zero (dono 04/12 02:01: "refazer esse chat, tá muito bugado"). UM componente, DOIS estados:
  //   FECHADA: só o botão redondo no canto (a bolinha avisa mensagem nova); a tela fica livre — nada tampa, a navegação é normal.
  //   ABERTA: um painel de baixo com a conversa TODA e a caixa dentro dele: abre sempre na última mensagem, recebe ao vivo e desce
  //   sozinho, sobe com o teclado (visualViewport); abre uma vez só (é o mesmo painel). Fechar: o ⌄ do painel, Esc ou tocar fora.
  // As mensagens: salas/{código}/mensagens {de 'dono'|'claude', sessao, texto ≤ 500, em}; o app lê TODAS (as suas e as das sessões)
  // a cada ronda e desenha a partir da lista da nuvem — uma fonte só, nada de cópia local que se perde.
  var TV_MSG = [];
  // a conversa da MESA é o componente único (src/nucleo/conversa.js): aqui só o que é dela — com quem fala e para onde vai
  var TV_CV = null;
  function tvConversa() {
    if (TV.estado !== 'testando') { if (TV_CV) { TV_CV.remove(); TV_CV = null; } return; }
    if (!TV_CV) TV_CV = cvCria({ id: 'tvConversa', ph: 'Fale com o Claude', vazio: 'Escreva para o Claude: ele lê enquanto está na sala.',
      quem: function (m) { return m.de === 'dono' ? '' : tvRatoNomeDe(m.sessao); },
      rosto: function (m) { return m.sessao === 'ARGUS' ? 'img/stella/argus.jpg' : ''; },
      fala: function (m) { return typeof reuFala === 'function' && reuFala(m ? m.sessao : null, m && m.texto); },   // a resposta no balão da câmera de quem falou
      nomes: function () { return ['Claude', 'Argus', 'Esboço'].concat(TV_SESSOES); },
      envia: function (t) {
        var m = { de: 'dono', texto: t, em: new Date().toISOString(), indo: 1 }; TV_MSG.push(m); tvLista();
        tvPede('POST', TV_DOC() + '/salas/' + TV.codigo + '/mensagens', { fields: tvCampos({ de: 'dono', texto: t, em: m.em }) })
          .then(function () { delete m.indo; tvLista(); }, function () { delete m.indo; m.erro = 1; tvLista(); });
      } });
    if (typeof reuPip === 'function') reuPip();   // a Reunião é o único lugar que decide a doca (a conversa pode nascer depois do último desenho)
    tvLista();
  }
  function tvAbreConversa(sim) { if (TV_CV) TV_CV.abre(sim); }
  function tvLista() { if (TV_CV) TV_CV.desenha(TV_MSG); }
  function tvLeMensagens(cod) { // a lista inteira da nuvem é a verdade (as do dono e as de todas as sessões, por hora)
    return tvPede('GET', TV_DOC() + '/salas/' + cod + '/mensagens?pageSize=300&orderBy=em').then(function (j) {
      var L = ((j && j.documents) || []).map(function (x) { var o = {}; Object.keys(x.fields || {}).forEach(function (k) { o[k] = tvJs(x.fields[k]); }); return o; });
      var indo = TV_MSG.filter(function (m) { return m.indo || m.erro; }).filter(function (m) { return !L.some(function (x) { return x.de === m.de && x.em === m.em; }); });
      var novo = L.concat(indo);
      if (novo.length !== TV_MSG.length || JSON.stringify(novo.map(function (m) { return m.em + m.texto; })) !== JSON.stringify(TV_MSG.map(function (m) { return m.em + m.texto; }))) { TV_MSG = novo; tvLista(); }
    }).catch(function () {});
  }
  function tvPara() { if (tvVez) { clearInterval(tvVez); tvVez = null; } }
  function tvNovaSala(chama) {
    var velho = TV.codigo, cod = tvCodigo(), vence = Date.now() + 55 * 60000;
    tvPara(); tvLido = {}; tvApaga(velho); // "Novo código" apaga a sala velha: o código antigo morre na hora
    tvMuda({ estado: 'esperando', codigo: cod, vence: vence, passo: 0, total: 0, agora: '', difs: 0, erro: '' });
    return tvCriaSala(cod).then(function (x) { tvAvisaArgus(cod, vence, chama); return tvAnda(x); }, function (e) {
      var m = relMotivo(e, 'o código não nasceu');
      if (cod === TV.codigo) tvMuda({ estado: 'desligado', codigo: '', erro: m });
      lfToast(m, 'erro');
    });
  }
  // STELLA PASSO 3 (dono 05/12 12:00, work/esbocos/stella-passo3/): ao ligar o laboratório, o app avisa o ARGUS — o vigia que mora
  // no PC e nunca dorme — pela caixa de pedidos da Stella (stellaPedidos, o mesmo caminho da tela Vozes), com o código e a hora em que
  // a sala vence; ele entra sozinho como ARGUS e responde na hora. O código só vai ao pedido (lido pelo crachá do Argus e pelo dono).
  // Sem o login da nuvem do app, nada muda: o laboratório segue como antes; só o Argus não entra sozinho.
  function tvAvisaArgus(cod, vence, chama) {
    if (!S.nuvem || !S.nuvem.rt || typeof nvToken !== 'function') return Promise.resolve(false);
    var id = 'sala' + Date.now() + Math.floor(Math.random() * 1e6), nome = 'projects/' + CANAL.nuvem.p + '/databases/(default)/documents/stellaPedidos/' + id;
    var f = { para: { stringValue: 'argus' }, de: { stringValue: 'dono' }, acao: { stringValue: 'sala_entra' }, ordem: { stringValue: 'o laboratório ligou: entre na sala' },
      estado: { stringValue: 'novo' }, dados: { mapValue: { fields: { codigo: { stringValue: cod }, vence: { timestampValue: new Date(vence).toISOString() }, chama: { arrayValue: { values: (chama || []).map(function (s) { return { stringValue: s }; }) } } } } } };   // chama: as sessões que o Argus acorda com uma mensagem (Mesa, dono 05/12 18:31)
    return nvToken().then(function (t) {
      return fetch(nvDb().replace(/\/$/, '') + ':commit', { method: 'POST', headers: { 'Content-Type': 'application/json', Authorization: 'Bearer ' + t },
        body: JSON.stringify({ writes: [{ update: { name: nome, fields: f }, currentDocument: { exists: false }, updateTransforms: [{ fieldPath: 'quando', setToServerValue: 'REQUEST_TIME' }] }] }) });
    }).then(function (r) { return !!(r && r.ok); }, function () { return false; });
  }
  function tvCopiaVelho(txt) { // o jeito antigo (WebView sem a área de transferência nova)
    try { var c = document.createElement('textarea'); c.value = txt; c.setAttribute('readonly', ''); c.style.position = 'fixed'; c.style.opacity = '0'; document.body.appendChild(c); c.select(); var r = document.execCommand('copy'); c.remove(); return r; } catch (e) { return false; }
  }
  document.addEventListener('DOMContentLoaded', function () {
    if (!tvLigado()) return;
    ACT.tvTeste = function () { if (TV.estado !== 'sessao' && (TV.estado === 'desligado' || TV.estado === 'terminado')) tvNovaSala(); tvJanela(); };
    ACT.tvNovo = function () { tvNovaSala(); };
    // a ferramenta interna da sessão (sem tela): entrar, entrar na sincronização e sair
    // A CÂMERA DE CADA UM NA REUNIÃO (Mesa parte 3, contrato em work/esbocos/mesa-compartilhada/CAMERA.md): o aparelho de uma sessão
    // (o do Argus, as mãos) publica ONDE ESTÁ — a tela, o que faz, o ponteiro (x, y em % da tela) e a foto — num documento SÓ DELE,
    // salas/{código}/aqui/{SESSÃO}, sobrescrito a cada vez (nada se acumula); a foto em salas/{código}/aqui/{SESSÃO}.jpg (≤ 200 KB).
    function tvAqui(o) {
      var ses = S.nuvem.equipe, cod = TV.codigo;
      if (!ses || !cod || TV_SESSOES.indexOf(ses) < 0) return Promise.reject(new Error('fora da mesa'));
      var x = Math.max(0, Math.min(100, +o.x || 50)), y = Math.max(0, Math.min(100, +o.y || 50)), cam = 'salas/' + cod + '/aqui/' + ses;
      return nvToken().then(function (tok) {
        var foto = !o.jpg ? Promise.resolve('') : (function () {
          var bin = atob(String(o.jpg)), u = new Uint8Array(bin.length); for (var i = 0; i < bin.length; i++) u[i] = bin.charCodeAt(i);
          if (u.length > 200 * 1024) return Promise.reject(new Error('foto grande demais'));
          var f = 'lfaqui' + Date.now(), corpo = new Blob(['--' + f + '\r\nContent-Type: application/json; charset=utf-8\r\n\r\n' + JSON.stringify({ name: cam + '.jpg', contentType: 'image/jpeg' }) +
            '\r\n--' + f + '\r\nContent-Type: image/jpeg\r\n\r\n', u, '\r\n--' + f + '--']);
          return fetch('https://firebasestorage.googleapis.com/v0/b/' + CANAL.nuvem.balde + '/o?name=' + encodeURIComponent(cam + '.jpg'), {
            method: 'POST', headers: { 'Content-Type': 'multipart/related; boundary=' + f, 'X-Goog-Upload-Protocol': 'multipart', Authorization: 'Firebase ' + tok }, body: corpo })
            .then(relResposta).then(function () { return cam + '.jpg'; });
        })();
        return foto.then(function (f) {
          var campos = { sessao: ses, tela: String(tvTela()).slice(0, 80), faz: String(o.faz || '').slice(0, 80), x: x, y: y, foto: f, em: Date.now() };
          return fetch(TV_URL + TV_DOC() + '/' + cam, { method: 'PATCH', headers: { 'Content-Type': 'application/json', Authorization: 'Bearer ' + tok }, body: JSON.stringify({ fields: tvCampos(campos) }) }).then(relResposta);
        });
      });
    }
    tvVolta();   // reiniciou com uma mesa aberta: volta para ela (dono 22:06)
    window.__lfMesa = { entra: tvSessaoEntra, sincroniza: function () { return ACT.syncentra(); }, aqui: tvAqui,
      sai: function () { S.nuvem.rt = ''; S.nuvem.equipe = ''; saveSoon(); tvMuda({ estado: 'desligado', quem: '', erro: '' }); } };
    // COPIAR PARA O CLAUDE (dono 03/12 21:43–21:45): a MENSAGEM pronta vai para a área de transferência — o pedido de conexão com o
    // código e até quando ele vale; o dono só cola na conversa com o Claude e envia
    ACT.tvCopia = function () {
      var txt = 'Claude, entra no Teste ao vivo do LaFouch Teste (v' + APP_BUILD + ') com o código ' + TV.codigo + '. Vale para todas as sessões.',
        ok = function () { lfToast('Copiado: cole para o Claude', 'ok'); };
      if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(txt).then(ok, function () { tvCopiaVelho(txt) ? ok() : lfToast('Não deu para copiar: anote o número', 'erro'); });
      else if (tvCopiaVelho(txt)) ok(); else lfToast('Não deu para copiar: anote o número', 'erro');
    };
    ACT.tvParar = function () { tvPara(); tvMuda({ estado: 'terminado' }); tvPainel({ estado: 'parada' }); }; // a sessão vê "parada" e para no passo em que está
    if (/#test/.test(location.hash)) { window.__tvEsboco = tvMuda; window.__tvFaz = TV_FAZ; window.__tvMsg = function (m) { TV_MSG.push(m); tvLista(); }; window.__tvAbre = tvAbreConversa; window.__tvRato = tvRatoVai; window.__tvAnda = tvAnda; } // provas e fotos: mostram cada estado sem a nuvem
  });
