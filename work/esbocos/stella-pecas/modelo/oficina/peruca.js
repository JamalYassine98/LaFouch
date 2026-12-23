/* A CABEÇA DELA COM A PERUCA SÓLIDA. Como o aro do Argus: uma régua 3D só diz onde cada parte está e se passa na frente ou atrás da cabeça; a pintura vai inteira, foto por foto (192 do cabelo, 120 da cabeça).
   Régua: 2480 pontos = 1 m; x para a direita, y para baixo, z para a frente dela. */
(R => {
class Cabeca {   /* um corpo sólido: o crânio e o pescoço */
  constructor(d) { this.d = d; const metro = 2480; this.g = 9.81 * metro; this.cint = { x: 0, y: 0, z: 0, a: 0, tomba: 0 }; this.junto = [0, 0, 0]; this.F = [{}]; this.o = { metro, V0: 0, sobe: 0, deita: 1, corpo: P => P.corpo() } }
  corpo() { const c = this.cint; return { bolas: [[c.x, 232 + c.y, 0, 172, 214, 168, c.a]], caps: [[c.x, 400 + c.y, 0, c.x, 520 + c.y, 0, 62, 70]] } }
  passo() {}
}
const NO = [-125, -94, -76, -49, 0, 49, 76, 94, 125];   /* os contornos da peruca em volta da cabeça, em graus */
class TelaPeruca {
  constructor(cv, P, forma, cabs, cabelos) {
    this.cv = cv; this.P = P; const d = P.d, g = this.g = cv.getContext('webgl', { antialias: true, alpha: true, premultipliedAlpha: true }); if (!g) throw Error('sem WebGL');
    const sh = (t, s) => { const x = g.createShader(t); g.shaderSource(x, s); g.compileShader(x); if (!g.getShaderParameter(x, g.COMPILE_STATUS)) throw Error(g.getShaderInfoLog(x)); return x }, pr = g.createProgram();
    g.attachShader(pr, sh(g.VERTEX_SHADER, 'attribute vec2 p;attribute vec4 u;varying vec4 U;uniform vec2 T;uniform vec2 O;void main(){U=u;gl_Position=vec4((p.x+O.x)/T.x*2.-1.,1.-(p.y+O.y)/T.y*2.,0.,1.);}'));
    g.attachShader(pr, sh(g.FRAGMENT_SHADER, 'precision highp float;varying vec4 U;uniform sampler2D t;uniform sampler2D m;uniform float c;void main(){vec4 q=texture2D(t,U.xy);if(c>.5)q*=clamp((texture2D(m,U.zw).r*2.-1.22)*4.+.5,0.,1.);gl_FragColor=q;}')); g.linkProgram(pr); g.useProgram(pr);
    this.U = {}; for (const n of ['T', 'O', 'c', 't', 'm']) this.U[n] = g.getUniformLocation(pr, n); const ap = g.getAttribLocation(pr, 'p'), au = g.getAttribLocation(pr, 'u'); g.bindBuffer(g.ARRAY_BUFFER, g.createBuffer()); g.enableVertexAttribArray(ap); g.enableVertexAttribArray(au); g.vertexAttribPointer(ap, 2, g.FLOAT, false, 24, 0); g.vertexAttribPointer(au, 4, g.FLOAT, false, 24, 8); g.uniform1i(this.U.t, 0); g.uniform1i(this.U.m, 1);
    const tx = (i, f = g.RGBA) => { const x = g.createTexture(); g.bindTexture(g.TEXTURE_2D, x); g.pixelStorei(g.UNPACK_PREMULTIPLY_ALPHA_WEBGL, f === g.RGBA); g.pixelStorei(g.UNPACK_ALIGNMENT, 1); g.texImage2D(g.TEXTURE_2D, 0, f, f, g.UNSIGNED_BYTE, i); for (const [k, v] of [[g.TEXTURE_MIN_FILTER, g.LINEAR], [g.TEXTURE_MAG_FILTER, g.LINEAR], [g.TEXTURE_WRAP_S, g.CLAMP_TO_EDGE], [g.TEXTURE_WRAP_T, g.CLAMP_TO_EDGE]]) g.texParameteri(g.TEXTURE_2D, k, v); return x };
    g.activeTexture(g.TEXTURE1); this.forma = tx(forma, g.LUMINANCE); g.activeTexture(g.TEXTURE0); this.cabs = cabs.map(i => tx(i)); this.cabelos = cabelos.map(i => tx(i));
    const malha = (nx, ny) => { const I = []; for (let j = 0; j < ny - 1; j++) for (let i = 0; i < nx - 1; i++) { const a = j * nx + i; I.push(a, a + nx, a + 1, a + 1, a + nx, a + nx + 1) } const b = g.createBuffer(); g.bindBuffer(g.ELEMENT_ARRAY_BUFFER, b); g.bufferData(g.ELEMENT_ARRAY_BUFFER, new Uint16Array(I), g.STATIC_DRAW); return { nx, ny, b, q: I.length, A: new Float32Array(nx * ny * 6) } };
    this.mQ = malha(2, 2); this.mP = malha(115, d.LIN); this.mC = malha(15, 14);
  }
  joga(m, tex, c) { const { g, U } = this; g.uniform1f(U.c, c); g.bindTexture(g.TEXTURE_2D, tex); g.bufferData(g.ARRAY_BUFFER, m.A, g.DYNAMIC_DRAW); g.bindBuffer(g.ELEMENT_ARRAY_BUFFER, m.b); g.drawElements(g.TRIANGLES, m.q, g.UNSIGNED_SHORT, 0) }
  foto(tex, n, col, lin, w, h) {   /* uma foto inteira, no lugar */
    const { P: { d, cint: c }, mQ: { A } } = this; for (let v = 0; v < 4; v++) { const i = v & 1, j = v >> 1, k = 6 * v; A[k] = (i - .5) * w + c.x; A[k + 1] = j * h - d.T0 + c.y; A[k + 2] = (n % col + .002 + .996 * i) / col; A[k + 3] = (Math.floor(n / col) + .002 + .996 * j) / lin } this.joga(this.mQ, tex, 0)
  }
  cabeca(tex, n, falta) {   /* a foto da cabeça; o que falta de giro até a foto do cabelo (menos de meia foto) o rosto anda na superfície dele; o pescoço fica */
    const { P: { d, cint: c }, mC: { A, nx, ny } } = this; for (let j = 0; j < ny; j++) for (let i = 0; i < nx; i++) { const x = (i / (nx - 1) - .5) * d.HW, y = j / (ny - 1) * d.HH - d.T0, v = 6 * (j * nx + i); A[v] = x - falta * Math.sqrt(Math.max(0, 172 * 172 - x * x)) * Math.max(0, Math.min(1, (500 - y) / 40)) + c.x; A[v + 1] = y + c.y; A[v + 2] = (n % 10 + .002 + .996 * i / (nx - 1)) / 10; A[v + 3] = (Math.floor(n / 10) + .002 + .996 * j / (ny - 1)) / 6 } this.joga(this.mC, tex, 0)
  }
  peruca(k) {   /* o corpo da peruca, girado: a parte dele que está do lado de cá da cabeça, com a pintura desta foto */
    const { P: { d, cint: c }, mP: { A, nx, ny } } = this, t = (d.ang[k] + 180) % 360 - 180, n = k % 16, meio = (nx - 1) / 2, N = d.ang.length, no = (e, j) => e % 4 ? d.encosta[((e < 4 ? e - 1 : e - 2) * N + k) * ny + j] : 0;
    for (let j = 0; j < ny; j++) {
      const y = j / (ny - 1) * d.CH - d.T0, X = i => { const q = (i - meio) * 2, w = ((q + t + 180) % 360 + 360) % 360, b = w / 5, b0 = Math.floor(b), r = d.raio[j * 72 + b0 % 72] * (1 - b + b0) + d.raio[j * 72 + (b0 + 1) % 72] * (b - b0), a = w - 180; let e = 0; if (a > -125 && a < 125) { let s = 0; while (NO[s + 1] < a) s++; const v = (a - NO[s]) / (NO[s + 1] - NO[s]); e = no(s, j) * (1 - v) + no(s + 1, j) * v } return r * Math.sin(q * Math.PI / 180) + e };
      const janela = q => { const a = ((q + t + 180) % 360 + 360) % 360 - 180, b = Math.abs(a); return Math.abs(q) > 69 && b > 73 && b < 95 ? q + Math.sign(a) * (115 - b) : q };   /* de raspão, a janela da orelha está fechada pelo cabelo */
      const poe = (i, x, g0) => { const v = 6 * (j * nx + i), l = Math.max(1 - d.CW / 2, Math.min(d.CW / 2 - 1, x)); A[v] = l + c.x; A[v + 1] = y + c.y; A[v + 2] = (n % 4 + l / d.CW + .5) / 4; A[v + 3] = (Math.floor(n / 4) + .002 + .996 * j / (ny - 1)) / 4; A[v + 4] = (g0 + t + 300) / 600; A[v + 5] = j / (ny - 1) };
      for (const l of [1, -1]) for (let n = 0, x = X(meio); n <= meio; n++) { const i = meio + l * n; x = n === meio ? l * d.CW / 2 : l * Math.max(l * x, l * X(i)); poe(i, x, janela(l * n * 2)) } }
    this.joga(this.mP, this.cabelos[k >> 4], 1)
  }
  desenha(ox, oy, W, H) {
    const { g, P, U } = this, d = P.d, gr = ((P.cint.a * 180 / Math.PI) % 360 + 360) % 360, k = d.ang.reduce((b, v, i) => { const e = Math.abs((gr - v + 540) % 360 - 180); return e < b[1] ? [i, e] : b }, [0, 999])[0], h = d.par[k];
    g.viewport(0, 0, this.cv.width, this.cv.height); g.clearColor(0, 0, 0, 0); g.clear(g.COLOR_BUFFER_BIT); g.disable(g.DEPTH_TEST); g.enable(g.BLEND); g.blendFunc(g.ONE, g.ONE_MINUS_SRC_ALPHA); g.uniform2f(U.T, W, H); g.uniform2f(U.O, ox, oy);
    this.foto(this.cabelos[k >> 4], k % 16, 4, 4, d.CW, d.CH); this.cabeca(this.cabs[Math.floor(h / 60)], h % 60, d.des[k] * Math.PI / 180); this.peruca(k)   /* a peruca inteira, a cabeça dentro dela, e o lado da peruca que está na frente da cabeça */
  }
}
R.Cabeca = Cabeca; R.TelaPeruca = TelaPeruca;
})(typeof window !== 'undefined' ? window : globalThis);
