  // ===== A CONVERSA — UM COMPONENTE SÓ (dono 03/12 08:40: "uma caixa de conversa única"; 05/12 17:19: "é o mesmo chat") =====
  // O CHAT ÚNICO (aprovado 08/12, work/esbocos/chat-todo-lugar): UMA conversa para o app inteiro (src/nucleo/chat-unico.js diz com
  // quem se fala e para onde vai). O CHAT NOVO (aprovado 12/12 20:52, work/esbocos/chat-novo): no jeito do WhatsApp, com o tema LaFouch.
  //   FECHADA: a BARRA é do dono — o ícone de Conversas · o campo · o BOTÃO REDONDO (o microfone com o campo vazio; com texto, o Enviar);
  //            acima dela, o CARTÃO DA CONVERSA (quem falou por último, a fala, a hora, o não lido; trabalhando = os pontinhos e o passo);
  //            tocar no cartão (ou puxar a barra para cima) abre as Conversas. A tela reserva o lugar dos dois (nunca cobrem um botão).
  //   ABERTA: a janela "Conversas" quase da tela inteira, com a caixa DENTRO; fecha só pela ALÇA (arrastar para baixo), tocando fora,
  //           Esc ou o voltar do celular (dono 12/12 20:53: sai a seta). O cartão cresce e vira a janela; fechar, ela encolhe de volta.
  // A resposta nova sai de onde quem fala está (o.fala: o balão do robô na Stella, a câmera, o ponteiro) — UMA vez (chat-unico decide).
  var CV_ICO = function (d) { return '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="' + d + '"/></svg>'; };
  var CV_MIC = 'M12 3a3 3 0 0 1 3 3v5a3 3 0 0 1-6 0V6a3 3 0 0 1 3-3zM5 11a7 7 0 0 0 14 0M12 18v3';
  // o: { id, ph() (o que a caixa vazia diz na tela de agora), vazio (texto da conversa vazia), quem(m) (o nome de quem falou, ou ''), rosto(m) (a foto, ou ''),
  //      fala(m) (põe a resposta no lugar de quem falou; true = pôs), nomes() (quem pode ser chamado no modo conversa),
  //      ouve(nível 0–1, ligado) (o modo conversa: a tela reage à voz), envia(texto),
  //      voz(m) (o estado da fala do banco: preparando · pronta · falando · sem), vozToque(m), som() / somMuda() (a chave de som),
  //      lingua() (a língua em que o microfone ouve: a da conversa) }
  var CV_SOM = 'M4 10v4h3l5 4V6l-5 4zM15.5 9.5a3.5 3.5 0 0 1 0 5M18 7a7 7 0 0 1 0 10', CV_MUDO = 'M4 10v4h3l5 4V6l-5 4zM16 10l4 4M20 10l-4 4';   // o alto-falante (a voz dos robôs)
  var CV_HIST = 'M4 5h11v8H8l-4 3zM18 9h2v8h-1v3l-4-3h-4';   // dois balões (o ícone de Conversas)
  var CV_TOCA = 'M8 5.5v13l11-6.5z';   // TOCAR (o vídeo que quem responde mandou)
  var CV_ARQ = { pdf: 'PDF', docx: 'Word', xlsx: 'Excel', csv: 'Tabela', pptx: 'PowerPoint', txt: 'Texto', md: 'Texto', html: 'Página', zip: 'Pacote' };   // o que cada arquivo é, na língua do dono
  // O TEXTO PURO abre DENTRO do app, no visualizador da foto e do vídeo (zoomFoto 'texto'); os outros documentos vão ao aparelho. A .md e a .csv
  // são texto puro como a .txt: aparecem como estão (sem desenhar a marcação nem montar tabela); a .html é página e continua indo ao aparelho.
  var CV_LE = { txt: 1, md: 1, csv: 1 };
  function cvArqExt(a) { return String(a.nome || '').split('.').pop().toLowerCase(); }   // a extensão do arquivo que quem responde mandou
  var CV_IMG = 'M4 6h16v12H4zM4 15l4-4 4 4 3-3 5 5M15.5 9.5h.01';   // a FOTO (um quadro com o morro e o sol: o mesmo traço dos outros ícones)
  var CV_SETA = 'M5 12h14M13 6l6 6-6 6';   // o Enviar
  var CV_GLOBO = '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="10"/><path d="M12 6v12M8.5 10h7"/></svg>';   // a Stella (o globo com a cruz)
  // O ROSTO de quem fala, num lugar só (o balão e o cartão): a foto; 'globo' = o ícone da Stella (o mesmo do topo das Conversas, ela não tem foto);
  // sem nenhum dos dois, a inicial.
  function cvRostoHtml(r, ini) {
    if (r === 'globo') return '<span class="cvRosto cvG" aria-hidden="true">' + CV_GLOBO + '</span>';
    return r ? '<img class="cvRosto" alt="" src="' + esc(r) + '">' : '<span class="cvRosto">' + esc(ini) + '</span>';
  }
  var CV_PTS = '<span class="cvPts" aria-hidden="true"><i></i><i></i><i></i></span>';   // os três pontinhos do "pensando…"
  // A ESCRITA DA FALA, NUM LUGAR SÓ (aprovada pelo dono 29/12 02:21, esboço work/esbocos/escrita-suave; antes, 14/12: "não faz do jeito que você e
  // outras ias fazem de escrever rapidão"): o texto é ESCRITO no tempo de uma fala, num relógio só (o do desenho da tela) e sem batidas — a
  // velocidade sobe macia, diminui depois da vírgula e do ponto e volta, sem parar; cada letra nasce do desfoque, subindo (.cvLt); a palavra guarda
  // o lugar antes de aparecer (.cvPl/.cvV: já nasce na linha certa); dois enters = o respiro do parágrafo (.cvPar). Atrasou mais de 120 letras,
  // anda mais depressa, sem pular. Serve à fala que chega aos pedaços (chat-unico: chatOuveRobo) e à que chega inteira (cvRevela, abaixo).
  // o.el() = onde escrever agora (ou nada) · o.falta(n) = não há onde: quem chama desenha com n letras, ou para · o.andou(n) = mostrou n letras ·
  // o.fim() = alcançou o fim do texto dito como o último
  function cvPars(t) { return esc(t).replace(/\n{2,}/g, '<span class="cvPar"></span>'); }   // dois enters = o respiro entre os parágrafos (dono 29/12: "como na redação"), e não uma linha em branco inteira
  function cvEscritor(o) {
    var alvo = '', mostra = 0, tic = null, pos = 0, vel = 0, freio = 0, ant = 0, pal = null, onde = null, ultimo = false;
    var solta = function (el) {   // a letra seguinte entra no balão
      var c = alvo[mostra], x;
      if (c === '\n') { if (alvo[mostra + 1] === '\n' && alvo[mostra - 1] !== '\n') { x = document.createElement('span'); x.className = 'cvPar'; el.appendChild(x); } else if (alvo[mostra - 1] !== '\n') el.appendChild(document.createTextNode(c)); pal = null; }
      else if (c === ' ') { el.appendChild(document.createTextNode(c)); pal = null; }
      else {
        if (!pal || !pal.querySelector('.cvV')) {
          var fim = mostra; while (fim < alvo.length && alvo[fim] !== ' ' && alvo[fim] !== '\n') fim++;
          if (!pal) { pal = document.createElement('span'); if (fim - mostra <= 24) pal.className = 'cvPl'; el.appendChild(pal); }   // (a palavra comprida demais pode quebrar: não sai do balão)
          for (var k = mostra, n; k < fim; k += n) {   // uma caixinha por posição do texto (a conta da escrita é por posição), e a LETRA inteira na primeira: um emoji são duas posições, e as outras ficam vazias
            n = cvLetra(alvo, k, fim);
            for (var j = 0; j < n; j++) { x = document.createElement('span'); x.className = 'cvV'; x.textContent = j ? '' : alvo.slice(k, k + n); pal.appendChild(x); }
          }
        }
        pal.querySelector('.cvV').className = 'cvLt';
        if (',;'.indexOf(c) >= 0) freio = .7; else if ('.:?!'.indexOf(c) >= 0) freio = .92;
      }
      mostra++;
    };
    var passo = function (t) {
      var dt = Math.min(.05, (t - (ant || t)) / 1000); ant = t;
      if (mostra >= alvo.length) { tic = null; vel = 0; if (ultimo && o.fim) o.fim(); return; }   // alcançou o que chegou: espera o pedaço seguinte
      if (pos < mostra || pos > mostra + 1) pos = mostra;
      freio *= Math.exp(-dt / .22); vel += (34 * (1 - freio) * (alvo.length - mostra > 120 ? 3 : 1) - vel) * Math.min(1, dt / .12); pos += vel * dt;
      var el = o.el();
      if (!el) { mostra = Math.max(mostra, 1); if (o.falta(mostra) === false) { tic = null; return; } }   // o balão ainda mostrava os pontinhos: nasce com a 1ª letra
      else { if (el !== onde) { onde = el; pal = null; } while (mostra < alvo.length && mostra < pos) solta(el); o.andou(mostra); }
      tic = requestAnimationFrame(passo);
    };
    var w = {
      chega: function (es, fim, desde) {   // o texto até aqui (recomeçou = escreve de novo do começo) · fim = é o texto inteiro · desde = já estão à vista as primeiras N letras
        if (desde != null) mostra = desde; else if (es.indexOf(alvo.slice(0, mostra)) !== 0) { mostra = 0; if (o.recomeca) o.recomeca(); }
        alvo = es; ultimo = !!fim;
        if (!tic) { ant = 0; tic = requestAnimationFrame(passo); }
      },
      para: function () { if (tic) cancelAnimationFrame(tic); tic = null; },
      zera: function () { w.para(); alvo = ''; mostra = 0; },
      alvo: function () { return alvo; }, mostra: function () { return mostra; }
    };
    return w;
  }
  // A LETRA QUE COMEÇA NESTA POSIÇÃO, em posições do texto (29/12, dono: "pq os emojis bugam?"): um emoji são duas metades que só valem juntas, e pode trazer atrás o sinal
  // que lhe dá a cor (o coração vermelho), o tom de pele, ou outra figura ligada a ele. Solta numa caixinha por posição, cada metade aparecia como "?" e o coração ficava branco
  function cvLetra(t, k, fim) {
    var par = function (i) { var c = t.charCodeAt(i); return c >= 0xD800 && c <= 0xDBFF && i + 1 < fim ? 2 : 1; }, n = par(k), c, d;
    while (k + n < fim) {
      c = t.charCodeAt(k + n); d = t.charCodeAt(k + n + 1);
      if (c === 0xFE0F) n++; else if (c === 0x200D && k + n + 1 < fim) n += 1 + par(k + n + 1); else if (c === 0xD83C && d >= 0xDFFB && d <= 0xDFFF) n += 2; else break;
    }
    return n;
  }
  // A FALA QUE CHEGA PRONTA TAMBÉM É ESCRITA (a inteira, como o "Feito: cheguei…", e o resto da que vinha aos pedaços): p = o balão dela, já
  // desenhado; ja = quantas letras já estavam à vista. A hora entra por último, clareando. Só o desenho muda: a fala já está guardada inteira —
  // se a conversa for desenhada de novo no meio, ela aparece pronta
  function cvRevela(p, texto, ja, segue) {
    var h = p && p.querySelector('.cvH'), q = p && p.querySelector('.tvQuem');
    if (!p || REDUCED || !texto || ja >= texto.length || texto.indexOf('```') >= 0 || p.querySelector('.cvCp,.cvFt,img,button,details')) return;
    [].slice.call(p.childNodes).forEach(function (n) { if (n !== q && n !== h) p.removeChild(n); });
    var e = document.createElement('span'), pena = document.createElement('i'); e.className = 'cvEscr'; e.innerHTML = cvPars(texto.slice(0, ja)); pena.className = 'cvPena';
    p.insertBefore(e, h); p.insertBefore(pena, h); if (h) h.classList.add('cvHEsp');
    var w = cvEscritor({ el: function () { return e.isConnected ? e : null; }, falta: function () { return false; }, andou: function () { if (segue) segue(); },
      fim: function () { pena.classList.add('fim'); if (h) h.classList.remove('cvHEsp'); } });
    w.chega(texto, true, ja);
  }   // os três pontinhos do "digitando…"
  var CV_VISTO = 'lf_cvVisto';
  var CV_FICA = 12000;   // quanto a fala nova fica no cartão (12 s: dá para ler duas linhas com calma; depois ele some — dono 13/12 02:02)   // até quando o dono já viu as Conversas (o não lido do cartão)
  function cvDia(em) { var d = em ? new Date(em) : new Date(); return isNaN(d) ? '' : d.getFullYear() + '-' + (d.getMonth() + 1) + '-' + d.getDate(); }
  function cvHora(em) { var d = new Date(em); return isNaN(d) ? '' : ('0' + d.getHours()).slice(-2) + ':' + ('0' + d.getMinutes()).slice(-2); }
  function cvFrase(m) { return String(m.texto || (m.versiculo || {}).r || '').replace(/```/g, ''); }   // a fala numa linha (o cartão, a citação, o aviso): só com o versículo, o endereço dele
  // O OUVIDO do modo conversa — um jeito só para a conversa, o aparelho certo por baixo (conserto 10/12, dono: "apertar [o microfone]
  // fecha o app": o reconhecimento de fala do navegador não existe dentro de aplicativo Android, e o app nem tinha a permissão do microfone):
  //   no APLICATIVO = o reconhecimento do próprio Android (o plugin LfOuve, android-extra/LfOuvePlugin.java: pede a permissão e ouve);
  //                   aplicativo de antes do plugin = não sabe ouvir (o microfone não aparece — nunca mais o caminho do navegador);
  //   no NAVEGADOR  = o reconhecimento do navegador, como sempre.
  // null = este aparelho não sabe ouvir. liga(h) → { para() }, com h.lingua ('pt-BR' · 'es-US': a língua em que se ouve) · h.texto(frase, terminou) ·
  // h.nivel(0–1) (opcional) · h.erro('permissao' | 'parou').
  function cvOuvido() {
    var C = window.Capacitor;
    if (C && C.isNativePlatform && C.isNativePlatform()) return C.Plugins && C.Plugins.LfOuve ? cvOuvidoApp(C.Plugins.LfOuve) : null;
    var Rec = window.SpeechRecognition || window.webkitSpeechRecognition;
    return Rec ? cvOuvidoNav(Rec) : null;
  }
  function cvOuvidoApp(P) {
    return { liga: function (h) {
      var vivo = true, L = [], ouve = function (ev, f) { L.push(P.addListener(ev, function (d) { if (vivo) f(d || {}); })); };
      ouve('parcial', function (d) { h.texto(String(d.texto || '').trim(), false); });
      ouve('final', function (d) { h.texto(String(d.texto || '').trim(), true); });
      if (h.nivel) ouve('nivel', function (d) { h.nivel(+d.n || 0); });
      ouve('erro', function (d) { h.erro(d.motivo === 'permissao' ? 'permissao' : 'parou'); });
      P.liga({ lingua: h.lingua || 'pt-BR' }).catch(function (e) { if (vivo) h.erro(e && e.code === 'NEGADO' ? 'permissao' : 'parou'); });
      return { para: function () {
        vivo = false; L.forEach(function (x) { Promise.resolve(x).then(function (k) { if (k && k.remove) k.remove(); }, function () {}); });
        P.desliga().catch(function () {});
      } };
    } };
  }
  function cvOuvidoNav(Rec) {
    return { liga: function (h) {
      var r = new Rec(), vivo = true, med = null; r.lang = h.lingua || 'pt-BR'; r.continuous = true; r.interimResults = true;
      r.onresult = function (e) {
        var fim = '', meio = '';
        for (var i = e.resultIndex; i < e.results.length; i++) (e.results[i].isFinal ? (fim += e.results[i][0].transcript) : (meio += e.results[i][0].transcript));
        h.texto((fim || meio).trim(), !!fim.trim());
      };
      r.onend = function () { if (vivo) try { r.start(); } catch (e) { h.erro('parou'); } };   // o aparelho fecha sozinho de tempos em tempos: reabre
      r.onerror = function (e) { if (e.error === 'not-allowed' || e.error === 'service-not-allowed') h.erro('permissao'); };
      try { r.start(); } catch (e) { setTimeout(function () { if (vivo) h.erro('parou'); }, 0); }
      // o NÍVEL da voz (para o globo): o mesmo microfone, só o volume — nada é gravado nem sai do aparelho
      if (h.nivel && navigator.mediaDevices && navigator.mediaDevices.getUserMedia && window.AudioContext) navigator.mediaDevices.getUserMedia({ audio: true }).then(function (st) {
        if (!vivo) { st.getTracks().forEach(function (k) { k.stop(); }); return; }
        var ac = new AudioContext(), an = ac.createAnalyser(), d = new Uint8Array(256), mede = true; an.fftSize = 512; ac.createMediaStreamSource(st).connect(an);
        (function passo() { if (!mede) return; an.getByteTimeDomainData(d); var s = 0; for (var i = 0; i < d.length; i++) { var v = (d[i] - 128) / 128; s += v * v; }
          h.nivel(Math.min(1, Math.sqrt(s / d.length) * 4)); requestAnimationFrame(passo); })();
        med = function () { mede = false; st.getTracks().forEach(function (k) { k.stop(); }); ac.close(); };
      }).catch(function () {});
      return { para: function () { vivo = false; try { r.abort(); } catch (e) {} if (med) med(); } };
    } };
  }
  function cvCria(o) {
    var c = document.getElementById(o.id);
    if (c && c._cv) return c._cv;
    c = document.createElement('div'); c.id = o.id; c.className = 'cvz';
    c.innerHTML = '<div class="tvFundo"></div><section class="tvPainel" role="dialog" aria-label="Conversas"><span class="cvAlca" aria-hidden="true"></span><div class="tvTopo"><span class="cvG">' + CV_GLOBO + '</span>' +
      '<span class="cvTit"><b>Conversas</b><small class="cvEst"></small></span>' + (o.som ? '<button type="button" class="cvSom"></button>' : '') + '</div><div class="tvLista" aria-live="polite"></div></section>' +
      '<button type="button" class="cvCard" hidden aria-label="Abrir as conversas"></button>' +
      '<form class="tvCx"><div class="cvJunto"><div class="cvCitaCx" hidden><span class="cvCita"></span><button type="button" class="cvCitaX" aria-label="Não responder a esta mensagem">' + CV_ICO('M6 6l12 12M18 6L6 18') + '</button></div>' +
      '<div class="cvFotoCx" hidden><img class="cvMini" alt=""><span class="cvFotoTx"><b>Foto</b><small></small></span><button type="button" class="cvFotoX" aria-label="Não mandar esta foto">' + CV_ICO('M6 6l12 12M18 6L6 18') + '</button></div></div><span class="cvCampo"><button type="button" class="cvHist" aria-label="Ver as conversas">' + CV_ICO(CV_HIST) + '</button>' +
      '<textarea rows="1" maxlength="500" enterkeyhint="enter"></textarea>' +
      (o.foto ? '<button type="button" class="cvFoto" aria-label="Mandar uma foto">' + CV_ICO(CV_IMG) + '</button><input type="file" class="cvArq" accept="image/*" hidden>' : '') + '</span>' +
      '<button type="submit" class="tvEnv" aria-label="Enviar">' + CV_ICO(CV_SETA) + '</button></form>';
    var api = { el: c, msgs: [], nAnt: 0, noFim: true, suas: 0 };
    var inp = c.querySelector('textarea'), pn = c.querySelector('.tvPainel'), card = c.querySelector('.cvCard'), env = c.querySelector('.tvEnv');
    try { api.visto = +localStorage.getItem(CV_VISTO) || 0; if (!api.visto) localStorage.setItem(CV_VISTO, String(api.visto = Date.now())); } catch (e) { api.visto = Date.now(); }   // a 1ª vez: nada de antes conta como não lido
    // abrir: o cartão CRESCE e vira a janela; fechar: ela ENCOLHE de volta ao cartão (a curva e o tempo do app; reduzir movimento = sem animar)
    api.abre = function (sim, ja) {   // ja = já saiu da tela (o dedo levou a janela embora): fecha sem o encolher
      clearTimeout(api.fecha);
      if (sim) {
        c.classList.add('aberta'); document.documentElement.classList.add('tvTrava'); pn.classList.remove('encolhe');
        if (!REDUCED) { pn.classList.remove('cresce'); void pn.offsetWidth; pn.classList.add('cresce'); }
        api.noFim = true; api.desenha(); api.teclado(); return;   // abriu = na última
      }
      inp.blur(); pn.classList.remove('cresce');
      var fim = function () { pn.classList.remove('encolhe'); c.classList.remove('aberta'); document.documentElement.classList.remove('tvTrava'); api.desenha(); };
      if (REDUCED || ja || !c.classList.contains('aberta')) return fim();
      pn.classList.add('encolhe'); api.fecha = setTimeout(fim, 360);
    };
    api.teclado = function () { // o painel fica em cima do teclado (o mesmo jeito das janelas de baixo)
      if (!window.visualViewport) return;
      c.style.setProperty('--tvTec', Math.max(0, innerHeight - visualViewport.height - visualViewport.offsetTop) + 'px');
      api.segue();
    };
    // A CONVERSA SEGUE A ÚLTIMA FALA SÓ SE ELE ESTÁ NELA (dono 21/12 22:42): o único lugar que desce a lista; onde ele está é a própria rolagem
    // que diz (api.noFim). Quem subiu para ler não é puxado — nem pela fala nova, nem pelo teclado, nem pela foto, nem ao responder
    api.revela = function (em, texto, ja) { var x = em && c.querySelector('.tvLista .cvL[data-em="' + em + '"] .tvB'); if (x && c.classList.contains('aberta')) cvRevela(x, texto, ja, api.segue); };   // a fala que acabou de chegar, escrita (cvRevela)
    api.segue = function () { var L = c.querySelector('.tvLista'); if (api.noFim) L.scrollTop = L.scrollHeight; };
    // uma fala: a sua à direita; a dos outros com o rosto e "Nome · 08:40" (o desenho aprovado das Conversas)
    // O BOTÃO COPIAR (dono 06/12 22:28: "aquele botãozinho para eu poder copiar seus prompts"): o texto que a sessão escreve entre
    // ``` … ``` (o recado para o dono colar noutra sessão) vira um bloco próprio com "Copiar" ao lado — um toque, está copiado
    var cvTexto = function (t) {
      return String(t || '').split('```').map(function (x, i) {
        return i % 2 ? '<span class="cvCp"><code>' + esc(x.trim()) + '</code><button type="button" class="cvCpB" data-cp="' + esc(x.trim()) + '">Copiar</button></span>' : cvPars(x);
      }).join('');
    };
    // a rubrica do balão (o jeito do WhatsApp): a hora DENTRO dele, embaixo à direita; na sua, o ✓✓ de entregue
    var rubrica = function (m) { return '<small class="cvH">' + (m.em ? cvHora(m.em) : '') + (m.de === 'dono' && !m.indo && !m.erro ? '<i>✓✓</i>' : '') + '</small>'; };
    // RESPONDER ARRASTANDO (conversa de grupo, aprovada pelo dono 07/12 04:16 — "como no WhatsApp", work/esbocos/conversa-grupo parte B):
    // a citação = barra na cor do tema + quem falou + a 1ª linha da mensagem; a MESMA peça em cima da caixa (antes de enviar) e dentro do
    // seu balão (depois). r = {de, sessao, em}: a mensagem citada é achada na conversa pela hora (o texto não viaja; a sala guarda só isso)
    var cita = function (r) {
      if (!r || !r.em) return '';
      var x = api.msgs.filter(function (k) { return k.em === r.em && k.de !== 'dono' && k.de !== 'sistema'; })[0] || r, q = o.quem ? o.quem(x) : '';
      return '<span class="cvCita" data-em="' + esc(r.em) + '"><b>' + esc(q || '…') + '</b>' + esc(cvFrase(x).split('\n')[0]) + '</span>';
    };
    // A AULA QUE A STELLA PREPAROU (esboço 20/12; dono: "você prepara as aulas da Stella agora, solicitado e ajustado por mim aqui… eu quero a
    // mesma coisa mas lá na central"): um cartão dentro do balão dela — o nome da aula e o que tem; tocar abre a janela de ler e aprovar (o.aula)
    var cvAula = function (m) {
      var a = m.aula, ok = a.estado === 'aprovada';
      return '<button type="button" class="cvAula' + (ok ? ' ok' : '') + '" data-aula="' + api.msgs.indexOf(m) + '"><b>' + esc(a.titulo) + '</b><small>' + (ok ? 'Aprovada · está na memória' : 'Rascunho · ' + a.jeitos.length + ' jeitos de dizer · ' + a.respostas.length + ' respostas') + '</small></button>';
    };
    // O ARQUIVO QUE QUEM RESPONDE MANDOU (a entrega única; m.arquivo = {cam, tipo, nome, tam, seg}; o.arquivoDe o baixa, o.arquivoAbre o abre):
    // a IMAGEM é a MESMA peça da foto do dono (.cvFt: tocar amplia); o VÍDEO e qualquer outro arquivo são o mesmo cartão do balão (a família
    // do cartão da aula): o que é, o nome, o tamanho — tocar abre (o vídeo e o texto puro no lugar da foto ampliada; o resto vai ao aparelho)
    var cvArq = function (m) {
      var a = m.arquivo; if (!a || !o.arquivoDe) return '';
      var u = o.arquivoDe(m);
      if (a.tipo === 'imagem') return u ? '<img class="cvFt" alt="A imagem que ela mandou" src="' + esc(u) + '">' : '<small class="cvFtE">' + (u === null ? 'A imagem não carregou.' : 'Carregando a imagem…') + '</small>';
      var ext = cvArqExt(a), q = a.tipo === 'video' ? 'Vídeo' : CV_ARQ[ext] || 'Arquivo';
      var det = [q, a.seg ? Math.floor(a.seg / 60) + ':' + ('0' + Math.round(a.seg % 60)).slice(-2) : '', a.tam ? (a.tam >= 1048576 ? (a.tam / 1048576).toFixed(1).replace('.', ',') + ' MB' : Math.max(1, Math.round(a.tam / 1024)) + ' KB') : ''].filter(Boolean).join(' · ');
      return '<button type="button" class="cvAula cvArq" data-arq="' + api.msgs.indexOf(m) + '" aria-label="' + (a.tipo === 'video' ? 'Tocar o vídeo' : 'Abrir o arquivo') + '"><span class="cvArqI">' + (a.tipo === 'video' ? CV_ICO(CV_TOCA) : esc(ext.slice(0, 4).toUpperCase())) + '</span><span class="cvArqT"><b>' + esc(String(a.nome || '').replace(/\.[a-z0-9]{2,5}$/i, '')) + '</b><small>' +
        esc(u === null ? 'Não carregou. Toque de novo.' : u === 0 ? 'Baixando…' : det) + '</small></span><em aria-hidden="true">›</em></button>';   // o nome sem a extensão (o que ele é já está na linha de baixo); "›" = sai daqui (regra 16)
    };
    // O BALÃO JÁ NASCE COM O ROSTO (dono 29/12: "sem balão de pensamento antes de confirmar o robô correto"): o pedido que ainda não tem dono
    // (o PC não disse quem responde) espera sem aparecer — na lista, no título e no cartão. Um lugar só diz qual "pensando…" se vê
    var pensa = function (m) { return m.pensando && (!o.quem || !!o.quem(m)); };
    var fala = function (m) {
      if (m.pensando && !pensa(m)) return '';
      if (m.de === 'sistema') return '<p class="cvSis">' + esc(m.texto) + '</p>';   // o que o sistema fez (o pedido de tela, quem entrou), numa pílula
      if (m.de === 'dono') return '<p class="tvB eu' + (m.erro ? ' err' : '') + (m.foto ? ' comFoto' : '') + '">' + cita(m.responde) +
        (m.foto ? '<img class="cvFt" alt="A foto que o senhor mandou" src="' + esc(m.foto) + '">' : '') + esc(m.texto) + (m.indo ? ' <small>· enviando</small>' : m.erro ? ' <small>· não foi</small>' : '') + rubrica(m) + '</p>';
      var q = o.quem ? o.quem(m) : '', r = o.rosto ? o.rosto(m) : '';
      var v = m.falas && !m.pensando && o.voz ? o.voz(m) : '', vt = { preparando: 'preparando a voz', falando: 'falando', sem: 'sem voz agora' }[v];
      return '<div class="cvL' + (v ? ' comVoz' : '') + '"' + (o.responde && m.em && !m.pensando ? ' data-em="' + esc(m.em) + '"' : '') + '>' + cvRostoHtml(r, m.pensando && !q ? '' : (q.split(' · ').pop() || '?').slice(0, 1)) +   // o balão ainda sem dono (21/12): o lugar do rosto vazio e nenhum nome, até o PC dizer quem responde
        '<p class="tvB cl' + (m.erro ? ' err' : '') + '">' + (q || vt ? '<small class="tvQuem">' + esc(q) + (vt ? '<span> · ' + esc(vt) + '</span>' : '') + '</small>' : '') +
        // TRABALHANDO (o "digitando…" do WhatsApp + a Stella trabalhando, 12/12 18:30): os três pontinhos em onda e o passo em que o pedido está
        // (o andamento que o robô escreve: "chamando a TRACO…", "lendo APP-MAPA.md…", "conferindo…"); sem passo, "pensando…"
        (m.pensando ? (m.escrevendo ? '<span class="cvEscr">' + cvTexto(m.escrevendo) + '</span><i class="cvPena" aria-hidden="true"></i>' + (o.camera && m.camera ? o.camera(m) : '') : '<span class="cvTrab">' + CV_PTS + '<small>' + esc(m.passo || 'pensando…') + '</small></span>' + (o.camera ? o.camera(m) : '')) : cvArq(m) + (m.versiculo ? elVers(m.versiculo) : '') + cvTexto(m.texto) + (m.aula ? cvAula(m) : '') + rubrica(m)) + '</p>' +
        (v ? '<button type="button" class="cvVoz' + (v === 'falando' ? ' on' : v === 'pronta' ? '' : ' esp') + '" data-i="' + api.msgs.indexOf(m) + '" aria-label="' + (v === 'falando' ? 'Parar a voz' : 'Ouvir de novo') + '">' + CV_ICO(CV_SOM) + '</button>' : '') + '</div>';
    };
    api.desenha = function (lista) {
      if (lista) api.msgs = lista;
      var ph = o.ph(); if (inp.placeholder !== ph) { inp.placeholder = ph; inp.setAttribute('aria-label', ph); }
      var L = c.querySelector('.tvLista'), hoje = cvDia(), dias = {}, ordem = [], sm = c.querySelector('.cvSom');
      if (sm) { var lig = o.som(), ih = CV_ICO(lig ? CV_SOM : CV_MUDO); sm.setAttribute('aria-pressed', lig); sm.setAttribute('aria-label', lig ? 'Desligar a voz dos robôs' : 'Ligar a voz dos robôs'); if (sm.innerHTML !== ih) sm.innerHTML = ih; }
      api.msgs.forEach(function (m) { var d = cvDia(m.em); if (!dias[d]) { dias[d] = []; ordem.push(d); } dias[d].push(m); });
      var ant = ordem.filter(function (d) { return d !== hoje; }).reverse();
      var h = !api.msgs.length ? '<p class="tvVazio">' + esc(o.vazio) + '</p>' :
        (dias[hoje] ? '<div class="lbl">Hoje</div>' + dias[hoje].map(fala).join('') : '') +
        (ant.length ? '<div class="lbl">Antes</div>' + ant.map(function (d) {
          var ms = dias[d], p = ms[0].em ? new Date(ms[0].em) : null, titulo = cvFrase(ms.filter(function (m) { return m.de === 'dono'; })[0] || ms[0]);
          return '<details class="cvAnt"><summary><span>' + esc(titulo.slice(0, 48)) + '</span><small>' + (p ? ('0' + p.getDate()).slice(-2) + '/' + ('0' + (p.getMonth() + 1)).slice(-2) : '') + '</small></summary>' + ms.map(fala).join('') + '</details>';
        }).join('') : '');
      // desenha só o que mudou — contra o que ELE escreveu da última vez (api.escrito), não contra a tela: a animação do balão que nasce e o dia
      // aberto mudam a tela, e ela parecia sempre diferente. QUEM LÊ EM CIMA FICA ONDE ESTÁ (dono 21/12 22:42: "não consigo subir a conversa,
      // ele fica puxando pra baixo"): só desce se ele estava no fim ou se acabou de mandar uma fala; o dia que ele abriu continua aberto
      if (api.escrito !== h) {
        var suas = api.msgs.filter(function (m) { return m.de === 'dono'; }).length, onde = L.scrollTop, abertos = [].map.call(L.querySelectorAll('.cvAnt[open] summary'), function (x) { return x.textContent; });
        L.innerHTML = api.escrito = h;
        if (abertos.length) [].forEach.call(L.querySelectorAll('.cvAnt'), function (x) { if (abertos.indexOf(x.querySelector('summary').textContent) >= 0) x.open = true; });
        if (suas > api.suas) api.noFim = true;
        api.suas = suas; L.scrollTop = onde; api.segue();
        if (api.msgs.length > api.nAnt && api.nAnt && !REDUCED && L.lastElementChild) L.lastElementChild.classList.add('nasce');
      }
      api.nAnt = api.msgs.length;
      var tr = api.msgs.filter(pensa).pop(), est = c.querySelector('.cvEst'), qt = tr && o.quem ? o.quem(tr) : '', et = !tr ? '' : qt ? qt + (tr.escrevendo ? ' está digitando…' : ' está pensando…') : 'pensando…';   // o título segue o balão (dono 14/12 13:34)
      if (est.textContent !== et) est.textContent = et;
      api.ultima();
    };
    // O BOTÃO REDONDO: um lugar, um botão por vez (o WhatsApp) — o campo vazio = o MICROFONE (o modo conversa); com texto = o ENVIAR.
    // Aparelho que não sabe ouvir = sempre o Enviar.
    api.botao = function () {
      var tx = !ouv && (!!inp.value.trim() || !!api.anexo || !OUV), k = tx ? 'env' : ouv ? 'ouve' : 'mic';
      if (env.dataset.k === k) return; env.dataset.k = k;
      env.innerHTML = CV_ICO(tx ? CV_SETA : CV_MIC); env.type = tx ? 'submit' : 'button';
      env.classList.toggle('mic', !tx); env.classList.toggle('on', k === 'ouve'); env.setAttribute('aria-pressed', k === 'ouve');
      env.setAttribute('aria-label', tx ? 'Enviar' : k === 'ouve' ? 'Parar de ouvir' : 'Conversar falando');
    };
    // FECHADA: O CARTÃO DA CONVERSA (aprovado 12/12 20:52 — a linha da lista de conversas do WhatsApp): quem falou por último, a fala, a
    // hora e o não lido; alguém trabalhando = ele, os pontinhos e o passo. A resposta nova também sai de onde quem fala está (o.fala: o
    // balão na Stella, a câmera, o ponteiro) — UMA vez por chegada, quem decide é o chat-unico. Aberta: a resposta entra direto na conversa.
    api.ultima = function () {
      var M = api.msgs, z = M[M.length - 1], aberta = c.classList.contains('aberta');
      if (aberta) { if (z && z.de !== 'dono' && z.de !== 'sistema' && !z.pensando && api.respostaNova) api.respostaNova(z); api.viu(); }
      var u = M.filter(pensa).pop() || M.filter(function (m) { return m.de !== 'sistema' && !m.pensando; }).pop();
      if (!u) { card.hidden = true; card._h = ''; return; }
      var dono = u.de === 'dono', q = dono ? 'Você' : (o.quem ? o.quem(u) : ''), r = dono ? '' : (o.rosto ? o.rosto(u) : '');
      var nl = aberta ? 0 : M.filter(function (m) { return m.de !== 'dono' && m.de !== 'sistema' && !m.pensando && (Date.parse(m.em) || 0) > api.visto; }).length;
      var tx = u.pensando ? CV_PTS + esc(u.passo || 'pensando…') : esc(cvFrase(u));
      var h = cvRostoHtml(r, dono ? 'V' : u.pensando && !q ? '' : (q.split(' · ').pop() || '?').slice(0, 1)) +
        '<span class="cvCt"><b>' + esc(q) + '<em>' + (u.em ? cvHora(u.em) : '') + '</em></b><span class="cvCl' + (u.pensando ? ' dig' : '') + '"><span class="cvTx">' + tx + '</span>' + (nl ? '<i class="cvNl">' + nl + '</i>' : '') + '</span></span>';
      // O CARTÃO SOME DEPOIS DE UM TEMPO (dono 13/12 02:02: "deveria desaparecer depois de um tempo"): cada fala nova fica CV_FICA e sai;
      // quem está digitando fica enquanto digita; a próxima fala o traz de volta. As Conversas continuam no ícone da caixa.
      var chave = u.pensando ? 'p' : u.de + '|' + (u.em || '') + '|' + u.texto;
      if (card._sumiu === chave) { card.hidden = true; card._h = ''; }
      else {
      if (card.hidden) { card.hidden = false; if (!REDUCED) { card.classList.remove('entra'); void card.offsetWidth; card.classList.add('entra'); } }
      if (card._chave !== chave) { card._chave = chave; clearTimeout(api.somem); if (!u.pensando) api.somem = setTimeout(function () { card._sumiu = chave; api.ultima(); }, CV_FICA); }
      if (card._h !== h) {   // a fala nova: a velha sobe e some, a nova entra por baixo; o não lido salta
        var velha = card._h && card.querySelector('.cvTx');
        var tro = velha && card._t !== (u.pensando ? 'p' : u.de + '|' + u.texto);
        card.innerHTML = h; card._h = h; card._t = u.pensando ? 'p' : u.de + '|' + u.texto;
        if (tro && !REDUCED) { var n = card.querySelector('.cvTx'), cl = card.querySelector('.cvCl'); velha.classList.add('sai'); cl.insertBefore(velha, n); n.classList.add('entra'); setTimeout(function () { velha.remove(); }, 360); }
      }
      }
      if (aberta) return;
      var ult = M.filter(function (m) { return m.de !== 'sistema' && !m.pensando; }).pop();
      if (ult && ult.de === 'dono') { if (o.fala) o.fala(null); }   // a vez do dono: os balões de antes saem
      else if (ult) { if (o.fala) o.fala(ult); if (api.respostaNova) api.respostaNova(ult); }
    };
    api.viu = function () {   // abriu as Conversas: tudo o que chegou até agora está lido
      var t = Date.now(); if (t - api.visto < 1000) return; api.visto = t; try { localStorage.setItem(CV_VISTO, String(t)); } catch (e) {}
    };
    api.remove = function () { if (c.classList.contains('aberta')) api.abre(false); if (api.para) api.para(); c.remove(); };
    c.querySelector('.cvHist').onclick = card.onclick = function () { api.abre(true); };
    c.addEventListener('click', function (e) {   // o Copiar de cada bloco, o alto-falante de cada fala e a chave de som (um ouvinte só para a conversa inteira)
      var z = e.target.closest && e.target.closest('.cvVoz, .cvSom');
      if (z) { e.stopPropagation(); if (z.classList.contains('cvSom')) o.somMuda(); else if (api.msgs[z.dataset.i]) o.vozToque(api.msgs[z.dataset.i]); return; }
      var au = e.target.closest && e.target.closest('.cvAula');
      if (au) { e.stopPropagation(); if (o.aula && api.msgs[au.dataset.aula]) o.aula(api.msgs[au.dataset.aula]); return; }
      var b = e.target.closest && e.target.closest('.cvCpB'); if (!b) return;
      e.stopPropagation(); var t = b.dataset.cp, ok = function () { lfToast('Copiado', 'ok'); };
      var velho = function () { var a = document.createElement('textarea'); a.value = t; a.setAttribute('readonly', ''); a.style.position = 'fixed'; a.style.opacity = '0'; document.body.appendChild(a); a.select(); var r = false; try { r = document.execCommand('copy'); } catch (x) {} a.remove(); r ? ok() : lfToast('Não deu para copiar', 'erro'); };
      if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(t).then(ok, velho); else velho();
    });
    // puxar a caixa (ou o cartão) para cima abre as Conversas; puxar a janela para baixo pela ALÇA fecha (o jeito das janelas de baixo)
    var y0 = null, cx = c.querySelector('.tvCx');
    cx.addEventListener('touchstart', function (e) { y0 = e.touches[0].clientY; }, { passive: true });
    cx.addEventListener('touchend', function (e) { if (y0 !== null && y0 - e.changedTouches[0].clientY > 40) api.abre(true); y0 = null; });
    // ARRASTAR PARA FECHAR (ajuste aprovado 12/12 21:34, dono 21:10: "a janela se mova acompanhando o dedo… às vezes dou o swipe e ele
    // não fecha"): a janela SEGUE o dedo; soltou depois de descer 1/4 da altura, ou num puxão rápido = fecha (encolhe); senão volta.
    // A alça e o cabeçalho arrastam sempre; na lista, só quando ela já está no topo (senão o dedo rola a conversa) — a raiz do "não fecha":
    // a lista abre na última mensagem, quase nunca no topo, e antes o gesto inteiro valia só com ela no topo.
    var arr = null, resp = null, lista = pn.querySelector('.tvLista');
    pn.addEventListener('touchstart', function (e) {
      var cab = e.target.closest && e.target.closest('.cvAlca, .tvTopo');
      if (e.target.closest && e.target.closest('button') && !cab) return;
      arr = (cab || lista.scrollTop <= 0) ? { y: e.touches[0].clientY, t: Date.now(), d: 0, cab: !!cab } : null;
      pn.classList.remove('volta');
    }, { passive: true });
    pn.addEventListener('touchmove', function (e) {
      if (!arr) return;
      if (resp && resp.lado) { arr = null; pn.classList.remove('arrasta'); pn.style.transform = ''; return; }   // o dedo foi de lado: é responder, não fechar
      var d = e.touches[0].clientY - arr.y;
      if (!arr.cab && lista.scrollTop > 0) { arr = null; return; }   // a lista rolou: o dedo é da conversa
      if (d <= 0) { if (arr.d) { arr.d = 0; pn.style.transform = ''; } return; }
      if (!arr.cab && e.cancelable) e.preventDefault();
      arr.d = d; pn.classList.add('arrasta'); pn.style.transform = 'translateY(' + d + 'px)';
    }, { passive: false });
    pn.addEventListener('touchend', function () {
      if (!arr) return; var a = arr; arr = null; pn.classList.remove('arrasta');
      if (!a.d) return;
      var rapido = a.d / Math.max(1, Date.now() - a.t) > 0.6, longe = a.d > pn.offsetHeight / 4;
      if (rapido || longe) {   // a janela continua descendo para fora, na mesma curva, e fecha
        pn.classList.add('volta'); pn.style.transform = 'translateY(' + pn.offsetHeight + 'px)';
        setTimeout(function () { pn.classList.remove('volta'); pn.style.transform = ''; api.abre(false, true); }, REDUCED ? 0 : 360); return;
      }
      pn.classList.add('volta'); pn.style.transform = '';
    });
    c.querySelector('.tvFundo').onclick = function () { api.abre(false); };
    c.querySelector('form').onsubmit = function (ev) { ev.preventDefault(); var t = inp.value.trim(); if (!t && !api.anexo) return; inp.value = ''; var r = api.resp, f = api.anexo; api.responde(null); api.anexa(null); api.botao(); o.envia(t, api, r, f); };
    // A FOTO (proposta 13/12, dono 00:52: "aproveitando para poder enviar imagens"): o ícone dentro da caixa abre a escolha do próprio
    // aparelho (a câmera ou a galeria); a foto é reduzida AQUI (até 1600 px, JPEG — o que sobe é leve) e espera na mesma faixa da citação,
    // em cima da caixa, com o × para desistir; o texto escrito vai junto, como legenda. Sem texto, o redondo já é o Enviar.
    api.anexo = null;
    api.anexa = function (f) {
      api.anexo = f || null; var x = c.querySelector('.cvFotoCx'); if (!x) return;
      x.hidden = !f; c.classList.toggle('cvComFoto', !!f);
      if (f) { x.querySelector('.cvMini').src = f.url; x.querySelector('small').textContent = f.w + ' × ' + f.h + ' · ' + Math.max(1, Math.round(f.kb)) + ' KB'; api.segue(); }
      api.botao();
    };
    if (o.foto) {
      var arq = c.querySelector('.cvArq');
      c.querySelector('.cvFoto').onclick = function () { arq.value = ''; arq.click(); };
      c.querySelector('.cvFotoX').onclick = function () { api.anexa(null); inp.focus(); };
      arq.onchange = function () {
        var a = arq.files && arq.files[0]; if (!a || !/^image\//.test(a.type)) return;
        var u = URL.createObjectURL(a), im = new Image();
        im.onload = function () {
          var k = Math.min(1, 1600 / Math.max(im.naturalWidth, im.naturalHeight)), w = Math.round(im.naturalWidth * k), h = Math.round(im.naturalHeight * k), cv = document.createElement('canvas');
          cv.width = w; cv.height = h; cv.getContext('2d').drawImage(im, 0, 0, w, h); URL.revokeObjectURL(u);
          var url = cv.toDataURL('image/jpeg', 0.82); api.anexa({ url: url, w: w, h: h, kb: url.length * 0.75 / 1024 }); inp.focus();
        };
        im.onerror = function () { URL.revokeObjectURL(u); lfToast('Não deu para abrir esta foto', 'erro'); };
        im.src = u;
      };
    }
    var ondeEsta = function () { if (lista.clientHeight) api.noFim = lista.scrollHeight - lista.scrollTop - lista.clientHeight < 48; };
    lista.addEventListener('scroll', ondeEsta, { passive: true }); lista.addEventListener('toggle', ondeEsta, true);   // rolou, ou abriu um dia
    api.resp = null;
    api.responde = function (m) {   // m = a mensagem de quem respondeu (null = desfaz): a faixa em cima da caixa mostra a quem vai
      api.resp = m ? { de: m.de, sessao: m.sessao || '', em: m.em } : null;
      var f = c.querySelector('.cvCitaCx'); f.hidden = !m; f.firstElementChild.outerHTML = m ? cita(api.resp) : '<span class="cvCita"></span>';
      c.classList.toggle('cvCitando', !!m);   // a janela abre o lugar da faixa (ela nunca cobre a última mensagem)
      if (m) { try { navigator.vibrate && navigator.vibrate(10); } catch (x) {} inp.focus(); api.segue(); }
    };
    c.querySelector('.cvCitaX').onclick = function () { api.responde(null); inp.focus(); };
    // O GESTO: arrastar o balão de quem falou para a DIREITA, só na horizontal (na vertical a lista rola e a janela fecha como sempre):
    // ele segue o dedo até 72 px; passou de 56 px = responde, com o toque leve. Solto, volta ao lugar na curva única do app.
    if (o.responde) lista.addEventListener('touchstart', function (e) {
      var b = e.target.closest && e.target.closest('.cvL[data-em]');
      resp = b ? { b: b, x: e.touches[0].clientX, y: e.touches[0].clientY, dx: 0, lado: null } : null;
    }, { passive: true });
    if (o.responde) lista.addEventListener('touchmove', function (e) {
      if (!resp) return; var dx = e.touches[0].clientX - resp.x, dy = e.touches[0].clientY - resp.y;
      if (resp.lado === null && Math.abs(dx) + Math.abs(dy) > 8) resp.lado = Math.abs(dx) > Math.abs(dy) * 1.5 && dx > 0;
      if (!resp.lado) return;
      resp.dx = Math.max(0, Math.min(dx, 72)); resp.b.classList.add('cvArr'); resp.b.style.transform = 'translateX(' + resp.dx + 'px)';
      resp.b.style.setProperty('--rp', Math.min(1, resp.dx / 56).toFixed(2));   // a setinha de responder nasce atrás do balão (o WhatsApp)
      if ((resp.dx >= 56) !== resp.b.classList.contains('cvVai')) { resp.b.classList.toggle('cvVai'); if (resp.dx >= 56) try { navigator.vibrate && navigator.vibrate(8); } catch (x) {} }
    }, { passive: true });
    if (o.responde) lista.addEventListener('touchend', function () {
      if (!resp) return; var b = resp.b, vai = resp.lado && resp.dx >= 56; resp = null;
      b.classList.remove('cvArr', 'cvVai'); b.style.transform = ''; b.style.removeProperty('--rp');
      if (vai) api.responde(api.msgs.filter(function (k) { return k.em === b.dataset.em && k.de !== 'dono'; })[0] || null);
    });
    c.addEventListener('click', function (e) {   // tocar numa citação (dentro de um balão) rola até a mensagem citada; numa foto, ela abre grande
      var ft = e.target.closest && e.target.closest('.cvFt'); if (ft && typeof zoomFoto === 'function') { e.stopPropagation(); return zoomFoto(ft.src); }
      var aq = e.target.closest && e.target.closest('[data-arq]'); if (aq && o.arquivoAbre) { e.stopPropagation(); return o.arquivoAbre(api.msgs[+aq.getAttribute('data-arq')]); }
      var q = e.target.closest && e.target.closest('.tvB .cvCita'); if (!q) return;
      var a = c.querySelector('.cvL[data-em="' + q.dataset.em + '"]'); if (a) a.scrollIntoView({ block: 'center', behavior: REDUCED ? 'auto' : 'smooth' });
    });
    inp.addEventListener('input', function () { api.botao(); });
    // A CAIXA DE ESCREVER TEM VÁRIAS LINHAS (dono 20/12: "como por exemplo / desta forma — e eu não consigo fazer isso no app"): ela cresce com o
    // texto (o estilo: field-sizing) até 5 linhas e a lista sobe junto — a altura dela é medida UMA vez aqui (--cvCampo) e quem reserva o
    // espaço embaixo da lista a lê. No celular o Enter do teclado é linha nova (envia o botão redondo); no teclado de mesa, Enter envia e
    // Shift+Enter é linha nova (como era o Enter até aqui).
    if (window.ResizeObserver) new ResizeObserver(function () { c.style.setProperty('--cvCampo', inp.offsetHeight + 'px'); }).observe(inp);
    inp.addEventListener('keydown', function (ev) { if (ev.key === 'Enter' && !ev.shiftKey && !ev.isComposing && window.matchMedia && matchMedia('(pointer:fine)').matches) { ev.preventDefault(); c.querySelector('form').requestSubmit(); } });
    // O MICROFONE = O MODO CONVERSA (dono 05/12 22:19–22:31: falar sem segurar): um toque liga, outro desliga. Ligado, o aparelho ouve
    // sem parar; quando você para de falar, a frase vai SOZINHA — mas só se começar com um NOME de quem está na conversa (o.nomes:
    // "Titan, …", "Argus, …"); o resto (a loja falando em volta) é ignorado. As respostas também são FALADAS (a voz do próprio
    // aparelho, grátis). O nível da sua voz vai para o.ouve(0–1) (a Stella: o globo pulsa). Desliga sozinho quando a conversa sai da
    // tela, o app vai para o fundo ou depois de 2 min sem nenhuma fala. Aparelho que não sabe ouvir = o microfone não aparece.
    var OUV = cvOuvido(), ouv = null, ouvL = '', quieto = 0, fala0 = 0;
    var semAcento = function (s) { return String(s || '').normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase(); };
    api.chamado = function (txt) {   // a frase começa com um nome? (só ela vira mensagem)
      var n = semAcento(txt).replace(/^[^a-z]+/, ''), L = (o.nomes ? o.nomes() : []).map(semAcento);
      return L.some(function (x) { return n.indexOf(x) === 0 && !/[a-z]/.test(n.charAt(x.length)); });
    };
    api.ouvindo = function (sim, nivel, parcial) {   // o desenho do modo conversa (também usado pelas fotos do esboço)
      c.classList.toggle('ouve', !!sim);
      if (parcial !== undefined) inp.value = parcial;
      api.botao();
      if (o.ouve) o.ouve(sim ? Math.max(0, Math.min(1, +nivel || 0)) : 0, !!sim);
    };
    var para = function () {
      if (!ouv) return; var r = ouv; ouv = null; clearInterval(quieto); r.para();
      api.ouvindo(false); inp.value = '';
    };
    var liga = function () {
      fala0 = Date.now(); api.ouvindo(true, 0, '');
      // OUVE NA LÍNGUA DA CONVERSA (dono 10/12 19:50: falou "buen día" e o aparelho escreveu "bom dia" — ouvia sempre em português):
      // o.lingua() = a língua da última resposta do robô; se ela mudar com o microfone ligado, ele religa na língua nova (respostaNova)
      ouvL = o.lingua ? o.lingua() : 'pt-BR';
      var eu = ouv = OUV.liga({
        lingua: ouvL,
        texto: function (t, terminou) {   // parou de falar: vai, se chamou alguém
          if (ouv !== eu) return; fala0 = Date.now(); api.ouvindo(true, api.nivel || 0.5, t);
          if (terminou && t) { inp.value = ''; if (api.chamado(t)) o.envia(t, api); }
        },
        nivel: o.ouve ? function (n) { if (ouv !== eu) return; api.nivel = n; o.ouve(n, true); } : null,
        erro: function (m) { if (ouv !== eu) return; para(); if (m === 'permissao') lfToast('Sem permissão para o microfone', 'erro'); }
      });
      api.botao();
      quieto = setInterval(function () { if (Date.now() - fala0 > 120000 || document.hidden || !c.isConnected) para(); }, 2000);
    };
    api.para = para;
    env.addEventListener('click', function (e) {   // o botão redondo: com o campo vazio é o microfone (com texto, o submit envia)
      if (!OUV || (!ouv && inp.value.trim())) return;
      e.preventDefault(); if (ouv) para(); else liga();
    });
    // as respostas faladas pela voz do APARELHO, só com o modo conversa ligado e a chave de som ligada — para quem ainda não tem voz
    // própria; a fala que tem etiquetas no banco (m.falas: hoje o Argus) toca com a voz dele, pelo banco de falas (falas.js)
    api.diz = function (txt) {
      if (!ouv || !window.speechSynthesis || !txt || (o.som && !o.som())) return;
      var u = new SpeechSynthesisUtterance(txt); u.lang = 'pt-BR'; speechSynthesis.cancel(); speechSynthesis.speak(u);
    };
    var falou = {};
    api.respostaNova = function (m) {
      var k = (m.em || '') + '|' + m.texto; if (falou[k]) return; falou[k] = 1; if (!m.falas) api.diz(m.texto);
      if (ouv && o.lingua && o.lingua() !== ouvL) { para(); liga(); }   // a conversa mudou de língua: o ouvido muda junto
    };
    document.addEventListener('keydown', function (ev) { if (ev.key === 'Escape' && c.classList.contains('aberta')) api.abre(false); });
    if (window.visualViewport) visualViewport.addEventListener('resize', api.teclado);
    c._cv = api; document.body.appendChild(c); api.botao(); api.desenha();
    return api;
  }
