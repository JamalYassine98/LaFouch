  // A SALA DO ARGUS · PARTE 2, AO VIVO (dono 03/12 14:37–15:17; caminho da NUVEM, ramo nuvem/argus-vivo): enquanto a sala ou a
  // câmera estão abertas, o app lê a rodada do Argus a cada 2 s — Firestore stellaArgus/{app|site|cam} (um documento por frente,
  // sempre substituído) — e as fotos de cada olho no Storage stellaArgus/{que}/{n}-agora.jpg e {n}-aprovado.jpg. Só existe no
  // LaFouch Teste (CANAL.nuvem = a nuvem de testes) e só o dono lê (o login dele em Ajustes › Cópias e nuvem). Nada é inventado: sem
  // rodada, a sala diz que não há conferência; sem login, diz como entrar. O mesmo caminho da nuvem do app (97-nuvem: nvApi, nvToken).
  var SA_FRENTES = ['app', 'site', 'cam'], SA_VIVO = { t: 0, docs: {}, fotos: {}, erro: '' }, SA_BUCKET = CANAL.nuvem.balde;   // o Storage do projeto que o canal escolheu (src/nucleo/canal.js)
  // o valor do Firestore (REST) → o valor do JavaScript
  function fsV(v) {
    if (!v) return null;
    if ('stringValue' in v) return v.stringValue;
    if ('integerValue' in v) return +v.integerValue;
    if ('doubleValue' in v) return +v.doubleValue;
    if ('booleanValue' in v) return !!v.booleanValue;
    if ('timestampValue' in v) return Date.parse(v.timestampValue);
    if ('mapValue' in v) return fsMapa(v.mapValue.fields);
    if ('arrayValue' in v) return (v.arrayValue.values || []).map(fsV);
    return null;
  }
  function fsMapa(f) { var o = {}; Object.keys(f || {}).forEach(function (k) { o[k] = fsV(f[k]); }); return o; }
  function saAberta() { return S.view === 'argus' || S.view === 'argcam' || S.view === 'argfotos' || S.view === 'argpend'; }
  // a frente que a sala mostra: a que está rodando agora; se nenhuma roda, a última que terminou
  function saEscolhe() {
    var L = SA_FRENTES.map(function (k) { return SA_VIVO.docs[k]; }).filter(Boolean);
    var vivas = L.filter(function (r) { return !r.selo && r.feitas < r.total; });
    return (vivas.length ? vivas : L).sort(function (a, b) { return (b.quando || 0) - (a.quando || 0); })[0] || null;
  }
  // O QUE CADA OLHO FAZ NO PC (o olho–PC, aprovado 08/12: stellaMaquinas/pc) — PELO SINAL (dono 21/12 18:53: "as câmeras pelo sinal, sem
  // relógio"): o PC marca o sinal quando o que os olhos fazem muda (ponte_stella.conta_maquina); o app lê aqui, e ao abrir a sala
  function saLePC() {
    if (!saAberta() || !CANAL_NUVEM_TESTE || !S.nuvem.rt) return;
    nvApi('GET', 'stellaMaquinas/pc').then(function (j) {
      var o = (fsMapa(j.fields) || {}).olhos || {}, antes = JSON.stringify(S.olhosPC || {});
      S.olhosPC = o; if (JSON.stringify(o) !== antes) { cmdSegue(); if (saAberta()) render(); }   // a obra de quem implementa abre/anda/fecha o cômodo dela
    }, function () {});
  }
  function saLe() {
    if (!saAberta() || !CANAL_NUVEM_TESTE || !S.nuvem.rt) return Promise.resolve();
    return Promise.all(SA_FRENTES.map(function (k) {
      return nvApi('GET', 'stellaArgus/' + k).then(function (j) { SA_VIVO.docs[k] = fsMapa(j.fields); }, function (e) { if (e && e.status === 404) delete SA_VIVO.docs[k]; else throw e; });
    })).then(function () {
      SA_VIVO.erro = '';
      var r = saEscolhe(), antes = JSON.stringify(S.argusRodada || null);
      S.argusRodada = r;
      if (JSON.stringify(r) !== antes) { saFotos(r); if (saAberta()) render(); }
      saVsGarante(r);
    }, function () { SA_VIVO.erro = 'sem-nuvem'; });
  }
  // as fotos vêm com o login do dono (Storage do teste); cada caminho é baixado uma vez por versão da rodada (feitas + avisos)
  function saFoto(caminho, versao) {
    var k = caminho + '#' + versao, f = SA_VIVO.fotos[caminho];
    if (f && f.k === k) return;
    SA_VIVO.fotos[caminho] = { k: k, url: f ? f.url : '' };
    nvToken().then(function (t) {
      return fetch('https://firebasestorage.googleapis.com/v0/b/' + SA_BUCKET + '/o/' + encodeURIComponent(caminho) + '?alt=media', { headers: { Authorization: 'Firebase ' + t } });
    }).then(function (r) { if (!r.ok) throw new Error('http ' + r.status); return r.blob(); }).then(function (b) {
      var velho = SA_VIVO.fotos[caminho] && SA_VIVO.fotos[caminho].url;
      SA_VIVO.fotos[caminho] = { k: k, url: URL.createObjectURL(b) };
      if (velho) URL.revokeObjectURL(velho);
      if (saAberta()) render();
    }).catch(function () {});
  }
  // fotos dos esboços e provas (só com #test, como o __reuEsboco): a rodada e as fotos do aviso vêm do roteiro, não da nuvem
  if (/#test/.test(location.hash)) window.__olhosPC = function (o) { S.olhosPC = o; cmdSegue(); render(); };   // o andamento do PC, nas fotos e provas
  if (/#test/.test(location.hash)) window.__saEsboco = function (r, fotos) { S.argusRodada = r; Object.keys(fotos || {}).forEach(function (k) { SA_VIVO.fotos[k] = { k: 'esboco', url: fotos[k] }; }); render(); };
  function saFotos(r) {
    if (!r) return;
    var v = r.rodada + ':' + r.feitas + ':' + r.avisos;
    if (r.aviso && r.aviso.fotos) { saFoto(r.aviso.fotos.agora, v); saFoto(r.aviso.fotos.aprovado, v); }
  }
  // AS CÂMERAS EM VÍDEO DE VERDADE (dono 14/12 09:52 "Concordo"; o Transmissor aprovado 06/12, work/esbocos/mesa-video — o mesmo jeito
  // da mesa, agora sem ela): o olho que CONFERE uma tela (a rodada ou a conferência do chat) é filmado pelo PC; quem começa é quem olha
  // (este celular, com o escritório ou a câmera ampliada abertos): a OFERTA vai para stellaVideoPede/<OLHO>, o crachá do Argus responde em
  // stellaVideoResp/<OLHO> com o mesmo id e o vídeo vai direto PC → celular (não passa pela nuvem). Saiu do escritório ou o olho parou:
  // fecha (a oferta vazia avisa o PC, que para de filmar). Sem vídeo (rede, PC desligado, o Argus na nuvem), a FOTO segue de reserva.
  var SA_VS = {}, SA_VS_STUN = [{ urls: 'stun:stun.l.google.com:19302' }];   // por olho: { pc, id, stream, desde }
  function saVsTem(id) { var v = SA_VS[id]; return !!(v && v.stream && v.pc.connectionState === 'connected'); }
  function saVsFecha(id) {
    Object.keys(SA_VS).forEach(function (s) {
      if (id && s !== id) return;
      var v = SA_VS[s]; delete SA_VS[s];
      try { v.pc.close(); } catch (e) {}
      nvApi('PATCH', 'stellaVideoPede/' + s, JSON.stringify({ fields: tvCampos({ id: v.id, oferta: '', em: Date.now() }) })).catch(function () {});
    });
  }
  function saVsNova(id) {
    var pc = new RTCPeerConnection({ iceServers: SA_VS_STUN }), v = { pc: pc, id: id + '-' + Date.now(), stream: null, desde: Date.now() };
    SA_VS[id] = v;
    pc.addTransceiver('video', { direction: 'recvonly' });
    try { v.dc = pc.createDataChannel('toque'); } catch (e) {}   // o toque de quem olha vai ao PC por dentro da mesma ligação (saVsToque)
    pc.ontrack = function (e) { v.stream = e.streams[0] || new MediaStream([e.track]); };
    pc.onconnectionstatechange = function () {
      if (pc.connectionState === 'connected' && saAberta()) render();
      if (saVsNoBalao(id)) chatDesenha();   // a câmera do balão: o vídeo chegou (ou caiu)
      // A LIGAÇÃO QUE CAIU É FECHADA DE VERDADE, DOS DOIS LADOS (dono 31/12 11:27 e 15:35: "tem uma ligação pendente que não foi fechada corretamente"): até aqui ela só saía da lista — continuava aberta neste celular, e o pedido de
      // filme ficava na caixa com a oferta viva: a câmera seguinte do PC respondia a ele, com ninguém do outro lado. saVsFecha fecha a ligação e avisa o PC (a oferta vazia)
      if (pc.connectionState === 'failed' || pc.connectionState === 'closed') { if (SA_VS[id] === v) saVsFecha(id); if (saAberta()) render(); }   // volta a foto
    };
    pc.createOffer().then(function (o) { return pc.setLocalDescription(o); }).then(function () {
      return new Promise(function (r) { setTimeout(r, 3000); if (pc.iceGatheringState === 'complete') r(); pc.onicegatheringstatechange = function () { if (pc.iceGatheringState === 'complete') r(); }; });
    }).then(function () {
      if (SA_VS[id] !== v) return;
      return nvApi('PATCH', 'stellaVideoPede/' + id, JSON.stringify({ fields: tvCampos({ id: v.id, oferta: JSON.stringify(pc.localDescription), em: Date.now() }) }));
    }).catch(function () { if (SA_VS[id] === v) saVsFecha(id); });
  }
  // a cada leitura (ao abrir e a cada sinal do PC): uma conexão por olho que confere uma tela agora — e pelo olho cuja câmera ampliada está aberta (dono 14/12 10:50:
  // depois de conferir, o aparelho dele fica aberto enquanto o dono olha, e as mãos tocam ali); a resposta do PC chega; quem parou fecha
  function saVsGarante(r) {
    var quem = ((r && !saSelo(r) && r.feitas < r.total && r.olhos) || []).filter(function (o) { return o.tela; }).map(function (o) { return (SA_NOMES[o.n - 1] || [])[0]; }).filter(Boolean);
    var amp = S.view === 'argcam' && (SA_NOMES[(S.saVez || 1) - 1] || [])[0]; if (amp && quem.indexOf(amp) < 0) quem.push(amp);
    // OS OLHOS COM CORPO (dono 15/12 01:37: "os olhos funcionando"): o olho que trabalha no APARELHO dele no PC (stellaMaquinas/pc, olhos)
    // também é filmado — a câmera dele mostra o trabalho ao vivo, não só a frase; sem o aparelho aberto o PC não responde e fica a frase
    Object.keys(S.olhosPC || {}).forEach(function (id) { if (saN(id) && quem.indexOf(id) < 0) quem.push(id); });
    Object.keys(SA_VS).forEach(function (s) { if (quem.indexOf(s) < 0 && !saVsNoBalao(s)) saVsFecha(s); });   // (a câmera aberta num balão da conversa não é da sala: quem a fecha é o balão)
    quem.forEach(function (id) {
      var v = SA_VS[id];
      if (!v) return saVsNova(id);
      if (v.pc.currentRemoteDescription) return;
      if (Date.now() - v.desde > 30000) return saVsFecha(id);   // o PC não respondeu em 30 s: tenta de novo na próxima leitura
      nvApi('GET', 'stellaVideoResp/' + id).then(function (d) {
        var o = fsMapa(d && d.fields);
        if (SA_VS[id] !== v || o.id !== v.id || v.pc.currentRemoteDescription) return;
        return v.pc.setRemoteDescription(JSON.parse(o.resposta));
      }).catch(function () {});
    });
  }
  // A CÂMERA DO PC DENTRO DE UM BALÃO DA CONVERSA (29/12: a pesquisa da Stella; cmdCamera a pede a cada desenho): a mesma apresentação das câmeras da sala — a oferta, e a resposta do PC, buscada até chegar
  // (de 1,5 em 1,5 s, só enquanto o balão espera e a ligação não fechou: acaba sozinha)
  function saVsNoBalao(id) { return (S.chat || []).some(function (m) { return m.pensando && m.camera === id; }); }
  function saVsBalao(id, balao) {
    if (!CANAL_NUVEM_TESTE || !S.nuvem.rt) return;
    var v = SA_VS[id];
    if (v && v.balao && v.balao !== balao) { saVsFecha(id); v = null; }   // CADA PESQUISA ABRE A SUA LIGAÇÃO (31/12): a que sobrou de outro balão não é reaproveitada — era ela que deixava este em "ligando a câmera…" para sempre
    if (!v) { saVsNova(id); v = SA_VS[id]; v.balao = balao; }
    if (v.buscando || v.pc.currentRemoteDescription) return;
    v.buscando = 1;
    (function busca() {
      if (SA_VS[id] !== v || v.pc.currentRemoteDescription || !saVsNoBalao(id)) { v.buscando = 0; return; }
      if (Date.now() - v.desde > 30000) { v.buscando = 0; saVsFecha(id); return; }   // o PC não respondeu: a próxima vez que o balão for desenhado, tenta de novo
      nvApi('GET', 'stellaVideoResp/' + id).then(function (d) {
        var o = fsMapa(d && d.fields);
        if (SA_VS[id] === v && o.id === v.id && !v.pc.currentRemoteDescription) return v.pc.setRemoteDescription(JSON.parse(o.resposta));
      }).catch(function () {}).then(function () { setTimeout(busca, 1500); });
    })();
  }
  // o toque na câmera do balão → o PC (de 0 a 1 dentro da tela filmada; o vídeo fica inteiro dentro do quadro, com sobras dos lados)
  function saVsToque(x, e) {
    var v = SA_VS[x.dataset.vs]; if (!v || !v.dc || v.dc.readyState !== 'open' || !x.videoWidth) return;
    var r = x.getBoundingClientRect(), k = Math.min(r.width / x.videoWidth, r.height / x.videoHeight), w = x.videoWidth * k, h = x.videoHeight * k;
    var px = (e.clientX - r.left - (r.width - w) / 2) / w, py = (e.clientY - r.top - (r.height - h) / 2) / h;
    if (px >= 0 && px <= 1 && py >= 0 && py <= 1) { v.dc.send(JSON.stringify({ x: +px.toFixed(4), y: +py.toFixed(4) })); x.classList.remove('tocou'); void x.offsetWidth; x.classList.add('tocou'); }
  }
  // o <video> do olho n (só com o vídeo chegando); depois de desenhar, saVsLiga dá a cada <video> o vídeo dele
  function saVideo(n) { var id = (SA_NOMES[n - 1] || [])[0]; return id && saVsTem(id) ? '<video data-vs="' + id + '" autoplay muted playsinline></video>' : ''; }
  function saVsLiga(el) {
    if (!el) return;
    [].forEach.call(el.querySelectorAll('video[data-vs]'), function (x) {
      if (x.closest('.cvCamPC') && !x.onclick) x.onclick = function (e) { saVsToque(x, e); };
      var v = SA_VS[x.dataset.vs]; if (v && v.stream && x.srcObject !== v.stream) { x.srcObject = v.stream; var p = x.play(); if (p && p.catch) p.catch(function () {}); }
    });
  }
  function saUrl(caminho) { var f = SA_VIVO.fotos[caminho]; return f && f.url || ''; }
  // a sala aberta (AO_ABRIR liga, AO_SAIR desliga quando sai das três telas da sala)
  function saLiga() { if (!SA_VIVO.t) { SA_VIVO.t = 1; saLe(); saLePC(); if (typeof pedidoVivo === 'function') pedidoVivo(); } }   // POR LÓGICA (dono 21/12 18:57 "Pode tirar"): lê ao abrir; depois, a cada sinal do PC (a rodada, o vídeo, os olhos) — a escuta fica aberta com a sala
  function saDesliga() { if (SA_VIVO.t && !saAberta()) { SA_VIVO.t = 0; saVsFecha(); if (typeof pedidoVivo === 'function') pedidoVivo(); } }
  ['argus', 'argcam', 'argfotos', 'argpend'].forEach(function (v) { AO_ABRIR[v] = saLiga; AO_SAIR[v] = function () { setTimeout(saDesliga, 0); }; });
  // o que a sala diz quando não há rodada para mostrar (sempre a verdade)
  function saSemRodada() {
    if (!CANAL_NUVEM_TESTE) return 'o ao vivo do Argus é só do LaFouch Teste';
    if (!S.nuvem.rt) return 'entre na nuvem em Ajustes para ver o Argus';
    if (SA_VIVO.erro) return 'sem notícia da nuvem agora';
    return 'nenhuma conferência agora';
  }
