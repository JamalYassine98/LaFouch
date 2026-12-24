/* O CAMINHAR E O CORRER DELA (dono 23/12 20:57). O movimento é o das gravações (passos_dados.py): um ciclo do andar e um da corrida; a velocidade passa de um ao outro.
   Quem manda é o chão: o pé que pisa fica CRAVADO no lugar do mundo em que pisou, e o corpo passa por cima dele; o que voa vai até onde o corpo vai estar. Parada, ela só dá um passinho quando o corpo virou e o pé ficou para trás.
   Mundo: metros no chão, u para a direita da tela, d para quem olha. a = para onde ela aponta (0 = para quem olha; cresce mostrando o lado esquerdo dela). */
(R => {
const { suave } = R.J3, mistura = (a, b, k) => a + (b - a) * k, le = (q, t) => { const x = Math.max(0, Math.min(1, t)) * (q.length - 1), i = Math.min(q.length - 2, Math.floor(x)); return q[i] + (q[i + 1] - q[i]) * (x - i) }, roda = (q, t) => { const n = q.length, x = ((t % 1) + 1) % 1 * n, i = Math.floor(x) % n; return q[i] + (q[(i + 1) % n] - q[i]) * (x - Math.floor(x)) };
class Passos {
  constructor(d, perna) {
    this.d = d; this.F = perna; const L = this.L = perna.coxa + perna.canela, t = this.t = Math.sqrt(L / .84);   /* perna mais curta, passo mais curto e mais ligeiro */
    this.ANDA = d.anda.vel * L / t; this.CORRE = d.corre.vel * L / t; this.u = this.d_ = 0; this.v = 0; this.alvo = 0; this.gira = 0; this.fase = 0; this.parada = true; this.w = 0; this.ultimo = 1; this.rasto = []; this.ac = 0;
    this.pe = [1, -1].map(l => ({ l, chao: true, s: 0, dur: .34, ...this.casa(l, 0, 0, 0) }));
  }
  /* o lugar do pé l com o corpo em (u, d), apontando para a, z à frente do descanso */
  casa(l, u, d, a, z = 0) { const c = this.F.chao, X = l * (c[0] - .016 * (this.junta || 0)), Z = c[2] + z + (this.adiante || 0), s = Math.sin(a), o = Math.cos(a); return { u: u + X * o - Z * s, d: d + X * s + Z * o, a } }
  /* o tornozelo de um pé apoiado em W com a sola inclinada: gira no calcanhar ou na ponta */
  apoia(W, sola) { const [y, z] = this.F.apoio(sola); return { u: W.u - Math.sin(W.a) * z, d: W.d + Math.cos(W.a) * z, y } }
  curva(q, i, t) { const { anda, corre } = this.d; return mistura(le(anda[q][i], t), le(corre[q][i], t), this.w) }
  corpo(i, f) { const { anda, corre } = this.d; return mistura(roda(anda.corpo[i], f), roda(corre.corpo[i], f), this.w) }
  passa(dt, a) {
    const { d, L, t, pe } = this, va = this.va = this.a === undefined ? 0 : (a - this.a) / dt; this.a = a; const antes = this.v, ac = this.alvo > 1.4 ? 3.2 : 1.7; this.v += Math.max(-2.6 * dt, Math.min(ac * dt, this.alvo - this.v)); this.ac += ((this.v - antes) / dt - this.ac) * Math.min(1, 6 * dt);
    const V = this.v, w = this.w = suave(V, 1.2, 1.75); this.u -= Math.sin(a) * V * dt; this.d_ += Math.cos(a) * V * dt;
    const ciclo = this.ciclo = mistura(d.anda.ciclo * t * Math.pow(Math.max(V, .25) / this.ANDA, -.45), d.corre.ciclo * t * Math.pow(Math.max(V, 1.2) / this.CORRE, -.2), w), chao = mistura(d.anda.chao, d.corre.chao, w), frente = mistura(d.anda.toca * Math.pow(V / this.ANDA, .8), d.corre.toca * Math.pow(V / this.CORRE, .7), w) * L, fo = this.forca = (this.forca || 0) + ((this.parada ? 0 : Math.min(1, .3 + V / this.ANDA * .7)) - (this.forca || 0)) * (1 - Math.exp(-10 * dt));
    if (this.parada && this.alvo > 0) { this.parada = false; const l = pe[0].chao ? (pe[1].chao ? -this.ultimo : -1) : 1; this.fase = l > 0 ? chao : chao + .5; for (const p of pe) { p.f0 = undefined; p.fa = 0 } } else if (!this.parada && !this.alvo && V < .16) { this.parada = true; for (const p of pe) if (!p.chao) p.dur = .36 }
    if (!this.parada) this.fase += dt / ciclo;
    for (const p of pe) { const f = ((this.fase + (p.l > 0 ? 0 : .5)) % 1 + 1) % 1; let falta;
      if (this.parada) {
        if (p.chao) { p.a = a + Math.max(-.65, Math.min(.65, p.a - a)); const c = this.casa(p.l, this.u, this.d_, a), torto = Math.hypot(c.u - p.u, c.d - p.d) / .035 + Math.abs(a - p.a) / .24, o = pe[p.l > 0 ? 1 : 0]; p.torto = torto; if (torto > 1 && o.chao && (this.ultimo !== p.l || (o.torto || 0) < 1)) { this.solta(p); p.s = 0; p.dur = Math.max(.2, .34 - Math.abs(va) * .03) } } else { p.s += dt / p.dur; if (p.s >= 1) this.pousa(p) } falta = (1 - p.s) * p.dur }
      else { if (p.chao) { if (f >= chao) { this.solta(p); p.f0 = f; p.s0 = 0 } else p.f = f / chao } else if (f < p.fa) { this.pousa(p); p.f = f / chao } if (!p.chao) { if (p.f0 === undefined) { p.f0 = f; p.s0 = p.s } p.s = p.s0 + (1 - p.s0) * (f - p.f0) / (1 - p.f0); falta = (1 - f) * ciclo } }   /* cada voo começa quando o pé sai e só acaba quando ele pousa, mesmo se ela muda de velocidade no meio */
      p.fa = f;
      if (!p.chao) { const z = this.parada ? 0 : frente, vira = a + Math.max(-.5, Math.min(.5, va * falta * .9)), am = (a + vira) / 2; p.vai = this.casa(p.l, this.u - Math.sin(am) * V * falta, this.d_ + Math.cos(am) * V * falta, vira, z) } } }
  solta(p) { p.de = { ...(p.real || this.agora(p)) }; p.real = null; p.chao = false; this.ultimo = p.l }
  pousa(p) { if (p.vai) { p.u = p.vai.u; p.d = p.vai.d; p.a = p.vai.a } p.chao = true; p.real = null; p.f = 0; p.s = 0; this.rasto.push({ u: p.u, d: p.d, a: p.a, l: p.l, t: 0 }); if (this.rasto.length > 14) this.rasto.shift() }
  /* o tornozelo no mundo, a sola, os dedos e para onde o pé aponta */
  agora(p) {
    const k = this.forca || 0; if (p.chao) { const sola = k * this.curva('pisa', 0, p.f || 0), q = this.apoia(p, sola); return { ...q, sola, dedos: k * this.curva('pisa', 1, p.f || 0), a: p.a } }
    const s = p.s, o = p.de, S0 = this.curva('voa', 0, 0), S1 = k * this.curva('pisa', 0, 0), kv = Math.max(k, .28), Y = this.L * kv, reto = suave(s, 0, 1), an = this.curva('voa', 2, s), h0 = this.curva('voa', 3, 0), h1 = this.curva('voa', 3, 1), sola = kv * this.curva('voa', 0, s) + (o.sola - kv * S0) * (1 - suave(s, 0, .45)) + (S1 - kv * this.curva('voa', 0, 1)) * suave(s, .6, 1), f = this.apoia(p.vai, S1), y = Y * this.curva('voa', 3, s) + (o.y - Y * h0) * (1 - reto) + (f.y - Y * h1) * reto;
    return { u: mistura(o.u, f.u, an), d: mistura(o.d, f.d, an), y: Math.max(y, 0), sola, dedos: mistura(o.dedos, k * this.curva('pisa', 1, 0), suave(s, 0, .35)), a: mistura(o.a, p.vai.a, reto) } }
  /* a perna l, na régua do corpo dela; desce: quanto o quadril está abaixo do lugar dele; ar: quanto ela está acima do chão no pulo; ponta: na ponta dos pés */
  perna(l, desce, ar = 0, ponta = 0, vaivem = 0) {
    const p = this.pe[l > 0 ? 0 : 1], q = this.agora(p), { F } = this, voa = suave(ar, 0, .07), extra = -.62 * Math.max(voa, ponta), s = Math.sin(this.a), o = Math.cos(this.a), H = F.d.quadril, r0 = F.apoio(q.sola); let sola = q.sola * (1 - voa) + extra, T;
    const poe = x => { const r1 = F.apoio(x), dy = p.chao ? r1[0] - r0[0] : 0, dz = p.chao ? r1[1] - r0[1] : 0, du = q.u - Math.sin(q.a) * dz - this.u, dd = q.d + Math.cos(q.a) * dz - this.d_; T = [l * (du * o + dd * s - vaivem), F.alto + q.y + dy + desce, -du * s + dd * o]; return Math.hypot(T[0] - H[0], T[1] - H[1], T[2] - H[2]) < this.L - .001 };
    if (!poe(sola) && p.chao && !voa && T[2] < H[2]) { let a = sola, b = sola; while (b > -1.35 && !poe(b)) { a = b; b -= .12 } for (let n = 0; n < 6; n++) { const m = (a + b) / 2; if (poe(m)) b = m; else a = m } sola = b; poe(sola) }   /* a perna de trás não alcança? O calcanhar sobe o que falta, e a ponta fica no mesmo lugar */
    if (p.chao && !voa) { const r1 = F.apoio(sola), dz = r1[1] - r0[1]; p.real = { u: q.u - Math.sin(q.a) * dz, d: q.d + Math.cos(q.a) * dz, y: q.y + r1[0] - r0[0], sola, dedos: q.dedos, a: q.a } }   /* de onde ele vai sair voando */
    const g = F.alcanca(T, sola, Math.max(q.dedos, p.chao ? Math.min(.75, -(sola - q.sola * (1 - voa)) * (1 - voa) + q.dedos) : 0), -l * (q.a - this.a), .010 * (this.forca || 0)); g.fecha = .075 * (this.junta || 0); return g }
}
R.Passos = Passos;
})(typeof window !== "undefined" ? window : globalThis);
