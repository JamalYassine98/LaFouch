/* A ROUPA DELA É PANO, AO VIVO (dono 23/12 12:18: "Essa saia você ja pode dar a ela a fisica de um pedaço de pano? Ou roupa?").
   A forma parada sai das próprias pinturas dos 8 lados; o cós vai com a cintura; o resto tem peso, atraso, pregas que abrem e fecham, e bate no corpo dela (quadril e coxas).
   Medidas em pontos da pintura; 1342 pontos = 1 m dela. A gravidade existe sempre. */
(function (R) {
/* o corpo se inclina da cintura para cima, inteiro: a mesma conta no fim do desenho de cada peça. valor = [altura da cintura, para o lado, para quem olha] na tela */
R.INCLINA = { u: 'uniform vec4 inclina[2];', faz: z => `float ih=max(0.,gl_Position.y-inclina[0].x);gl_Position.x+=ih*inclina[0].y;gl_Position.y-=ih*inclina[0].z;gl_Position.y=inclina[1].x+(gl_Position.y-inclina[1].x)*inclina[1].y-((${z})*inclina[1].w+ih*inclina[0].w)*inclina[1].z;`, valor: [0, 0, 0, 0, 0, 1, 0, 0] };   /* de onde se olha para ela: um lugar só para todas as partes. O corpo pende da cintura para cima; depois a câmera sobe e cada ponto desce o tanto que está para a frente (z, em pontos) */
const DEITA = .978;
const pega = (h, xs, ys) => { let i = 0; while (i < xs.length - 2 && h > xs[i + 1]) i++; const f = Math.max(0, Math.min(1, (h - xs[i]) / (xs[i + 1] - xs[i]))); return ys[i] * (1 - f) + ys[i + 1] * f };
class Pano {   /* o tecido: L fileiras x C colunas. Quem veste diz a forma (r), o que esta preso (w), os fios e a hitbox de dentro */
  constructor(d, o) {
    Object.assign(this, { d, L: o.L, C: o.C, fecha: o.fecha, freia: o.freia, sente: o.sente, g: 9.81 * o.metro, sobe: o.sobe }); const { L, C } = this, n = this.n = L * C;
    for (const k of ['r', 'p', 'q', 'v', 'alvo']) this[k] = new Float32Array(n * 3); this.w = new Float32Array(n); this.K = new Float32Array(n);
    for (let i = 0; i < L; i++) for (let j = 0; j < C; j++) { const k = i * C + j; this.r.set(o.ponto(i, j), 3 * k); this.w[k] = i < o.presas ? 0 : 1; this.K[k] = o.memoria(i) }
    this.p.set(this.r); this.q.set(this.r); this.alvo.set(this.r);
    /* fios: [a, b, menor, maior, quanto cede]. Em pe quase nao estica; de lado abre e fecha */
    const F = [], f = o.fios, dist = (a, b) => Math.hypot(this.r[3 * a] - this.r[3 * b], this.r[3 * a + 1] - this.r[3 * b + 1], this.r[3 * a + 2] - this.r[3 * b + 2]), tem = j => this.fecha || j < C, em = (i, j) => i * C + j % C, fio = (a, b, [x, y, c]) => { if (this.w[a] + this.w[b]) { const l = dist(a, b); F.push([a, b, l * x, l * y, c]) } };
    for (let i = 0; i < L; i++) for (let j = 0; j < C; j++) { const k = em(i, j);
      if (i < L - 1) { fio(k, k + C, f.pe); if (tem(j + 1)) { fio(k, em(i + 1, j + 1), f.cruz); fio(em(i, j + 1), k + C, f.cruz) } }
      if (tem(j + 1)) fio(k, em(i, j + 1), f.lado); if (tem(j + 2)) fio(k, em(i, j + 2), f.lado2); if (i < L - 2) fio(k, k + 2 * C, f.pe2) }
    this.fa = Uint16Array.from(F, e => e[0]); this.fb = Uint16Array.from(F, e => e[1]); this.fc = Float64Array.from(F.flatMap(e => [e[2], e[3], e[4], this.w[e[0]] + this.w[e[1]]]));   /* menor, maior, quanto cede, peso das duas pontas */
    this.cint = { x: 0, y: 0, z: 0, a: 0, tomba: 0 }; this.ar = [0, 0]; this.o = o; if (d.corte) { this.alvo.set(d.corte); for (let i = 0; i < 40; i++) this.passo(1 / 60, 3); this.v.fill(0) } else this.arruma();
  }
  arruma() {   /* o corte: acha a forma do molde que, com o peso do proprio tecido, cai exatamente como na pintura */
    for (let k = 0; k < 14; k++) { for (let i = 0; i < 40; i++) this.passo(1 / 60, 3); for (let i = 0; i < this.n * 3; i++) this.alvo[i] += Math.max(-25, Math.min(25, (this.r[i] - this.p[i]) * .7)) } this.v.fill(0);
  }
  mundo(x, y, z, c = this.cint) { const s = Math.sin(c.a), o = Math.cos(c.a), t = Math.sin(c.tomba), u = Math.cos(c.tomba), y1 = y * u - z * t, z1 = y * t + z * u; return [x * o - z1 * s + c.x, y1 + c.y, x * s + z1 * o + c.z] }
  /* ela anda e a câmera vai junto: o ar passa por ela ao contrário, e quem acelera deixa o pano para trás */
  vento(x, z) { const { v, w, ar } = this, a = x - ar[0], b = z - ar[1]; for (let k = 0; k < this.n; k++) if (w[k]) { v[3 * k] += a; v[3 * k + 2] += b } this.ar = [x, z] }
  passo(dt, freio = this.freia) {
    const sen = this.senta || 0;   /* sentada, a saia vai com as coxas: dobra na altura do quadril */
    const { p, q, v, w, n, fa, fb, fc, alvo } = this, nf = fa.length, S = Math.max(1, Math.round(dt * 600)), h = dt / S, ant = this.ant || { ...this.cint }, at = { ...this.cint }, KK = this.K, [arx, arz] = this.ar;
    const sx = (at.x - ant.x) / S * (1 - this.sente), sy = (at.y - ant.y) / S * (1 - this.sente);   /* sente: quanto do balanço do corpo sacode o pano; o resto ele acompanha junto (dono 23/12 22:28: "Diminui a sensibilidade da saía") */
    for (let s = 1; s <= S; s++) {
      const f = s / S, c = this.cint = { x: ant.x + (at.x - ant.x) * f, y: ant.y + (at.y - ant.y) * f, z: ant.z + (at.z - ant.z) * f, a: ant.a + (at.a - ant.a) * f, tomba: ant.tomba + (at.tomba - ant.tomba) * f };
      if (sx || sy) for (let k = 0; k < n; k++) if (w[k]) { p[3 * k] += sx; p[3 * k + 1] += sy }
      const d = Math.exp(-freio * h), sa = Math.sin(c.a), ca = Math.cos(c.a), st = Math.sin(c.tomba), ct = Math.cos(c.tomba);
      for (let k = 0; k < n; k++) { const i = 3 * k, K = KK[k]; let ay = alvo[i + 1], az = alvo[i + 2]; if (sen) { let g = Math.max(0, Math.min(1, (ay - 100) / 130)); g = sen * g * g * (3 - 2 * g); const gs = Math.sin(g), gc = Math.cos(g), cai = Math.max(0, ay - 330) * Math.max(0, Math.min(1, az / 60 + .5)) * Math.min(1, sen), Y = ay - 174 - cai, meio = az > 0 ? Math.max(0, 1 - (alvo[i] / 90) ** 2) * Math.max(0, Math.min(1, (ay - 230) / 90)) * Math.min(1, sen) * 62 : 0; ay = 174 + Y * gc - az * gs * .82 + cai * 1.25 + meio; az = Y * gs + az * gc }   /* cai: a barra da frente dobra por cima das coxas e fecha entre elas */ const y1 = ay * ct - az * st, z1 = ay * st + az * ct, m0 = alvo[i] * ca - z1 * sa + c.x, m1 = y1 + c.y, m2 = alvo[i] * sa + z1 * ca + c.z; q[i] = p[i]; q[i + 1] = p[i + 1]; q[i + 2] = p[i + 2];
        if (!w[k]) { p[i] = m0; p[i + 1] = m1; p[i + 2] = m2; continue }
        v[i] = (v[i] + (m0 - p[i]) * K * h - arx) * d + arx; v[i + 1] = (v[i + 1] + this.g * h + (m1 - p[i + 1]) * K * h) * d; v[i + 2] = (v[i + 2] + (m2 - p[i + 2]) * K * h - arz) * d + arz; p[i] += v[i] * h; p[i + 1] += v[i + 1] * h; p[i + 2] += v[i + 2] * h }
      for (let k = 0; k < 2; k++) for (let u = 0; u < nf; u++) { const a = fa[u], b = fb[u], i = 3 * a, j = 3 * b, mn = fc[4 * u], mx = fc[4 * u + 1]; let x = p[j] - p[i], y = p[j + 1] - p[i + 1], z = p[j + 2] - p[i + 2]; const l2 = x * x + y * y + z * z; if (l2 >= mn * mn && l2 <= mx * mx) continue; const l = Math.sqrt(l2) || 1e-6, e = l < mn ? l - mn : l - mx, t = e / l / (fc[4 * u + 3] + fc[4 * u + 2] / h / h); x *= t; y *= t; z *= t; p[i] += x * w[a]; p[i + 1] += y * w[a]; p[i + 2] += z * w[a]; p[j] -= x * w[b]; p[j + 1] -= y * w[b]; p[j + 2] -= z * w[b] }
      this.bate(); for (let i = 0; i < n * 3; i++) v[i] = (p[i] - q[i]) / h;
    }
    this.cint = at; this.ant = at;
  }
  bate() {   /* a hitbox de dentro: bolas achatadas [x, y, z, rx, ry, rz, giro] e capsulas [x, y, z, x, y, z, r, r] */
    const { p, w, n, r } = this, { bolas, caps: outras, pernas: retas } = this.o.corpo(this), deitada = this.senta > .5, caps = deitada ? [...outras, ...retas] : outras, pernas = deitada ? [] : retas   /* coxa deitada: o pano sai por cima dela, como em qualquer corpo */, sa = Math.sin(this.cint.a), ca = Math.cos(this.cint.a);
    const O6 = bolas.map(O => [...O.slice(0, 6), Math.sin(O[6]), Math.cos(O[6])]), G = caps.map(g => { const a = [g[3] - g[0], g[4] - g[1], g[5] - g[2]]; const r = Math.max(g[6], g[7]); return [...g, ...a, a[0] * a[0] + a[1] * a[1] + a[2] * a[2], ...[0, 1, 2].flatMap(e => [Math.min(g[e], g[e + 3]) - r, Math.max(g[e], g[e + 3]) + r])] });   /* no fim, a caixa em volta: longe dela nem se faz a conta */
    const Q = pernas.map(g => { const a = [g[3] - g[0], g[4] - g[1], g[5] - g[2]]; return [...g, ...a, a[0] * a[0] + a[1] * a[1] + a[2] * a[2]] });
    for (let k = 0; k < n; k++) { if (!w[k]) continue; const i = 3 * k;
      /* a perna está sempre por DENTRO da saia: o pano sai pelo rumo dele (para fora da cintura), nunca pelos lados da perna; e quem ficou para dentro passa para fora */
      { const l = Math.hypot(r[i], r[i + 2]) || 1, x0 = r[i] / l, z0 = r[i + 2] / l, dx = x0 * ca - z0 * sa, dz = x0 * sa + z0 * ca; for (let b = 0; b < Q.length; b++) { const g = Q[b], ax = g[8], ay = g[9], az = g[10]; let s = 0; for (let v = 0; v < 2; v++) { const px = p[i] + dx * s - g[0], py = p[i + 1] - g[1], pz = p[i + 2] + dz * s - g[2]; let u = (px * ax + py * ay + pz * az) / g[11]; u = u < 0 ? 0 : u > 1 ? 1 : u; const R = g[6] + (g[7] - g[6]) * u, X = p[i] - g[0] - ax * u, Y = p[i + 1] - g[1] - ay * u, Z = p[i + 2] - g[2] - az * u, h = X * dx + Z * dz, D = h * h - (X * X + Y * Y + Z * Z - R * R); s = D > 0 ? Math.max(0, Math.sqrt(D) - h) : 0; if (!s) break } if (s > 0) { s = Math.min(s, 40); p[i] += dx * s; p[i + 2] += dz * s; this.roca(i) } } }
      for (let b = 0; b < O6.length; b++) { const O = O6[b], s = O[6], o = O[7]; let x = p[i] - O[0], y = p[i + 1] - O[1], z = p[i + 2] - O[2], lx = x * o + z * s, lz = -x * s + z * o; const e2 = lx * lx / O[3] / O[3] + y * y / O[4] / O[4] + lz * lz / O[5] / O[5]; if (e2 < 1) { const t = 1 / Math.max(Math.sqrt(e2), .2); lx *= t; y *= t; lz *= t; p[i] = lx * o - lz * s + O[0]; p[i + 1] = y + O[1]; p[i + 2] = lx * s + lz * o + O[2]; this.roca(i) } }
      for (let b = 0; b < G.length; b++) { const g = G[b]; if (p[i] < g[12] || p[i] > g[13] || p[i + 1] < g[14] || p[i + 1] > g[15] || p[i + 2] < g[16] || p[i + 2] > g[17]) continue; const ax = g[8], ay = g[9], az = g[10]; let u = ((p[i] - g[0]) * ax + (p[i + 1] - g[1]) * ay + (p[i + 2] - g[2]) * az) / g[11]; u = u < 0 ? 0 : u > 1 ? 1 : u; const r = g[6] + (g[7] - g[6]) * u, X = p[i] - g[0] - ax * u, Y = p[i + 1] - g[1] - ay * u, Z = p[i + 2] - g[2] - az * u, l2 = X * X + Y * Y + Z * Z; if (l2 < r * r) { const t = r / (Math.sqrt(l2) || 1) - 1; p[i] += X * t; p[i + 1] += Y * t; p[i + 2] += Z * t; this.roca(i) } } }
  }
  roca(i) { const { p, q } = this; for (let e = 0; e < 3; e++) p[i + e] -= (p[i + e] - q[i + e]) * .25 }   /* atrito do pano na pele */
}
/* A SAIA */
const saia = d => { const V0 = 25, H = (d.alto - 22 - V0 - .21 * 180) / DEITA, L = 15, C = 60, de = (a, h) => { const t = Math.max(.06, Math.min(.93, (V0 + h * DEITA) / d.alto)) * (a.length - 1), i = Math.floor(t), f = t - i; return a[i] * (1 - f) + a[Math.min(i + 1, a.length - 1)] * f };   /* a barra e da forma, nao da pintura: por isso ela nunca se rasga ao girar */
  return { L, C, fecha: true, freia: 2.2, sente: .5, metro: 1342, sobe: .21, deita: DEITA, V0, presas: 2, memoria: i => 330 - 90 * i / (L - 1), fios: { pe: [.995, 1.004, 0], cruz: [.82, 1.16, 2e-7], lado: [.72, 1.22, 1e-7], lado2: [.80, 1.3, 6e-7], pe2: [.965, 1.01, 5e-7] },
    ponto(i, j) { const h = i < 2 ? i * 42 : 42 + (H - 42) * (i - 1) / (L - 2), f = j / C * 2 * Math.PI, s = Math.cos(f); return [Math.sin(f) * de(d.a, h) * .985, h - (i === L - 1 ? (j % 3) * 5 : 0), s * de(s > 0 ? d.frente : d.atras, h) * .985] },
    corpo(P) { const pernas = P.pernas || d.pernas.flatMap(([A, B, ra, rb]) => [1, -1].map(l => [...P.mundo(l * A[0], A[1], A[2]), ...P.mundo(l * B[0], B[1], B[2]), ra, rb])), O = P.mundo(0, 105, 4);   /* as pernas de verdade (perna.js); paradas, as guardadas em saia.json */
      return { bolas: [[...O, 150, 120, 112, P.cint.a]], caps: P.bracos || [], pernas } } } };
class Tela {   /* a pintura por cima do tecido: UMA só, enrolada na volta inteira e presa nele; as pregas giram com a saia */
  constructor(g, pano, img) {   /* g: a tela dela, uma só para o corpo todo */
    this.g = g; this.P = pano; this.va = g.createVertexArray(); g.bindVertexArray(this.va);
    const sh = (t, s) => { const x = g.createShader(t); g.shaderSource(x, s); g.compileShader(x); if (!g.getShaderParameter(x, g.COMPILE_STATUS)) throw Error(g.getShaderInfoLog(x)); return x }, pr = this.pr = g.createProgram();
    g.attachShader(pr, sh(g.VERTEX_SHADER, 'attribute vec3 p;attribute vec4 u;attribute float l;varying vec4 U;varying float S;uniform vec2 T;uniform vec2 O;uniform float E;uniform float K;' + R.INCLINA.u + 'void main(){U=u;S=l;gl_Position=vec4((p.x+O.x)/T.x*2.-1.,1.-(p.y+O.y)/T.y*2.,-p.z*K+E,1.);' + R.INCLINA.faz('-gl_Position.z*600.') + '}'));
    g.attachShader(pr, sh(g.FRAGMENT_SHADER, 'precision highp float;varying vec4 U;varying float S;uniform sampler2D t;uniform float m;uniform vec4 cor;void main(){float f=fract(atan(U.x,U.y)/6.2831853+1.);vec4 a=texture2D(t,vec2((f*m+8.)/(m+16.),U.z));gl_FragColor=vec4(cor.a>.95?cor.rgb:cor.a>.5?mix(vec3(.80,.76,.70),cor.rgb,smoothstep(.02,.07,U.z)):a.rgb*S,1.);}'));
    g.linkProgram(pr); g.useProgram(pr); const tx = i => { const x = g.createTexture(); g.bindTexture(g.TEXTURE_2D, x); g.texImage2D(g.TEXTURE_2D, 0, g.RGBA, g.RGBA, g.UNSIGNED_BYTE, i); for (const [k, v] of [[g.TEXTURE_MIN_FILTER, g.LINEAR], [g.TEXTURE_MAG_FILTER, g.LINEAR], [g.TEXTURE_WRAP_S, g.CLAMP_TO_EDGE], [g.TEXTURE_WRAP_T, g.CLAMP_TO_EDGE]]) g.texParameteri(g.TEXTURE_2D, k, v); return x }; this.tx = tx(img);
    const { L, C, fecha } = pano, I = []; for (let i = 0; i < L - 1; i++) for (let j = 0; j < (fecha ? C : C - 1); j++) { const a = i * C + j, b = i * C + (j + 1) % C, c = a + C, d = b + C; I.push(a, c, b, b, c, d) } this.ni = I.length; this.B = g.createBuffer(); this.IB = g.createBuffer(); g.bindBuffer(g.ELEMENT_ARRAY_BUFFER, this.IB); g.bufferData(g.ELEMENT_ARRAY_BUFFER, new Uint16Array(I), g.STATIC_DRAW);
    this.A = new Float32Array(pano.n * 8); this.N = new Float32Array(pano.n * 3); this.Nr = this.normais(pano.r, new Float32Array(pano.n * 3)); this.U = {}; for (const n of ['T', 'O', 'E', 'm', 'cor', 'K', 'inclina']) this.U[n] = g.getUniformLocation(pr, n); this.at = [['p', 3, 0], ['u', 4, 12], ['l', 1, 28]].map(([n, q, o]) => [g.getAttribLocation(pr, n), q, o]);
  }
  normais(p, N) { const { L, C, fecha } = this.P, v = j => fecha ? (j + C) % C : Math.max(0, Math.min(C - 1, j)); for (let i = 0; i < L; i++) for (let j = 0; j < C; j++) { const k = i * C + j, a = 3 * (i * C + v(j + 1)), b = 3 * (i * C + v(j - 1)), c = 3 * (Math.min(i + 1, L - 1) * C + j), d = 3 * (Math.max(i - 1, 0) * C + j), ux = p[a] - p[b], uy = p[a + 1] - p[b + 1], uz = p[a + 2] - p[b + 2], vx = p[c] - p[d], vy = p[c + 1] - p[d + 1], vz = p[c + 2] - p[d + 2]; let x = vy * uz - vz * uy, y = vz * ux - vx * uz, z = vx * uy - vy * ux; const l = Math.hypot(x, y, z) || 1; N[3 * k] = -x / l; N[3 * k + 1] = -y / l; N[3 * k + 2] = -z / l } return N }
  liga(dado) { const g = this.g; g.bindBuffer(g.ARRAY_BUFFER, this.B); g.bufferData(g.ARRAY_BUFFER, dado, g.DYNAMIC_DRAW); for (const [x, q, o] of this.at) { g.enableVertexAttribArray(x); g.vertexAttribPointer(x, q, g.FLOAT, false, 32, o) } }
  desenha(ox, oy, W, H, fundo, perto = 0) {   /* fundo: a profundidade de um ponto dela na tela do corpo; perto: quanto o eixo dela está à frente do eixo do corpo */
    const { g, P, A, U } = this, { d, o: O } = P, c = P.cint, N = this.normais(P.p, this.N), s = Math.sin(c.a), o = Math.cos(c.a);
    for (let k = 0; k < P.n; k++) { const i = 3 * k, e = 8 * k, nx = N[i], nz = N[i + 2], rx = this.Nr[i] * o - this.Nr[i + 2] * s, rz = this.Nr[i] * s + this.Nr[i + 2] * o, luz = (nx - rx) * -.45 + (nz - rz) * .35 + (N[i + 1] - this.Nr[i + 1]) * -.3; A[e] = P.p[i]; A[e + 1] = O.V0 + P.p[i + 1] * DEITA + P.p[i + 2] * O.sobe; A[e + 2] = P.p[i + 2]; A[e + 3] = Math.sin(k % P.C / P.C * 2 * Math.PI); A[e + 4] = Math.cos(k % P.C / P.C * 2 * Math.PI); A[e + 5] = (P.r[i + 1] + .5) / d.LIN; A[e + 7] = Math.max(.72, Math.min(1.25, 1 + luz * .55)) }
    g.useProgram(this.pr); g.bindVertexArray(this.va); g.uniform1f(U.K, fundo); g.uniform4fv(U.inclina, R.INCLINA.valor); g.enable(g.DEPTH_TEST); g.enable(g.BLEND); g.blendFunc(g.ONE, g.ONE_MINUS_SRC_ALPHA); g.uniform2f(U.T, W, H); g.uniform2f(U.O, ox, oy); g.uniform1f(U.m, d.NT); g.bindTexture(g.TEXTURE_2D, this.tx); g.bindBuffer(g.ELEMENT_ARRAY_BUFFER, this.IB);
    const malha = (dado, face, E, cor) => { this.liga(dado); g.enable(g.CULL_FACE); g.cullFace(face); g.uniform1f(U.E, E - perto); g.uniform4f(U.cor, ...cor); g.drawElements(g.TRIANGLES, this.ni, g.UNSIGNED_SHORT, 0) }, casca = e => { const X = new Float32Array(A); for (let k = 0; k < P.n; k++) { const i = 3 * k, l = Math.hypot(N[i], N[i + 2]) || 1; X[8 * k] += N[i] / l * e } return X };
    const linha = (ks, e, vert) => { const T = []; for (const k of ks) { const q = 8 * k; for (const t of [-e, e]) T.push(A[q] + (vert ? t : 0), A[q + 1] + (vert ? 0 : t), A[q + 2] + 3, 0, 0, 0, 0, 1) } g.disable(g.CULL_FACE); this.liga(new Float32Array(T)); g.drawArrays(g.TRIANGLE_STRIP, 0, T.length / 8); }, { L, C } = P, conta = (n, fn) => Array.from({ length: n }, (_, i) => fn(i));
    malha(casca(3), g.FRONT, .02, [.07, .06, .12, 1]);   /* a linha escura em volta */
    malha(A, g.FRONT, 0, [.19, .19, .31, .9]); malha(A, g.BACK, 0, [0, 0, 0, 0]);   /* o avesso e o direito */
    g.uniform4f(U.cor, .07, .06, .12, 1); linha(conta(C + 1, j => j % C), 1.5); linha(conta(C + 1, j => (L - 1) * C + j % C), 1.9)
  }
}
R.Pano = Pano; R.TelaPano = Tela; R.ROUPA = { saia };
})(typeof window !== 'undefined' ? window : globalThis);
