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
    const leva = (p, w) => { const a = ap(o, p), q = ap(f, [p[0], p[1] - yc, p[2]]); q[0] += C[0]; q[1] += C[1]; q[2] += C[2]; return [a[0] + (q[0] - a[0]) * w, a[1] + (q[1] - a[1]) * w, a[2] + (q[2] - a[2]) * w] }, vira = (n, w) => { const a = ap(o, n), q = ap(f, n); return un([a[0] + (q[0] - a[0]) * w, a[1] + (q[1] - a[1]) * w, a[2] + (q[2] - a[2]) * w]) };
    const m = this.m, k = this.N - 1, W = leva([m.xc[k] * tam, -this.pulsoY * tam, m.zc[k] * tam], 1), mao = mul(o, mul(dob, mul(eixo([0, 1, 0], g.torce), mul(eixo([0, 0, 1], -g.pulso), eixo([1, 0, 0], -g.quina))))); return { O, leva, vira, W, mao, baixo: Math.max(0, -ap(o, [0, -1, 0])[1]), tam, yc }
  }
  fios() { const I = [], c = this.S + 1; for (let i = 0; i < this.N - 1; i++) for (let j = 0; j < this.S; j++) { const a = i * c + j, b = a + c; I.push(a, b, a + 1, a + 1, b, b + 1) } return new Uint16Array(I) }
  malha(q, l, corpo, M, ALTO, INC, FOLGA) {   /* os pontos da manga na tela: x, y, z, nx, ny, nz, ângulo e altura na pintura, quanto de linha */
    const { m, N, S, fim } = this, A = this.A || (this.A = {}), a = A[l] || (A[l] = new Float32Array(N * (S + 1) * 9)), s = Math.sin(corpo.a), c = Math.cos(corpo.a), tam = q.tam, desce = Math.pow(q.baixo, 6);
    for (let i = 0; i < N; i++) { const xx = m.xx[i] / 1e4, zz = m.zz[i] / 1e4, xz = m.xz[i] / 1e4, y = m.y[i], w = suave(y * tam, -q.yc - .042, -q.yc + .042), dy = (m.y[Math.min(N - 1, i + 1)] - m.y[Math.max(0, i - 1)]);
      for (let j = 0; j <= S; j++) { const f = j / S * 2 * Math.PI, sn = Math.sin(f), cn = Math.cos(f), h = Math.sqrt(Math.max(1e-9, xx * sn * sn + zz * cn * cn + 2 * xz * sn * cn)), px = (xx * sn + xz * cn) / h, pz = (xz * sn + zz * cn) / h, r = i2 => Math.sqrt(Math.max(1e-9, m.xx[i2] / 1e4 * sn * sn + m.zz[i2] / 1e4 * cn * cn)), sobe = (r(Math.min(N - 1, i + 1)) - r(Math.max(0, i - 1))) / dy, p = q.leva([(m.xc[i] + px) * tam, -y * tam, (m.zc[i] + pz) * tam], w), n = q.vira(un([sn, sobe, cn]), w), e = 9 * (i * (S + 1) + j), X = (p[0] + q.O[0]) * l, Y = p[1] + q.O[1], Z = p[2] + q.O[2], nx = n[0] * l, zt = X * s + Z * c, dist = Math.hypot(p[0], p[1], p[2]);
        a[e] = (X * c - Z * s) * M + corpo.x; a[e + 1] = (ALTO - Y + zt * INC) * M + corpo.y; a[e + 2] = zt * M + FOLGA * (1 - suave(dist, .03, .13)) - 22 * desce * suave(dist, .03, .13); a[e + 3] = nx * c - n[2] * s; a[e + 4] = -n[1]; a[e + 5] = nx * s + n[2] * c; a[e + 6] = f; a[e + 7] = m.v[i]; a[e + 8] = suave(dist, .045, .12) } } return a }
}
Braco.SOLTO = { frente: 0, lado: 0, giro: 0, dobra: 0, torce: 0, pulso: 0, quina: 0, solta: 0, dedos: [0, 0, 0, 0], polegar: 0, abre: 0 };   /* o descanso, como no desenho aprovado */
R.Braco = Braco; R.J3 = { mul, ap, eixo, un, suave };
})(window);
