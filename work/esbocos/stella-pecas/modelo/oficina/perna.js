/* A PERNA DELA COM JUNTAS (dono 23/12 20:25: "Pode começar as pernas e pés"): quadril, joelho, tornozelo e a dobra dos dedos do pé.
   A perna é um Tubo como a manga, com a forma da folha das 7 dobras do joelho; o pé é um corpo sólido só, o esquerdo, e o direito é ele no espelho (perna_dados.py). Metros; x para fora do corpo, y para cima, z para a frente dela. */
(R => {
const { mul, ap, eixo, suave } = R.J3, X = [1, 0, 0], Y = [0, 1, 0], Z = [0, 0, 1], soma = (a, b) => a.map((v, i) => v + b[i]), limita = (v, a, b) => v < a ? a : v > b ? b : v;
class Perna {
  constructor(d) { this.d = d; this.tubo = new R.Tubo(d.manga); this.coxa = d.manga.cot; const [z, y] = d.torno; this.canela = Math.hypot(z, y); this.pende = Math.atan2(z, -y); this.alto = d.quadril[1] - this.coxa + y; this.chao = [.059, this.alto, -.022] }   /* alto: do chão ao tornozelo; chao: onde o tornozelo fica com ela em pé */
  malha() { const { P, v } = this.d.manga, fim = P[4 * v.length - 1] - .012, q = this.tubo.malha(d => d > fim ? 0 : 1, () => 1); this.tubo.dobra(0, 0, q); return q }   /* a ponta fica dentro do cano da meia: sem linha */
  /* g em radianos: frente, lado, giro, fecha (quadril; fecha: os joelhos juntos, sentada); joelho; torno (+ levanta a ponta); dedos (+ para cima) */
  pose(g) {
    const { d } = this, H = d.quadril, o = mul(eixo(Y, -(g.fecha || 0)), mul(eixo(Z, g.lado), mul(eixo(X, -g.frente), eixo(Y, g.giro)))), K = soma(H, ap(o, [0, -this.coxa, 0])), s = mul(o, eixo(X, g.joelho)), A = soma(K, ap(s, [0, d.torno[1], d.torno[0]])), f = mul(s, mul(eixo(Y, d.fora + (g.vira || 0)), eixo(X, -g.torno))), t = mul(f, eixo(X, -g.dedos)), h = [0, d.pe.dobra[1], d.pe.dobra[0]], ph = ap(f, h), pt = ap(t, h);
    return { H, K, A, perna: [[o.map((v, i) => i % 3 === 2 ? -v : v), H]], pe: [[s, A], [f, A], [t, A.map((v, i) => v + ph[i] - pt[i])]], f } }   /* a perna fecha para trás: é o Tubo visto no espelho */
  /* as juntas que levam o tornozelo até T com a sola inclinada (sola: + ponta para cima). Se não alcança, a perna fica esticada na direção dele */
  alcanca(T, sola, dedos = 0, vira = 0, macio = 0) {   /* macio: em movimento o joelho nunca trava de repente ao esticar */
    const H = this.d.quadril, x = T[0] - H[0], y = T[1] - H[1], z = T[2] - H[2], a = this.coxa, b = this.canela, D0 = Math.hypot(x, y, z), D = macio > 1e-4 && D0 > a + b - macio ? a + b - macio * Math.exp(-(D0 - a - b + macio) / macio) : D0, be = Math.max(-this.pende, Math.acos(limita((D * D - a * a - b * b) / (2 * a * b), -1, 1))), joelho = be + this.pende, frente = Math.atan2(z, Math.hypot(x, y)) + Math.atan2(b * Math.sin(be), a + b * Math.cos(be)); return { frente, lado: Math.atan2(x, -y), giro: 0, joelho, torno: sola - frente + joelho, dedos, vira: limita(vira, -.7, .7) } }
  /* quanto o tornozelo anda [para cima, para a frente] quando a sola se inclina sem o pé sair do lugar: gira no calcanhar (ponta para cima) ou na dobra dos dedos */
  apoio(sola) { const c = sola > 0 ? [0, -this.alto, -.030] : [0, -this.alto, this.d.pe.dobra[0]], r = ap(eixo(X, -sola), c); return [c[1] - r[1], c[2] - r[2]] }
  /* a hitbox [a, b, raio a, raio b]: coxa, canela e pé */
  capsulas(q) { const em = v => soma(q.A, ap(q.f, v)); return [[q.H, q.K, .064, .057], [q.K, q.A, .046, .030], [em([0, .024 - this.alto, -.012]), em([0, .020 - this.alto, .105]), .024, .020]] }
}
Perna.SOLTA = { frente: 0, lado: 0, giro: 0, joelho: 0, torno: 0, dedos: 0, vira: 0, fecha: 0, solta: 0 };
R.Perna = Perna;
})(typeof window !== "undefined" ? window : globalThis);
