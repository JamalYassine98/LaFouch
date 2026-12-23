/* A HITBOX DELA, NA FORMA DELA (dono 23/12 19:01 e 19:03, conferida na pose em T). Um corpo sólido só, esculpido nos contornos das pinturas (corpo_dados.py): cabeça, pescoço, gola, tronco e saia.
   Os braços, as mãos, o cabelo e o que passa na frente perguntam a ele. Metros; x para o lado esquerdo dela, y para cima, z para a frente dela. */
(R => {
class Corpo {
  constructor(d) { Object.assign(this, { y0: d.y0, passo: d.passo, n: d.n, pescoco: d.pescoco }); this.r = Float32Array.from(d.r, x => x / 1e4); this.alto = d.y0; for (let j = 0; j < d.n; j++) if (this.r[72 * j] > 0) this.alto = d.y0 + j * d.passo; this.baixo = d.y0; while (this.r[72 * Math.round((this.baixo - d.y0) / d.passo)] <= 0) this.baixo += d.passo; this.nx = this.ny = this.nz = 0 }
  /* a que distância da pele está este ponto (negativo = dentro dela). Deixa em nx, ny, nz o rumo de saída */
  dist(x, y, z) {
    const h = Math.hypot(x, z) || 1e-6; if (y > this.alto) { this.nx = 0; this.ny = 1; this.nz = 0; return Math.max(y - this.alto, h - .07) } if (y < this.baixo || h > .3) { this.nx = x / h; this.ny = 0; this.nz = z / h; return h > .3 ? h - .2 : .1 }
    const { r } = this, g = (y - this.y0) / this.passo, j = Math.min(this.n - 2, Math.floor(g)), u = g - j, a = Math.atan2(x, z) * 11.459155902616466 + 72, k = Math.floor(a), w = a - k, k0 = k % 72, k1 = (k + 1) % 72, A = r[72 * j + k0], B = r[72 * j + k1], C = r[72 * j + 72 + k0], D = r[72 * j + 72 + k1], R0 = (A * (1 - w) + B * w) * (1 - u) + (C * (1 - w) + D * w) * u;
    let ry = ((C * (1 - w) + D * w) - (A * (1 - w) + B * w)) / this.passo, ra = ((B - A) * (1 - u) + (D - C) * u) * 11.459155902616466 / h; ry = ry > 2.5 ? 2.5 : ry < -2.5 ? -2.5 : ry; ra = ra > 1 ? 1 : ra < -1 ? -1 : ra; const l = 1 / Math.sqrt(1 + ry * ry + ra * ra), sx = x / h, sz = z / h; this.nx = (sx - ra * sz) * l; this.ny = -ry * l; this.nz = (sz + ra * sx) * l; return (h - R0) * l }
  /* a fatia nesta altura, vista de lado a: para cada ponto da tela x[i], a que fundura está a pele de cá (NaN = não há corpo ali) */
  frente(y, a, x, z) { const g = Math.max(0, Math.min(this.n - 1.001, (y - this.y0) / this.passo)), j = Math.floor(g), u = g - j, s = Math.sin(a), c = Math.cos(a); z.fill(NaN); let px = 0, pz = 0; for (let k = 0; k <= 72; k++) { const q = k % 72, r = this.r[72 * j + q] * (1 - u) + this.r[72 * j + 72 + q] * u, f = q * Math.PI / 36, X = r * Math.sin(f), Z = r * Math.cos(f), vx = X * c - Z * s, vz = X * s + Z * c; if (k) for (let i = 0; i < x.length; i++) { const t = (x[i] - px) / (vx - px); if (t >= 0 && t <= 1) { const v = pz + (vz - pz) * t; if (!(z[i] >= v)) z[i] = v } } px = vx; pz = vz } }
  /* o contorno dela visto do lado a: [altura, esquerda, direita] */
  contorno(a) { const s = Math.sin(a), c = Math.cos(a), o = []; for (let j = 0; j < this.n; j++) { let e = 9, d = -9; for (let k = 0; k < 72; k++) { const r = this.r[72 * j + k], f = k * Math.PI / 36, v = r * (Math.sin(f) * c - Math.cos(f) * s); if (v < e) e = v; if (v > d) d = v } if (this.r[72 * j] > 0) o.push([this.y0 + j * this.passo, e, d]) } return o }
}
R.Corpo = Corpo;
})(window);
