  // ===== A TELA AO VIVO: O FILME DA TELA DO DONO (01/01/2027; circuito: visao.seuapp) =====
  // Enquanto alguém está com o dono na tela dele (a faixa do LaFouch Teste), o APK copia cada quadro dela (android-extra/LfFilme.java), e esta página
  // guarda os pedaços do filme aqui, no celular. Nada sai sozinho: quem quer ver pede (a ordem 'olhar', teste-ao-vivo.js), e recebe só o que é novo.
  // Parada, nada se gasta; ninguém pediu, nada sobe; o app oficial nunca (tvLigado, e o próprio APK se recusa).
  // AQUI NÃO SE JULGA NADA: o que piscou, travou, pulou ou apagou quem diz é a visão, a mesma de todos (work/stella/cerebro/visao.py). Com cada pedaço
  // vai só o que a página sabe e o filme não mostra: onde o dedo tocou, e o que se mexe sem parar de propósito.
  var FIL = null, FIL_MEDE = false;   // o filme que corre: {M: os pedaços · anda: desde quando a tela se mexe (0 = parada) · toques: os que ainda não foram · quer: quem espera o próximo pedaço · esperam: quem espera ela parar} · mede = a tela é da medida

  // ---------- CORRE ENQUANTO HÁ ALGUÉM ----------
  function filme() {   // a faixa (tvFaixa) chama a cada mudança: é ela que sabe quem está com o dono
    var sim = tvLigado() && !document.hidden && !FIL_MEDE && !!TV.codigo && !!(TV_VEZ.de || (TV.sessoes || []).indexOf('CLAUDINHO') >= 0);
    if (sim && !FIL) filAnda(); else if (!sim && FIL) filPara();
  }
  function filAnda() {
    var f = FIL = { M: [], n: 0, anda: 0, longo: false, toques: [], quer: [], esperam: [], fecha: [] };
    var ouve = function (ev, faz) { document.addEventListener(ev, faz, { capture: true, passive: true }); f.fecha.push(function () { document.removeEventListener(ev, faz, { capture: true }); }); };
    var o = new MutationObserver(function (L) { if (L.some(function (m) { var e = filPeca(m.target); return e && !e.closest('#comodos,#canalFaixa'); })) filMexeu(); });   // (as câmeras dos olhos e a faixa do teste não são a tela dele)
    o.observe(document.body, { subtree: true, childList: true, attributes: true, characterData: true }); f.fecha.push(function () { o.disconnect(); });
    ['scroll', 'transitionrun', 'animationstart'].forEach(function (ev) { ouve(ev, filMexeu); });
    ouve('pointerdown', filTocou);
    filAbre(f, filPedaco).then(function () { f.corre = true; }, function () {});   // (o APK de antes não filma: fica a foto, quando alguém pedir)
  }
  function filPara() {
    var f = FIL; FIL = null; clearTimeout(f.t);
    f.fecha.forEach(function (x) { x(); });
    f.esperam.concat(f.quer).forEach(function (ok) { ok(); });   // quem esperava não fica esperando
  }
  // f.escala = quantos pontos da tela vale um ponto do quadro; f.topo = onde ele começa (a faixa do teste fica de fora: tela apagada é a que não mostra nada)
  function filAbre(f, chega, escala) {
    var F = tvLfFoto(), c = document.getElementById('canalFaixa'), e = escala === undefined ? Math.max(1, Math.round(devicePixelRatio / 1.5)) : escala;
    if (!F.assiste) return Promise.reject(new Error('este APK ainda não filma'));
    f.topo = c ? Math.ceil(c.getBoundingClientRect().bottom) : 0; var o = F.addListener('pedaco', chega);
    f.fechaFilme = function () { Promise.resolve(o).then(function (k) { if (k && k.remove) k.remove(); }); return F.para(); };   // → o que o celular aguentou
    f.fecha.push(function () { f.fechaFilme().catch(function () {}); });
    return F.assiste({ escala: e, topo: f.topo, altura: telaCheia().h });
  }

  // ---------- QUANDO A TELA PARA ----------
  // O movimento começou, ou continua. Acabou = nada muda por 150 ms, e nenhuma animação com fim ainda corre
  function filPeca(x) { return x && (x.nodeType === 1 ? x : x.parentElement); }
  function filEspera(f) { clearTimeout(f.t); f.t = setTimeout(filParou, 150); }
  function filMexeu() {
    var f = FIL, q = Date.now(); if (!f) return;
    if (!f.anda && !f.longo) f.anda = q;
    filEspera(f); if (f.anda && q - f.anda > 4000) { f.longo = true; filAssentou(); }   // não para: ninguém fica esperando por ela
  }
  function filParou() {
    var f = FIL, resta = f && f.anda ? 4000 - (Date.now() - f.anda) : 0; if (!f) return;
    var A = document.getAnimations().filter(function (a) { return a.playState === 'running' && filFim(a) !== Infinity; });
    if (!A.length || resta <= 0) { f.longo = false; return filAssentou(); }
    Promise.race([Promise.all(A.map(function (a) { return a.finished.catch(function () {}); })), filDorme(resta)]).then(function () { if (FIL === f) filEspera(f); });
  }
  function filFim(a) { return a.effect ? a.effect.getComputedTiming().endTime : 0; }   // Infinity = repete sem fim
  function filDorme(ms) { return new Promise(function (ok) { setTimeout(ok, ms); }); }
  function filAssentou() {
    var f = FIL; f.anda = 0; f.esperam.splice(0).forEach(function (ok) { ok(); });
  }
  function filAssenta() {   // → quando o movimento acabar. Sem o filme, dois quadros: a tela já desenhou o que a ordem mudou
    return new Promise(function (ok) {
      var f = FIL; if (!f || f.longo) return requestAnimationFrame(function () { requestAnimationFrame(ok); });
      f.esperam.push(ok); if (!f.anda) filEspera(f);
    });
  }

  // ---------- O FILME ----------
  function filHora(t) { return Math.round(Date.now() - (performance.now() - t)); }   // do relógio da página (que para quando o celular dorme) para a hora de verdade
  function filOnde(r, topo) { return [r.left, r.top - topo, r.width, r.height].map(Math.round); }   // em pontos da tela, a partir de onde o filme começa
  function filTocou(e) {   // o dedo do dono, ou o do olho que tem a vez: é a causa do que vier depois
    var f = FIL; if (!f) return; tvArgus();
    var A = window.__argus, b = e.target && e.target.closest && e.target.closest(A.TOC);
    f.toques.push({ em: filHora(e.timeStamp), o: (b ? 'tocou em ' + A.nome(b) : 'tocou na tela').slice(0, 80), onde: b ? filOnde(b.getBoundingClientRect(), f.topo) : [Math.round(e.clientX), Math.round(e.clientY - f.topo), 1, 1] });
  }
  function filVivos(f) {   // o que se mexe sem parar, e de propósito: a animação sem fim, o desenho 3D, o filme, o ponteiro de quem testa, e o tracinho de onde se escreve
    var c = document.activeElement, E = document.getAnimations().filter(function (a) { return a.playState === 'running' && filFim(a) === Infinity && a.effect.target; }).map(function (a) { return a.effect.target; })
      .concat([].slice.call(document.querySelectorAll('canvas,video,.tvOlho')), c && /^(INPUT|TEXTAREA)$/.test(c.tagName) ? [c] : []);
    return E.map(function (e) { return filOnde(e.getBoundingClientRect(), f.topo); }).filter(function (r) { return r[2] && r[3]; }).slice(0, 40);
  }
  function filPedaco(p) {   // o APK o entrega no instante em que o movimento acaba, ou de segundo em segundo enquanto a tela anda. O último quadro dele é a tela como ficou
    var f = FIL; if (!f) return;
    f.M = f.M.concat([{ n: ++f.n, h264: p.h264, quando: p.quando, repete: !!p.repete, tela: tvTela(), toques: f.toques.splice(0), vivos: filVivos(f), foi: {} }]).slice(-20);   // (os pedaços pesam: ficam os 20 últimos)
    f.quer.splice(0).forEach(function (ok) { ok(); });
  }
  function filEntrega(L, ses) {   // cada pedaço sobe (sempre nos mesmos 100 nomes), e vai a quem pediu. Sem internet: fica para a próxima
    return Promise.all(L.map(function (m) {
      var x = { n: m.n, quando: m.quando, repete: !!m.repete, tela: m.tela.slice(0, 80), largura: innerWidth, toques: m.toques, vivos: m.vivos.map(function (r) { return { onde: r }; }), foto: 'salas/' + TV.codigo + '/fotos/dono-viu-' + m.n % 100 + (m.h264 ? '.h264' : '.jpg') };
      return tvSobeFoto(x.foto, m.h264 || m.jpg).then(function () { return x; });
    })).then(function (V) { L.forEach(function (m) { m.foi[ses] = 1; }); return { viu: V }; });
  }

  // ---------- ELE AGUENTA? ----------
  // A ordem 'mede', só de quem tem a vez na tela do dono; uns 15 s, com um véu quase invisível que obriga a tela inteira a mudar a cada quadro: quantos o
  // app faz sozinho, e com o filme aberto, em cada tamanho (quanto custa copiar cada quadro, e quantos se perdem) → {coleta: {linhas}}. Depois, com o filme
  // de sempre já correndo, um ponto de 12 some por um quadro, 5 vezes: a visão, do outro lado, tem de achar as 5
  function filMede() {
    var v = document.createElement('div'), L = [], poe = function (t) { L.push(t); }, devolve = function () { v.remove(); FIL_MEDE = false; filme(); };
    FIL_MEDE = true; filme(); v.style.cssText = 'position:fixed;inset:0;z-index:99999;pointer-events:none;background:#fff;opacity:0'; document.body.appendChild(v);
    return filMedeApp(v).then(function (app) { poe('sozinho, ' + app); return [3, 2, 1].reduce(function (p, e) { return p.then(function () { return filMedeFilme(v, e); }).then(poe); }, Promise.resolve()); })
      .then(function () { devolve(); return filPisca(5); }, function (e) { devolve(); throw e; })
      .then(function () { return { coleta: { titulo: 'a medida do celular', linhas: L, pontos: devicePixelRatio, tela: innerWidth + ' x ' + innerHeight } }; });
  }
  function filNum(x) { return String(Math.round(x * 10) / 10).replace('.', ','); }
  function filMedeApp(v) {   // 3 s: o véu muda a cada quadro → quantos foram
    return new Promise(function (ok) {
      var n = 0, t0 = performance.now(), ult = t0, pior = 0;
      requestAnimationFrame(function passo(t) {
        n++; pior = Math.max(pior, t - ult); ult = t; v.style.opacity = n % 2 ? '.02' : '.04'; if (t - t0 < 3000) return requestAnimationFrame(passo);
        v.style.opacity = '0'; ok('o app fez ' + Math.round(n * 1000 / (t - t0)) + ' quadros por segundo (o pior levou ' + Math.round(pior) + ' ms)');
      });
    });
  }
  function filMedeFilme(v, escala) {
    var f = { fecha: [] }, tam = '', kb = 0;
    return filAbre(f, function (p) { kb += p.h264.length * 0.75 / 1024; }, escala).then(function (r) { tam = r.largura + ' x ' + r.altura; return filDorme(300); }).then(function () { return filMedeApp(v); }).then(function (app) {
      return f.fechaFilme().then(function (c) { return 'o filme em ' + tam + ': pegou ' + c.vistos + ' e perdeu ' + c.perdidos + ' dos ' + c.desenhados + ' quadros; copiar leva ' + filNum(c.copiou) + ' ms (até ' + filNum(c.copiou_pior) + '), comprimir ' + filNum(c.filmou) + ' (até ' + filNum(c.filmou_pior) + '); ' + Math.round(kb / 3) + ' KB por segundo; ' + app + (c.mA ? '; a bateria entrega ' + c.mA + ' mA' : ''); });
    });
  }
  function filPisca(vezes) {
    var p = document.createElement('div'); p.style.cssText = 'position:fixed;left:48%;top:40%;z-index:99999;pointer-events:none;width:12px;height:12px;border-radius:3px;background:#c2185b'; document.body.appendChild(p);
    var de_novo = function (n) { return filDorme(900).then(function () { return n ? filUmQuadro(p, 'visibility', 'hidden').then(function () { return de_novo(n - 1); }) : p.remove(); }); };
    return de_novo(vezes);
  }
  function filUmQuadro(e, prop, val) { return new Promise(function (ok) { requestAnimationFrame(function () { var era = e.style[prop]; e.style[prop] = val; requestAnimationFrame(function () { e.style[prop] = era; ok(); }); }); }); }
