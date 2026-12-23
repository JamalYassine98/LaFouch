/* a saia no dedo do dono: a cintura obedece a ele, o pano obedece à física */
{
const cv = document.getElementById('saia'), giro = document.getElementById('giro'), diz = t => document.getElementById('aviso').textContent = t;
fetch('saia.json').then(r => r.json()).then(async d => {
  const im = new Image(); im.src = d.folha; await im.decode(); const P = new Pano(d), T = new TelaPano(cv, P, im), M = { x: 0, y: 0, a: 0, anda: 0, ergue: 0, volta: 0, caixa: 0, fase: 0, vy: 0, alto: 0, s: 0, f: 0 };
  let W, H, esc; const cx2 = document.createElement('canvas'), k2 = cx2.getContext('2d'); cx2.style.cssText = 'position:absolute;pointer-events:none'; cv.after(cx2);
  const mede = () => { const r = Math.min(2, devicePixelRatio || 1); cv.width = cv.clientWidth * r; cv.height = cv.clientHeight * r; H = 900; W = H * cv.clientWidth / cv.clientHeight; if (W < 760) { W = 760; H = W * cv.clientHeight / cv.clientWidth } esc = cv.clientWidth / W; cx2.width = cv.width; cx2.height = cv.height; cx2.style.width = cv.clientWidth + 'px'; cx2.style.height = cv.clientHeight + 'px'; cx2.style.left = cv.offsetLeft + 'px'; cx2.style.top = cv.offsetTop + 'px' }; new ResizeObserver(mede).observe(cv); mede();
  let ult = null; cv.addEventListener('pointerdown', e => { ult = [e.clientX, e.clientY]; cv.setPointerCapture(e.pointerId) }); cv.addEventListener('pointermove', e => { if (!ult) return; M.x += (e.clientX - ult[0]) / esc; M.y += (e.clientY - ult[1]) / esc; ult = [e.clientX, e.clientY] }); for (const n of ['pointerup', 'pointercancel']) cv.addEventListener(n, () => { ult = null });
  giro.addEventListener('input', () => { M.a = giro.value * Math.PI / 180; M.volta = 0 });
  document.getElementById('bot').addEventListener('click', e => { const b = e.target.closest('button'); if (!b) return; const f = b.dataset.f; if (f === 'volta') M.volta += 2 * Math.PI; else if (f === 'pula') { if (M.alto === 0) M.vy = -2.1 * 1342 } else { M[f] = M[f] ? 0 : 1; b.setAttribute('aria-pressed', !!M[f]); const o = { ergue: 'anda', anda: 'ergue' }[f]; if (o && M[f] && M[o]) { M[o] = 0; document.querySelector(`[data-f=${o}]`).setAttribute('aria-pressed', false) } } });
  const limita = (v, a, b) => v < a ? a : v > b ? b : v;
  window.passaSaia = dt => {   /* a cintura vai atrás do dedo com o peso do corpo; nada pula de lugar */
    M.x = limita(M.x, -W / 2 + 120, W / 2 - 120); M.y = limita(M.y, -180, H - 760); const c = { ...P.cint }, g = 1 - Math.exp(-14 * dt); if (!ult) { M.x *= Math.exp(-1.2 * dt); M.y *= Math.exp(-1.2 * dt) }
    if (M.volta > 0) { const v = Math.min(M.volta, dt * 7 * Math.min(1, M.volta / .8 + .08)); M.volta -= v; M.a += v; if (M.volta < .002) M.volta = 0; giro.value = ((M.a * 180 / Math.PI + 180) % 360 + 360) % 360 - 180 }
    if (M.vy || M.alto < 0) { M.vy += 9.81 * 1342 * dt; M.alto += M.vy * dt; if (M.alto >= 0) { M.alto = 0; M.vy = 0 } }
    M.f += (M.anda - M.f) * (1 - Math.exp(-5 * dt)); M.s += (M.ergue - M.s) * (1 - Math.exp(-3.2 * dt)); M.fase += dt * 2 * Math.PI * .98; const w = M.fase, s = M.s * M.s * (3 - 2 * M.s);
    P.coxas = [Math.sin(w) * .42 * M.f + s * 1.25, -Math.sin(w) * .42 * M.f]; const dif = Math.atan2(Math.sin(M.a - c.a), Math.cos(M.a - c.a));
    c.x += (M.x - c.x) * g; c.y += (M.y + M.alto - Math.abs(Math.cos(w)) * 14 * M.f - c.y) * (M.alto < 0 ? .8 : g); c.a += dif * g + (Math.cos(w) * .07 * M.f - (M.torce || 0)); M.torce = Math.cos(w) * .07 * M.f; P.cint = c; P.passo(dt) };
  const caixa = () => { k2.setTransform(1, 0, 0, 1, 0, 0); k2.clearRect(0, 0, cx2.width, cx2.height); if (!M.caixa) return; const e = cx2.width / W; k2.setTransform(e, 0, 0, e, W / 2 * e, 210 * e); k2.lineWidth = 3; k2.strokeStyle = '#ff4f93'; k2.fillStyle = 'rgba(255,79,147,.22)'; const pt = (x, y, z) => [x, 25 + y * .978 + z * .21];
    for (const g of P.corpo()) { const a = pt(g[0], g[1], g[2]), b = pt(g[3], g[4], g[5]), an = Math.atan2(b[1] - a[1], b[0] - a[0]); k2.beginPath(); k2.arc(a[0], a[1], g[6], an + Math.PI / 2, an - Math.PI / 2); k2.arc(b[0], b[1], g[7], an - Math.PI / 2, an + Math.PI / 2); k2.closePath(); k2.fill(); k2.stroke() }
    const O = P.mundo(0, 105, 4), q = pt(...O), s = Math.sin(P.cint.a), o = Math.cos(P.cint.a); k2.beginPath(); k2.ellipse(q[0], q[1], Math.hypot(150 * o, 112 * s), 120, 0, 0, 7); k2.fill(); k2.stroke() };
  window.pintaSaia = () => { T.desenha(W / 2, 210, W, H); caixa() }; window.SAIA = { P, M };
  if (window.PARADA) return; let a = 0, resto = 0; const q = t => { const dt = Math.min(.05, (t - (a || t)) / 1000); a = t; resto += dt; let v = 0; while (resto > 1 / 60 && v++ < 3) { passaSaia(1 / 60); resto -= 1 / 60 } pintaSaia(); requestAnimationFrame(q) }; requestAnimationFrame(q);
}).catch(e => diz('Não consegui abrir a saia aqui: ' + e.message));
}
