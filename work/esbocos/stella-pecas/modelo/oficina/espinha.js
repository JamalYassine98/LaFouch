/* A ESPINHA DELA (dono 24/12 00:13: "vamos terminar o corpo dela"): a cintura que inclina, as costas que curvam e pendem, os ombros que sobem, e o pescoço que abaixa, levanta e tomba.
   Uma conta só para tudo o que ela tem da cintura para cima: a blusa, a gola, a cabeça, o cabelo, os braços e o cós da saia perguntam aqui aonde cada ponto foi. Antes o corpo era uma tábua que entortava no fim do desenho.
   Metros, em volta do eixo do corpo: h para cima, x e z como quem olha a vê (já com o giro). Ângulos em radianos: pende (cintura, + para a frente), curva (costas), lado (+ para a esquerda dela), olha (pescoço, + para baixo), tomba (+ para a esquerda dela); sobeE e sobeD em metros. */
(R => {
const { mul, ap, eixo, suave } = R.J3, X = [1, 0, 0], Z = [0, 0, 1], EU = [1, 0, 0, 0, 1, 0, 0, 0, 1], N = 18, H0 = .77, H1 = 1.10, ARCO = .15, solta = z => 1.205 + .065 * suave(-z, .02, .09), OMBRO = 1.0767, vira = m => [m[0], m[3], m[6], m[1], m[4], m[7], m[2], m[5], m[8]], olho = a => { const s = Math.sin(a), c = Math.cos(a); return [c, 0, -s, 0, 1, 0, s, 0, c] };
const NOMES = ['pende', 'curva', 'lado', 'olha', 'tomba', 'sobeE', 'sobeD'];
class Espinha {
  constructor() { this.M = []; this.c = []; this.m = new Float64Array(9); this.x = this.h = this.z = 0; this.cab = false; this.arma({}, 0, 0) }
  /* q: os ângulos; at e ac: o giro do tronco e o da cabeça */
  arma(q, at, ac) {
    this.q = NOMES.map(n => q[n] || 0); this.at = at; this.ac = ac; const [pende, curva, lado, olha, tomba] = this.q; this.reta = this.q.every(v => Math.abs(v) < 2e-4); this.s = Math.sin(at); this.o = Math.cos(at); if (this.reta) return this;
    const Y = olho(at), Yt = vira(Y), C = olho(ac), Ct = vira(C), giro = h => mul(eixo(Z, -lado * suave(h, .80, H1)), eixo(X, pende * suave(h, H0, .87) + curva * suave(h, .83, H1))), d = (H1 - H0) / N; let c = [0, H0, 0];
    for (let i = 0; i <= N; i++) { const h = H0 + d * i; if (i) { const u = ap(giro(h - d / 2), [0, d, 0]); c = [c[0] + u[0], c[1] + u[1], c[2] + u[2]] } this.M[i] = mul(Y, mul(giro(h), Yt)); this.c[i] = ap(Y, c) }
    const f = (OMBRO - H0) / d, i = Math.floor(f), u = f - i, cb = ap(Yt, this.c[i].map((v, e) => v + (this.c[i + 1][e] - v) * u)), Mb = giro(OMBRO); this.braco_ = {}; for (const l of [1, -1]) this.braco_[l] = { G: Mb.map((v, e) => l < 0 && (e === 1 || e === 2 || e === 3 || e === 6) ? -v : v), t: [cb[0] * l, cb[1], cb[2]], s: this.q[l > 0 ? 5 : 6] };
    this.Rc = mul(C, mul(mul(eixo(Z, -tomba), eixo(X, olha)), Ct)); this.K = ap(C, [0, 1.160 + olha * (olha < 0 ? .055 : .12), -.004]);   /* medido: para olhar para cima gente gira na base do pescoço; para baixo, no alto dele */
    this.H = mul(this.M[N], this.Rc); this.cai = Math.atan2(this.H[7], this.H[4]); return this }   /* cai: quanto o alto da cabeça vem para quem olha */
  poe(x, h, z) { this.x = x; this.h = h; this.z = z }
  /* a blusa, a gola, o cós: cada altura tem o seu lugar na curva; a ponta do ombro sobe com ele */
  tronco(x, h, z) {
    if (this.reta || h <= H0) return this.poe(x, h, z); const xb = x * this.o + z * this.s, e = this.q[xb > 0 ? 5 : 6]; if (e) h += e * suave(Math.abs(xb), .03, .092) * suave(h, .93, 1.07); const f = Math.min(N - 1e-6, (h - H0) / (H1 - H0) * N), i = Math.floor(f), u = f - i, a = this.M[i], b = this.M[i + 1], c = this.c[i], d = this.c[i + 1], y = Math.max(0, h - H1), g = k => (a[k] + (b[k] - a[k]) * u);
    this.poe(c[0] + (d[0] - c[0]) * u + g(0) * x + g(1) * y + g(2) * z, c[1] + (d[1] - c[1]) * u + g(3) * x + g(4) * y + g(5) * z, c[2] + (d[2] - c[2]) * u + g(6) * x + g(7) * y + g(8) * z) }
  /* a cabeça e o pescoço. gira = 1: do queixo para cima, vai inteira com a cabeça; dali até a gola diminui: é o pescoço, que dobra e não estica */
  cabeca(x, h, z, gira = 1) {
    if (this.reta) return this.poe(x, h, z); const { K, Rc: r } = this, a = x - K[0], b = h - K[1], c = z - K[2], M = this.M[N], t = this.c[N]; x += gira * (r[0] * a + r[1] * b + r[2] * c - a); h += gira * (r[3] * a + r[4] * b + r[5] * c - b) - H1; z += gira * (r[6] * a + r[7] * b + r[8] * c - c);
    this.poe(t[0] + M[0] * x + M[1] * h + M[2] * z, t[1] + M[3] * x + M[4] * h + M[5] * z, t[2] + M[6] * x + M[7] * h + M[8] * z) }
  /* o cabelo: o de trás se solta no ponto mais largo da cabeça; o dos lados, embaixo da orelha. Dali para baixo vai virando para o prumo, num arco, e o resto é com a física dele. segue: quanto o fio ainda aponta para onde a cabeça aponta */
  cabelo(x, h, z) { if (this.reta) return this.poe(x, h, z); const cai = Math.max(0, solta(z * Math.cos(this.ac) - x * Math.sin(this.ac)) - h), { H } = this; this.cabeca(x, h + cai, z); if (!cai) return; const u = cai / ARCO, g = u < 1 ? cai - ARCO * u * u * u * (1 - u / 2) : ARCO / 2; this.x -= H[1] * g; this.h -= cai + (H[4] - 1) * g; this.z -= H[7] * g }
  segue(h, z) { return 1 - suave(solta(z) - h, 0, ARCO) }
  /* o caminho de volta: um ponto do mundo no corpo em pé (para perguntar à hitbox). Deixa em m o giro dali e em cab se é da cabeça */
  desfaz(x, h, z, pescoco) {
    const { K, m } = this, M = this.M[N], t = this.c[N]; { const a = x - t[0], b = h - t[1], c = z - t[2], X = M[0] * a + M[3] * b + M[6] * c - K[0], Y = M[1] * a + M[4] * b + M[7] * c + H1 - K[1], W = M[2] * a + M[5] * b + M[8] * c - K[2], r = this.Rc, y = K[1] + r[1] * X + r[4] * Y + r[7] * W; if (y > pescoco) { this.cab = true; for (let e = 0; e < 9; e++) m[e] = this.H[e]; return this.poe(K[0] + r[0] * X + r[3] * Y + r[6] * W, y, K[2] + r[2] * X + r[5] * Y + r[8] * W) } }
    this.cab = false; if (h <= H0) { for (let e = 0; e < 9; e++) m[e] = EU[e]; return this.poe(x, h, z) }
    let q = h, a, b, c; for (let v = 0; v < 3; v++) { const f = Math.max(0, Math.min(N - 1e-6, (q - H0) / (H1 - H0) * N)), i = Math.floor(f), u = f - i, A = this.M[i], B = this.M[i + 1], C = this.c[i], D = this.c[i + 1]; for (let e = 0; e < 9; e++) m[e] = A[e] + (B[e] - A[e]) * u; a = x - C[0] - (D[0] - C[0]) * u; b = h - C[1] - (D[1] - C[1]) * u; c = z - C[2] - (D[2] - C[2]) * u; q = H0 + f / N * (H1 - H0) + m[1] * a + m[4] * b + m[7] * c } this.poe(m[0] * a + m[3] * b + m[6] * c, q, m[2] * a + m[5] * b + m[8] * c) }
  /* os braços vão inteiros com o ombro. Na régua do braço l (x para fora); desbraco é a volta; gira só leva um rumo */
  braco(l, p) { if (this.reta) return p; const { G, t, s } = this.braco_[l], v = ap(G, [p[0], p[1] - OMBRO + s, p[2]]); return [v[0] + t[0], v[1] + t[1], v[2] + t[2]] }
  desbraco(l, p) { if (this.reta) return p; const { G, t, s } = this.braco_[l], v = ap(vira(G), [p[0] - t[0], p[1] - t[1], p[2] - t[2]]); return [v[0], v[1] + OMBRO - s, v[2]] }
  osso(l, [G, v]) { return this.reta ? [G, v] : [mul(this.braco_[l].G, G), this.braco(l, v)] }
  desgira(l, v) { return this.reta ? v : ap(vira(this.braco_[l].G), v) }
}
R.Espinha = Espinha;
})(typeof window !== 'undefined' ? window : globalThis);
