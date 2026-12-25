// A PÁGINA DO CIRCUITO (circuito_gera.py a monta; D = o que cada caixa mostra). Um quadro (o circuito inteiro, a escola…) abre na mesa: arrastar, aproximar, ver inteiro. Tocar
// numa peça abre o quadro dela, com a mesma peça acesa lá dentro. O que ainda é lista abre na caixa de baixo.
var el = function (i) { return document.getElementById(i); }, box = el('dentro'), miolo = el('miolo'), mesa = el('mesa'), AGORA = '', PILHA = [], VISTA = {}, atual = null;
var LG = 1, AL = 1, V = { x: 0, y: 0, z: 1 }, DEDOS = {}, ANTES = null, INI = null, ARRASTOU = false, CABIA = 0;

// ---------- abrir e voltar
function abre(k, acende, voltando) {
  if (!D[k]) return; if (atual) VISTA[AGORA] = { x: V.x, y: V.y, z: V.z };
  if (AGORA && !voltando) PILHA.push(AGORA); if (k === 'unico') PILHA = [];
  AGORA = k; var q = D[k].lastIndexOf('<svg class="quadro"', 0) === 0; box.classList.toggle('ab', !q); el('perto').hidden = !q; miolo.innerHTML = q ? '' : D[k]; mesa.innerHTML = q ? D[k] : ''; atual = q ? mesa.firstChild : null;
  if (q) { LG = atual.viewBox.baseVal.width; AL = atual.viewBox.baseVal.height; if (VISTA[k]) { V = VISTA[k]; limita(); poe(); } else inteiro(); if (acende) pisca(peca(acende)); } else box.scrollTop = 0;
  el('volta').hidden = !PILHA.length; el('volta').textContent = PILHA.length > 1 ? '‹ Voltar' : '‹ O circuito'; el('resto').hidden = k !== 'unico'; logo();
}
function volta() { if (PILHA.length) abre(PILHA.pop(), null, true); }
function toca(g) { var k = g.getAttribute('data-dentro'); if (k && k !== AGORA) abre(k, g.getAttribute('data-peca')); else foco(g.getAttribute('data-peca')); }
el('volta').onclick = volta; el('resto').onclick = function () { abre('resto'); };
document.addEventListener('click', function (e) { if (ARRASTOU || !e.target.closest) return; var g = e.target.closest('[data-dentro],[data-peca]'); logo(oque(e)); if (g) toca(g); else if (atual) foco(null); });
document.addEventListener('keydown', function (e) { var g = e.target.closest && e.target.closest('[data-dentro]'); if (g && (e.key === 'Enter' || e.key === ' ')) { e.preventDefault(); toca(g); } if (e.key === 'Escape') volta(); });

// ---------- a mesa: arrastar, aproximar, ver inteiro
function poe(anima) { atual.style.transition = anima ? 'transform .4s ease' : 'none'; atual.style.transform = 'translate(' + V.x + 'px,' + V.y + 'px) scale(' + V.z + ')'; logo(); }
function limita() {   // o desenho nunca some da mesa
  var w = mesa.clientWidth, h = mesa.clientHeight, a = LG * V.z, b = AL * V.z;
  V.x = a <= w ? (w - a) / 2 : Math.min(40, Math.max(w - a - 40, V.x)); V.y = b <= h ? (h - b) / 2 : Math.min(40, Math.max(h - b - 70, V.y));
}
function cabe() { return Math.min(mesa.clientWidth / LG, mesa.clientHeight / AL); }
function inteiro(anima) { V = { x: 0, y: 0, z: cabe() }; CABIA = V.z; limita(); poe(anima); }
function perto(f, x, y, anima) { var z = Math.min(2.4, Math.max(cabe(), V.z * f)); y -= mesa.offsetTop; V.x = x - (x - V.x) * z / V.z; V.y = y - (y - V.y) * z / V.z; V.z = z; limita(); poe(anima); }
function vai(g, anima) { var b = g.querySelector('.cx').getBBox(); V.z = Math.max(V.z, .8); V.x = mesa.clientWidth / 2 - (b.x + b.width / 2) * V.z; V.y = mesa.clientHeight / 2 - (b.y + b.height / 2) * V.z; limita(); poe(anima); }
function dedos() { var L = Object.keys(DEDOS).map(function (k) { return DEDOS[k]; }), n = L.length, x = 0, y = 0; L.forEach(function (p) { x += p.x / n; y += p.y / n; }); return { n: n, x: x, y: y, d: n > 1 ? Math.hypot(L[0].x - L[1].x, L[0].y - L[1].y) : 0 }; }
mesa.addEventListener('pointerdown', function (e) { DEDOS[e.pointerId] = { x: e.clientX, y: e.clientY }; ANTES = dedos(); if (ANTES.n === 1) { ARRASTOU = false; INI = ANTES; } });
mesa.addEventListener('pointermove', function (e) {
  if (!DEDOS[e.pointerId] || !atual) return; DEDOS[e.pointerId] = { x: e.clientX, y: e.clientY }; var m = dedos();
  if (!ARRASTOU && m.n === 1 && Math.hypot(m.x - INI.x, m.y - INI.y) < 7) return;
  if (!ARRASTOU) { ARRASTOU = true; mesa.classList.add('puxa'); foco(null); try { mesa.setPointerCapture(e.pointerId); } catch (_) {} }
  V.x += m.x - ANTES.x; V.y += m.y - ANTES.y; if (m.n > 1 && ANTES.d) perto(m.d / ANTES.d, m.x, m.y); else { limita(); poe(); } ANTES = m;
});
function solta(e) { delete DEDOS[e.pointerId]; ANTES = dedos(); if (!ANTES.n) mesa.classList.remove('puxa'); }
addEventListener('pointerup', solta); addEventListener('pointercancel', solta); document.addEventListener('pointerdown', function (e) { if (!e.target.closest('#mesa')) ARRASTOU = false; }, true);
mesa.addEventListener('wheel', function (e) { e.preventDefault(); if (atual) perto(Math.exp(-e.deltaY * (e.ctrlKey ? .01 : .0016)), e.clientX, e.clientY); }, { passive: false });
mesa.addEventListener('dblclick', function (e) { if (!e.target.closest('.peca')) perto(2, e.clientX, e.clientY, true); });
mesa.addEventListener('scroll', function () { mesa.scrollLeft = mesa.scrollTop = 0; });
[].forEach.call(document.querySelectorAll('#perto button'), function (b) { b.onclick = function () { var f = +b.getAttribute('data-f'); if (f) perto(f, mesa.clientWidth / 2, mesa.offsetTop + mesa.clientHeight / 2, true); else inteiro(true); }; });
addEventListener('resize', function () { VISTA = {}; if (!atual) return; if (Math.abs(V.z - CABIA) < .001) inteiro(); else { limita(); poe(); } });

// ---------- de onde vem e para onde vai: o cursor em cima de uma peça (no celular, o toque numa que não abre) acende só as linhas dela
function peca(k) { return atual && atual.querySelector('[data-peca="' + k + '"]'); }
function foco(k) {
  if (!atual) return; atual.classList.toggle('foco', !!k); [].forEach.call(atual.querySelectorAll('.aceso'), function (x) { x.classList.remove('aceso'); }); if (!k) return;
  var viz = {}; viz[k] = 1;
  [].forEach.call(atual.querySelectorAll('[data-de]'), function (f) { var a = f.getAttribute('data-de'), b = f.getAttribute('data-para'); if (a === k || b === k) { f.classList.add('aceso'); viz[a] = viz[b] = 1; } });
  Object.keys(viz).forEach(function (p) { peca(p).classList.add('aceso'); });
}
mesa.addEventListener('pointerover', function (e) { if (e.pointerType !== 'mouse' || e.buttons) return; var g = e.target.closest('.peca'); foco(g && g.getAttribute('data-peca')); });
mesa.addEventListener('pointerleave', function (e) { if (e.pointerType === 'mouse') foco(null); });
function pisca(g) { if (!g) return; g.classList.remove('aponta'); void g.getBoundingClientRect(); g.classList.add('aponta'); setTimeout(function () { g.classList.remove('aponta'); }, 5000); }

// ---------- VER JUNTO, AO VIVO: a página conta ao Claudinho o que está aberto, o que foi tocado e as peças que estão na tela (junto/dono), e acende ou abre o que ele
// aponta (junto/claudinho: {quadro, caixa, abre, em}). O banco é da página e só o dono a vê; sem ele, a página é a de sempre
var JUNTO = null, TOCOU = '', DISSE = '', INDO = false, ESPERA, APONTOU = '';
function logo(t) { if (typeof t === 'string') TOCOU = t; clearTimeout(ESPERA); ESPERA = setTimeout(conta, 300); }
function vendo() { var L = []; [].forEach.call((atual || box).querySelectorAll('[data-peca],[data-dentro]'), function (g) { var r = g.getBoundingClientRect(), k = g.getAttribute('data-peca') || g.getAttribute('data-dentro'); if (r.right > 0 && r.left < innerWidth && r.bottom > 52 && r.top < innerHeight && L.indexOf(k) < 0) L.push(k); }); return L; }
function oque(e) {
  var g = e.target.closest('[aria-label]'), x = e.target; if (g) return g.getAttribute('aria-label').replace('Abrir por dentro: ', '');
  if (!x.closest('svg') || /bg|grid/.test(x.getAttribute('fill') || '')) return '';
  while (x && !(x.textContent || '').trim()) x = x.nextElementSibling;   // o quadro vem antes do texto dele
  return x ? x.textContent.trim().slice(0, 140) : '';
}
function conta() {
  if (!JUNTO) return; if (INDO) return logo();
  var d = { aberta: AGORA, tocou: TOCOU, vendo: vendo(), perto: Math.round(V.z * 100) / 100 }, t = JSON.stringify(d); if (t === DISSE) return;
  DISSE = t; INDO = true; d.em = new Date().toISOString(); JUNTO.doc('junto/dono').set(d).catch(function () { DISSE = ''; }).then(function () { INDO = false; });
}
function aponta(d) {
  if (!d || d.em === APONTOU || Date.now() - Date.parse(d.em) > 120000) return; APONTOU = d.em;
  if (d.quadro && d.quadro !== AGORA) abre(d.quadro); if (d.abre) return abre(d.caixa); if (!d.caixa) return;
  var g = peca(d.caixa); if (!g && AGORA !== 'unico') { abre('unico'); g = peca(d.caixa); } if (g) { vai(g, true); pisca(g); }
}
box.addEventListener('scroll', logo);
if (window.claude && claude.use) claude.use('db').then(function (db) {
  if (!db) return; JUNTO = db; el('junto').hidden = false; logo();
  db.doc('junto/claudinho').onSnapshot(function (s) { if (s.exists) aponta(s.data()); }, function () { JUNTO = null; el('junto').hidden = true; });
}, function () {});
abre('unico');
