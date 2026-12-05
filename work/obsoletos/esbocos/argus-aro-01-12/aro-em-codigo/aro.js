/* O aro do Argus — desenhado em código, por cima do vídeo do rosto (que vem SEM aro).
   Um lugar só: ARO.desenha(ctx, estado, t, opc). estado = um dos nomes de COMPORTAMENTOS.
   O aro é parte do corpo: reage ao que o Argus está fazendo, não gira à toa.
   Cores pela regra do app: azul-gelo = o Argus em ordem · âmbar = atenção · vermelho = problema.
   "reduzir movimento": opc.reduzir = true → posição de descanso, só o brilho muda. */
(function (G) {
  var N = 8;                                   // um olho por parte do sistema
  var NOMES = ['App', 'Site', 'Nuvem', 'Dados', 'Backup', 'Segurança', 'Velocidade', 'Prazos'];
  var GELO = [170, 215, 255], AMBAR = [244, 178, 74], VERM = [235, 87, 87];
  var DESCANSO = Math.PI / 2;                  // olho 0 de frente, no meio

  function ease(x) { x = Math.max(0, Math.min(1, x)); return x < .5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2; }
  function rgba(c, a) { return 'rgba(' + c[0] + ',' + c[1] + ',' + c[2] + ',' + a.toFixed(3) + ')'; }
  function mix(a, b, k) { return [0, 1, 2].map(function (i) { return Math.round(a[i] + (b[i] - a[i]) * k); }); }

  /* Cada comportamento devolve a "pose" do aro num instante u (0..1) da cena de D segundos:
     fase (giro), luz[i] (0..1 de cada olho), cor[i], olhar (para onde as pupilas olham),
     dy (acompanha a cabeça), incl (inclinação), brilho geral, rotulo (nome tocado). */
  function base() {
    var p = { fase: DESCANSO, luz: [], cor: [], olhar: [0, 0], dy: 0, incl: 0, brilho: 1, rotulo: null, pisca: [] };
    for (var i = 0; i < N; i++) { p.luz.push(.85); p.cor.push(GELO); p.pisca.push(0); }
    return p;
  }
  function respira(p, t) { p.brilho = .82 + .18 * Math.sin(t * 2 * Math.PI / 4); p.dy = 2 * Math.sin(t * 2 * Math.PI / 5); }
  function piscaEm(p, i, t, t0) { var d = Math.abs(t - t0); if (d < .14) p.pisca[i] = 1 - d / .14; }

  var COMPORTAMENTOS = {
    parado: function (u, t, D) { var p = base(); respira(p, t); piscaEm(p, 3, t, D * .55); return p; },
    ouvindo: function (u, t, D) {
      var p = base(); respira(p, t);
      var k = ease(Math.min(1, u * 4)) * (1 - ease(Math.max(0, (u - .8) * 5)));
      p.olhar = [-1 * k, .35 * k];             // quem fala está à frente, à esquerda
      return p;
    },
    conferindo: function (u, t, D) {
      var p = base(); var k = u * (N + 1);     // apaga e acende um a um
      for (var i = 0; i < N; i++) { var on = ease(k - i); p.luz[i] = .18 + .8 * on; }
      var ativo = Math.min(N - 1, Math.floor(k));
      p.fase = DESCANSO - 2 * Math.PI * ease(u) * .25;   // anda um pouco, acompanhando o olho que trabalha
      p.brilho = .9; return p;
    },
    grande: function (u, t, D) {               // conferência grande: devagar → rápido → desacelera e para
      var p = base(); var voltas = 3;
      var s = u < .75 ? Math.pow(u / .75, 2) * .8 : .8 + .2 * ease((u - .75) / .25);
      p.fase = DESCANSO - 2 * Math.PI * voltas * s;
      var acesos = Math.floor(u * N + .001);
      for (var i = 0; i < N; i++) p.luz[i] = i < acesos ? .95 : .25;
      return p;
    },
    selo: function (u, t, D) {
      var p = base();
      p.fase = DESCANSO - 2 * Math.PI * ease(Math.min(1, u / .35));          // uma volta rápida, para no descanso
      var f = Math.max(0, 1 - Math.abs(u - .4) / .18);                         // brilho forte
      p.brilho = 1 + .9 * f; for (var i = 0; i < N; i++) p.luz[i] = .85 + .15 * f;
      p.dy = 9 * Math.sin(Math.PI * Math.max(0, Math.min(1, (u - .45) / .3))); // desce e sobe com o aceno
      return p;
    },
    alerta: function (u, t, D) {
      var p = base(); var freio = .25, i, k;
      var prob = 1, alvo = DESCANSO - (2 * Math.PI / N) * prob;              // o olho do Site para de frente
      if (u < freio) p.fase = alvo + .8 * (1 - u / freio);                      // vinha girando devagar
      else { k = (u - freio) / .25; p.fase = alvo + .1 * Math.sin(Math.PI * Math.min(1, k)) * Math.exp(-2 * k); } // freia com um tranco para trás
      var apaga = ease((u - freio) / .08);
      for (i = 0; i < N; i++) { p.luz[i] = i === prob ? .85 + .15 * apaga : .85 * (1 - apaga) + .08 * apaga; p.cor[i] = i === prob ? mix(GELO, VERM, apaga) : GELO; }
      p.olhar = [0, .6 * apaga]; p.brilho = 1;
      return p;
    },
    pensando: function (u, t, D) {
      var p = base(); p.incl = .06 * Math.sin(t * 2 * Math.PI / 2.6);
      var onda = (t / 2.2) % 1 * N;
      for (var i = 0; i < N; i++) { var d = Math.min(Math.abs(i - onda), N - Math.abs(i - onda)); p.luz[i] = .3 + .7 * Math.max(0, 1 - d / 1.4); }
      return p;
    },
    chegar: function (u, t, D) {
      var p = base();
      for (var i = 0; i < N; i++) p.luz[i] = .85 * ease((u - .05 - i * .06) / .12);
      p.fase = DESCANSO + Math.PI * (1 - ease(Math.min(1, u / .75)));       // meia volta suave, para no descanso
      p.brilho = .9; return p;
    },
    toque: function (u, t, D) {
      var p = base(); respira(p, t); var i = 5, k = ease(Math.min(1, (u - .12) / .15)) * (1 - ease((u - .85) / .15));
      p.fase = DESCANSO - (2 * Math.PI / N) * i * ease(Math.min(1, (u - .12) / .3)) * (1 - ease((u - .85) / .15));
      p.luz[i] = .85 + .15 * k; p.destaque = i; p.dk = k; p.rotulo = k > .2 ? NOMES[i] + ' · em ordem' : null;
      p.olhar = [0, .5 * k]; return p;
    },
    conta: function (u, t, D) {
      var p = base(); respira(p, t);
      for (var i = 0; i < N; i++) { p.luz[i] = i < 6 ? .9 : .12; }
      p.cor[6] = AMBAR; p.luz[6] = .7; p.rotulo = '6 de 8 em ordem';
      return p;
    }
  };

  function desenhaOlho(ctx, x, y, s, larg, luz, cor, olhar, pisca, brilho, frente) {
    var w = 22 * s * larg, h = 12 * s * (1 - .9 * pisca);
    if (w < 1.5) return;
    var a = Math.min(1, luz * brilho) * (.45 + .55 * frente);
    ctx.save(); ctx.translate(x, y);
    ctx.shadowColor = rgba(cor, .9 * a); ctx.shadowBlur = 20 * s * luz * brilho;
    ctx.beginPath(); ctx.moveTo(-w, 0); ctx.quadraticCurveTo(0, -h * 1.5, w, 0); ctx.quadraticCurveTo(0, h * 1.5, -w, 0); ctx.closePath();
    ctx.fillStyle = rgba(mix([20, 28, 40], cor, .35 + .5 * luz), .55 + .4 * a); ctx.fill();
    ctx.lineWidth = 1.4 * s; ctx.strokeStyle = rgba(mix([200, 210, 225], cor, .5), .5 + .5 * a); ctx.stroke();
    ctx.shadowBlur = 0;
    if (h > 1.2) {
      ctx.save(); ctx.clip();
      var px = olhar[0] * w * .38, py = olhar[1] * h * .45, r = Math.min(h * .95, w * .55);
      var g = ctx.createRadialGradient(px, py, 0, px, py, r);
      g.addColorStop(0, rgba([255, 255, 255], a)); g.addColorStop(.35, rgba(cor, a)); g.addColorStop(1, rgba(mix(cor, [10, 20, 40], .6), a * .9));
      ctx.fillStyle = g; ctx.beginPath(); ctx.ellipse(px, py, r * larg, r, 0, 0, 7); ctx.fill();
      ctx.fillStyle = rgba([8, 12, 20], .85 * a); ctx.beginPath(); ctx.ellipse(px, py, r * .38 * larg, r * .38, 0, 0, 7); ctx.fill();
      ctx.restore();
    }
    ctx.restore();
  }

  /* geo = onde fica a cabeça no quadro: cx, cy (centro do aro), rx, ry, s (escala) */
  function desenha(ctx, p, geo) {
    var cx = geo.cx, cy = geo.cy + p.dy, rx = geo.rx, ry = geo.ry, banda = 9 * geo.s;
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(p.incl);
    function arco(de, ate, alfa, larg) {
      [0, banda].forEach(function (off, j) {
        ctx.beginPath(); ctx.ellipse(0, off, rx, ry, 0, de, ate);
        ctx.strokeStyle = rgba([205, 220, 240], alfa * (j ? .55 : 1) * Math.min(1.25, p.brilho));
        ctx.lineWidth = larg * geo.s; ctx.shadowColor = rgba(GELO, .6 * alfa); ctx.shadowBlur = 10 * geo.s * p.brilho; ctx.stroke();
      });
    }
    var olhos = [];
    for (var i = 0; i < N; i++) {
      var th = p.fase + i * 2 * Math.PI / N, sn = Math.sin(th);
      olhos.push({ i: i, x: rx * Math.cos(th), y: ry * sn + banda / 2, frente: (sn + 1) / 2, larg: .25 + .75 * Math.abs(sn) });
    }
    olhos.sort(function (a, b) { return a.frente - b.frente; });
    arco(Math.PI, 2 * Math.PI, .4, 1.8);                       // metade de trás, mais apagada
    olhos.filter(function (o) { return o.frente < .5; }).forEach(function (o) { var d = o.i === p.destaque ? 1 + .5 * p.dk : 1; desenhaOlho(ctx, o.x, o.y, geo.s * (.7 + .3 * o.frente) * d, o.larg, p.luz[o.i], p.cor[o.i], p.olhar, p.pisca[o.i], p.brilho, o.frente); });
    arco(0, Math.PI, .95, 2.6);                                 // metade da frente
    olhos.filter(function (o) { return o.frente >= .5; }).forEach(function (o) { var d = o.i === p.destaque ? 1 + .5 * p.dk : 1; desenhaOlho(ctx, o.x, o.y, geo.s * (.7 + .3 * o.frente) * d, o.larg, p.luz[o.i], p.cor[o.i], p.olhar, p.pisca[o.i], p.brilho, o.frente); });
    ctx.restore();
    if (p.rotulo) {
      ctx.save(); ctx.font = '500 ' + Math.round(17 * geo.s) + 'px Inter'; ctx.textAlign = 'center';
      ctx.textAlign = 'left'; var tx = cx + rx + 28 * geo.s, ty = cy + 6 * geo.s, tw = ctx.measureText(p.rotulo).width;
      ctx.fillStyle = 'rgba(10,14,22,.72)'; ctx.beginPath(); ctx.roundRect(tx - 14, ty - 26 * geo.s * .9, tw + 28, 34 * geo.s, 17 * geo.s); ctx.fill();
      ctx.fillStyle = 'rgba(235,242,250,.95)'; ctx.fillText(p.rotulo, tx, ty); ctx.restore();
    }
  }

  function pose(estado, t, D, opc) {
    var p = COMPORTAMENTOS[estado](Math.max(0, Math.min(1, t / D)), t, D);
    if (opc && opc.reduzir) { p.fase = DESCANSO; p.dy = 0; p.incl = 0; p.olhar = [0, 0]; }
    return p;
  }
  G.ARO = { N: N, NOMES: NOMES, COMPORTAMENTOS: Object.keys(COMPORTAMENTOS), pose: pose, desenha: desenha };
})(window);
