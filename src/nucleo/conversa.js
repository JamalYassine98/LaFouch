  // ===== A CONVERSA — UM COMPONENTE SÓ (dono 03/12 08:40: "uma caixa de conversa única"; 05/12 17:19: "é o mesmo chat") =====
  // O CHAT ÚNICO (aprovado 08/12, work/esbocos/chat-todo-lugar): UMA conversa para o app inteiro (src/nucleo/chat-unico.js diz com
  // quem se fala e para onde vai). Dois estados — sai o botão redondo ("na janela de conversas eu já falo com o robô"):
  //   FECHADA: a BARRA presa embaixo em todas as telas (a tela reserva o lugar dela: nunca cobre um botão);
  //   ABERTA: a janela "Conversas" com a caixa DENTRO dela (uma peça só); abre na última mensagem, sobe com o teclado, fecha no ⌄, Esc ou fora.
  // A caixa: o ÍCONE DE CONVERSAS no começo (um toque abre a janela "Conversas": hoje inteira + as anteriores ⌄; puxar a caixa para
  // cima também abre — aprovado 03/12 09:09, opção A), o campo "Fale com …" com o MICROFONE dentro e o enviar redondo ao lado.
  // FECHADA: a sua mensagem fica logo acima da caixa até alguém responder; a resposta aparece em BALÃO no lugar de quem falou
  // (o.fala(m) devolve true quando a tela tem esse lugar: a câmera na Reunião, o robô na Stella) — senão, acima da caixa, com o nome.
  // Padrão de TODAS as conversas (dono 05/12 22:21–22:28: "padronizar o chat da Stella com o chat flutuante").
  var CV_ICO = function (d) { return '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="' + d + '"/></svg>'; };
  var CV_MIC = 'M12 3a3 3 0 0 1 3 3v5a3 3 0 0 1-6 0V6a3 3 0 0 1 3-3zM5 11a7 7 0 0 0 14 0M12 18v3';
  // o: { id, ph ("Fale com …"), vazio (texto da conversa vazia), quem(m) (o nome de quem falou, ou ''), rosto(m) (a foto, ou ''),
  //      fala(m) (põe a resposta no lugar de quem falou; true = pôs), nomes() (quem pode ser chamado no modo conversa),
  //      ouve(nível 0–1, ligado) (o modo conversa: a tela reage à voz), envia(texto),
  //      voz(m) (o estado da fala do banco: preparando · pronta · falando · sem), vozToque(m), som() / somMuda() (a chave de som),
  //      lingua() (a língua em que o microfone ouve: a da conversa) }
  var CV_SOM = 'M4 10v4h3l5 4V6l-5 4zM15.5 9.5a3.5 3.5 0 0 1 0 5M18 7a7 7 0 0 1 0 10', CV_MUDO = 'M4 10v4h3l5 4V6l-5 4zM16 10l4 4M20 10l-4 4';   // o alto-falante (a voz dos robôs)
  var CV_HIST = 'M4 5h11v8H8l-4 3zM18 9h2v8h-1v3l-4-3h-4';   // dois balões (o ícone de Conversas)
  function cvDia(em) { var d = em ? new Date(em) : new Date(); return isNaN(d) ? '' : d.getFullYear() + '-' + (d.getMonth() + 1) + '-' + d.getDate(); }
  function cvHora(em) { var d = new Date(em); return isNaN(d) ? '' : ('0' + d.getHours()).slice(-2) + ':' + ('0' + d.getMinutes()).slice(-2); }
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
    c.innerHTML = '<div class="tvFundo"></div><section class="tvPainel" role="dialog" aria-label="Conversas"><span class="cvAlca" aria-hidden="true"></span><div class="tvTopo"><b>Conversas</b>' +
      (o.som ? '<button type="button" class="cvSom"></button>' : '') +
      '<button type="button" class="tvFecha" aria-label="Fechar as conversas">' + CV_ICO('M6 9l6 6 6-6') + '</button></div><div class="tvLista" aria-live="polite"></div></section>' +
      '<div class="cvUlt" aria-live="polite"></div>' +
      '<form class="tvCx"><span class="cvCampo"><button type="button" class="cvHist" aria-label="Ver as conversas">' + CV_ICO(CV_HIST) + '</button>' +
      '<input type="text" maxlength="500" aria-label="' + esc(o.ph) + '" placeholder="' + esc(o.ph) + '">' +
      '<button type="button" class="cvMic" aria-label="Falar em vez de escrever">' + CV_ICO(CV_MIC) + '</button></span>' +
      '<button type="submit" class="tvEnv" aria-label="Enviar">' + CV_ICO('M5 12h14M13 6l6 6-6 6') + '</button></form>';
    var api = { el: c, msgs: [] };
    var inp = c.querySelector('input');
    api.abre = function (sim) {
      c.classList.toggle('aberta', !!sim); document.documentElement.classList.toggle('tvTrava', !!sim);
      if (sim) { api.desenha(); api.teclado(); } else inp.blur();
    };
    api.teclado = function () { // o painel fica em cima do teclado (o mesmo jeito das janelas de baixo)
      if (!window.visualViewport) return;
      c.style.setProperty('--tvTec', Math.max(0, innerHeight - visualViewport.height - visualViewport.offsetTop) + 'px');
      var L = c.querySelector('.tvLista'); if (L) L.scrollTop = L.scrollHeight;
    };
    // uma fala: a sua à direita; a dos outros com o rosto e "Nome · 08:40" (o desenho aprovado das Conversas)
    // O BOTÃO COPIAR (dono 06/12 22:28: "aquele botãozinho para eu poder copiar seus prompts"): o texto que a sessão escreve entre
    // ``` … ``` (o recado para o dono colar noutra sessão) vira um bloco próprio com "Copiar" ao lado — um toque, está copiado
    var cvTexto = function (t) {
      return String(t || '').split('```').map(function (x, i) {
        return i % 2 ? '<span class="cvCp"><code>' + esc(x.trim()) + '</code><button type="button" class="cvCpB" data-cp="' + esc(x.trim()) + '">Copiar</button></span>' : esc(x);
      }).join('');
    };
    var fala = function (m) {
      if (m.de === 'dono') return '<p class="tvB eu' + (m.erro ? ' err' : '') + '">' + esc(m.texto) + (m.indo ? ' <small>· enviando</small>' : m.erro ? ' <small>· não foi</small>' : '') + '</p>';
      var q = o.quem ? o.quem(m) : '', r = o.rosto ? o.rosto(m) : '';
      var v = m.falas && !m.pensando && o.voz ? o.voz(m) : '', vt = { preparando: 'preparando a voz', falando: 'falando', sem: 'sem voz agora' }[v];
      return '<div class="cvL' + (v ? ' comVoz' : '') + '">' + (r ? '<img class="cvRosto" alt="" src="' + esc(r) + '">' : '<span class="cvRosto">' + esc((q.split(' · ').pop() || '?').slice(0, 1)) + '</span>') +
        '<p class="tvB cl' + (m.erro ? ' err' : '') + '"><small class="tvQuem">' + esc([q, m.em && cvHora(m.em), vt].filter(Boolean).join(' · ')) + '</small>' +
        // A STELLA TRABALHANDO (dono 12/12 18:30: "algo assim mas com a stella no lugar"): o globo com a cruz respirando e o passo em que o
        // pedido está (o andamento que o robô escreve: "chamando a ESBOCO…", "lendo APP-MAPA.md…", "conferindo…"); sem passo, "pensando…"
        (m.pensando ? '<span class="cvTrab"><svg class="cvStella" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="10"/><path d="M12 6v12M8.5 10h7"/></svg><small>' + esc(m.passo || 'pensando…') + '</small></span>' : cvTexto(m.texto)) + '</p>' +
        (v ? '<button type="button" class="cvVoz' + (v === 'falando' ? ' on' : v === 'pronta' ? '' : ' esp') + '" data-i="' + api.msgs.indexOf(m) + '" aria-label="' + (v === 'falando' ? 'Parar a voz' : 'Ouvir de novo') + '">' + CV_ICO(CV_SOM) + '</button>' : '') + '</div>';
    };
    api.desenha = function (lista) {
      if (lista) api.msgs = lista;
      var L = c.querySelector('.tvLista'), hoje = cvDia(), dias = {}, ordem = [], sm = c.querySelector('.cvSom');
      if (sm) { var lig = o.som(), ih = CV_ICO(lig ? CV_SOM : CV_MUDO); sm.setAttribute('aria-pressed', lig); sm.setAttribute('aria-label', lig ? 'Desligar a voz dos robôs' : 'Ligar a voz dos robôs'); if (sm.innerHTML !== ih) sm.innerHTML = ih; }
      api.msgs.forEach(function (m) { var d = cvDia(m.em); if (!dias[d]) { dias[d] = []; ordem.push(d); } dias[d].push(m); });
      var ant = ordem.filter(function (d) { return d !== hoje; }).reverse();
      var h = !api.msgs.length ? '<p class="tvVazio">' + esc(o.vazio) + '</p>' :
        (dias[hoje] ? '<div class="lbl">Hoje</div>' + dias[hoje].map(fala).join('') : '') +
        (ant.length ? '<div class="lbl">Antes</div>' + ant.map(function (d) {
          var ms = dias[d], p = ms[0].em ? new Date(ms[0].em) : null, titulo = (ms.filter(function (m) { return m.de === 'dono'; })[0] || ms[0]).texto;
          return '<details class="cvAnt"><summary><span>' + esc(titulo.slice(0, 48)) + '</span><small>' + (p ? ('0' + p.getDate()).slice(-2) + '/' + ('0' + (p.getMonth() + 1)).slice(-2) : '') + '</small></summary>' + ms.map(fala).join('') + '</details>';
        }).join('') : '');
      if (L.innerHTML !== h) { L.innerHTML = h; L.scrollTop = L.scrollHeight; }   // desenha só o que mudou (a tela parada não muda), sempre na última
      api.ultima();
    };
    // presa: a sua última mensagem acima da caixa até responderem; a resposta vai para o lugar de quem falou (o.fala) ou fica aqui
    api.ultima = function () {
      var u = c.querySelector('.cvUlt'), M = api.msgs, i = M.length - 1;
      if (c.classList.contains('aberta')) {   // a janela aberta: a resposta entra direto na conversa (sem balão nem aviso)
        var z = M[i]; if (z && z.de !== 'dono' && !z.pensando && api.respostaNova) api.respostaNova(z);
        if (u.innerHTML) u.innerHTML = ''; return;
      }
      while (i >= 0 && M[i].de !== 'dono' && M[i].pensando) i--;
      var m = M[i], h = '';
      if (m && m.de === 'dono') { h = '<p class="tvB eu">' + esc(m.texto) + '</p>'; if (o.fala) o.fala(null); }   // a sua vez: os balões de antes saem
      else if (m && !m.pensando && cvDia(m.em) === cvDia()) {   // só a resposta de HOJE vira balão (a conversa de ontem fica nas Conversas)
        // a cada desenho (a tela pode ter sido redesenhada, a cena 3D pode ter nascido agora): o.fala é idempotente — põe ou mantém
        if (!(o.fala && o.fala(m))) h = fala(m);
        if (api.respostaNova) api.respostaNova(m);
      }
      if (u.innerHTML !== h) u.innerHTML = h;
    };
    api.remove = function () { if (c.classList.contains('aberta')) api.abre(false); if (api.para) api.para(); c.remove(); };
    c.querySelector('.cvHist').onclick = function () { api.abre(true); };
    c.addEventListener('click', function (e) {   // o Copiar de cada bloco, o alto-falante de cada fala e a chave de som (um ouvinte só para a conversa inteira)
      var z = e.target.closest && e.target.closest('.cvVoz, .cvSom');
      if (z) { e.stopPropagation(); if (z.classList.contains('cvSom')) o.somMuda(); else if (api.msgs[z.dataset.i]) o.vozToque(api.msgs[z.dataset.i]); return; }
      var b = e.target.closest && e.target.closest('.cvCpB'); if (!b) return;
      e.stopPropagation(); var t = b.dataset.cp, ok = function () { lfToast('Copiado', 'ok'); };
      var velho = function () { var a = document.createElement('textarea'); a.value = t; a.setAttribute('readonly', ''); a.style.position = 'fixed'; a.style.opacity = '0'; document.body.appendChild(a); a.select(); var r = false; try { r = document.execCommand('copy'); } catch (x) {} a.remove(); r ? ok() : lfToast('Não deu para copiar', 'erro'); };
      if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(t).then(ok, velho); else velho();
    });
    // puxar a caixa para cima abre as Conversas; puxar a janela para baixo fecha (o jeito das janelas de baixo)
    var y0 = null, cx = c.querySelector('.tvCx'), pn = c.querySelector('.tvPainel');
    cx.addEventListener('touchstart', function (e) { y0 = e.touches[0].clientY; }, { passive: true });
    cx.addEventListener('touchend', function (e) { if (y0 !== null && y0 - e.changedTouches[0].clientY > 40) api.abre(true); y0 = null; });
    pn.addEventListener('touchstart', function (e) { y0 = pn.querySelector('.tvLista').scrollTop > 0 ? null : e.touches[0].clientY; }, { passive: true });
    pn.addEventListener('touchend', function (e) { if (y0 !== null && e.changedTouches[0].clientY - y0 > 60) api.abre(false); y0 = null; });
    c.querySelector('.tvFecha').onclick = c.querySelector('.tvFundo').onclick = function () { api.abre(false); };
    c.querySelector('form').onsubmit = function (ev) { ev.preventDefault(); var t = inp.value.trim(); if (!t) return; inp.value = ''; o.envia(t, api); };
    // O MICROFONE = O MODO CONVERSA (dono 05/12 22:19–22:31: falar sem segurar): um toque liga, outro desliga. Ligado, o aparelho ouve
    // sem parar; quando você para de falar, a frase vai SOZINHA — mas só se começar com um NOME de quem está na conversa (o.nomes:
    // "Titan, …", "Argus, …"); o resto (a loja falando em volta) é ignorado. As respostas também são FALADAS (a voz do próprio
    // aparelho, grátis). O nível da sua voz vai para o.ouve(0–1) (a Stella: o globo pulsa). Desliga sozinho quando a conversa sai da
    // tela, o app vai para o fundo ou depois de 2 min sem nenhuma fala. Aparelho que não sabe ouvir = o microfone não aparece.
    var OUV = cvOuvido(), mic = c.querySelector('.cvMic'), ouv = null, ouvL = '', quieto = 0, fala0 = 0;
    var semAcento = function (s) { return String(s || '').normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase(); };
    api.chamado = function (txt) {   // a frase começa com um nome? (só ela vira mensagem)
      var n = semAcento(txt).replace(/^[^a-z]+/, ''), L = (o.nomes ? o.nomes() : []).map(semAcento);
      return L.some(function (x) { return n.indexOf(x) === 0 && !/[a-z]/.test(n.charAt(x.length)); });
    };
    api.ouvindo = function (sim, nivel, parcial) {   // o desenho do modo conversa (também usado pelas fotos do esboço)
      c.classList.toggle('ouve', !!sim); mic.classList.toggle('on', !!sim); mic.setAttribute('aria-pressed', !!sim);
      mic.setAttribute('aria-label', sim ? 'Parar de ouvir' : 'Conversar falando');
      if (parcial !== undefined) inp.value = parcial;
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
      quieto = setInterval(function () { if (Date.now() - fala0 > 120000 || document.hidden || !c.isConnected) para(); }, 2000);
    };
    api.para = para;
    if (!OUV) mic.hidden = true;
    else mic.onclick = function () { if (ouv) para(); else liga(); };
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
    c._cv = api; document.body.appendChild(c); api.desenha();
    return api;
  }
