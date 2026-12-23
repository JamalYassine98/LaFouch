/* O BRAÇO DELA COM JUNTAS (dono 23/12 17:37: "pq não experimentamos as articulações dos dedos e braços dela?").
   A manga é o corpo sólido de sempre, com a pintura dos 8 lados enrolada, agora ao vivo: roda no ombro, dobra no cotovelo, e o antebraço gira. O braço direito é o esquerdo no espelho.
   Régua: metros; x para fora do corpo, y para cima, z para a frente dela. */
(R => {
const mul = (a, b) => { const r = Array(9); for (let i = 0; i < 3; i++) for (let j = 0; j < 3; j++) r[3 * i + j] = a[3 * i] * b[j] + a[3 * i + 1] * b[3 + j] + a[3 * i + 2] * b[6 + j]; return r }, ap = (m, v) => [m[0] * v[0] + m[1] * v[1] + m[2] * v[2], m[3] * v[0] + m[4] * v[1] + m[5] * v[2], m[6] * v[0] + m[7] * v[1] + m[8] * v[2]];
const eixo = (u, t) => { const [x, y, z] = u, s = Math.sin(t), c = Math.cos(t), k = 1 - c; return [c + x * x * k, x * y * k - z * s, x * z * k + y * s, y * x * k + z * s, c + y * y * k, y * z * k - x * s, z * x * k - y * s, z * y * k + x * s, c + z * z * k] };
const un = v => { const l = Math.hypot(...v) || 1; return v.map(x => x / l) }, suave = (x, a, b) => { x = Math.max(0, Math.min(1, (x - a) / (b - a))); return x * x * (3 - 2 * x) }, COT = .507;   /* onde o desenho dobra: a altura do cotovelo, do ombro ao pulso */
class Braco {
  constructor(d) { const m = this.m = d.manga; this.d = d; this.N = m.y.length; this.S = 36; this.fim = m.y[this.N - 1]; this.pulsoY = .97 * (this.fim - m.y[0]) + m.y[0] }
  /* g = { frente, lado, giro (ombro), dobra (cotovelo), torce (antebraço), pulso, quina (pulso) } em radianos */
  pose(g) {
    const E = this.d.encaixe.braco, O = E.ombro, P = E.pulso, tam = E.s, D = un([P[0] - O[0], P[1] - O[1], P[2] - O[2]]), ex = un([D[2] * 0 - D[1] * 0 - D[2], 0, D[0]]), an = Math.acos(-D[1]), R0 = eixo(ex, an);   /* do braço reto para baixo ao braço em descanso dela */
    const o = mul(eixo([0, 0, 1], g.lado), mul(eixo([1, 0, 0], -g.frente), mul(R0, eixo([0, 1, 0], g.giro)))), yc = -COT * (this.pulsoY) * tam, c0 = [0, yc, 0], dob = eixo([1, 0, 0], -g.dobra), f = mul(o, mul(dob, eixo([0, 1, 0], g.torce * .55))), C = ap(o, c0);
    const m = this.m, k = this.N - 1, no = (G, base, q) => { const v = ap(G, q); return base.map((x, e) => x + v[e]) }, W = no(f, C, [m.xc[k] * tam, -this.pulsoY * tam - yc, m.zc[k] * tam]), mao = mul(o, mul(dob, mul(eixo([0, 1, 0], g.torce), mul(eixo([0, 0, 1], -g.pulso), eixo([1, 0, 0], -g.quina))))), v = ap(f, [0, yc, 0]);
    return { ossos: [[o, O], [f, O.map((x, e) => x + C[e] - v[e])]], W: W.map((x, e) => x + O[e]), O, cotovelo: O.map((x, e) => x + C[e]), mao, baixo: Math.max(0, -ap(o, [0, -1, 0])[1]) }
  }
  malha() {   /* a manga parada, uma vez só: cada ponto diz quanto segue o braço e quanto segue o antebraço */
    const { m, N, S } = this, tam = this.d.encaixe.braco.s, yc = COT * this.pulsoY * tam, v = [], n = [], t = [], o = [], w = [], f = [];
    for (let i = 0; i < N; i++) { const xx = m.xx[i] / 1e4, zz = m.zz[i] / 1e4, xz = m.xz[i] / 1e4, y = m.y[i], a = Math.max(0, i - 1), b = Math.min(N - 1, i + 1), p = suave(y * tam, yc - .042, yc + .042);
      for (let j = 0; j <= S; j++) { const q = j / S * 2 * Math.PI, sn = Math.sin(q), cn = Math.cos(q), h = Math.sqrt(Math.max(1e-9, xx * sn * sn + zz * cn * cn + 2 * xz * sn * cn)), r = k => Math.sqrt(Math.max(1e-9, m.xx[k] / 1e4 * sn * sn + m.zz[k] / 1e4 * cn * cn)), x = [(m.xc[i] + (xx * sn + xz * cn) / h) * tam, -y * tam, (m.zc[i] + (xz * sn + zz * cn) / h) * tam], d = Math.hypot(...x);
        v.push(...x); n.push(...un([sn, (r(b) - r(a)) / (m.y[b] - m.y[a]), cn])); t.push(j / S, m.v[i], suave(d, .045, .12), suave(d, .03, .13)); o.push(0, 1, 0); w.push(1 - p, p, 0); if (i < N - 1 && j < S) { const e = i * (S + 1) + j, g = e + S + 1; f.push(e, g, e + 1, e + 1, g, g + 1) } } }
    return { v: new Float32Array(v), n: new Float32Array(n), t: new Float32Array(t), o: new Float32Array(o), w: new Float32Array(w), f: new Uint16Array(f) } }
}
Braco.SOLTO = { frente: 0, lado: 0, giro: 0, dobra: 0, torce: 0, pulso: 0, quina: 0, solta: 0, dedos: [0, 0, 0, 0], polegar: 0, abre: 0 };   /* o descanso, como no desenho aprovado */
R.Braco = Braco; R.J3 = { mul, ap, eixo, un, suave };
})(typeof window !== "undefined" ? window : globalThis);
