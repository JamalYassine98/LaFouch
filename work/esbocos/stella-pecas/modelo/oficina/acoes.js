/* O QUE ELA FAZ NO QUARTO (dono 23/12 22:38: "Pq não fazemos já todas as possibilidades no quarto dela?"). Cada ação é só uma ficha: aonde ela vai, para onde vira, se senta, onde a mão alcança e o que olha. O corpo acha o resto sozinho: caminho, passos, juntas, hitbox, cabelo e saia.
   Lugares em medidas do quarto [x, altura, z]; alturas do corpo em metros. t = segundos desde que chegou; D = a mão direita dela, E = a esquerda. */
(R => {
const { ap, suave } = R.J3, S = Math.sin, C = Math.cos, mao = (p, dedos = .25, extra = {}) => ({ p, dedos, ...extra });
const ACOES = {
  janela: { nome: 'Olhar as estrelas', de: [1.262, -.99], para: [1, 0], cabeca: t => .22 * S(t * .35), dura: 14, D: t => mao({ corpo: [.035, .985 + .004 * S(t * 1.3), .150] }, .45, { torce: 1.1, pulso: .25 }), E: t => mao({ corpo: [.030, .955 + .004 * S(t * 1.3), .165] }, .45, { torce: 1.1, pulso: .25 }) },
  painel: { nome: 'Mexer no painel', de: [.80, -1.375], para: [-.42, -1], cabeca: t => .16 * S(t * .5), dura: 12, D: t => mao([.70 + .055 * S(t * .9), .375 + .035 * S(t * 1.7), -1.478], .0, { aponta: 1, torce: .3 }) },
  planta: { nome: 'Cuidar da planta', de: [1.262, -1.318], para: [1, -.35], baixa: .03, cabeca: t => -.05 + .10 * S(t * .6), dura: 12, D: t => mao([1.318, .285 + .012 * S(t * 1.1), -1.325 + .012 * S(t * .7)], .1, { torce: .5 }), E: t => mao([1.300, .235 + .012 * S(t * 1.1 + 2), -1.352 + .01 * S(t * .8 + 1)], .1, { torce: .5 }) },
  livros: { nome: 'Escolher um livro', de: [1.262, -1.06], para: [1, -.06], baixa: .13, cabeca: t => -.10 + .14 * S(t * .45), dura: 12, D: t => mao([1.352, .212, -1.105 + .05 * S(t * .55)], 0, { aponta: 1, torce: .4 }) },
  cadeira: { nome: 'Sentar para estudar', de: [.905, -.842], para: [-1, .10], em: [.690, -.762], fica: [-.05, -1], baixa: .225, pe: .20, sentada: 1, camadas: 1, tempo: 1.5, cabeca: t => .10 * S(t * .3) - .05, dura: 22, D: t => mao([.700 + .016 * S(t * 5.2) + .02 * S(t * .5), .262, -.868 + .010 * S(t * 7.1)], .75, { torce: .5, quina: .2 }), E: () => mao([.628, .252, -.850], .15, { torce: .9 }) },
  cama: { nome: 'Sentar na cama', de: [.372, -1.150], para: [.10, 1], em: [.392, -1.262], baixa: .285, pe: .30, sentada: 1, tempo: 1.4, cabeca: t => .34 * S(t * .4), dura: 16, balanca: 1, D: t => mao({ corpo: [.012, .812 + .002 * S(t * 1.3), .165] }, .25, { torce: 1.0, pulso: .3 }), E: t => mao({ corpo: [.028, .800 + .002 * S(t * 1.3), .150] }, .25, { torce: 1.0, pulso: .3 }) }
};
/* a mão alcança: as juntas do ombro e do cotovelo que levam a palma até o ponto, partindo de onde estavam. alvo: na régua do corpo, x para o lado do braço */
const ANG = ['frente', 'lado', 'giro', 'dobra'], MIN = [-.7, -.02, -1.2, .05], MAX = [2.6, 1.5, 1.2, 2.45], JEITO = [.5, .12, 0, .8];
const alcanca = (B, g, alvo, voltas = 5) => {
  const f = { ...R.Braco.SOLTO, ...g }, falta = v => { ANG.forEach((k, i) => { f[k] = v[i] }); const q = B.pose(f), m = ap(q.mao, [0, -.062, 0]); return [q.W[0] + m[0] - alvo[0], q.W[1] + m[1] - alvo[1], q.W[2] + m[2] - alvo[2]] }; let v = ANG.map((k, i) => g[k] ?? JEITO[i]);
  for (let n = 0; n < voltas; n++) { const e = falta(v), J = v.map((x, i) => { const w = [...v]; w[i] += .01; return falta(w).map((y, k) => (y - e[k]) / .01) }), A = [], b = [];
    for (let i = 0; i < 4; i++) { A.push([0, 1, 2, 3].map(j => J[i][0] * J[j][0] + J[i][1] * J[j][1] + J[i][2] * J[j][2] + (i === j ? .0035 : 0))); b.push(-(J[i][0] * e[0] + J[i][1] * e[1] + J[i][2] * e[2]) + .0006 * (JEITO[i] - v[i])) }
    for (let i = 0; i < 4; i++) { const p = A[i][i]; for (let k = i + 1; k < 4; k++) { const m = A[k][i] / p; for (let j = i; j < 4; j++) A[k][j] -= m * A[i][j]; b[k] -= m * b[i] } } const d = [0, 0, 0, 0]; for (let i = 3; i >= 0; i--) { let s = b[i]; for (let j = i + 1; j < 4; j++) s -= A[i][j] * d[j]; d[i] = s / A[i][i] }
    v = v.map((x, i) => Math.max(MIN[i], Math.min(MAX[i], x + Math.max(-.35, Math.min(.35, d[i]))))) }
  return { v: Object.fromEntries(ANG.map((k, i) => [k, v[i]])), falta: Math.hypot(...falta(v)) } };
/* quem conduz: vai até lá, vira, faz, e desfaz pelo mesmo caminho antes de sair */
class Agir {
  constructor(o) { Object.assign(this, o); this.agora = null; this.depois = null; this.mira = { D: null, E: null }; this.cabeca = 0 }
  faz(n) { const f = () => { this.agora = { n, F: ACOES[n], fase: 'vai', k: 0, t: 0, preso: 0 }; const { x, z } = this.regua(); this.M.rota = this.QT.caminho([x, z], this.QT.livre(...ACOES[n].de)); this.M.chamada = 0 }; this.larga(f) }
  /* larga o que está fazendo; depois = o que vem em seguida */
  larga(depois) { const A = this.agora; if (!A || A.fase === 'vai' || A.fase === 'vira' || A.k < .02) { this.agora = null; this.soltas(); if (depois) depois(); return } this.depois = depois || null; A.fase = 'sai' }
  soltas() { for (const k of ['D', 'E']) if (this.mira[k]) { this.mira[k] = null; this.solta(k) } this.S.adiante = this.S.junta = 0; this.M.baixa = 0; this.M.sentada = 0 }
  /* devolve true enquanto é ela quem manda no corpo */
  passa(dt) {
    const A = this.agora, { M, S, C: corpo, QT, E } = this; this.cabeca += ((A && A.fase === 'faz' && A.F.cabeca ? A.F.cabeca(A.t) : 0) - this.cabeca) * (1 - Math.exp(-3 * dt)); if (!A) return false; const F = A.F;
    if (A.fase === 'vai') { if (M.rota) return false; A.fase = 'vira' }
    S.alvo = 0; const de = (p, r) => { const a = QT.tela(p[0], 0, p[1]), n = Math.hypot(...r), b = QT.tela(p[0] + r[0] / n * .03, 0, p[1] + r[1] / n * .03); return Math.atan2(-(b[0] - a[0]), (b[1] - a[1]) / this.regua().deita) }, curto = x => Math.atan2(S_(x), C(x)), S_ = Math.sin;
    if (A.fase === 'vira') { const q = this.regua(), f = curto(de([q.x, q.z], F.para) - M.a); M.a += Math.max(-3 * dt, Math.min(3 * dt, f)); if (Math.abs(f) < .03 && S.parada && Math.abs(curto(M.a - corpo.a)) < .06) { A.fase = 'faz'; A.t = 0; A.u = E.u; A.v = E.v; A.a = M.a; A.b = F.fica ? A.a + curto(de(F.em, F.fica) - A.a) : A.a } return true }
    A.k = Math.max(0, Math.min(1, A.k + (A.fase === 'sai' ? -1 : 1) * dt / (F.tempo || .9))); if (A.fase === 'faz') { A.t += dt; if (A.t > (A.dura || F.dura) && this.livre()) this.larga() } const s = suave(A.k, 0, 1);
    if (F.em) { const q = QT.tela(F.em[0], 0, F.em[1]), vai = suave(A.k, 0, .85), u = A.u + (q[0] - A.u) * vai, v = A.v + (q[1] - A.v) * vai, r = this.regua(); S.u += (u - E.u) / r.m; S.d_ += (v - E.v) / r.m / r.deita; E.u = u; E.v = v; M.a = A.a + (A.b - A.a) * suave(A.k, .1, .8) }
    M.baixa = (F.baixa || 0) * suave(A.k, F.em ? .25 : 0, 1); S.adiante = (F.pe || 0) * suave(A.k, F.fica ? .2 : 0, .85); M.sentada = S.junta = F.sentada ? s : 0; if (F.balanca && A.fase === 'faz') M.balanca = suave(A.t, 2, 4);
    else M.balanca = 0;
    for (const k of ['D', 'E']) if (F[k]) { if (A.fase === 'sai' || A.k < .35) { if (this.mira[k]) { this.mira[k] = null; this.solta(k) } } else this.mira[k] = F[k](A.t) }
    if (A.fase === 'sai' && A.k <= 0) { this.agora = null; this.soltas(); M.espera = .6; const f = this.depois; this.depois = null; if (f) f() } return true }
}
R.ACOES = ACOES; R.Agir = Agir; R.alcancaMao = alcanca;
})(window);
