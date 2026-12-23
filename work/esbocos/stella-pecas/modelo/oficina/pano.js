/* A ROUPA DELA É PANO, AO VIVO (dono 23/12 12:18: "Essa saia você ja pode dar a ela a fisica de um pedaço de pano? Ou roupa?").
   A forma parada sai das próprias pinturas dos 8 lados; o cós vai com a cintura; o resto tem peso, atraso, pregas que abrem e fecham, e bate no corpo dela (quadril e coxas).
   Medidas em pontos da pintura; 1342 pontos = 1 m dela. A gravidade existe sempre. */
(function (R) {
const SOBE = .21, DEITA = .978, G = 9.81 * 1342, V0 = 25;
class Pano {
  constructor(d) {
    const L = this.L = 15, C = this.C = 60, n = this.n = L * C; this.d = d; this.H = (d.alto - 22 - V0 - SOBE * 180) / DEITA;   /* a barra é da forma, não da pintura: por isso ela nunca se rasga ao girar */
    this.r = new Float32Array(n * 3); this.p = new Float32Array(n * 3); this.q = new Float32Array(n * 3); this.v = new Float32Array(n * 3); this.alvo = new Float32Array(n * 3); this.w = new Float32Array(n);
    const pega = (a, h) => { const t = Math.max(.06, Math.min(.93, (V0 + h * DEITA) / d.alto)) * (a.length - 1), i = Math.floor(t), f = t - i; return a[i] * (1 - f) + a[Math.min(i + 1, a.length - 1)] * f };
    for (let i = 0; i < L; i++) for (let j = 0; j < C; j++) {
      const h = i < 2 ? i * 42 : 42 + (this.H - 42) * (i - 1) / (L - 2), f = j / C * 2 * Math.PI, k = i * C + j, s = Math.cos(f);
      this.r[3 * k] = Math.sin(f) * pega(d.a, h) * .985; this.r[3 * k + 1] = h - (i === L - 1 ? (j % 3) * 5 : 0); this.r[3 * k + 2] = s * pega(s > 0 ? d.frente : d.atras, h) * .985; this.w[k] = i < 2 ? 0 : 1;
    }
    this.p.set(this.r); this.q.set(this.r); this.alvo.set(this.r);
    /* fios: [a, b, menor, maior, quanto cede]. Em pé quase não estica; de lado as pregas abrem e fecham */
    const F = this.F = [], dist = (a, b) => Math.hypot(this.r[3 * a] - this.r[3 * b], this.r[3 * a + 1] - this.r[3 * b + 1], this.r[3 * a + 2] - this.r[3 * b + 2]), fio = (a, b, x, y, c) => { if (this.w[a] + this.w[b]) { const l = dist(a, b); F.push([a, b, l * x, l * y, c]) } };
    for (let i = 0; i < L; i++) for (let j = 0; j < C; j++) { const k = i * C + j, e = i * C + (j + 1) % C, e2 = i * C + (j + 2) % C;
      if (i < L - 1) { fio(k, k + C, .995, 1.004, 0); fio(k, (i + 1) * C + (j + 1) % C, .82, 1.16, 2e-7); fio(e, k + C, .82, 1.16, 2e-7) }
      fio(k, e, .72, 1.22, 1e-7); fio(k, e2, .80, 1.3, 6e-7); if (i < L - 2) fio(k, k + 2 * C, .965, 1.01, 5e-7) }
    this.cint = { x: 0, y: 0, z: 0, a: 0, tomba: 0 }; this.coxas = [0, 0]; this.abre = [0, 0]; this.mem = 60; if (d.corte) { this.alvo.set(d.corte); for (let i = 0; i < 40; i++) this.passo(1 / 60, 3); this.v.fill(0) } else this.arruma();
  }
  arruma() {   /* o corte: acha a forma do molde que, com o peso do próprio pano, cai exatamente como na pintura */
    for (let k = 0; k < 14; k++) { for (let i = 0; i < 40; i++) this.passo(1 / 60, 3); for (let i = 0; i < this.n * 3; i++) { this.alvo[i] += Math.max(-25, Math.min(25, (this.r[i] - this.p[i]) * .7)); } }
    this.v.fill(0);
  }
  mundo(x, y, z, c = this.cint) { const s = Math.sin(c.a), o = Math.cos(c.a), t = Math.sin(c.tomba), u = Math.cos(c.tomba), y1 = y * u - z * t, z1 = y * t + z * u; return [x * o - z1 * s + c.x, y1 + c.y, x * s + z1 * o + c.z] }
  corpo() {   /* a hitbox: quadril (bola achatada) e duas coxas (cápsulas) que obedecem às pernas */
    const o = []; for (const l of [1, -1]) { const g = this.coxas[l > 0 ? 0 : 1], ab = this.abre[l > 0 ? 0 : 1]; const A = this.mundo(l * 82, 150, 2), B = this.mundo(l * (82 - 8 + ab), 150 + Math.cos(g) * 400, 2 + Math.sin(g) * 400); o.push([...A, ...B, 72, 58]) } return o }
  passo(dt, freio = 1.4) {
    const { p, q, v, w, n, C, F, alvo } = this, S = 10, h = dt / S, ant = this.ant || { ...this.cint }, at = { ...this.cint }, K = this.mem, pa = this.pa || [...this.coxas], pt = [...this.coxas];
    for (let s = 1; s <= S; s++) {
      const f = s / S, c = this.cint = { x: ant.x + (at.x - ant.x) * f, y: ant.y + (at.y - ant.y) * f, z: ant.z + (at.z - ant.z) * f, a: ant.a + (at.a - ant.a) * f, tomba: ant.tomba + (at.tomba - ant.tomba) * f }; this.coxas = [pa[0] + (pt[0] - pa[0]) * f, pa[1] + (pt[1] - pa[1]) * f];
      const d = Math.exp(-freio * h);
      for (let k = 0; k < n; k++) { const i = 3 * k, m = this.mundo(alvo[i], alvo[i + 1], alvo[i + 2], c); q[i] = p[i]; q[i + 1] = p[i + 1]; q[i + 2] = p[i + 2];
        if (!w[k]) { p[i] = m[0]; p[i + 1] = m[1]; p[i + 2] = m[2]; continue }
        v[i] = (v[i] + (m[0] - p[i]) * K * h) * d; v[i + 1] = (v[i + 1] + G * h + (m[1] - p[i + 1]) * K * h) * d; v[i + 2] = (v[i + 2] + (m[2] - p[i + 2]) * K * h) * d; p[i] += v[i] * h; p[i + 1] += v[i + 1] * h; p[i + 2] += v[i + 2] * h }
      for (let k = 0; k < 2; k++) for (const [a, b, mn, mx, ce] of F) { const i = 3 * a, j = 3 * b; let x = p[j] - p[i], y = p[j + 1] - p[i + 1], z = p[j + 2] - p[i + 2]; const l = Math.sqrt(x * x + y * y + z * z) || 1e-6, e = l < mn ? l - mn : l > mx ? l - mx : 0; if (!e) continue; const t = e / l / (w[a] + w[b] + ce / h / h); x *= t; y *= t; z *= t; p[i] += x * w[a]; p[i + 1] += y * w[a]; p[i + 2] += z * w[a]; p[j] -= x * w[b]; p[j + 1] -= y * w[b]; p[j + 2] -= z * w[b] }
      this.bate(); for (let i = 0; i < n * 3; i++) v[i] = (p[i] - q[i]) / h;
    }
    this.cint = at; this.ant = at; this.coxas = pt; this.pa = pt;
  }
  bate() {
    const { p, q, w, n } = this, c = this.cint, B = this.corpo(), O = this.mundo(0, 105, 4), s = Math.sin(c.a), o = Math.cos(c.a), RX = 150, RY = 120, RZ = 112;
    for (let k = 0; k < n; k++) { if (!w[k]) continue; const i = 3 * k; let x = p[i] - O[0], y = p[i + 1] - O[1], z = p[i + 2] - O[2], lx = x * o + z * s, lz = -x * s + z * o, e = Math.sqrt(lx * lx / RX / RX + y * y / RY / RY + lz * lz / RZ / RZ);
      if (e < 1) { const t = 1 / Math.max(e, .2); lx *= t; y *= t; lz *= t; p[i] = lx * o - lz * s + O[0]; p[i + 1] = y + O[1]; p[i + 2] = lx * s + lz * o + O[2]; this.roca(i) }
      for (const g of B) { const ax = g[3] - g[0], ay = g[4] - g[1], az = g[5] - g[2]; let u = ((p[i] - g[0]) * ax + (p[i + 1] - g[1]) * ay + (p[i + 2] - g[2]) * az) / (ax * ax + ay * ay + az * az); u = u < 0 ? 0 : u > 1 ? 1 : u; const r = g[6] + (g[7] - g[6]) * u, X = p[i] - g[0] - ax * u, Y = p[i + 1] - g[1] - ay * u, Z = p[i + 2] - g[2] - az * u, l = Math.sqrt(X * X + Y * Y + Z * Z) || 1; if (l < r) { const t = r / l - 1; p[i] += X * t; p[i + 1] += Y * t; p[i + 2] += Z * t; this.roca(i) } } }
  }
  roca(i) { const { p, q } = this; for (let e = 0; e < 3; e++) p[i + e] -= (p[i + e] - q[i + e]) * .25 }   /* atrito do pano na pele */
}
class Tela {   /* a pintura por cima do pano: em cada ângulo, o lado pintado mais perto; na passagem, um vira o outro */
  constructor(cv, pano, img) {
    this.cv = cv; this.P = pano; const g = this.g = cv.getContext('webgl', { antialias: true, alpha: true, premultipliedAlpha: true }); if (!g) throw Error('sem WebGL');
    const sh = (t, s) => { const x = g.createShader(t); g.shaderSource(x, s); g.compileShader(x); if (!g.getShaderParameter(x, g.COMPILE_STATUS)) throw Error(g.getShaderInfoLog(x)); return x }, pr = this.pr = g.createProgram();
    g.attachShader(pr, sh(g.VERTEX_SHADER, 'attribute vec3 p;attribute vec4 u;attribute float l;varying vec4 U;varying float S;uniform vec2 T;uniform vec2 O;uniform float E;void main(){U=u;S=l;gl_Position=vec4((p.x+O.x)/T.x*2.-1.,1.-(p.y+O.y)/T.y*2.,-p.z/2000.+E,1.);}'));
    g.attachShader(pr, sh(g.FRAGMENT_SHADER, 'precision mediump float;varying vec4 U;varying float S;uniform sampler2D t;uniform float m;uniform vec4 cor;void main(){vec4 x=texture2D(t,U.xy),y=texture2D(t,U.zw),a=mix(x,y,m);vec3 c=cor.a>.5?cor.rgb:a.rgb*S;gl_FragColor=vec4(c,1.);}'));
    g.linkProgram(pr); g.useProgram(pr); this.tx = g.createTexture(); g.bindTexture(g.TEXTURE_2D, this.tx); g.pixelStorei(g.UNPACK_PREMULTIPLY_ALPHA_WEBGL, false); g.texImage2D(g.TEXTURE_2D, 0, g.RGBA, g.RGBA, g.UNSIGNED_BYTE, img); for (const [k, v] of [[g.TEXTURE_MIN_FILTER, g.LINEAR], [g.TEXTURE_MAG_FILTER, g.LINEAR], [g.TEXTURE_WRAP_S, g.CLAMP_TO_EDGE], [g.TEXTURE_WRAP_T, g.CLAMP_TO_EDGE]]) g.texParameteri(g.TEXTURE_2D, k, v);
    const { L, C } = pano, I = []; for (let i = 0; i < L - 1; i++) for (let j = 0; j < C; j++) { const a = i * C + j, b = i * C + (j + 1) % C, c = a + C, d = b + C; I.push(a, c, b, b, c, d) } this.ni = I.length; this.B = g.createBuffer(); this.B2 = g.createBuffer(); this.IB = g.createBuffer(); g.bindBuffer(g.ELEMENT_ARRAY_BUFFER, this.IB); g.bufferData(g.ELEMENT_ARRAY_BUFFER, new Uint16Array(I), g.STATIC_DRAW);
    this.A = new Float32Array(pano.n * 8); this.N = new Float32Array(pano.n * 3); this.Nr = this.normais(pano.r, new Float32Array(pano.n * 3));
  }
  normais(p, N) { const { L, C } = this.P; for (let i = 0; i < L; i++) for (let j = 0; j < C; j++) { const k = i * C + j, a = 3 * (i * C + (j + 1) % C), b = 3 * (i * C + (j + C - 1) % C), c = 3 * (Math.min(i + 1, L - 1) * C + j), d = 3 * (Math.max(i - 1, 0) * C + j), ux = p[a] - p[b], uy = p[a + 1] - p[b + 1], uz = p[a + 2] - p[b + 2], vx = p[c] - p[d], vy = p[c + 1] - p[d + 1], vz = p[c + 2] - p[d + 2]; let x = vy * uz - vz * uy, y = vz * ux - vx * uz, z = vx * uy - vy * ux; const l = Math.hypot(x, y, z) || 1; N[3 * k] = -x / l; N[3 * k + 1] = -y / l; N[3 * k + 2] = -z / l } return N }
  desenha(ox, oy, W, H) {
    const g = this.g, P = this.P, d = P.d, c = P.cint, A = this.A, N = this.normais(P.p, this.N); let al = c.a / (Math.PI / 4); al = ((al % 8) + 8) % 8; const k0 = Math.floor(al) % 8, k1 = (k0 + 1) % 8, f = al - Math.floor(al); let m = Math.max(0, Math.min(1, (f - .36) / .28)); m = m * m * (3 - 2 * m);
    const uv = (k, i) => { const a = k * Math.PI / 4, x = P.r[i], y = P.r[i + 1], z = P.r[i + 2], u = x * Math.cos(a) - z * Math.sin(a), w = x * Math.sin(a) + z * Math.cos(a); return [(d.meio[k][0] + u) / d.W, (d.meio[k][1] + V0 + y * DEITA + w * SOBE) / d.H] }, s = Math.sin(c.a), o = Math.cos(c.a);
    for (let k = 0; k < P.n; k++) { const i = 3 * k, e = 8 * k, nx = N[i], nz = N[i + 2], rx = this.Nr[i] * o - this.Nr[i + 2] * s, rz = this.Nr[i] * s + this.Nr[i + 2] * o, luz = (nx - rx) * -.45 + (nz - rz) * .35 + (N[i + 1] - this.Nr[i + 1]) * -.3; A[e] = P.p[i]; A[e + 1] = V0 + P.p[i + 1] * DEITA + P.p[i + 2] * SOBE; A[e + 2] = P.p[i + 2] - P.p[i + 1] * SOBE; const a = uv(k0, i), b = uv(k1, i); A[e + 3] = a[0]; A[e + 4] = a[1]; A[e + 5] = b[0]; A[e + 6] = b[1]; A[e + 7] = Math.max(.72, Math.min(1.25, 1 + luz * .55)) }
    g.viewport(0, 0, this.cv.width, this.cv.height); g.clearColor(0, 0, 0, 0); g.clear(g.COLOR_BUFFER_BIT | g.DEPTH_BUFFER_BIT); g.enable(g.DEPTH_TEST); g.enable(g.BLEND); g.blendFunc(g.ONE, g.ONE_MINUS_SRC_ALPHA); const U = n => g.getUniformLocation(this.pr, n); g.uniform2f(U('T'), W, H); g.uniform2f(U('O'), ox, oy); g.uniform1f(U('m'), m);
    const liga = (buf, dado) => { g.bindBuffer(g.ARRAY_BUFFER, buf); g.bufferData(g.ARRAY_BUFFER, dado, g.DYNAMIC_DRAW); for (const [n, q, of] of [['p', 3, 0], ['u', 4, 12], ['l', 1, 28]]) { const x = g.getAttribLocation(this.pr, n); g.enableVertexAttribArray(x); g.vertexAttribPointer(x, q, g.FLOAT, false, 32, of) } };
    g.enable(g.CULL_FACE); const casca = new Float32Array(A); for (let k = 0; k < P.n; k++) { const i = 3 * k, l = Math.hypot(N[i], N[i + 2]) || 1; casca[8 * k] += N[i] / l * 3; } g.bindBuffer(g.ELEMENT_ARRAY_BUFFER, this.IB);
    liga(this.B2, casca); g.cullFace(g.FRONT); g.uniform1f(U('E'), .02); g.uniform4f(U('cor'), .07, .06, .12, 1); g.drawElements(g.TRIANGLES, this.ni, g.UNSIGNED_SHORT, 0);   /* a linha escura em volta */
    liga(this.B, A); g.uniform1f(U('E'), 0); g.uniform4f(U('cor'), .19, .19, .31, 1); g.drawElements(g.TRIANGLES, this.ni, g.UNSIGNED_SHORT, 0);   /* o avesso */
    g.cullFace(g.BACK); g.uniform4f(U('cor'), 0, 0, 0, 0); g.drawElements(g.TRIANGLES, this.ni, g.UNSIGNED_SHORT, 0);
    /* a linha do cós e a da barra */
    g.disable(g.CULL_FACE); g.uniform4f(U('cor'), .07, .06, .12, 1); const C = P.C; for (const [l, e] of [[0, 1.5], [P.L - 1, 1.9]]) { const T = []; for (let j = 0; j <= C; j++) { const q = 8 * (l * C + j % C); for (const t of [-e, e]) T.push(A[q], A[q + 1] + t, A[q + 2] + 3, 0, 0, 0, 0, 1) } liga(this.B2, new Float32Array(T)); g.drawArrays(g.TRIANGLE_STRIP, 0, T.length / 8) }
  }
}
R.Pano = Pano; R.TelaPano = Tela;
})(typeof window !== 'undefined' ? window : globalThis);
