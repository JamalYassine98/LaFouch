// A PÁGINA DO CIRCUITO (circuito_gera.py a monta): o circuito único na mesa (arrastar, aproximar, ver inteiro), a caixa que o toque abre por dentro e o ver junto.
var el = function (i) { return document.getElementById(i); }, box = el('dentro'), miolo = el('miolo'), mesa = el('mesa'), unico = el('unico'), PILHA = [];
var LG = unico.viewBox.baseVal.width, AL = unico.viewBox.baseVal.height, V = { x: 0, y: 0, z: 1 }, DEDOS = {}, ANTES = null, INI = null, ARRASTOU = false;

// ---------- a caixa que abre por dentro
function liga(raiz) { [].forEach.call(raiz.querySelectorAll('[data-dentro]'), function (g) { g.onclick = function () { if (!ARRASTOU) abre(g.getAttribute('data-dentro')); }; }); }
function abre(k, voltando) {
  if (k === 'unico') { PILHA = []; box.classList.remove('ab'); return logo(); }
  if (!D[k]) return;
  if (!voltando && box.classList.contains('ab')) PILHA.push(box.getAttribute('data-k'));   // aberto de dentro de outro: o voltar volta para ele
  miolo.innerHTML = D[k]; liga(miolo); box.setAttribute('data-k', k); el('volta').textContent = PILHA.length ? '‹ Voltar' : '‹ O circuito';
  box.classList.add('ab'); box.scrollTop = 0; el('volta').focus({ preventScroll: true }); foco(null); logo();
}
function fecha() { if (PILHA.length) return abre(PILHA.pop(), true); box.classList.remove('ab'); logo(); }
liga(document); el('volta').onclick = fecha; el('resto').onclick = function () { abre('resto'); };
document.addEventListener('keydown', function (e) { var g = e.target.closest && e.target.closest('[data-dentro]'); if (g && (e.key === 'Enter' || e.key === ' ')) { e.preventDefault(); abre(g.getAttribute('data-dentro')); } if (e.key === 'Escape') fecha(); });

// ---------- a mesa: arrastar, aproximar, ver inteiro
function poe(anima) { unico.style.transition = anima ? 'transform .4s ease' : 'none'; unico.style.transform = 'translate(' + V.x + 'px,' + V.y + 'px) scale(' + V.z + ')'; logo(); }
function limita() {   // o desenho nunca some da mesa
  var w = mesa.clientWidth, h = mesa.clientHeight, a = LG * V.z, b = AL * V.z;
  V.x = a <= w ? (w - a) / 2 : Math.min(40, Math.max(w - a - 40, V.x)); V.y = b <= h ? (h - b) / 2 : Math.min(40, Math.max(h - b - 70, V.y));
}
function cabe() { return Math.min(mesa.clientWidth / LG, mesa.clientHeight / AL); }
function inteiro(anima) { V.z = cabe(); limita(); poe(anima); }
function perto(f, x, y, anima) { var z = Math.min(2.4, Math.max(cabe(), V.z * f)); V.x = x - (x - V.x) * z / V.z; V.y = y - (y - V.y) * z / V.z; V.z = z; limita(); poe(anima); }
function vai(g, anima) { var r = g.querySelector('rect.cx') || g.querySelector('rect'), b = r.getBBox(); V.z = Math.max(V.z, .8); V.x = mesa.clientWidth / 2 - (b.x + b.width / 2) * V.z; V.y = mesa.clientHeight / 2 - (b.y + b.height / 2) * V.z; limita(); poe(anima); }
function dedos() { var L = Object.keys(DEDOS).map(function (k) { return DEDOS[k]; }), n = L.length, x = 0, y = 0; L.forEach(function (p) { x += p.x / n; y += p.y / n; }); return { n: n, x: x, y: y, d: n > 1 ? Math.hypot(L[0].x - L[1].x, L[0].y - L[1].y) : 0 }; }
mesa.addEventListener('pointerdown', function (e) { DEDOS[e.pointerId] = { x: e.clientX, y: e.clientY }; ANTES = dedos(); if (ANTES.n === 1) { ARRASTOU = false; INI = ANTES; } });
mesa.addEventListener('pointermove', function (e) {
  if (!DEDOS[e.pointerId]) return; DEDOS[e.pointerId] = { x: e.clientX, y: e.clientY }; var m = dedos();
  if (!ARRASTOU && m.n === 1 && Math.hypot(m.x - INI.x, m.y - INI.y) < 7) return;
  if (!ARRASTOU) { ARRASTOU = true; mesa.classList.add('puxa'); foco(null); try { mesa.setPointerCapture(e.pointerId); } catch (_) {} }
  V.x += m.x - ANTES.x; V.y += m.y - ANTES.y; if (m.n > 1 && ANTES.d) perto(m.d / ANTES.d, m.x, m.y); else { limita(); poe(); } ANTES = m;
});
function solta(e) { delete DEDOS[e.pointerId]; ANTES = dedos(); if (!ANTES.n) mesa.classList.remove('puxa'); }
mesa.addEventListener('pointerup', solta); mesa.addEventListener('pointercancel', solta); addEventListener('pointerup', solta);
mesa.addEventListener('wheel', function (e) { e.preventDefault(); perto(Math.exp(-e.deltaY * (e.ctrlKey ? .01 : .0016)), e.clientX, e.clientY); }, { passive: false });
mesa.addEventListener('dblclick', function (e) { if (!e.target.closest('.peca')) perto(2, e.clientX, e.clientY, true); });
mesa.addEventListener('scroll', function () { mesa.scrollLeft = mesa.scrollTop = 0; });
[].forEach.call(document.querySelectorAll('#perto button'), function (b) { b.onclick = function () { var f = +b.getAttribute('data-f'); if (f) perto(f, mesa.clientWidth / 2, mesa.clientHeight / 2, true); else inteiro(true); }; });
var CABIA = 0; addEventListener('resize', function () { if (Math.abs(V.z - CABIA) < .001) inteiro(); else { limita(); poe(); } CABIA = cabe(); });

// ---------- de onde vem e para onde vai: o cursor em cima de uma peça acende só as linhas dela
function foco(k) {
  unico.classList.toggle('foco', !!k); [].forEach.call(unico.querySelectorAll('.aceso'), function (x) { x.classList.remove('aceso'); }); if (!k) return;
  var viz = {}; viz[k] = 1;
  [].forEach.call(unico.querySelectorAll('[data-de]'), function (f) { var a = f.getAttribute('data-de'), b = f.getAttribute('data-para'); if (a === k || b === k) { f.classList.add('aceso'); viz[a] = viz[b] = 1; } });
  [].forEach.call(unico.querySelectorAll('.peca'), function (p) { if (viz[p.getAttribute('data-peca')]) p.classList.add('aceso'); });
}
[].forEach.call(unico.querySelectorAll('.peca'), function (p) {
  p.addEventListener('pointerenter', function (e) { if (e.pointerType === 'mouse' && !e.buttons) foco(p.getAttribute('data-peca')); }); p.addEventListener('pointerleave', function (e) { if (e.pointerType === 'mouse') foco(null); });
});

// ---------- VER JUNTO, AO VIVO: a página conta ao Claudinho a caixa aberta, o que foi tocado e as peças que estão na tela (junto/dono), e acende ou abre a que ele
// aponta (junto/claudinho: {caixa, abre, em}). O banco é da página e só o dono a vê; sem ele, a página é a de sempre
var JUNTO = null, TOCOU = '', DISSE = '', INDO = false, ESPERA, APONTOU = '';
function logo(t) { if (typeof t === 'string') TOCOU = t; clearTimeout(ESPERA); ESPERA = setTimeout(conta, 300); }
function aberta() { return box.classList.contains('ab'); }
function nome(g) { return g.getAttribute('data-peca') || g.getAttribute('data-dentro'); }
function aqui() { return [].slice.call((aberta() ? box : unico).querySelectorAll('[data-dentro]')); }
function vendo() { var V_ = []; aqui().forEach(function (g) { var r = g.getBoundingClientRect(), k = nome(g); if (r.right > 0 && r.left < innerWidth && r.bottom > 0 && r.top < innerHeight && V_.indexOf(k) < 0) V_.push(k); }); return V_; }
function oque(e) {
  var g = e.target.closest && e.target.closest('[data-dentro]'), x = e.target;
  if (g) return (g.getAttribute('aria-label') || '').replace('Abrir por dentro: ', '');
  if (!x.closest || !x.closest('svg') || /bg|grid/.test(x.getAttribute('fill') || '')) return '';
  while (x && !(x.textContent || '').trim()) x = x.nextElementSibling;   // o quadro vem antes do texto dele
  return x ? x.textContent.trim().slice(0, 140) : '';
}
function conta() {
  if (!JUNTO) return; if (INDO) return logo();
  var d = { aberta: aberta() ? box.getAttribute('data-k') : '', tocou: TOCOU, vendo: vendo(), perto: Math.round(V.z * 100) / 100 }, t = JSON.stringify(d);
  if (t === DISSE) return;
  DISSE = t; INDO = true; d.em = new Date().toISOString();
  JUNTO.doc('junto/dono').set(d).catch(function () { DISSE = ''; }).then(function () { INDO = false; });
}
function aponta(d) {
  if (!d || d.em === APONTOU || Date.now() - Date.parse(d.em) > 120000) return; APONTOU = d.em;
  if (d.abre) return abre(d.caixa);
  var acha = function () { return aqui().filter(function (g) { return nome(g) === d.caixa || g.getAttribute('data-dentro') === d.caixa; })[0]; }, g = acha();
  if (!g) { PILHA = []; box.classList.remove('ab'); g = acha(); } if (!g) return abre(d.caixa);
  if (aberta()) g.scrollIntoView({ block: 'center', inline: 'center' }); else vai(g, true);
  g.classList.remove('aponta'); void g.getBoundingClientRect(); g.classList.add('aponta'); setTimeout(function () { g.classList.remove('aponta'); }, 7000);
}
document.addEventListener('click', function (e) { if (!ARRASTOU) logo(oque(e)); }); box.addEventListener('scroll', logo);
if (window.claude && claude.use) claude.use('db').then(function (db) {
  if (!db) return; JUNTO = db; el('junto').hidden = false; logo();
  db.doc('junto/claudinho').onSnapshot(function (s) { if (s.exists) aponta(s.data()); }, function () { JUNTO = null; el('junto').hidden = true; });
}, function () {});
inteiro(); CABIA = cabe();
