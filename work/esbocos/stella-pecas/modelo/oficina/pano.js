/* A ROUPA DELA É PANO, AO VIVO (dono 23/12 12:18: "Essa saia você ja pode dar a ela a fisica de um pedaço de pano? Ou roupa?").
   A forma parada sai das próprias pinturas dos 8 lados; o cós vai com a cintura; o resto tem peso, atraso, pregas que abrem e fecham, e bate no corpo dela (quadril e coxas).
   Medidas em pontos da pintura; 1342 pontos = 1 m dela. A gravidade existe sempre. */
(function (R) {
const DEITA = .978;
const pega = (h, xs, ys) => { let i = 0; while (i < xs.length - 2 && h > xs[i + 1]) i++; const f = Math.max(0, Math.min(1, (h - xs[i]) / (xs[i + 1] - xs[i]))); return ys[i] * (1 - f) + ys[i + 1] * f };
class Pano {   /* o tecido: L fileiras x C colunas. Quem veste diz a forma (r), o que esta preso (w), os fios e a hitbox de dentro */
  constructor(d, o) {
    Object.assign(this, { d, L: o.L, C: o.C, fecha: o.fecha, freia: o.freia, g: 9.81 * o.metro, sobe: o.sobe }); const { L, C } = this, n = this.n = L * C;
    for (const k of ['r', 'p', 'q', 'v', 'alvo']) this[k] = new Float32Array(n * 3); this.w = new Float32Array(n); this.K = new Float32Array(n);
    for (let i = 0; i < L; i++) for (let j = 0; j < C; j++) { const k = i * C + j; this.r.set(o.ponto(i, j), 3 * k); this.w[k] = i < o.presas ? 0 : 1; this.K[k] = o.memoria(i) }
    this.p.set(this.r); this.q.set(this.r); this.alvo.set(this.r);
    /* fios: [a, b, menor, maior, quanto cede]. Em pe quase nao estica; de lado abre e fecha */
    const F = this.F = [], f = o.fios, dist = (a, b) => Math.hypot(this.r[3 * a] - this.r[3 * b], this.r[3 * a + 1] - this.r[3 * b + 1], this.r[3 * a + 2] - this.r[3 * b + 2]), tem = j => this.fecha || j < C, em = (i, j) => i * C + j % C, fio = (a, b, [x, y, c]) => { if (this.w[a] + this.w[b]) { const l = dist(a, b); F.push([a, b, l * x, l * y, c]) } };
    for (let i = 0; i < L; i++) for (let j = 0; j < C; j++) { const k = em(i, j);
      if (i < L - 1) { fio(k, k + C, f.pe); if (tem(j + 1)) { fio(k, em(i + 1, j + 1), f.cruz); fio(em(i, j + 1), k + C, f.cruz) } }
      if (tem(j + 1)) fio(k, em(i, j + 1), f.lado); if (tem(j + 2)) fio(k, em(i, j + 2), f.lado2); if (i < L - 2) fio(k, k + 2 * C, f.pe2) }
    this.cint = { x: 0, y: 0, z: 0, a: 0, tomba: 0 }; this.o = o; this.junto = o.junto ? o.junto() : null; if (d.corte) { this.alvo.set(d.corte); for (let i = 0; i < 40; i++) this.passo(1 / 60, 3); this.v.fill(0) } else this.arruma();
  }
  arruma() {   /* o corte: acha a forma do molde que, com o peso do proprio tecido, cai exatamente como na pintura */
    for (let k = 0; k < 14; k++) { for (let i = 0; i < 40; i++) this.passo(1 / 60, 3); for (let i = 0; i < this.n * 3; i++) this.alvo[i] += Math.max(-25, Math.min(25, (this.r[i] - this.p[i]) * .7)) } this.v.fill(0);
  }
  mundo(x, y, z, c = this.cint) { const s = Math.sin(c.a), o = Math.cos(c.a), t = Math.sin(c.tomba), u = Math.cos(c.tomba), y1 = y * u - z * t, z1 = y * t + z * u; return [x * o - z1 * s + c.x, y1 + c.y, x * s + z1 * o + c.z] }
  passo(dt, freio = this.freia) {
    const { p, q, v, w, n, C, F, alvo } = this, S = 10, h = dt / S, ant = this.ant || { ...this.cint }, at = { ...this.cint }, KK = this.K, jt = this.junto ? [...this.junto] : null, ja = this.ja || jt, emPe = this.o.emPe;
    for (let s = 1; s <= S; s++) {
      const f = s / S, c = this.cint = { x: ant.x + (at.x - ant.x) * f, y: ant.y + (at.y - ant.y) * f, z: ant.z + (at.z - ant.z) * f, a: ant.a + (at.a - ant.a) * f, tomba: ant.tomba + (at.tomba - ant.tomba) * f }; if (jt) this.junto = jt.map((x, i) => ja[i] + (x - ja[i]) * f);
      const d = Math.exp(-freio * h);
      for (let k = 0; k < n; k++) { const i = 3 * k, K = KK[k], m = this.mundo(alvo[i], alvo[i + 1], alvo[i + 2], c); q[i] = p[i]; q[i + 1] = p[i + 1]; q[i + 2] = p[i + 2];
        if (!w[k]) { p[i] = m[0]; p[i + 1] = m[1]; p[i + 2] = m[2]; continue }
        v[i] = (v[i] + (m[0] - p[i]) * K * h) * d; v[i + 1] = (v[i + 1] + this.g * h + (m[1] - p[i + 1]) * K * emPe * h) * d; v[i + 2] = (v[i + 2] + (m[2] - p[i + 2]) * K * h) * d; p[i] += v[i] * h; p[i + 1] += v[i + 1] * h; p[i + 2] += v[i + 2] * h }
      for (let k = 0; k < 2; k++) for (const [a, b, mn, mx, ce] of F) { const i = 3 * a, j = 3 * b; let x = p[j] - p[i], y = p[j + 1] - p[i + 1], z = p[j + 2] - p[i + 2]; const l = Math.sqrt(x * x + y * y + z * z) || 1e-6, e = l < mn ? l - mn : l > mx ? l - mx : 0; if (!e) continue; const t = e / l / (w[a] + w[b] + ce / h / h); x *= t; y *= t; z *= t; p[i] += x * w[a]; p[i + 1] += y * w[a]; p[i + 2] += z * w[a]; p[j] -= x * w[b]; p[j + 1] -= y * w[b]; p[j + 2] -= z * w[b] }
      this.bate(); for (let i = 0; i < n * 3; i++) v[i] = (p[i] - q[i]) / h;
    }
    this.cint = at; this.ant = at; this.junto = this.ja = jt;
  }
  bate() {   /* a hitbox de dentro: bolas achatadas [x, y, z, rx, ry, rz, giro] e capsulas [x, y, z, x, y, z, r, r] */
    const { p, w, n } = this, { bolas, caps } = this.o.corpo(this);
    for (let k = 0; k < n; k++) { if (!w[k]) continue; const i = 3 * k;
      for (const O of bolas) { const s = Math.sin(O[6]), o = Math.cos(O[6]); let x = p[i] - O[0], y = p[i + 1] - O[1], z = p[i + 2] - O[2], lx = x * o + z * s, lz = -x * s + z * o, e = Math.sqrt(lx * lx / O[3] / O[3] + y * y / O[4] / O[4] + lz * lz / O[5] / O[5]); if (e < 1) { const t = 1 / Math.max(e, .2); lx *= t; y *= t; lz *= t; p[i] = lx * o - lz * s + O[0]; p[i + 1] = y + O[1]; p[i + 2] = lx * s + lz * o + O[2]; this.roca(i) } }
      for (const g of caps) { const ax = g[3] - g[0], ay = g[4] - g[1], az = g[5] - g[2]; let u = ((p[i] - g[0]) * ax + (p[i + 1] - g[1]) * ay + (p[i + 2] - g[2]) * az) / (ax * ax + ay * ay + az * az); u = u < 0 ? 0 : u > 1 ? 1 : u; const r = g[6] + (g[7] - g[6]) * u, X = p[i] - g[0] - ax * u, Y = p[i + 1] - g[1] - ay * u, Z = p[i + 2] - g[2] - az * u, l = Math.sqrt(X * X + Y * Y + Z * Z) || 1; if (l < r) { const t = r / l - 1; p[i] += X * t; p[i + 1] += Y * t; p[i + 2] += Z * t; this.roca(i) } } }
  }
  roca(i) { const { p, q } = this; for (let e = 0; e < 3; e++) p[i + e] -= (p[i + e] - q[i + e]) * .25 }   /* atrito do pano na pele */
}
/* A SAIA */
const saia = d => { const V0 = 25, H = (d.alto - 22 - V0 - .21 * 180) / DEITA, L = 15, C = 60, de = (a, h) => { const t = Math.max(.06, Math.min(.93, (V0 + h * DEITA) / d.alto)) * (a.length - 1), i = Math.floor(t), f = t - i; return a[i] * (1 - f) + a[Math.min(i + 1, a.length - 1)] * f };   /* a barra e da forma, nao da pintura: por isso ela nunca se rasga ao girar */
  return { L, C, fecha: true, freia: 1.4, metro: 1342, sobe: .21, V0, presas: 2, memoria: () => 60, emPe: 1, junto: () => [0, 0], fios: { pe: [.995, 1.004, 0], cruz: [.82, 1.16, 2e-7], lado: [.72, 1.22, 1e-7], lado2: [.80, 1.3, 6e-7], pe2: [.965, 1.01, 5e-7] },
    ponto(i, j) { const h = i < 2 ? i * 42 : 42 + (H - 42) * (i - 1) / (L - 2), f = j / C * 2 * Math.PI, s = Math.cos(f); return [Math.sin(f) * de(d.a, h) * .985, h - (i === L - 1 ? (j % 3) * 5 : 0), s * de(s > 0 ? d.frente : d.atras, h) * .985] },
    corpo(P) { const caps = [1, -1].map((l, i) => { const g = P.junto[i], A = P.mundo(l * 82, 150, 2), B = P.mundo(l * 74, 150 + Math.cos(g) * 400, 2 + Math.sin(g) * 400); return [...A, ...B, 72, 58] }), O = P.mundo(0, 105, 4); return { bolas: [[...O, 150, 120, 112, P.cint.a]], caps } } } };
/* O CABELO: aberto na frente, preso atras da orelha e na nuca; embaixo solto. junto = [giro do corpo] (a cabeca vira, os ombros ficam) */
const cabelo = d => { const L = 19, C = 53, H0 = 42, H = 842; return { L, C, fecha: false, freia: 2.1, metro: 2480, sobe: .12, V0: 0, presas: 4, emPe: 0 /* em pe quem segura e o fio, nao a memoria */, memoria: i => i < 7 ? 160 : 160 - 130 * Math.min(1, (i - 6) / 8), junto: () => [0, 0, 0], fios: { pe: [.995, 1.004, 0], cruz: [.7, 1.25, 3e-7], lado: [.5, 1.3, 2e-7], lado2: [.6, 1.4, 8e-7], pe2: [.93, 1.01, 4e-7] },
    ponto(i, j) { const h = H0 + (H - H0) * i / (L - 1), t = 2 * j / (C - 1) - 1, ab = pega(h, [0, 270, 330, 430, 560, 700, 900], [72, 72, 80, 97, 103, 96, 80]) * Math.PI / 180, f = t * ab, c = Math.cos(f); return [-Math.sin(f) * pega(h, d.altura, d.lado), h, -c * pega(h, d.altura, c > 0 ? d.atras : d.frente)] },
    corpo(P) { const c = P.cint, [a, x, y] = P.junto, s = Math.sin(a), o = Math.cos(a), O = P.mundo(0, 235, -12), ombro = l => [l * 175 * o + x, 650 + y, l * 175 * s]; return { bolas: [[...O, 196, 215, 178, c.a], [x, 905 + y, 0, 262, 380, 200, a]], caps: [[...P.mundo(0, 380, -20), x, 640 + y, -10, 78, 92], [...ombro(-1), ...ombro(1), 118, 118]] } } } };
class Tela {   /* a pintura por cima do tecido: em cada angulo, o lado pintado mais perto; na passagem, um vira o outro */
  constructor(cv, pano, img, cab) {
    this.cv = cv; this.P = pano; const g = this.g = cv.getContext('webgl', { antialias: true, alpha: true, premultipliedAlpha: true }); if (!g) throw Error('sem WebGL');
    const sh = (t, s) => { const x = g.createShader(t); g.shaderSource(x, s); g.compileShader(x); if (!g.getShaderParameter(x, g.COMPILE_STATUS)) throw Error(g.getShaderInfoLog(x)); return x }, pr = this.pr = g.createProgram();
    g.attachShader(pr, sh(g.VERTEX_SHADER, 'attribute vec3 p;attribute vec4 u;attribute float l;varying vec4 U;varying float S;uniform vec2 T;uniform vec2 O;uniform float E;void main(){U=u;S=l;gl_Position=vec4((p.x+O.x)/T.x*2.-1.,1.-(p.y+O.y)/T.y*2.,-p.z/2000.+E,1.);}'));
    g.attachShader(pr, sh(g.FRAGMENT_SHADER, 'precision mediump float;varying vec4 U;varying float S;uniform sampler2D t;uniform float m;uniform float vaza;uniform vec4 cor;void main(){vec4 x=texture2D(t,U.xy),y=texture2D(t,U.zw),a=mix(x,y,m);float A=vaza>.5?a.a:1.;if(A<.02)discard;vec3 c=cor.a>.5?cor.rgb:cor.a>.1?a.rgb*cor.rgb:a.rgb*S;gl_FragColor=vec4(c*A,A);}'));
    g.linkProgram(pr); g.useProgram(pr); const tx = i => { const x = g.createTexture(); g.bindTexture(g.TEXTURE_2D, x); g.texImage2D(g.TEXTURE_2D, 0, g.RGBA, g.RGBA, g.UNSIGNED_BYTE, i); for (const [k, v] of [[g.TEXTURE_MIN_FILTER, g.LINEAR], [g.TEXTURE_MAG_FILTER, g.LINEAR], [g.TEXTURE_WRAP_S, g.CLAMP_TO_EDGE], [g.TEXTURE_WRAP_T, g.CLAMP_TO_EDGE]]) g.texParameteri(g.TEXTURE_2D, k, v); return x }; this.tx = tx(img); this.tc = cab && tx(cab);
    const { L, C, fecha } = pano, I = []; for (let i = 0; i < L - 1; i++) for (let j = 0; j < (fecha ? C : C - 1); j++) { const a = i * C + j, b = i * C + (j + 1) % C, c = a + C, d = b + C; I.push(a, c, b, b, c, d) } this.ni = I.length; this.B = g.createBuffer(); this.IB = g.createBuffer(); g.bindBuffer(g.ELEMENT_ARRAY_BUFFER, this.IB); g.bufferData(g.ELEMENT_ARRAY_BUFFER, new Uint16Array(I), g.STATIC_DRAW);
    this.A = new Float32Array(pano.n * 8); this.N = new Float32Array(pano.n * 3); this.Nr = this.normais(pano.r, new Float32Array(pano.n * 3)); this.U = {}; for (const n of ['T', 'O', 'E', 'm', 'vaza', 'cor']) this.U[n] = g.getUniformLocation(pr, n); this.at = [['p', 3, 0], ['u', 4, 12], ['l', 1, 28]].map(([n, q, o]) => [g.getAttribLocation(pr, n), q, o]);
  }
  normais(p, N) { const { L, C, fecha } = this.P, v = j => fecha ? (j + C) % C : Math.max(0, Math.min(C - 1, j)); for (let i = 0; i < L; i++) for (let j = 0; j < C; j++) { const k = i * C + j, a = 3 * (i * C + v(j + 1)), b = 3 * (i * C + v(j - 1)), c = 3 * (Math.min(i + 1, L - 1) * C + j), d = 3 * (Math.max(i - 1, 0) * C + j), ux = p[a] - p[b], uy = p[a + 1] - p[b + 1], uz = p[a + 2] - p[b + 2], vx = p[c] - p[d], vy = p[c + 1] - p[d + 1], vz = p[c + 2] - p[d + 2]; let x = vy * uz - vz * uy, y = vz * ux - vx * uz, z = vx * uy - vy * ux; const l = Math.hypot(x, y, z) || 1; N[3 * k] = -x / l; N[3 * k + 1] = -y / l; N[3 * k + 2] = -z / l } return N }
  liga(dado) { const g = this.g; g.bindBuffer(g.ARRAY_BUFFER, this.B); g.bufferData(g.ARRAY_BUFFER, dado, g.DYNAMIC_DRAW); for (const [x, q, o] of this.at) { g.enableVertexAttribArray(x); g.vertexAttribPointer(x, q, g.FLOAT, false, 32, o) } }
  desenha(ox, oy, W, H) {
    const { g, P, A, U } = this, { d, o: O } = P, c = P.cint, N = this.normais(P.p, this.N), s = Math.sin(c.a), o = Math.cos(c.a), passa = (f, a, b) => { f = Math.max(0, Math.min(1, (f - a) / (b - a))); return f * f * (3 - 2 * f) }; let al = c.a / (Math.PI / 4); al = ((al % 8) + 8) % 8; const k0 = Math.floor(al) % 8, k1 = (k0 + 1) % 8, f = al - Math.floor(al);
    const lado = (an, x0, y0, i) => { const x = P.r[i], y = P.r[i + 1], z = P.r[i + 2], u = x * Math.cos(an) - z * Math.sin(an), w = x * Math.sin(an) + z * Math.cos(an); return [(x0 + u) / d.W, (y0 + O.V0 + y * DEITA + w * O.sobe) / d.H] }, M4 = Math.PI / 4; let m, uv0, uv1;
    if (this.tc) { const g3 = al * 45, frente = g3 < 60 || g3 > 300, casa = (q, i) => lado((3 + q) * M4, (q + .5) * d.CW, d.T0, i); m = passa(g3, 156, 166) * (1 - passa(g3, 194, 204)); uv0 = i => casa((frente ? P.r[i] > 0 : g3 < 180) ? 0 : 2, i); uv1 = i => casa(1, i) }
    else { m = passa(f, .36, .64); uv0 = i => lado(k0 * M4, ...d.meio[k0], i); uv1 = i => lado(k1 * M4, ...d.meio[k1], i) }
    for (let k = 0; k < P.n; k++) { const i = 3 * k, e = 8 * k, nx = N[i], nz = N[i + 2], rx = this.Nr[i] * o - this.Nr[i + 2] * s, rz = this.Nr[i] * s + this.Nr[i + 2] * o, luz = (nx - rx) * -.45 + (nz - rz) * .35 + (N[i + 1] - this.Nr[i + 1]) * -.3, a = uv0(i), b = uv1(i); A[e] = P.p[i]; A[e + 1] = O.V0 + P.p[i + 1] * DEITA + P.p[i + 2] * O.sobe; A[e + 2] = P.p[i + 2] - P.p[i + 1] * O.sobe; A[e + 3] = a[0]; A[e + 4] = a[1]; A[e + 5] = b[0]; A[e + 6] = b[1]; A[e + 7] = Math.max(.72, Math.min(1.25, 1 + luz * (this.tc ? .35 : .55))) }
    g.viewport(0, 0, this.cv.width, this.cv.height); g.clearColor(0, 0, 0, 0); g.clear(g.COLOR_BUFFER_BIT | g.DEPTH_BUFFER_BIT); g.enable(g.DEPTH_TEST); g.enable(g.BLEND); g.blendFunc(g.ONE, g.ONE_MINUS_SRC_ALPHA); g.uniform2f(U.T, W, H); g.uniform2f(U.O, ox, oy); g.uniform1f(U.m, m); g.uniform1f(U.vaza, this.tc ? 1 : 0); g.bindTexture(g.TEXTURE_2D, this.tx); g.bindBuffer(g.ELEMENT_ARRAY_BUFFER, this.IB);
    const malha = (dado, face, E, cor) => { this.liga(dado); g.enable(g.CULL_FACE); g.cullFace(face); g.uniform1f(U.E, E); g.uniform4f(U.cor, ...cor); g.drawElements(g.TRIANGLES, this.ni, g.UNSIGNED_SHORT, 0) }, casca = e => { const X = new Float32Array(A); for (let k = 0; k < P.n; k++) { const i = 3 * k, l = Math.hypot(N[i], N[i + 2]) || 1; X[8 * k] += N[i] / l * e } return X };
    const linha = (ks, e, vert) => { const T = []; for (const k of ks) { const q = 8 * k; for (const t of [-e, e]) T.push(A[q] + (vert ? t : 0), A[q + 1] + (vert ? 0 : t), A[q + 2] + 3, 0, 0, 0, 0, 1) } g.disable(g.CULL_FACE); this.liga(new Float32Array(T)); g.uniform1f(U.vaza, 0); g.drawArrays(g.TRIANGLE_STRIP, 0, T.length / 8); g.uniform1f(U.vaza, this.tc ? 1 : 0) }, { L, C } = P, conta = (n, fn) => Array.from({ length: n }, (_, i) => fn(i));
    if (!this.tc) {
      malha(casca(3), g.FRONT, .02, [.07, .06, .12, 1]);   /* a linha escura em volta */
      malha(A, g.FRONT, 0, [.19, .19, .31, 1]); malha(A, g.BACK, 0, [0, 0, 0, 0]);   /* o avesso e o direito */
      g.uniform4f(U.cor, .07, .06, .12, 1); linha(conta(C + 1, j => j % C), 1.5); linha(conta(C + 1, j => (L - 1) * C + j % C), 1.9); return }
    g.uniform1f(U.m, 1); malha(A, g.FRONT, 0, [.82, .76, .83, .3]);   /* o cabelo visto por dentro */
    g.disable(g.CULL_FACE); { const a = k => [(k % 4) * d.HW, Math.floor(k / 4) * d.HH], [x0, y0] = a(k0), [x1, y1] = a(k1), Q = []; for (const [i, j] of [[0, 0], [1, 0], [0, 1], [1, 1]]) Q.push(c.x + (i - .5) * d.HW, c.y * DEITA - 12 + j * d.HH, -(c.y + j * d.HH) * O.sobe - 8, (x0 + i * d.HW) / d.HW / 4, (y0 + j * d.HH) / d.HH / 2, (x1 + i * d.HW) / d.HW / 4, (y1 + j * d.HH) / d.HH / 2, 1); this.liga(new Float32Array(Q)); g.bindTexture(g.TEXTURE_2D, this.tc); g.uniform1f(U.m, passa(f, .47, .53)); g.uniform4f(U.cor, 0, 0, 0, 0); g.drawArrays(g.TRIANGLE_STRIP, 0, 4); g.bindTexture(g.TEXTURE_2D, this.tx) }   /* a cabeca, no meio da profundidade: o que esta atras dela fica atras */
    g.uniform1f(U.m, m); malha(casca(2.6), g.BACK, .02, [.36, .30, .33, 1]); malha(A, g.BACK, 0, [0, 0, 0, 0]);
  }
}
R.Pano = Pano; R.TelaPano = Tela; R.ROUPA = { saia, cabelo };
})(typeof window !== 'undefined' ? window : globalThis);
