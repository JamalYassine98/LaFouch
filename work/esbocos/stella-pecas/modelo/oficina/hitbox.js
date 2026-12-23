/* A HITBOX DO BRAÇO DELA (dono 23/12 17:59: "Hitbox meu caro..."; 19:01, "caprichar BONITO"). O braço é medido na manga; a mão é a palma e cada dedo, na pose em que eles estão; o corpo é o Corpo (corpo.js).
   Se a pose pedida entra no corpo, as juntas cedem o mínimo para ele encostar por fora, como gente. Metros; x para o lado do braço, y para cima, z para a frente dela. */
(R => {
const { ap, un, suave } = R.J3, MANGA = [[.044, .041], [.043, .031]], PALMA = [.023, .021], DEDO = .0085, JUNTAS = ['frente', 'lado', 'giro', 'dobra', 'quina'], MIN = [-.9, -.05, -1.6, 0, -.7], MAX = [3, 2.9, 1.8, 2.5, .7];
const lerp = (a, b, t) => [a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, a[2] + (b[2] - a[2]) * t];
const reta = (p, a, b) => { const d = [b[0] - a[0], b[1] - a[1], b[2] - a[2]], t = Math.max(0, Math.min(1, ((p[0] - a[0]) * d[0] + (p[1] - a[1]) * d[1] + (p[2] - a[2]) * d[2]) / (d[0] * d[0] + d[1] * d[1] + d[2] * d[2]))); return [t, Math.hypot(p[0] - a[0] - d[0] * t, p[1] - a[1] - d[1] * t, p[2] - a[2] - d[2] * t)] };
class Hitbox {
  constructor(braco, corpo, tam) { this.B = braco; this.C = corpo; this.k = .138 / 328 * tam; this.cabeca = 0; const c = this.casa = this.forma(R.Braco.SOLTO); this.dir = [0, 1].map(i => un(c[i][1].map((x, e) => x - c[i][0][e]))); this.folga = this.amostras(c).map(([p, r], i) => i < 4 ? this.dentro(p, r) : 0);   /* só a manga encosta no corpo em descanso; a mão, nunca */ this.cede = { E: [0, 0, 0, 0, 0], D: [0, 0, 0, 0, 0] } }
  /* o braço em cápsulas [a, b, raio a, raio b]: braço, antebraço, palma, e os cinco dedos do nó à ponta */
  forma(g, q = this.B.pose(g)) { const em = p => { const v = ap(q.mao, [p[0] * this.k, -p[1] * this.k, p[2] * this.k]); return [q.W[0] + v[0], q.W[1] + v[1], q.W[2] + v[2]] }, D = R.MaoOssos.juntas(g); return [[q.O, q.cotovelo, ...MANGA[0]], [q.cotovelo, q.W, ...MANGA[1]], [q.W, em([5, 112, 0]), ...PALMA], ...D.flatMap(j => [[em(j[0]), em(j[1]), DEDO, DEDO], [em(j[1]), em(j[2]), DEDO, DEDO * .8]])] }
  dentro(p, r) { let [x, y, z] = p; if (this.cabeca && y > this.C.pescoco) { const s = Math.sin(this.cabeca), c = Math.cos(this.cabeca), X = x * c + z * s; z = z * c - x * s; x = X } return r - this.C.dist(x, y, z) }
  amostras(c) { const A = []; for (const t of [.25, .5, .75, 1]) A.push([lerp(c[1][0], c[1][1], t), c[1][2] + (c[1][3] - c[1][2]) * t]); for (const t of [.5, 1]) A.push([lerp(c[2][0], c[2][1], t), PALMA[1]]); for (let i = 3; i < c.length; i++) A.push([c[i][1], c[i][3]]); return A }
  entra(g, outro) { const c = this.forma(g); let s = 0; this.amostras(c).forEach(([p, r], i) => { const m = this.dentro(p, r) - Math.max(0, this.folga[i]) - .001; if (m > 0) s += m; if (outro) for (const k of [1, 2]) { const [t, d] = reta(p, outro[k][0], outro[k][1]), e = r + outro[k][2] + (outro[k][3] - outro[k][2]) * t; if (d < e) s += (e - d) * .7 } }); return s }
  /* a pose que ela consegue fazer: a pedida, menos o que entraria no corpo */
  resolve(n, g, outro, dt) {
    const e = this.cede[n], f = Math.exp(-2 * dt), poe = v => { const q = { ...g }; JUNTAS.forEach((k, i) => { q[k] = Math.max(MIN[i], Math.min(MAX[i], g[k] + v[i])) }); return q }; let v = e.map(x => x * f), c = this.entra(poe(v), outro);
    for (let volta = 0; volta < 6 && c > .0008; volta++) { const J = v.map((x, i) => { const w = [...v]; w[i] += .02; return (this.entra(poe(w), outro) - c) / .02 }), m = J.reduce((s, x) => s + x * x, 1e-5), a = v.map((x, i) => x - Math.max(-.22, Math.min(.22, c * J[i] / m))), d = this.entra(poe(a), outro); if (d >= c) break; v = a; c = d } this.cede[n] = v = v.map((x, i) => e[i] + (x - e[i]) * Math.min(1, dt * 22)); return poe(v) }
  /* as cápsulas da pose, e k = quanto o braço e a mão já saíram do descanso */
  capsulas(g) { const c = this.forma(g), fora = i => { const d = un(c[i][1].map((x, e) => x - c[i][0][e])), a = this.dir[i]; return suave(Math.acos(Math.max(-1, Math.min(1, d[0] * a[0] + d[1] * a[1] + d[2] * a[2]))), .12, .5) }, k = [fora(0), Math.max(fora(0), fora(1))], pontas = [4, 6, 8, 10].map(i => c[i][1]), meio = [0, 1, 2].map(e => pontas.reduce((s, p) => s + p[e], 0) / 4); return { k, caps: c, feixe: [c[2][1], meio, .021, .017] } }   /* feixe: os quatro dedos juntos, para o cabelo e o pano */
}
R.Hitbox = Hitbox;
})(window);
