/* A HITBOX DO BRAÇO DELA (dono 23/12 17:59: "Hitbox meu caro..."). O braço é três cápsulas (braço, antebraço, mão); o corpo, um peito, uma cabeça e a saia.
   Se a pose pedida entra no corpo, as juntas cedem o mínimo para ele encostar por fora, como gente. O cabelo e a saia recebem as mesmas cápsulas e saem da frente.
   Metros; x para o lado do braço, y para cima, z para a frente dela. */
(R => {
const { ap, un, suave } = R.J3, RAIOS = [[.045, .046], [.049, .036], [.027, .02]], JUNTAS = ['frente', 'lado', 'giro', 'dobra'], MIN = [-.9, -.05, -1.6, 0], MAX = [3, 2.9, 1.8, 2.5];
const pontos = q => { const c = q.cotovelo, w = q.W, d = ap(q.mao, [0, -1, 0]); return [q.O, c, w, w.map((x, i) => x + d[i] * .115)] };
const lerp = (a, b, t) => a.map((x, i) => x + (b[i] - x) * t);
const dentro = (p, r) => {   /* quanto este ponto do braço está dentro dela */
  const [x, y, z] = p; let m = 0; const cil = (a, b, cz) => { const A = a + r, B = b + r, e = Math.hypot(x / A, (z - cz) / B); return e < 1 ? (1 - e) * Math.min(A, B) : 0 };
  if (y > .845 - r && y < 1.12 + r) { const t = Math.max(0, Math.min(1, (y - .85) / .24)); m = Math.max(m, cil(.112 - .024 * t, .096 - .022 * t, .002) * suave(y, .845 - r, .845) * (1 - suave(y, 1.1, 1.12 + r))) }
  if (y < .87 + r && y > .46) { const t = Math.max(0, Math.min(1, (.85 - y) / .33)); m = Math.max(m, cil(.1 + .066 * t, .088 + .056 * t, .004) * (1 - suave(y, .85, .87 + r))) }
  { const A = .112 + r, B = .143 + r, C = .108 + r, e = Math.hypot(x / A, (y - 1.302) / B, z / C); if (e < 1) m = Math.max(m, (1 - e) * C) } return m };
const reta = (p, a, b) => { const d = b.map((x, i) => x - a[i]), t = Math.max(0, Math.min(1, ((p[0] - a[0]) * d[0] + (p[1] - a[1]) * d[1] + (p[2] - a[2]) * d[2]) / (d[0] * d[0] + d[1] * d[1] + d[2] * d[2]))); return [t, Math.hypot(p[0] - a[0] - d[0] * t, p[1] - a[1] - d[1] * t, p[2] - a[2] - d[2] * t)] };
class Hitbox {
  constructor(braco) { this.B = braco; const q = braco.pose(R.Braco.SOLTO), P = this.casa = pontos(q); this.dir = [0, 1].map(i => un(P[i + 1].map((x, e) => x - P[i][e]))); this.folga = this.amostras(P).map(([p, r]) => dentro(p, r)); this.cede = { E: [0, 0, 0, 0], D: [0, 0, 0, 0] } }
  amostras(P) { const A = []; for (const t of [.25, .5, .75, 1]) A.push([lerp(P[1], P[2], t), RAIOS[1][0] + (RAIOS[1][1] - RAIOS[1][0]) * t]); for (const t of [.4, .75, 1]) A.push([lerp(P[2], P[3], t), RAIOS[2][0] + (RAIOS[2][1] - RAIOS[2][0]) * t]); return A }
  entra(g, outro) { const P = pontos(this.B.pose(g)); let c = 0; this.amostras(P).forEach(([p, r], i) => { c += Math.max(0, dentro(p, r) - this.folga[i] - .001); if (outro) for (const k of [1, 2]) { const [t, d] = reta(p, outro[k], outro[k + 1]), s = r + RAIOS[k][0] + (RAIOS[k][1] - RAIOS[k][0]) * t; if (d < s) c += (s - d) * .7 } }); return c }
  /* a pose que ela consegue fazer: a pedida, menos o que entraria no corpo */
  resolve(n, g, outro, dt) {
    const e = this.cede[n], f = Math.exp(-2 * dt), poe = v => { const q = { ...g }; JUNTAS.forEach((k, i) => { q[k] = Math.max(MIN[i], Math.min(MAX[i], g[k] + v[i])) }); return q }; let v = e.map(x => x * f), c = this.entra(poe(v), outro);
    for (let volta = 0; volta < 6 && c > .0008; volta++) { const J = v.map((x, i) => { const w = [...v]; w[i] += .02; return (this.entra(poe(w), outro) - c) / .02 }), m = J.reduce((s, x) => s + x * x, 1e-5), a = v.map((x, i) => x - Math.max(-.22, Math.min(.22, c * J[i] / m))), d = this.entra(poe(a), outro); if (d >= c) break; v = a; c = d } this.cede[n] = v = v.map((x, i) => e[i] + (x - e[i]) * Math.min(1, dt * 22)); return poe(v) }
  /* as cápsulas para o cabelo e o pano: [a, b, raio a, raio b]; em descanso valem zero, porque a pintura parada já é ela com o braço ali */
  capsulas(q) { const P = pontos(q), fora = i => { const d = un(P[i + 1].map((x, e) => x - P[i][e])), a = this.dir[i]; return suave(Math.acos(Math.max(-1, Math.min(1, d[0] * a[0] + d[1] * a[1] + d[2] * a[2]))), .12, .5) }, k = [fora(0), Math.max(fora(0), fora(1))]; return { P, k, caps: [0, 1, 2].map(i => [P[i], P[i + 1], ...RAIOS[i], k[Math.min(i, 1)]]) } }
}
R.Hitbox = Hitbox;
})(window);
