// ESBOÇO 08/12 — o CHAT ÚNICO, como o dono decidiu (desenho para o vídeo; o montável vem na vez da mesa nova):
//  · UMA conversa (#pxChat), o componente que já existe, igual em todas as telas: fechada = a barra presa embaixo (a tela reserva o
//    lugar dela: nunca cobre um botão); aberta = a janela "Conversas" com a caixa dentro dela (uma peça só).
//  · Você embaixo (escrevendo ou falando, na própria barra). O robô fala de ONDE ELE ESTÁ: na tela (câmera do escritório) → do lugar
//    dele; com o ponteiro trabalhando → do ponteiro; fora da tela → do topo, como a notificação do WhatsApp. Com a janela aberta,
//    a resposta entra direto na conversa (sem aviso). Chamou vários → cada um responde a sua parte.
() => {
  const IMG = f => 'img/stella/' + f + '.jpg';
  const esc = s => String(s).replace(/[&<>"]/g, c => ({'&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;'}[c]));
  const ico = d => '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="' + d + '"/></svg>';
  const hora = () => { const d = new Date(); return ('0' + d.getHours()).slice(-2) + ':' + ('0' + d.getMinutes()).slice(-2); };
  const P = { msgs: [{de: 'esboco', q: 'Claude · ESBOCO', tx: 'Bom dia, senhor. Estou no escritório do Argus.', h: '08:40'}], falas: [] };
  const c = document.createElement('div'); c.id = 'pxChat'; c.className = 'cvz doca';
  c.innerHTML = '<div class="tvFundo"></div><section class="tvPainel" role="dialog" aria-label="Conversas"><span class="cvAlca"></span>' +
    '<div class="tvTopo"><b>Conversas</b><button type="button" class="tvFecha" aria-label="Fechar">' + ico('M6 9l6 6 6-6') + '</button></div>' +
    '<div class="tvLista"></div></section><div class="cvUlt"></div>' +
    '<form class="tvCx"><span class="cvCampo"><button type="button" class="cvHist" aria-label="Ver as conversas">' + ico('M4 5h11v8H8l-4 3zM18 9h2v8h-1v3l-4-3h-4') + '</button>' +
    '<input type="text" placeholder="Chame pelo nome…"><button type="button" class="cvMic" aria-label="Falar">' + ico('M12 3a3 3 0 0 1 3 3v5a3 3 0 0 1-6 0V6a3 3 0 0 1 3-3zM5 11a7 7 0 0 0 14 0M12 18v3') + '</button></span>' +
    '<button type="submit" class="tvEnv" aria-label="Enviar">' + ico('M5 12h14M13 6l6 6-6 6') + '</button></form>';
  document.body.appendChild(c);
  const pont = document.createElement('div'); pont.id = 'pxPont';
  pont.innerHTML = '<svg width="22" height="22" viewBox="0 0 24 24"><path d="M3 2l7 19 2.5-7.5L20 11z" fill="#fff" stroke="#000" stroke-width="1.2"/></svg><b></b>';
  document.body.appendChild(pont);
  const dedo = document.createElement('div'); dedo.id = 'pxDedo'; document.body.appendChild(dedo);
  const fora = document.createElement('div'); fora.id = 'pxFora'; fora.innerHTML = '<div class="hora">22:30</div><div class="not"></div>'; document.body.appendChild(fora);
  const inp = c.querySelector('input'), ult = c.querySelector('.cvUlt');
  c.querySelector('form').addEventListener('submit', e => { e.preventDefault(); P.envia(); });
  const fala = m => m.de === 'dono' ? '<p class="tvB eu">' + esc(m.tx) + '</p>' :
    '<div class="cvL">' + (m.de === 'esboco' ? '<span class="cvRosto">E</span>' : '<img class="cvRosto" alt="" src="' + IMG(m.de) + '">') +
    '<p class="tvB cl"><small class="tvQuem">' + esc(m.q + ' · ' + (m.h || hora())) + '</small>' + esc(m.tx) + '</p></div>';
  P.desenha = () => { const L = c.querySelector('.tvLista'); L.innerHTML = '<p class="lbl">Hoje</p>' + P.msgs.map(fala).join(''); L.scrollTop = L.scrollHeight; };
  const aberta = () => c.classList.contains('aberta');
  P.abre = sim => { c.classList.toggle('aberta', !!sim); if (sim) { P.desenha(); ult.innerHTML = ''; P.limpaFalas(); } };
  P.toca = sel => { const e = typeof sel === 'string' ? document.querySelector(sel) : sel; if (!e) return; const b = e.getBoundingClientRect(); dedo.style.left = (b.left + b.width / 2) + 'px'; dedo.style.top = (b.top + b.height / 2) + 'px'; dedo.classList.add('on'); setTimeout(() => dedo.classList.remove('on'), 350); };
  P.tocaNav = t => { const e = [...document.querySelectorAll('button,a')].find(x => x.textContent.trim() === t && x.getBoundingClientRect().top > innerHeight - 120); if (e) { P.toca(e); setTimeout(() => e.click(), 250); } };
  // você: embaixo — a sua fala fica logo acima da barra até alguém responder (o desenho de hoje)
  P.envia = () => { const t = inp.value.trim(); if (!t) return; P.msgs.push({de: 'dono', tx: t}); inp.value = ''; if (aberta()) P.desenha(); else ult.innerHTML = '<p class="tvB eu">' + esc(t) + ' <small>· enviando</small></p>'; };
  P.limpaFalas = () => { P.falas.forEach(f => { f.classList.remove('on'); setTimeout(() => f.remove(), 300); }); P.falas = []; };
  // o robô responde: de onde ele está. onde = 'topo' | o nome no cartão da câmera dele | 'ponteiro'
  P.responde = (f, q, t, onde) => {
    P.msgs.push({de: f, q, tx: t}); ult.innerHTML = '';
    if (aberta()) { P.desenha(); return; }
    const e = document.createElement('div'); e.className = 'pxFala ' + (onde === 'topo' ? 'topo' : 'lugar');
    e.innerHTML = (onde === 'topo' ? '<img alt="" src="' + IMG(f) + '">' : '') + '<p><small>' + esc(q) + ' · agora</small>' + esc(t) + '</p>';
    document.body.appendChild(e);
    if (onde === 'topo') {   // as do topo empilham (chamou vários: cada um a sua)
      const s = [...document.querySelectorAll('button')].find(b => b.innerHTML.includes('M6 16V11') && b.offsetParent && b.getBoundingClientRect().top < 140);
      const base = s ? s.getBoundingClientRect().bottom + 8 : 80;
      const acima = P.falas.filter(x => x.classList.contains('topo')).reduce((h, x) => h + x.offsetHeight + 8, 0);
      e.style.top = (base + acima) + 'px';
    } else {
      const r = onde === 'ponteiro' ? pont.getBoundingClientRect() : P.lugar(onde), w = Math.min(260, innerWidth - 32);
      e.style.width = w + 'px'; e.style.left = Math.min(Math.max(16, r.left), innerWidth - 16 - w) + 'px';
      e.style.top = (r.bottom + (onde === 'ponteiro' ? 32 : 8)) + 'px';   // do ponteiro: abaixo do nome dele, sem cobri-lo
    }
    P.falas.push(e); requestAnimationFrame(() => e.classList.add('on'));
  };
  // o lugar de quem está na tela: o cartão da câmera dele (procura o nome e sobe até o cartão)
  P.lugar = nome => { const e = [...document.querySelectorAll('.reuCam')].find(x => x.offsetParent && x.textContent.trim().endsWith(nome)); return e ? e.getBoundingClientRect() : {left: 16, bottom: 200}; };   // a câmera dele no escritório (o cartão real .reuCam)
  // o ponteiro do robô: só o nome; vai até o alvo e toca
  P.ponteiro = (nome, sel) => { pont.querySelector('b').textContent = nome; const e = document.querySelector(sel); if (!e) return; const r = e.getBoundingClientRect(); if (!pont.classList.contains('on')) { pont.style.transition = 'none'; pont.style.transform = 'translate(' + (innerWidth * .4) + 'px,' + (innerHeight * .6) + 'px)'; pont.getBoundingClientRect(); pont.style.transition = ''; pont.classList.add('on'); } pont.classList.toggle('esq', r.left + r.width / 2 > innerWidth - 90);   // perto da borda: o nome vai para o outro lado (nunca sai da tela)
    requestAnimationFrame(() => { pont.style.transform = 'translate(' + (r.left + r.width / 2) + 'px,' + (r.top + r.height / 2) + 'px)'; }); };
  P.pontToca = sel => { const e = document.querySelector(sel); if (e) { e.animate([{transform: 'scale(1)'}, {transform: 'scale(.9)'}, {transform: 'scale(1)'}], {duration: 250}); P.toca(e); } };
  P.pontSai = () => pont.classList.remove('on');
  // falar: segurar o microfone da barra — o que você diz entra na própria barra; soltar envia
  P.segura = sim => { if (sim) { P.toca('#pxChat .cvMic'); c.classList.add('ouvindo'); inp.value = ''; inp.placeholder = 'Ouvindo… solte para enviar'; return; } c.classList.remove('ouvindo'); inp.placeholder = 'Chame pelo nome…'; P.envia(); };
  P.ouve = w => { inp.value = (inp.value ? inp.value + ' ' : '') + w; };
  // o app em segundo plano: a notificação do celular
  P.fora = (sim, f, q, t) => { if (sim) fora.querySelector('.not').innerHTML = '<img alt="" src="' + IMG(f) + '"><div><small>LaFouch · agora</small><b>' + esc(q) + '</b><br>' + esc(t) + '</div>'; fora.classList.toggle('on', !!sim); };
  c.querySelector('.tvFecha').onclick = () => P.abre(false);
  window.PX = P; P.desenha();
}
