/* O BRAÇO DELA COM JUNTAS (dono 23/12 17:37: "pq não experimentamos as articulações dos dedos e braços dela?").
   A manga é a da folha das 6 dobras (18:52): a cada ângulo do cotovelo, a forma e a pintura são as do desenho, e entre um e outro passa de um para o seguinte. Roda no ombro, e o antebraço gira. O braço direito é o esquerdo no espelho.
   Régua: metros; x para fora do corpo, y para cima, z para a frente dela. */
(R => {
const mul = (a, b) => { const r = Array(9); for (let i = 0; i < 3; i++) for (let j = 0; j < 3; j++) r[3 * i + j] = a[3 * i] * b[j] + a[3 * i + 1] * b[3 + j] + a[3 * i + 2] * b[6 + j]; return r }, ap = (m, v) => [m[0] * v[0] + m[1] * v[1] + m[2] * v[2], m[3] * v[0] + m[4] * v[1] + m[5] * v[2], m[6] * v[0] + m[7] * v[1] + m[8] * v[2]];
const eixo = (u, t) => { const [x, y, z] = u, s = Math.sin(t), c = Math.cos(t), k = 1 - c; return [c + x * x * k, x * y * k - z * s, x * z * k + y * s, y * x * k + z * s, c + y * y * k, y * z * k - x * s, z * x * k - y * s, z * y * k + x * s, c + z * z * k] };
const un = v => { const l = Math.hypot(...v) || 1; return v.map(x => x / l) }, suave = (x, a, b) => { x = Math.max(0, Math.min(1, (x - a) / (b - a))); return x * x * (3 - 2 * x) };
/* UM TUBO QUE DOBRA (a manga no cotovelo, a perna no joelho): cada anel vai de fora [z, y] a dentro [z, y] e gira com a junta; a cada ângulo a forma é a do desenho, e entre um e outro passa de um para o seguinte */
class Tubo {
  constructor(m) { this.m = m; this.N = m.v.length; this.S = 36; this.anel = new Float64Array(4 * this.N) }
  malha(linha, folga) {   /* o que não muda: a pintura, a linha e quem é vizinho de quem */
    const { m, N, S } = this, t = [], f = [], n = N * (S + 1); for (let i = 0; i < N; i++) for (let j = 0; j <= S; j++) { const d = Math.abs((m.P[4 * i + 1] + m.P[4 * i + 3]) / 2); t.push(j / S, m.v[i], linha(d), folga(d)); if (i < N - 1 && j < S) { const e = i * (S + 1) + j, g = e + S + 1; f.push(e, g, e + 1, e + 1, g, g + 1) } }
    const w = new Float32Array(3 * n); for (let i = 0; i < n; i++) w[3 * i] = 1; return { v: new Float32Array(3 * n), n: new Float32Array(3 * n), t: new Float32Array(t), o: new Float32Array(3 * n), w, f: new Uint16Array(f), viva: true } }
  dobra(dobra, T, { v, n }) {   /* T: quanto torce da junta para baixo. Devolve em que dobra da folha está */
    const { m, N, S, anel: A } = this, fim = m.ang.length - 1, a = Math.max(0, Math.min(m.ang[fim], dobra)); let k = 0; while (k < fim - 1 && a > m.ang[k + 1]) k++; const u = (a - m.ang[k]) / (m.ang[k + 1] - m.ang[k]), p0 = 4 * N * k, p1 = p0 + 4 * N;
    for (let i = 0; i < N; i++) { const r = m.peso[i] * dobra, s = Math.sin(r), c = Math.cos(r); for (const e of [0, 2]) { const z = m.P[p0 + 4 * i + e] * (1 - u) + m.P[p1 + 4 * i + e] * u, y = m.P[p0 + 4 * i + e + 1] * (1 - u) + m.P[p1 + 4 * i + e + 1] * u - m.cot; A[4 * i + e] = z * c + y * s; A[4 * i + e + 1] = y * c - z * s + m.cot } }
    const sd = Math.sin(dobra), cd = Math.cos(dobra);
    for (let i = 0, e = 0; i < N; i++) { const cz = (A[4 * i] + A[4 * i + 2]) / 2, cy = (A[4 * i + 1] + A[4 * i + 3]) / 2, ez = A[4 * i + 2] - cz, ey = A[4 * i + 3] - cy, l = Math.hypot(ez, ey) || 1e-5, b = m.larg[i] * .49, w = m.peso[i] * m.peso[i] * T, sw = Math.sin(w), cw = Math.cos(w);
      for (let j = 0; j <= S; j++, e += 3) { const f = j / S * 2 * Math.PI, sn = Math.sin(f), cn = Math.cos(f), gira = (x, y, z) => { if (!w) return [x, y, z]; const ky = -cd, kz = sd, kv = ky * y + kz * z; return [x * cw + (ky * z - kz * y) * sw, y * cw + kz * x * sw + ky * kv * (1 - cw), z * cw - ky * x * sw + kz * kv * (1 - cw)] }, d = gira(sn * b, -ey * cn, ez * cn), h = gira(sn / Math.max(b, .004), -ey / l * cn / Math.max(l, .004), ez / l * cn / Math.max(l, .004)); v[e] = d[0]; v[e + 1] = d[1] - cy; v[e + 2] = d[2] + cz; n[e] = h[0]; n[e + 1] = h[1]; n[e + 2] = h[2] } }
    for (let i = 0, e = 0, L = 3 * (S + 1); i < N; i++) for (let j = 0; j <= S; j++, e += 3) { const p = i ? e - L : e, s = i < N - 1 ? e + L : e, x = v[s] - v[p], y = v[s + 1] - v[p + 1], z = v[s + 2] - v[p + 2], t = x * x + y * y + z * z; let a = n[e], b = n[e + 1], c = n[e + 2]; if (t > 1e-6) { const k = (a * x + b * y + c * z) / t; a -= k * x; b -= k * y; c -= k * z } const l = Math.hypot(a, b, c) || 1; n[e] = a / l; n[e + 1] = b / l; n[e + 2] = c / l }   /* a pele olha para fora do anel e acompanha a curva do braço */
    return k + u }
}
class Braco {
  constructor(d) { this.d = d; const m = this.m = d.manga; this.tubo = new Tubo(m); this.mao = Math.hypot(...d.encaixe.braco.pulso.map((x, i) => x - d.encaixe.braco.ombro[i])) }   /* mao: do ombro ao pulso, com o braço reto */
  /* g = { frente, lado, giro (ombro), dobra (cotovelo), torce (antebraço), pulso, quina (pulso) } em radianos */
  pose(g) {
    const { m } = this, { ombro: O, pulso: P } = this.d.encaixe.braco, D = un([P[0] - O[0], P[1] - O[1], P[2] - O[2]]), R0 = eixo(un([-D[2], 0, D[0]]), Math.acos(-D[1]));   /* do braço reto para baixo ao braço em descanso dela */
    const o = mul(eixo([0, 0, 1], g.lado), mul(eixo([1, 0, 0], -g.frente), mul(R0, eixo([0, 1, 0], g.giro)))), dob = eixo([1, 0, 0], -g.dobra), c = [0, -m.cot, 0], w = ap(dob, [0, m.cot - this.mao, 0]), ergue = -ap(o, [0, 1, 0])[1], cai = .012 * suave(ergue, -.92, -.1) * (1 - .6 * suave(ergue, .1, .9)), em = v => ap(o, v).map((x, e) => x + O[e] - (e === 1 ? cai : 0));   /* cai: com o braço aberto, o alto da manga continua a linha do ombro */
    return { ossos: [[[1, 0, 0, 0, 1, 0, 0, 0, 1], O]], o, R0, cai, R1: -ergue, W: em(c.map((x, e) => x + w[e])), O: [O[0], O[1] - cai, O[2]], cotovelo: em(c), mao: mul(o, mul(dob, mul(eixo([0, 1, 0], g.torce), mul(eixo([0, 0, 1], -g.pulso), eixo([1, 0, 0], -g.quina))))), baixo: Math.max(0, -ap(o, [0, -1, 0])[1]) }
  }
  malha() { const q = this.tubo.malha(d => suave(d, .045, .12), d => suave(d, .03, .13)); this.molda(Braco.SOLTO, q, this.pose(Braco.SOLTO)); return q }
  /* a forma da manga nesta dobra, lida do desenho. Devolve em que dobra da folha está (0 a 5) */
  molda(g, q, ps) {
    const { m, S, N } = this.tubo, k = this.tubo.dobra(g.dobra, g.torce * .55, q), { v, n } = q;
    /* o ombro: em cima a manga fica costurada na blusa, no lugar do descanso; dali para baixo o pano vai girando até acompanhar o braço */
    const X = mul(ps.o, [ps.R0[0], ps.R0[3], ps.R0[6], ps.R0[1], ps.R0[4], ps.R0[7], ps.R0[2], ps.R0[5], ps.R0[8]]), an = Math.acos(Math.max(-1, Math.min(1, (X[0] + X[4] + X[8] - 1) / 2))), ei = an > 1e-4 ? un([X[7] - X[5], X[2] - X[6], X[3] - X[1]]) : [1, 0, 0];
    for (let i = 0, e = 0; i < N; i++) { const y = (m.P[4 * i + 1] + m.P[4 * i + 3]) / 2, f = suave(y, -.045, .03), some = y < 0 ? 1 - .5 * suave(-ps.R1, -.92, -.35) : 1, G = f > .999 ? ps.o : mul(eixo(ei, an * f), ps.R0); for (let j = 0; j <= S; j++, e += 3) for (const c of [v, n]) { const h = c === v ? some : 1, a = c[e] * h, b = c[e + 1] * h, d = c[e + 2] * h; c[e] = G[0] * a + G[1] * b + G[2] * d; c[e + 1] = G[3] * a + G[4] * b + G[5] * d - (c === v ? ps.cai * f : 0); c[e + 2] = G[6] * a + G[7] * b + G[8] * d } }
    return k }
}
Braco.SOLTO = { frente: 0, lado: 0, giro: 0, dobra: 0, torce: 0, pulso: 0, quina: 0, solta: 0, dedos: [0, 0, 0, 0], polegar: 0, abre: 0 };   /* o descanso, como no desenho aprovado */
R.Braco = Braco; R.Tubo = Tubo; R.J3 = { mul, ap, eixo, un, suave };
})(typeof window !== "undefined" ? window : globalThis);
