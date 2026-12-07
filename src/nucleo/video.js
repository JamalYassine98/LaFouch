  // MESA · VÍDEO DE VERDADE (aprovado pelo dono 06/12 21:13; work/esbocos/mesa-video): a câmera de quem está na mesa anda AO VIVO.
  // Quem começa é quem OLHA (este celular, com a Reunião ou a visita aberta): uma conexão WebRTC por pessoa da mesa — a OFERTA vai
  // para salas/{código}/videoPede/{QUEM}; o Transmissor do PC (work/stella/central/video.py) responde em videoResp/{QUEM} com o mesmo
  // id. O vídeo vai direto PC → celular (não passa pela nuvem). Saiu da Reunião/visita: tudo fecha (o PC para de filmar). Sem vídeo
  // (rede ruim, Transmissor fora), a FOTO de sempre continua de reserva — a câmera nunca fica vazia por causa do vídeo.
  var VS = { cod: '', por: {} };   // por pessoa: { pc, id, stream, desde }
  var VS_STUN = [{ urls: 'stun:stun.l.google.com:19302' }];
  function vsTem(ses) { var v = VS.por[ses]; return !!(v && v.stream && v.pc.connectionState === 'connected'); }
  function vsFecha(ses) {
    Object.keys(VS.por).forEach(function (s) {
      if (ses && s !== ses) return;
      var v = VS.por[s]; delete VS.por[s];
      try { v.pc.close(); } catch (e) {}
      // avisa o PC na hora (a oferta vazia com o mesmo id): ele para de filmar sem esperar a rede perceber
      if (VS.cod && TV.codigo === VS.cod) tvPede('PATCH', TV_DOC() + '/salas/' + VS.cod + '/videoPede/' + s, { fields: tvCampos({ id: v.id, oferta: '', em: Date.now() }) }).catch(function () {});
    });
  }
  function vsNova(cod, ses) {
    var pc = new RTCPeerConnection({ iceServers: VS_STUN }), id = ses + '-' + Date.now(), v = { pc: pc, id: id, stream: null, desde: Date.now() };
    VS.por[ses] = v;
    pc.addTransceiver('video', { direction: 'recvonly' });
    pc.ontrack = function (e) { v.stream = e.streams[0] || new MediaStream([e.track]); };
    pc.onconnectionstatechange = function () {
      if (pc.connectionState === 'connected' && (S.view === 'reuniao' || S.view === 'reucam')) render();
      if (pc.connectionState === 'failed' || pc.connectionState === 'closed') { if (VS.por[ses] === v) delete VS.por[ses]; render(); }   // volta a foto
    };
    pc.createOffer().then(function (o) { return pc.setLocalDescription(o); }).then(function () {
      return new Promise(function (r) { setTimeout(r, 3000); if (pc.iceGatheringState === 'complete') r(); pc.onicegatheringstatechange = function () { if (pc.iceGatheringState === 'complete') r(); }; });
    }).then(function () {
      if (VS.por[ses] !== v) return;
      return tvPede('PATCH', TV_DOC() + '/salas/' + cod + '/videoPede/' + ses, { fields: tvCampos({ id: id, oferta: JSON.stringify(pc.localDescription), em: Date.now() }) });
    }).catch(function () { if (VS.por[ses] === v) { vsFecha(ses); } });
  }
  // a cada ronda (2 s) com a Reunião ou a visita aberta: uma conexão por quem tem câmera; a resposta do PC chega; quem saiu fecha
  function vsGarante(cod, quem) {
    if (VS.cod !== cod) { vsFecha(); VS.cod = cod; }
    Object.keys(VS.por).forEach(function (s) { if (quem.indexOf(s) < 0) vsFecha(s); });
    quem.forEach(function (ses) {
      var v = VS.por[ses];
      if (!v) return vsNova(cod, ses);
      if (v.pc.currentRemoteDescription) return;
      if (Date.now() - v.desde > 30000) return vsFecha(ses);   // o PC não respondeu em 30 s: tenta de novo na próxima ronda
      tvPede('GET', TV_DOC() + '/salas/' + cod + '/videoResp/' + ses).then(function (d) {
        var o = {}; Object.keys((d && d.fields) || {}).forEach(function (k) { o[k] = tvJs(d.fields[k]); });
        if (VS.por[ses] !== v || o.id !== v.id || v.pc.currentRemoteDescription) return;
        return v.pc.setRemoteDescription(JSON.parse(o.resposta));
      }).catch(function () {});
    });
  }
  // desenha a Reunião e a visita SÓ NO QUE MUDOU (dono 06/12 23:37: "os vídeos ficam piscando, os balões de fala também"): o desenho
  // vem a cada ponteiro/foto que muda (a cada ronda, de cada um); trocar o HTML inteiro recriava cada foto (pisca enquanto decodifica),
  // cada balão (refaz a entrada) e cada <video> (preto até o próximo quadro, e o Transmissor só manda quadro quando a tela muda).
  // Agora o desenho novo é comparado nó a nó com o que está na tela: igual fica (o mesmo elemento, sem piscar); mudou só o que mudou
  // (o texto, um atributo — a foto troca o src no lugar, a antiga fica até a nova chegar); o <video> de cada pessoa é sempre o mesmo.
  function vsDesenha(el, html) {
    var t = document.createElement('template'); t.innerHTML = html;
    vsIgual(el, t.content);
    [].forEach.call(el.querySelectorAll('video[data-vs]'), function (x) {
      var ses = x.dataset.vs, v = VS.por[ses]; if (!v || !v.stream || x.readyState >= 2) return;
      // o <video> vivo da pessoa em OUTRA tela (da grade para a visita e de volta) passa para cá, com o quadro que já tem
      var vivo = [].filter.call(document.querySelectorAll('video[data-vs]'), function (o) { return o.dataset.vs === ses && o.readyState >= 2 && !el.contains(o); })[0];
      if (vivo) { x.replaceWith(vivo); vivo.play().catch(function () {}); return; }
      if (x.srcObject !== v.stream) { x.srcObject = v.stream; x.play().catch(function () {}); }   // quem ainda não tinha recebe o vídeo
    });
  }
  // o "‹ voltar" (.nvVs) que a navegação põe dentro da tela é dela, não do desenho: fica onde está, nunca é trocado nem apagado
  // (antes cada desenho o apagava e a navegação o recriava — um toque no meio caía no vazio: "o Voltar da visita não funcionou")
  function vsIgual(a, b) {   // a = o que está na tela, b = o desenho novo: a fica igual a b mexendo só no que é diferente
    var A = [].filter.call(a.childNodes, function (n) { return !(n.nodeType === 1 && n.parentNode.classList.contains('view') && n.classList.contains('nvVs')); }), B = [].slice.call(b.childNodes);
    B.forEach(function (y, i) {
      var x = A[i];
      if (!x) return a.appendChild(y);
      if (x.isEqualNode(y)) return;
      if (x.nodeType === 3 && y.nodeType === 3) { x.nodeValue = y.nodeValue; return; }
      if (x.nodeType !== 1 || y.nodeType !== 1 || x.tagName !== y.tagName || (x.tagName === 'VIDEO' && x.dataset.vs !== y.dataset.vs)) return a.replaceChild(y, x);
      [].slice.call(x.attributes).forEach(function (at) { if (!y.hasAttribute(at.name)) x.removeAttribute(at.name); });
      [].slice.call(y.attributes).forEach(function (at) { if (x.getAttribute(at.name) !== at.value) x.setAttribute(at.name, at.value); });
      if (x.tagName !== 'VIDEO') vsIgual(x, y);
    });
    for (var k = A.length - 1; k >= B.length; k--) a.removeChild(A[k]);
  }

  function vsTela(p) { return '<video data-vs="' + esc(p.id) + '" autoplay muted playsinline></video>'; }
