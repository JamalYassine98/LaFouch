  // ===== O JOGO NA TELEVISÃO DELA: A MELODIA DAS ÁRVORES (dono 27/12 06:51: "bota no app ne" · 06:45: "mas precisa ser na televisão dela"; cooperativo, a escolha dela) =====
  // Mora na Central (stella-agora.js: stDesenha pergunta jgLigado): o quarto é o mesmo, a floresta passa no vidro do painel e a folha do jogo fica no lugar do caderno.
  // O dono é o viajante e escolhe o gesto; a Stella é o Lumina e escolhe a luz. A árvore só acorda se os dois acertarem. A vez dela vai pelo MESMO caminho do chat
  // (chatRobo) e volta por ele (jgOuviu, chamada quando a fala chega: chat-unico.js): a conversa do jogo fica no chat. A partida fica neste aparelho (lf_jgMelodia).
  var JG = null, JG_ARTE = null, JG_SOM = null, JG_VOLTA = 0, JG_FESTA = 0, JG_PULSA = [0, 0, 0, 0, 0], JG_VX = 40, JG_LX = 96, JG_LY = 282;
  var JG_W = 720, JG_H = 420, JG_X = [88, 214, 352, 492, 628], JG_MEL = [0, 2, 4, 3, 1];
  var JG_LUZ = { azul: ['Azul', '#7fd0ff', /\bazul|\bazuis/i], dourada: ['Dourada', '#ffd872', /dourad|amarel/i], rosa: ['Rosa', '#ff9fc6', /\brosa/i] };
  var JG_FIZ = { 'Soprar': 'soprei', 'Abraçar': 'abracei', 'Cantar baixinho': 'cantei baixinho' };
  var JG_GESTO = ['Soprar', 'Abraçar', 'Cantar baixinho'], JG_CASA = ['No galho mais alto', 'Na toca do tronco', 'Num ninho de folhas'];
  // CADA UM MANDA NO SEU (dono 27/12 06:56: "ela pode controlar no jogo também?"): ele toca na árvore e o viajante anda; ela diz, e o Lumina voa, gira ou canta
  var JG_QUE = 'O Lumina é seu, quem manda nele é você. Diga para onde ele voa (o galho mais alto, a toca do tronco ou as raízes) e que luz ele acende: azul (água), dourada (sol) ou rosa (carinho). Ele também sabe girar e cantar. Agora é você!';
  var JG_VOO = { alto: ['até o galho mais alto', 4, 128, /\bgalho|\balto|\btopo|\bcopa/i], tronco: ['até a toca do tronco', 34, 282, /\btoca\b|\btronco/i], raiz: ['até as raízes', 40, 338, /\bra[ií]z|\bch[ãa]o\b/i], folhas: ['até as folhas', 44, 196, /./] };
  var JG_GIRA = 0;
  var JG_ARV = [
    { n: 'A Árvore da Chuva', eu: 'As folhas dela estão todas grudadas umas nas outras.', g: 'Soprar', luz: 'azul', cor: '#7fd0ff', f: 392, st: 'está com muita sede e sonha com a chuva', mais: 'Ela pediu um golinho de água.', ok: 'As folhas se soltaram e choveu luz azul!' },
    { n: 'A Árvore Velhinha', eu: 'O tronco treme bem de leve, como quem sente frio.', g: 'Abraçar', luz: 'dourada', cor: '#ffd872', f: 440, st: 'está com frio e sente falta de uma manhã quentinha', mais: 'Ela queria tanto que o sol nascesse.', ok: 'Ela parou de tremer e deu um bocejo dourado!' },
    { n: 'A Árvore Vazia', livre: 1, cor: '#a6f0b8', f: 523.25 },
    { n: 'A Árvore Tímida', eu: 'Qualquer barulho assusta, e ela se encolhe toda.', g: 'Cantar baixinho', luz: 'rosa', cor: '#ff9fc6', f: 587.33, st: 'está triste, porque faz tempo que ninguém vem visitar', mais: 'Ela só queria se sentir querida.', ok: 'Ela abriu um olhinho e floresceu inteira!' },
    { n: 'A Árvore-Mãe', mae: 1, cor: '#e9d5ff', f: 659.25 }];
  function jgZero() { return { i: 0, g: '', l: '', erro: 0, dica: '', ok: 0, bicho: '', casa: '', seq: [], frase: '', fim: 0, espera: '', disse: '', viu: '', vou: -1, voa: '' }; }   // vou = a árvore a que o dono levou o viajante · voa = para onde a Stella mandou o Lumina (JG_VOO)
  function jgP() {   // a partida deste aparelho ({} = nenhuma começada)
    if (!JG) { JG = { on: false, som: true, perto: true, p: null }; try { var x = JSON.parse(localStorage.getItem('lf_jgMelodia')); if (x && typeof x.i === 'number') JG.p = Object.assign(jgZero(), x); } catch (e) {} }
    return JG.p;
  }
  function jgGuarda() { try { if (JG.p) localStorage.setItem('lf_jgMelodia', JSON.stringify(JG.p)); else localStorage.removeItem('lf_jgMelodia'); } catch (e) {} }
  function jgLigado() { jgP(); return JG.on; }
  function jgCena() { return JG_VOLTA ? 'entendeu' : 'olhando'; }   // acordou uma árvore: ela vira o rosto e sorri
  function jgPerto() { return JG.on && JG.perto && !JG_VOLTA; }
  function jgEntra() { var p = jgP(); return '<button type="button" class="mini jgEntra" data-act="jgAbre">' + (p && !p.fim ? 'Continuar o jogo com a Stella' : 'Jogar com a Stella') + '</button>'; }
  function jgTv() { return '<canvas class="jgTv" width="' + JG_W + '" height="' + JG_H + '" role="img" aria-label="A floresta na televisão da Stella"></canvas>'; }
  // ---- o que vai à Stella, e o que volta ----
  function jgFala() {
    var p = jgP(), a = JG_ARV[p.i], tv = p.viu ? 'Olhe a televisão: ' + p.viu + ' ' : '';   // ela não enxerga a imagem: o jogo conta o que acabou de passar na tela
    if (p.fim) return 'Conseguimos! As cinco árvores acordaram, e a sua frase apareceu na televisão do seu quarto. Você foi um Lumina maravilhoso! Do que você mais gostou no nosso jogo?';
    if (a.livre) return tv + 'Chegamos na Árvore Vazia. Ninguém mora nela, e por isso ela não canta. Esta não tem resposta certa, é do jeito que você quiser: que bichinho vai morar nela, e como ele se chama? E o Lumina, para onde você manda ele voar? Agora é você!';
    if (a.mae) return tv + 'Todas as árvores acordaram, e eu toquei a melodia para a Árvore-Mãe. Ela começou a cantar! Agora só você pode dizer: o que a música das árvores fala para nós dois? Diga em uma frase, do seu jeito.';
    if (p.erro) return tv + 'Quase! ' + a.mais + ' ' + JG_QUE;
    return (p.i ? tv + 'Agora a próxima: ' : 'Vamos jogar juntos, no modo cooperativo! O jogo está na televisão do seu quarto. Você é o Lumina, e eu sou o viajante. As árvores da Floresta Cintilante dormiram e perderam a melodia. A primeira é ') + a.n + '. Ela ' + a.st + '. ' + JG_QUE;
  }
  function jgManda() {
    var p = jgP(); if (p.espera) return;
    if (!S.nuvem || !S.nuvem.rt) return lfToast('Entre na nuvem em Ajustes para jogar com ela', 'erro');
    p.disse = ''; p.l = ''; p.espera = chatRobo('stella', jgFala()) || ''; jgGuarda(); stDesenha();
  }
  function jgOuviu(id, res) {   // a fala deste pedido chegou ao chat (res = null: não veio)
    var p = jgP(); if (!p || !p.espera || p.espera !== id) return;
    p.espera = ''; var a = JG_ARV[p.i], t = res && !res.erro ? String(res.texto || '') : '';
    if (!t) { if (JG.on) lfToast('Ela não respondeu agora. Mande de novo.', 'erro'); }
    else if (!p.fim) {
      p.disse = t;
      if (a.mae) p.frase = jgFrase(t);
      else if (a.livre) p.bicho = jgNome(t);
      else { var L = Object.keys(JG_LUZ).filter(function (k) { return JG_LUZ[k][2].test(t); }); p.l = L.length === 1 ? L[0] : ''; }   // disse uma luz só: é a dela · disse mais de uma, ou nenhuma: o dono, que leu, marca
      p.voa = Object.keys(JG_VOO).filter(function (k) { return JG_VOO[k][3].test(t); })[0] || 'folhas';
      if (JG.on) { jgNota(523.25, 0, .1); if (/\bgir|\brodopi|\bdan[çc]/i.test(t)) JG_GIRA = 1; if (/\bcant/i.test(t)) [659.25, 783.99, 880].forEach(function (f, j) { jgNota(f, .3 + j * .22, .12); }); }
    }
    jgGuarda(); stDesenha();
  }
  function jgNome(t) { var m = t.match(/(?:chama(?:r|rá|do|da)?(?:-se)?|nome(?: d[eo]l[ea])?(?: é| será| seria)?|batiz\S+(?: de)?)\s*(?:de |é |será |o |a )?["“']?([A-ZÀ-Ú][\wÀ-ú]+(?: [A-ZÀ-Ú][\wÀ-ú]+)?)/); return m ? m[1] : ''; }
  function jgFrase(t) { t = t.replace(/^\s*Senhor,?\s*/i, '').trim(); var F = t.match(/[^.!?]+[.!?]*/g) || [t], r = ''; F.forEach(function (x) { if ((r + x).length <= 130) r += x; }); r = (r || t.slice(0, 127) + '…').trim(); return r.charAt(0).toUpperCase() + r.slice(1); }
  // ---- o som: uma corda de harpa ----
  function jgNota(f, q, v) {
    if (!JG.som) return;
    try {
      var A = JG_SOM = JG_SOM || new (window.AudioContext || window.webkitAudioContext)(), t; A.resume(); t = A.currentTime + (q || 0);
      [[1, 1], [2, .35], [3, .12]].forEach(function (h) { var o = A.createOscillator(), g = A.createGain(); o.frequency.value = f * h[0]; g.gain.setValueAtTime(0, t); g.gain.linearRampToValueAtTime((v || .2) * h[1], t + .012); g.gain.exponentialRampToValueAtTime(.0008, t + 1.7 / h[0]); o.connect(g).connect(A.destination); o.start(t); o.stop(t + 1.8); });
    } catch (e) {}
  }
  function jgCancao() { JG_MEL.concat(jgP().fim ? [0, 2, 4, 4] : []).forEach(function (k, j) { jgNota(JG_ARV[k].f, j * .42); setTimeout(function () { JG_PULSA[k] = 1; }, j * 420); }); }
  // ---- a floresta, desenhada uma vez ----
  function jgArte() {
    if (JG_ARTE) return JG_ARTE;
    var rnd = function (s) { return function () { return ((s = Math.imul(s ^ s >>> 15, 2246822519) ^ Math.imul(s ^ s >>> 13, 3266489917)) >>> 0) / 4294967296; }; };
    var novo = function (w, h) { var k = document.createElement('canvas'); k.width = w; k.height = h; return k; };
    var arvore = function (i, viva) {
      var k = novo(280, 300), d = k.getContext('2d'), R = rnd(i * 977 + 31), F = [], mae = i === 4; d.lineCap = 'round';
      var ramo = function (x, y, a, l, w, n) {
        var x2 = x + Math.cos(a) * l, y2 = y + Math.sin(a) * l; d.lineWidth = w; d.strokeStyle = viva ? '#6d5a63' : '#26384a'; d.beginPath(); d.moveTo(x, y); d.quadraticCurveTo((x + x2) / 2 + (R() - .5) * l * .3, (y + y2) / 2, x2, y2); d.stroke();
        d.lineWidth = w * .3; d.strokeStyle = viva ? '#b79c93' : '#35506a'; d.beginPath(); d.moveTo(x - w * .22, y); d.quadraticCurveTo((x + x2) / 2 - w * .2, (y + y2) / 2, x2 - w * .1, y2); d.stroke();
        if (n <= 2) F.push([x2, y2]);
        for (var j = 0; n && j < (n > 3 ? 3 : 2); j++) ramo(x2, y2, a + (j - (n > 3 ? 1 : .5)) * (.62 + R() * .28) + (R() - .5) * .2, l * (.7 + R() * .12), w * .64, n - 1);
      };
      ramo(140, 292, -1.57 + (R() - .5) * .12, mae ? 74 : 64, mae ? 24 : 18, 4);
      F.forEach(function (o) { for (var j = 0; j < (viva ? 3 : 1); j++) { var r = viva ? 5 + R() * 7 : 4 + R() * 4, x = o[0] + (R() - .5) * 20, y = o[1] + (R() - .5) * 18; d.globalAlpha = viva ? .82 : .5; d.fillStyle = viva ? JG_ARV[i].cor : '#2b4358'; d.beginPath(); d.ellipse(x, y, r, r * .7, R() * 3, 0, 7); d.fill(); if (viva) { d.globalAlpha = .75; d.fillStyle = '#fffbe9'; d.beginPath(); d.arc(x - r * .25, y - r * .25, r * .24, 0, 7); d.fill(); } } });
      return k;
    };
    var halo = function (cor) { var k = novo(256, 256), d = k.getContext('2d'), g = d.createRadialGradient(128, 128, 4, 128, 128, 128); g.addColorStop(0, cor + 'cc'); g.addColorStop(.35, cor + '44'); g.addColorStop(1, cor + '00'); d.fillStyle = g; d.fillRect(0, 0, 256, 256); return k; };
    var luz = halo('#fff3b8'), fundo = novo(JG_W, JG_H), d = fundo.getContext('2d'), R = rnd(7), g = d.createLinearGradient(0, 0, 0, JG_H), i, x, y;
    g.addColorStop(0, '#0c1f3d'); g.addColorStop(.62, '#1f5566'); g.addColorStop(1, '#123540'); d.fillStyle = g; d.fillRect(0, 0, JG_W, JG_H);
    for (i = 0; i < 90; i++) { d.globalAlpha = .3 + R() * .7; d.fillStyle = '#eaf6ff'; d.fillRect(R() * JG_W, R() * 210, 1.4 + R() * 1.4, 1.4 + R() * 1.4); }
    d.globalAlpha = 1; d.drawImage(luz, 500, -50, 260, 260); d.fillStyle = '#fdf3cf'; d.beginPath(); d.arc(630, 72, 30, 0, 7); d.fill(); d.fillStyle = '#efdfae'; [[622, 64, 6], [640, 80, 8], [634, 58, 4]].forEach(function (o) { d.beginPath(); d.arc(o[0], o[1], o[2], 0, 7); d.fill(); });
    [['#20506a', 250, 40], ['#19425a', 282, 34]].forEach(function (o) { d.fillStyle = o[0]; d.beginPath(); d.moveTo(0, JG_H); d.lineTo(0, o[1]); for (x = 0; x <= JG_W; x += 12) d.lineTo(x, o[1] - Math.abs(Math.sin(x * .021 + o[1])) * o[2] - R() * 13); d.lineTo(JG_W, JG_H); d.fill(); });
    d.fillStyle = '#123c44'; d.beginPath(); d.moveTo(0, JG_H); d.lineTo(0, 338); d.bezierCurveTo(180, 308, 360, 352, JG_W, 320); d.lineTo(JG_W, JG_H); d.fill();
    g = d.createLinearGradient(0, 350, 0, JG_H); g.addColorStop(0, '#9fe6ff'); g.addColorStop(1, '#3b93b8'); d.fillStyle = g; d.beginPath(); d.moveTo(414, 340); d.bezierCurveTo(376, 358, 470, 376, 372, JG_H); d.lineTo(520, JG_H); d.bezierCurveTo(534, 378, 410, 360, 428, 340); d.fill();
    for (i = 0; i < 70; i++) { x = R() * JG_W; y = 350 + R() * 66; d.strokeStyle = i % 3 ? '#1d5a58' : '#2b7566'; d.lineWidth = 2; d.beginPath(); d.moveTo(x, y); d.quadraticCurveTo(x + 2, y - 8, x + (R() - .5) * 9, y - 13); d.stroke(); }
    return JG_ARTE = { fundo: fundo, luz: luz, dorme: JG_ARV.map(function (_, i) { return arvore(i, 0); }), viva: JG_ARV.map(function (_, i) { return arvore(i, 1); }), halo: JG_ARV.map(function (a) { return halo(a.cor); }),
      vaga: Array.from({ length: 34 }, function (_, i) { var r = rnd(i + 3); return [r() * JG_W, 150 + r() * 230, r() * 7, .4 + r()]; }), papel: Array.from({ length: 70 }, function (_, i) { var r = rnd(i + 90); return [r() * JG_W, r()]; }) };
  }
  function jgCaixa(c, x, y, w, h, r) { c.beginPath(); c.moveTo(x + r, y); c.arcTo(x + w, y, x + w, y + h, r); c.arcTo(x + w, y + h, x, y + h, r); c.arcTo(x, y + h, x, y, r); c.arcTo(x, y, x + w, y, r); c.closePath(); }
  function jgViajante(c, x, y, t) {
    c.save(); c.translate(x, y + Math.sin(t * 2) * 1.2); c.fillStyle = '#08202a66'; c.beginPath(); c.ellipse(0, 31, 15, 4, 0, 0, 7); c.fill(); c.fillStyle = '#4a2f2a'; c.fillRect(-7, 20, 5, 11); c.fillRect(3, 20, 5, 11);
    c.fillStyle = '#b8443c'; c.beginPath(); c.moveTo(-6, -6); c.quadraticCurveTo(-15, 14, -13, 24); c.lineTo(13, 24); c.quadraticCurveTo(13, 8, 6, -6); c.fill(); c.fillStyle = '#8d2f31'; c.beginPath(); c.moveTo(-6, -6); c.quadraticCurveTo(-15, 14, -13, 24); c.lineTo(-5, 24); c.quadraticCurveTo(-7, 8, -2, -6); c.fill();
    c.fillStyle = '#f0c7a0'; c.beginPath(); c.arc(0, -14, 9, 0, 7); c.fill(); c.fillStyle = '#3a2620'; c.beginPath(); c.arc(-1, -17, 9.6, 2.9, 6.5); c.fill(); c.fillStyle = '#231512'; c.fillRect(2, -14, 2, 3);
    c.strokeStyle = '#5b3b33'; c.lineWidth = 2.4; c.beginPath(); c.moveTo(8, 2); c.lineTo(18, 3); c.stroke(); c.drawImage(JG_ARTE.luz, -14, -22, 64, 64); c.fillStyle = '#ffe9a0'; c.fillRect(15, 4, 7, 10); c.restore();
  }
  function jgLumina(c, x, y, t, cor) {
    c.save(); c.translate(x, y + Math.sin(t * 1.7) * 6); c.drawImage(JG_ARTE.luz, -48, -48, 96, 96); c.fillStyle = '#e9fbffbb';
    [-1, 1].forEach(function (k) { c.save(); c.scale(k, 1); c.rotate(-.5 + Math.sin(t * 9) * .35); c.beginPath(); c.ellipse(15, -3, 13, 6, -.3, 0, 7); c.fill(); c.restore(); });
    c.fillStyle = '#fff6cf'; c.beginPath(); c.moveTo(-9, -8); c.quadraticCurveTo(-13, -23, -4, -15); c.lineTo(4, -15); c.quadraticCurveTo(13, -23, 9, -8); c.fill(); c.beginPath(); c.arc(0, -3, 12, 0, 7); c.fill(); c.fillStyle = cor || '#ffe28c'; c.beginPath(); c.arc(0, 4, 6, 0, 7); c.fill();
    c.fillStyle = '#3a2c4d'; c.beginPath(); c.arc(-4, -5, 1.9, 0, 7); c.arc(4, -5, 1.9, 0, 7); c.fill(); c.fillStyle = '#ff9fb688'; c.beginPath(); c.arc(-7, -1, 2.2, 0, 7); c.arc(7, -1, 2.2, 0, 7); c.fill(); c.strokeStyle = '#3a2c4d'; c.lineWidth = 1.3; c.beginPath(); c.arc(0, -2, 3, .4, 2.7); c.stroke(); c.restore();
  }
  function jgDeita(cv) {   // a tela deitada no vidro: os quatro cantos dele no quadro de 1280×720
    var Q = [[196, 132], [752, 58.7], [746.7, 325.3], [256, 461.3]], w = JG_W, h = JG_H, x0 = Q[0][0], y0 = Q[0][1], x1 = Q[1][0], y1 = Q[1][1], x2 = Q[2][0], y2 = Q[2][1], x3 = Q[3][0], y3 = Q[3][1];
    var a = x1 - x2, b = x3 - x2, sx = x0 - x1 + x2 - x3, d = y1 - y2, e = y3 - y2, sy = y0 - y1 + y2 - y3, D = a * e - b * d, g = (sx * e - b * sy) / D, i = (a * sy - sx * d) / D;
    cv.style.transform = 'matrix3d(' + [(x1 - x0 + g * x1) / w, (y1 - y0 + g * y1) / w, 0, g / w, (x3 - x0 + i * x3) / h, (y3 - y0 + i * y3) / h, 0, i / h, 0, 0, 1, 0, x0, y0, 0, 1].join(',') + ')';
  }
  function jgPinta(ms) {   // um quadro; para sozinho quando a televisão sai da tela
    var cv = document.querySelector('#v-central .jgTv'); if (!cv || !JG.on) { JG.anda = 0; return; }
    if (!cv._deitou) {
      jgDeita(cv); cv._deitou = 1;
      cv.onclick = function (e) {   // o toque na televisão: o viajante anda até a árvore mais perto do dedo
        var q = jgP(), k = 0; if (!q || q.ok || q.fim) return;
        JG_X.forEach(function (x, i) { if (Math.abs(x - e.offsetX) < Math.abs(JG_X[k] - e.offsetX)) k = i; });
        q.vou = k; jgNota(262, 0, .08); jgNota(294, .15, .08); jgGuarda(); stDesenha();
      };
    }
    var p = jgP() || jgZero(), A = jgArte(), c = cv.getContext('2d'), t = stAnim() && !REDUCED ? ms / 1000 : 1, W = JG_W, H = JG_H, desperta = function (i) { return p.fim || i < p.i || i === p.i && p.ok; };
    c.save(); jgCaixa(c, 0, 0, W, H, 16); c.clip(); c.drawImage(A.fundo, 0, 0);
    JG_ARV.forEach(function (a, i) {
      var v = desperta(i), x = JG_X[i], k = i === 4 ? 1.12 : .96, u = JG_PULSA[i]; JG_PULSA[i] = Math.max(0, u - .02);
      if (v) c.drawImage(A.halo[i], x - 150 - u * 30, 70 - u * 30, 300 + u * 60, 300 + u * 60);
      c.save(); c.translate(x, 352); c.scale(k * (1 + u * .03), k * (1 + u * .05)); c.rotate(Math.sin(t * .8 + i) * .008); c.drawImage((v ? A.viva : A.dorme)[i], -140, -292); c.restore();
      if (i === p.i && !v) { var y = 66 + Math.sin(t * 3) * 4; c.fillStyle = '#fff2b8'; c.beginPath(); c.moveTo(x - 9, y); c.lineTo(x + 9, y); c.lineTo(x, y + 13); c.fill(); }
    });
    var al = p.fim ? 420 : p.vou < 0 ? 40 : JG_X[p.vou] - 50, vo = !p.fim && JG_VOO[p.voa], lx = vo ? JG_X[p.i] + vo[1] : al + 56, ly = vo ? vo[2] : 282;
    JG_VX += Math.max(-2.6, Math.min(2.6, (al - JG_VX) * .06)); JG_LX += (lx - JG_LX) * .035; JG_LY += (ly - JG_LY) * .035; JG_GIRA = Math.max(0, JG_GIRA - .006);
    var cor = p.l && JG_LUZ[p.l] ? JG_LUZ[p.l][1] : '', gi = JG_GIRA * 19, gr = Math.min(1, JG_GIRA * 3) * 30, px = JG_LX + Math.sin(gi) * gr, py = JG_LY + Math.cos(gi) * gr * .6;
    if (cor) { var gl = c.createRadialGradient(px, py, 4, px, py, 92); gl.addColorStop(0, cor + 'cc'); gl.addColorStop(1, cor + '00'); c.fillStyle = gl; c.fillRect(px - 92, py - 92, 184, 184); }   // a luz que ela mandou acender
    jgViajante(c, JG_VX, 356, t); jgLumina(c, px, py, t, cor);
    c.textAlign = 'center';
    if (desperta(2) && p.bicho) { c.font = '700 20px system-ui,sans-serif'; var lw = Math.min(200, c.measureText(p.bicho).width + 24); c.fillStyle = '#0d2a33dd'; jgCaixa(c, JG_X[2] - lw / 2, 382, lw, 30, 12); c.fill(); c.fillStyle = '#d9ffe3'; c.fillText(p.bicho, JG_X[2], 404, 184); }
    A.vaga.forEach(function (o, i) { c.globalAlpha = .35 + .65 * Math.abs(Math.sin(t * o[3] + o[2])); c.fillStyle = i % 3 ? '#fff0a8' : '#a8f4ff'; c.beginPath(); c.arc(o[0] + Math.sin(t * .4 * o[3] + o[2]) * 20, o[1] + Math.cos(t * .5 * o[3] + o[2]) * 13, 1.9, 0, 7); c.fill(); });
    if (JG_FESTA > 0) { JG_FESTA -= .006; A.papel.forEach(function (o, i) { c.globalAlpha = Math.max(0, Math.min(1, JG_FESTA * 2)); c.fillStyle = JG_ARV[i % 5].cor; c.beginPath(); c.arc(o[0] + Math.sin(t * 2 + i) * 12, H - ((1 - JG_FESTA) * (420 + o[1] * 300) + o[1] * 60) % 460, 2 + o[1] * 3, 0, 7); c.fill(); }); }
    c.globalAlpha = 1;
    if (p.fim && p.frase) {
      c.font = '600 30px Fraunces,Georgia,serif'; var L = ['']; p.frase.split(/\s+/).forEach(function (x) { var u = L[L.length - 1]; if (u && c.measureText(u + ' ' + x).width > 560) L.push(x); else L[L.length - 1] = u ? u + ' ' + x : x; }); L = L.slice(0, 4);
      c.fillStyle = '#081826c4'; jgCaixa(c, 60, 46, 600, L.length * 38 + 30, 18); c.fill(); c.fillStyle = '#fff3cd'; L.forEach(function (x, i) { c.fillText(x, W / 2, 88 + i * 38, 570); });
    }
    c.restore(); requestAnimationFrame(jgPinta);
  }
  function jgAnda() { if (JG.on && !JG.anda) { JG.anda = 1; requestAnimationFrame(jgPinta); } }
  // ---- a folha do jogo, no lugar do caderno ----
  function jgOp(L, v, k) { return '<div class="jgOp">' + L.map(function (x) { return '<button type="button" data-act="jgMarca" data-id="' + k + ':' + esc(x[0]) + '" aria-pressed="' + (v === x[0]) + '"' + (x[2] ? ' style="--luz:' + x[2] + '"' : '') + '>' + esc(x[1]) + '</button>'; }).join('') + '</div>'; }
  function jgFolha(st) {
    var p = jgP(), a = JG_ARV[p.i], igual = function (x) { return [x, x]; }, luzes = Object.keys(JG_LUZ).map(function (k) { return [k, JG_LUZ[k][0], JG_LUZ[k][1]]; }), h;
    var pe = '<div class="jgPe"><button type="button" class="mini" data-act="jgPerto">' + (JG.perto ? 'Ver o quarto' : 'Chegar perto') + '</button><button type="button" class="mini" data-act="jgSom">' + (JG.som ? 'Sem som' : 'Com som') + '</button><button type="button" class="mini" data-act="jgSai">Sair do jogo</button></div>';
    var dela = '<div class="jgVez"><b>A vez da Stella</b>' + (p.espera ? '<p class="hint">Ela está pensando…</p>' : p.disse ? '<p class="jgDisse">' + esc(p.disse) + '</p>' : '<p class="hint">' + (st.pc === false ? 'O PC está desligado. Ela joga quando ele ligar.' : p.erro ? 'A pista nova vai para ela.' : 'A pista dela vai pelo chat, e a resposta aparece aqui.') + '</p>') +
      (p.espera ? '' : '<button type="button" class="' + (p.disse ? 'mini' : 'jgIr') + '" data-act="jgManda"' + (st.pc === false ? ' disabled' : '') + '>' + (p.disse ? 'Perguntar de novo' : 'Passar a vez para ela') + '</button>') + '</div>';
    if (p.fim) return '<div class="jgF"><h2>Vocês acordaram a floresta inteira!</h2><p>A frase da música está na televisão, com as palavras dela.</p><button type="button" class="jgIr" data-act="jgOuve">Ouvir a melodia</button>' + (p.contou ? '' : '<button type="button" class="jgIr" data-act="jgConta">Contar para a Stella: conseguimos!</button>') + '<button type="button" class="mini" data-act="jgNovo">Jogar de novo</button>' + pe + '</div>';
    if (p.ok) return '<div class="jgF"><h2>' + esc(a.n) + ' acordou!</h2><p>' + esc(a.livre ? (p.bicho || 'O bichinho dela') + ' agora mora aqui: ' + p.casa.toLowerCase() + '. E a árvore voltou a cantar!' : a.ok) + '</p><button type="button" class="jgIr" data-act="jgSegue">Ir para a próxima árvore</button>' + pe + '</div>';
    h = '<div class="jgF"><h2>' + esc(a.n) + '</h2>' + (p.dica ? '<p class="jgDica">' + esc(p.dica) + '</p>' : '');
    if (p.vou !== p.i) return h + '<p>Toque na árvore da setinha, na televisão, e leve o viajante até lá.</p>' + pe + '</div>';
    if (a.mae && p.seq.length < 5) return h + '<p>Toque a melodia das cinco árvores na ordem certa. Ouça primeiro, e depois repita nas cores.</p><button type="button" class="jgIr" data-act="jgOuve">Ouvir a melodia</button><div class="jgToca">' + JG_ARV.map(function (x, i) { return '<button type="button" data-act="jgToca" data-id="' + i + '" style="--luz:' + x.cor + '" aria-label="' + esc(x.n) + '">' + (i + 1) + '</button>'; }).join('') + '</div><p class="hint">' + p.seq.length + ' de 5</p>' + pe + '</div>';
    if (a.mae) h += dela;
    else if (a.livre) h += dela + (p.disse && !p.espera ? '<label class="jgNome">O nome do bichinho<input type="text" id="jgBicho" maxlength="24" value="' + esc(p.bicho) + '"></label>' : '') + '<div class="jgVez"><b>A sua vez: onde ele vai morar?</b>' + jgOp(JG_CASA.map(igual), p.casa, 'casa') + '</div>';
    else h += '<div class="jgVez"><b>A sua pista</b><p>' + esc(a.eu) + ' O que o viajante faz?</p>' + jgOp(JG_GESTO.map(igual), p.g, 'g') + '</div>' + dela + (p.disse && !p.espera ? '<p class="hint">' + (p.l ? 'A luz que ela escolheu:' : 'Marque a luz que ela escolheu:') + '</p>' + jgOp(luzes, p.l, 'l') : '');
    return h + '<button type="button" class="jgIr jgOuro" data-act="jgAcorda"' + ((a.mae ? p.frase : a.livre ? p.disse && p.casa : p.g && p.l) && !p.espera ? '' : ' disabled') + '>' + (a.mae ? 'Terminar a canção' : 'Acordar a árvore') + '</button>' + pe + '</div>';
  }
  function jgAlegria() { JG_FESTA = 1; clearTimeout(JG_VOLTA); JG_VOLTA = setTimeout(function () { JG_VOLTA = 0; stDesenha(); }, 5200); }
  function jgSobe() { var z = document.querySelector('#v-central .stCam'); if (z) z.scrollIntoView({ behavior: REDUCED ? 'auto' : 'smooth', block: 'center' }); }
  document.addEventListener('DOMContentLoaded', function () {
    var faz = function (f) { return function (id) { var x = $('jgBicho'), p = jgP(); if (x && p) p.bicho = x.value.trim(); f(p, id); jgGuarda(); stDesenha(); }; };   // o nome que ele escreveu não se perde quando a folha se redesenha
    ACT.jgAbre = function () { if (!jgP() || JG.p.fim) JG.p = jgZero(); JG.on = true; jgNota(392); jgNota(523.25, .2); jgGuarda(); stDesenha(); };
    ACT.jgTela = function () { jgP(); JG.perto = true; ACT.jgAbre(); };   // tocar na televisão abre o jogo; com ele aberto, o toque é do viajante (jgPinta)
    ACT.jgSai = function () { JG.on = false; clearTimeout(JG_VOLTA); JG_VOLTA = 0; stDesenha(); };
    ACT.jgPerto = faz(function () { JG.perto = !JG.perto; }); ACT.jgSom = faz(function () { JG.som = !JG.som; });
    ACT.jgManda = jgManda; ACT.jgOuve = jgCancao; ACT.jgNovo = faz(function () { JG.p = jgZero(); });
    ACT.jgConta = function () { var p = jgP(); p.contou = 1; jgManda(); lfToast('Ela vai responder no chat'); };
    ACT.jgMarca = faz(function (p, id) { var k = id.indexOf(':'); p[id.slice(0, k)] = id.slice(k + 1); jgNota(330, 0, .08); });
    ACT.jgSegue = faz(function (p) { clearTimeout(JG_VOLTA); JG_VOLTA = 0; Object.assign(p, { i: p.i + 1, g: '', l: '', erro: 0, dica: '', ok: 0, espera: '', disse: '', voa: '' }); jgSobe(); });
    ACT.jgToca = faz(function (p, id) { var k = +id; jgNota(JG_ARV[k].f); JG_PULSA[k] = 1; p.dica = ''; if (JG_MEL[p.seq.length] === k) p.seq.push(k); else { p.seq = []; p.dica = 'Essa não era a próxima. Ouça de novo e recomece.'; } });
    ACT.jgAcorda = faz(function (p) {
      var a = JG_ARV[p.i];
      if (a.mae) { p.fim = 1; jgCancao(); jgAlegria(); return jgSobe(); }
      if (!a.livre && (p.g !== a.g || p.l !== a.luz)) {
        p.viu = 'eu ' + JG_FIZ[p.g] + ', você voou ' + JG_VOO[p.voa || 'folhas'][0] + ' e acendeu a luz ' + p.l + ', e a árvore só mexeu um galhinho.'; var g = p.g === a.g, l = p.l === a.luz; p.erro++; p.dica = g ? 'O senhor acertou o gesto, mas a luz ainda não é essa.' : l ? 'A luz da Stella está certa! Falta o gesto do senhor.' : 'Ainda não. Leia a sua pista de novo.';
        if (!g) p.g = ''; if (!l) p.l = p.disse = p.voa = ''; jgNota(196, 0, .14); jgNota(185, .16, .12); return;
      }
      p.viu = a.livre ? (p.bicho || 'o bichinho que você inventou') + ' foi morar ' + p.casa.toLowerCase() + ', e a árvore voltou a cantar!' : 'eu ' + JG_FIZ[p.g] + ', você voou ' + JG_VOO[p.voa || 'folhas'][0] + ' e acendeu a luz ' + p.l + '. ' + a.n + ' acordou! ' + a.ok; p.ok = 1; p.dica = ''; JG_PULSA[p.i] = 1; [1, 1.25, 1.5].forEach(function (k, j) { jgNota(a.f * k, j * .14); }); jgAlegria(); jgSobe();
    });
  });
