// ESBOÇO 08/12 — o CHAT ÚNICO (desenho para o vídeo; o montável vem na vez da mesa nova). UMA conversa (#pxChat) para o app inteiro:
// as mesmas mensagens, as mesmas cores, o mesmo componente em todas as telas. Fechada: o rosto no topo (do lado do sino); na Reunião
// e na Stella, a mesma caixa presa embaixo. Você fala/escreve EMBAIXO (no lugar da caixa); o robô responde EM CIMA (o aviso que desce).
() => {
  const IMG = f => 'img/stella/' + f + '.jpg';
  const esc = s => String(s).replace(/[&<>"]/g, c => ({'&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;'}[c]));
  const ico = d => '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="' + d + '"/></svg>';
  const DOCA = ['reuniao', 'mesa'];
  const ROBOS = [['Stella', ''], ['Argus', 'argus'], ['Semp', 'semp'], ['Titan', 'titan'], ['Elia', 'elia'], ['Lulinet', 'lulinet'], ['Laulinet', 'laulinet']];
  const hora = () => { const d = new Date(); return ('0' + d.getHours()).slice(-2) + ':' + ('0' + d.getMinutes()).slice(-2); };
  const P = { msgs: [
    {de: 'dono', tx: 'Titan, quantas peças estão acabando?', f: 'titan'},
    {de: 'titan', q: 'Titan', tx: 'Vou conferir o estoque e já falo.', f: 'titan'},
    {de: 'esboco', q: 'Claude · ESBOCO', tx: 'Desenho pronto: um chat só, em todo lugar.', f: 'sessoes'}], filtro: '', ult: 'titan' };
  const c = document.createElement('div'); c.id = 'pxChat'; c.className = 'cvz';
  c.innerHTML = '<div class="tvFundo"></div><section class="tvPainel" role="dialog" aria-label="Conversas"><span class="cvAlca"></span>' +
    '<div class="tvTopo"><b>Conversas</b><button type="button" class="tvFecha" aria-label="Fechar">' + ico('M6 9l6 6 6-6') + '</button></div>' +
    '<div class="pxFichas"><button class="on so" data-f="">Todos</button>' +
    ROBOS.map(([n, f]) => '<button data-f="' + (f || 'stella') + '"' + (f ? '' : ' class="so"') + '>' + (f ? '<img alt="" src="' + IMG(f) + '">' : '') + n + '</button>').join('') +
    '<button class="so" data-f="sessoes">Sessões</button></div><div class="tvLista"></div></section><div class="cvUlt"></div>' +
    '<form class="tvCx"><span class="cvCampo"><button type="button" class="cvHist">' + ico('M4 5h11v8H8l-4 3zM18 9h2v8h-1v3l-4-3h-4') + '</button>' +
    '<input type="text" placeholder="Chame pelo nome…"><button type="button" class="cvMic">' + ico('M12 3a3 3 0 0 1 3 3v5a3 3 0 0 1-6 0V6a3 3 0 0 1 3-3zM5 11a7 7 0 0 0 14 0M12 18v3') + '</button></span>' +
    '<button type="submit" class="tvEnv" aria-label="Enviar">' + ico('M5 12h14M13 6l6 6-6 6') + '</button></form>';
  document.body.appendChild(c);
  const r = document.createElement('button'); r.id = 'pxRosto'; r.setAttribute('aria-label', 'Conversas'); r.innerHTML = '<img alt=""><i></i>'; document.body.appendChild(r);
  const a = document.createElement('div'); a.id = 'pxAviso'; document.body.appendChild(a);
  const dedo = document.createElement('div'); dedo.id = 'pxDedo'; document.body.appendChild(dedo);
  const inp = c.querySelector('input'), ult = c.querySelector('.cvUlt');
  c.querySelector('form').addEventListener('submit', e => { e.preventDefault(); P.envia(); });
  const fala = m => m.de === 'dono' ? '<p class="tvB eu">' + esc(m.tx) + '</p>' :
    '<div class="cvL">' + (m.de === 'esboco' ? '<span class="cvRosto">E</span>' : '<img class="cvRosto" alt="" src="' + IMG(m.de) + '">') +
    '<p class="tvB cl"><small class="tvQuem">' + esc(m.q + ' · ' + (m.h || '08:41')) + '</small>' + esc(m.tx) + '</p></div>';
  P.desenha = () => {
    const L = c.querySelector('.tvLista');
    L.innerHTML = '<p class="lbl">Hoje</p>' + P.msgs.filter(m => !P.filtro || m.f === P.filtro).map(fala).join('');
    L.scrollTop = L.scrollHeight;
    c.querySelectorAll('.pxFichas button').forEach(b => b.classList.toggle('on', b.dataset.f === P.filtro));
  };
  // a tela mudou: presa (Reunião, Stella) ou o rosto no topo, alinhado ao sino
  P.tela = () => {
    const v = document.documentElement.dataset.view || '';
    const presa = DOCA.includes(v); c.classList.toggle('doca', presa); r.hidden = presa;
    const sino = [...document.querySelectorAll('button')].find(b => b.innerHTML.includes('M6 16V11') && b.offsetParent && b.getBoundingClientRect().top < 140);
    const s = sino ? sino.getBoundingClientRect() : {top: 32, height: 44, bottom: 76};
    r.style.top = (s.top + (s.height - 44) / 2) + 'px'; a.style.top = (s.bottom + 8) + 'px';
    r.querySelector('img').src = IMG(P.ult);
  };
  P.abre = sim => { c.classList.toggle('aberta', !!sim); if (sim) { r.classList.remove('nova'); P.desenha(); } };
  P.filtra = f => { P.filtro = f; P.desenha(); const b = c.querySelector('.pxFichas button.on'); if (b) b.scrollIntoView({inline: 'center', block: 'nearest', behavior: 'smooth'}); };
  P.toca = sel => { const e = document.querySelector(sel); if (!e) return; const b = e.getBoundingClientRect(); dedo.style.left = (b.left + b.width / 2) + 'px'; dedo.style.top = (b.top + b.height / 2) + 'px'; dedo.classList.add('on'); setTimeout(() => dedo.classList.remove('on'), 350); };
  P.tocaNav = t => { const e = [...document.querySelectorAll('button,a')].find(x => x.textContent.trim() === t && x.getBoundingClientRect().top > innerHeight - 120); if (e) { e.id = e.id || 'pxNav'; P.toca('#' + e.id); } };
  // você: embaixo, no lugar da caixa (presa: acima dela, até alguém responder)
  const sua = (t, nota) => { ult.innerHTML = '<p class="tvB eu">' + esc(t) + (nota ? ' <small>· ' + nota + '</small>' : '') + '</p>'; };
  P.envia = () => { const t = inp.value.trim(); if (!t) return; P.msgs.push({de: 'dono', tx: t, f: /argus/i.test(t) ? 'argus' : /semp/i.test(t) ? 'semp' : ''}); inp.value = ''; if (!c.classList.contains('aberta')) sua(t, 'enviando'); P.desenha(); };
  // o robô: em cima — o aviso desce do topo e some sozinho; na conversa aberta, entra na lista
  P.responde = (f, q, t) => {
    P.msgs.push({de: f, q, tx: t, f, h: hora()}); P.ult = f; r.querySelector('img').src = IMG(f); ult.innerHTML = '';
    if (c.classList.contains('aberta')) { P.desenha(); return; }
    r.classList.add('nova');
    a.innerHTML = '<img alt="" src="' + IMG(f) + '"><p><small>' + esc(q) + ' · agora</small>' + esc(t) + '</p>'; a.classList.add('on');
    clearTimeout(P._t); P._t = setTimeout(() => a.classList.remove('on'), 2800);
  };
  // segurar o rosto: a caixa do chat aparece embaixo e o que você fala entra nela; soltar envia
  P.segura = sim => {
    if (sim) { P.toca('#pxRosto'); r.classList.add('ouve'); c.classList.add('ouvindo', 'doca'); inp.value = ''; inp.placeholder = 'Ouvindo… solte para enviar'; ult.innerHTML = ''; return; }
    r.classList.remove('ouve'); c.classList.remove('ouvindo'); inp.placeholder = 'Chame pelo nome…'; P.envia();
    setTimeout(() => { if (!DOCA.includes(document.documentElement.dataset.view)) c.classList.remove('doca'); }, 1400);
  };
  P.ouve = w => { inp.value = (inp.value ? inp.value + ' ' : '') + w; };
  c.querySelector('.tvFecha').onclick = () => P.abre(false);
  window.PX = P; P.tela(); P.desenha();
}
