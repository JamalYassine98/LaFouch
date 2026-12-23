/* no dedo do dono: a cintura (ou a cabeça) obedece a ele, o tecido obedece à física */
{
const limita = (v, a, b) => v < a ? a : v > b ? b : v; window.VIVOS = {};
const vive = async (nome, alto, cx0, junta, salto) => {
  const S = document.getElementById('viva-' + nome), cv = S.querySelector('canvas'), giro = S.querySelector('input'), aviso = S.querySelector('small');
  try {
  const d = await (await fetch(nome + '.json')).json(), pinta = async s => { const i = new Image(); i.src = s; await i.decode(); return i }, im = await pinta(d.folha), cab = d.cabeca && await pinta(d.cabeca), P = new Pano(d, ROUPA[nome](d)), T = new TelaPano(cv, P, im, cab), M = { x: 0, y: 0, a: 0, anda: 0, ergue: 0, nao: 0, volta: 0, caixa: 0, fase: 0, tn: 9, vy: 0, alto: 0, base: 0, s: 0, f: 0, extra: 0 };
  let W, H, esc, ult = null; const c2 = document.createElement('canvas'), k2 = c2.getContext('2d'); c2.style.cssText = 'position:absolute;pointer-events:none'; cv.after(c2);
  const mede = () => { const r = Math.min(2, devicePixelRatio || 1); cv.width = cv.clientWidth * r; cv.height = cv.clientHeight * r; H = alto; W = H * cv.clientWidth / cv.clientHeight; if (W < 760) { W = 760; H = W * cv.clientHeight / cv.clientWidth } esc = cv.clientWidth / W; c2.width = cv.width; c2.height = cv.height; c2.style.width = cv.clientWidth + 'px'; c2.style.height = cv.clientHeight + 'px'; c2.style.left = cv.offsetLeft + 'px'; c2.style.top = cv.offsetTop + 'px' }; new ResizeObserver(mede).observe(cv); mede();
  cv.addEventListener('pointerdown', e => { ult = [e.clientX, e.clientY]; cv.setPointerCapture(e.pointerId) }); cv.addEventListener('pointermove', e => { if (!ult) return; M.x += (e.clientX - ult[0]) / esc; M.y += (e.clientY - ult[1]) / esc; ult = [e.clientX, e.clientY] }); for (const n of ['pointerup', 'pointercancel']) cv.addEventListener(n, () => { ult = null });
  giro.addEventListener('input', () => { M.a = giro.value * Math.PI / 180; M.volta = 0 });
  S.querySelector('.bot').addEventListener('click', e => { const b = e.target.closest('button'); if (!b) return; const f = b.dataset.f; if (f === 'volta') M.volta += 2 * Math.PI; else if (f === 'pula') { if (!M.pulo && M.alto >= 0) M.pulo = 1 } else if (f === 'nao') M.tn = 0; else { M[f] = M[f] ? 0 : 1; b.setAttribute('aria-pressed', !!M[f]); const o = { ergue: 'anda', anda: 'ergue' }[f], q = o && S.querySelector(`[data-f=${o}]`); if (q && M[f] && M[o]) { M[o] = 0; q.setAttribute('aria-pressed', false) } } });
  const passa = dt => {   /* o corpo vai atras do dedo com o peso dele; nada pula de lugar */
    M.x = limita(M.x, -W / 2 + 120, W / 2 - 120); M.y = limita(M.y, -cx0 + 30, 180); const c = { ...P.cint }, g = 1 - Math.exp(-14 * dt); if (!ult) { M.x *= Math.exp(-1.2 * dt); M.y *= Math.exp(-1.2 * dt) }
    if (M.volta > 0) { const v = Math.min(M.volta, dt * 7 * Math.min(1, M.volta / .8 + .08)); M.volta -= v; M.a += v; if (M.volta < .002) M.volta = 0; giro.value = ((M.a * 180 / Math.PI + 180) % 360 + 360) % 360 - 180 }
    const m = P.o.metro, fundo = .055 * salto * m; if (M.alto < 0) M.vy += P.g * dt; else if (M.pulo === 2) M.vy -= salto * salto * m * m / (2 * fundo) * dt; else M.vy += ((M.pulo ? fundo * 1.15 : 0) - M.alto) * 90 * dt - M.vy * 19 * dt; M.alto += M.vy * dt; if (M.pulo === 1 && M.alto > fundo) { M.pulo = 2; M.vy = 0 } if (M.pulo === 2 && M.alto < 0) M.pulo = 0;   /* agacha, empurra o chao, voa, e a perna amortece a queda */
    M.f += (M.anda - M.f) * (1 - Math.exp(-5 * dt)); M.s += (M.ergue - M.s) * (1 - Math.exp(-3.2 * dt)); M.fase += dt * 2 * Math.PI * .98; M.tn += dt; const e = junta(M), base = c.a - M.extra, dif = Math.atan2(Math.sin(M.a - base), Math.cos(M.a - base)); M.extra = e.extra;
    c.x += (M.x - c.x) * g; M.base += (M.y - Math.abs(Math.cos(M.fase)) * .0104 * P.o.metro * M.f - M.base) * g; c.y = M.base + M.alto; c.a = base + dif * g + M.extra; P.cint = c; P.junto = e.junto(c, base + dif * g); P.passo(dt) };
  const caixa = () => { k2.setTransform(1, 0, 0, 1, 0, 0); k2.clearRect(0, 0, c2.width, c2.height); if (!M.caixa) return; const e = c2.width / W, pt = (x, y, z) => [x, P.o.V0 + y * .978 + z * P.o.sobe], { bolas, caps } = P.o.corpo(P); k2.setTransform(e, 0, 0, e, W / 2 * e, cx0 * e); k2.lineWidth = 3; k2.strokeStyle = '#ff4f93'; k2.fillStyle = 'rgba(255,79,147,.22)';
    for (const g of caps) { const a = pt(g[0], g[1], g[2]), b = pt(g[3], g[4], g[5]), an = Math.atan2(b[1] - a[1], b[0] - a[0]); k2.beginPath(); k2.arc(a[0], a[1], g[6], an + Math.PI / 2, an - Math.PI / 2); k2.arc(b[0], b[1], g[7], an - Math.PI / 2, an + Math.PI / 2); k2.closePath(); k2.fill(); k2.stroke() }
    for (const O of bolas) { const q = pt(O[0], O[1], O[2]), s = Math.sin(O[6]), o = Math.cos(O[6]); k2.beginPath(); k2.ellipse(q[0], q[1], Math.hypot(O[3] * o, O[5] * s), O[4], 0, 0, 7); k2.fill(); k2.stroke() } };
  const desenha = () => { T.desenha(W / 2, cx0, W, H); caixa() }; VIVOS[nome] = { P, M, passa, desenha };
  if (window.PARADA) return; let a = 0, resto = 0, perto = true; new IntersectionObserver(q => { perto = q[0].isIntersecting }).observe(cv);
  const q = t => { const dt = Math.min(.05, (t - (a || t)) / 1000); a = t; if (perto) { resto += dt; let v = 0; while (resto > 1 / 60 && v++ < 3) { passa(1 / 60); resto -= 1 / 60 } desenha() } requestAnimationFrame(q) }; requestAnimationFrame(q);
  } catch (e) { aviso.textContent = 'Não consegui abrir aqui: ' + e.message }
};
vive('cabelo', 1120, 130, M => ({ extra: Math.sin(M.tn * 2 * Math.PI * 1.15) * .37 * Math.max(0, 1 - M.tn / 2.4) + Math.cos(M.fase) * .05 * M.f, junto: (c, corpo) => [corpo, c.x, c.y] }), .95);
vive('saia', 900, 210, M => { const w = M.fase, s = M.s * M.s * (3 - 2 * M.s); return { extra: Math.cos(w) * .07 * M.f, junto: () => [Math.sin(w) * .42 * M.f + s * 1.25, -Math.sin(w) * .42 * M.f] } }, 1.7);
}
