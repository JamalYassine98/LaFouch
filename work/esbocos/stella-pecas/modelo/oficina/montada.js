/* ELA MONTADA (dono 23/12 16:41 e 17:37). Cada parte dá a volta inteira sozinha; as juntas dizem onde ela prende; e quem passa na frente é decidido ponto por ponto pela profundidade do corpo sólido de cada uma (a hitbox), nunca por recorte.
   Tudo é pintado numa tela só, direto na placa de vídeo (17:48: "lag extremo").
   Régua: 1000 pontos = 1 m; x para a direita, y para baixo desde o alto da cabeça, z para quem olha. */
(R => {
const M = 1000, ALTO = 1.4487, INC = .12;   /* INC: quem olha está um pouco acima. O lugar e o tamanho de cada peça (d.encaixe) saem do encaixador, que mede contra o desenho aprovado: encaixa.py */
const LINHA = [.372, .298, .274], dado = (b, T) => { const s = atob(b), u = new Uint8Array(s.length); for (let i = 0; i < s.length; i++) u[i] = s.charCodeAt(i); return new T(u.buffer) };
class Montada {
  /* partes: { cabelo, cabeca, peruca, forma, saia, blusa, gola, manga, mao } com as pinturas e a malha da mão; P e S: a física do cabelo e a da saia */
  constructor(cv, d, partes, P, S) {
    this.cv = cv; this.d = d; const g = this.g = cv.getContext('webgl2', { antialias: true, alpha: true, premultipliedAlpha: true, powerPreference: 'high-performance' }); if (!g) throw Error('sem WebGL2');
    const programa = (v, f) => { const p = g.createProgram(); for (const [t, x] of [[g.VERTEX_SHADER, v], [g.FRAGMENT_SHADER, f]]) { const q = g.createShader(t); g.shaderSource(q, x); g.compileShader(q); if (!g.getShaderParameter(q, g.COMPILE_STATUS)) throw Error(g.getShaderInfoLog(q)); g.attachShader(p, q) } g.bindAttribLocation(p, 0, 'q'); g.linkProgram(p); if (!g.getProgramParameter(p, g.LINK_STATUS)) throw Error(g.getProgramInfoLog(p)); return { p } };
    this.pr = programa('#version 300 es\nin vec2 q;uniform vec4 A;uniform vec2 O,T,P;uniform vec4 L,F;out vec2 u,l;void main(){vec2 s=vec2(q.x*L.x,q.y*L.y)-P;l=s*L.z;vec2 p=vec2(A.x*l.x*L.w-A.y*l.y,A.y*l.x*L.w+A.x*l.y)+A.zw+O;u=(F.xy+q)*F.zw;gl_Position=vec4(p.x/T.x*2.-1.,1.-p.y/T.y*2.,0.,1.);}', '#version 300 es\nprecision highp float;in vec2 u,l;out vec4 o;uniform sampler2D t;uniform vec3 z;uniform vec2 c;uniform vec4 s;void main(){o=texture(t,u);if(o.a<c.x||o.a>=c.y)discard;float w=max(1.,s.x+s.y*l.y),e=clamp(l.x/w,-1.,1.);float Z=z.x+z.y*l.x+z.z*l.y+(s.z+s.w*l.y)*sqrt(1.-e*e);gl_FragDepth=clamp(.5-Z/1200.,0.,1.);}').p;
    this.U = {}; for (const n of ['A', 'O', 'T', 'P', 'L', 'F', 'z', 's', 'c']) this.U[n] = g.getUniformLocation(this.pr, n);
    this.telaCabelo = new TelaPeruca(g, P, partes.forma, partes.cabeca, partes.cabelo); this.telaSaia = new TelaPano(g, S, partes.saia); this.saia = S;
    this.quad = g.createVertexArray(); g.bindVertexArray(this.quad); g.bindBuffer(g.ARRAY_BUFFER, g.createBuffer()); g.bufferData(g.ARRAY_BUFFER, new Float32Array([0, 0, 1, 0, 0, 1, 1, 1]), g.STATIC_DRAW); g.enableVertexAttribArray(0); g.vertexAttribPointer(0, 2, g.FLOAT, false, 0, 0); g.bindVertexArray(null);
    const tx = i => { const x = g.createTexture(); g.bindTexture(g.TEXTURE_2D, x); g.pixelStorei(g.UNPACK_PREMULTIPLY_ALPHA_WEBGL, true); g.texImage2D(g.TEXTURE_2D, 0, g.RGBA, g.RGBA, g.UNSIGNED_BYTE, i); for (const [k, v] of [[g.TEXTURE_MIN_FILTER, g.LINEAR], [g.TEXTURE_MAG_FILTER, g.LINEAR], [g.TEXTURE_WRAP_S, g.CLAMP_TO_EDGE], [g.TEXTURE_WRAP_T, g.CLAMP_TO_EDGE]]) g.texParameteri(g.TEXTURE_2D, k, v); return { x, W: i.width, H: i.height } };
    d.gola = { ...d.blusa, h: partes.gola.height / 12 }; this.fo = { blusa: partes.blusa.map(tx), gola: [tx(partes.gola)] }; this.manga = tx(partes.manga).x;
    this.so_ = new Solidos(g, programa); this.B = new Braco(d); this.manga_ = {}; for (const l of [1, -1]) { const q = this.B.malha(); this.manga_[l] = { q, m: this.so_.malha(q) } } const m = partes.mao, pesos = dado(m.w, Uint8Array), q = dado(m.v, Int16Array), n = q.length / 3, t = new Float32Array(4 * n); for (let i = 0; i < n; i++) { t[4 * i + 1] = q[3 * i + 1] / 64 / 290; t[4 * i + 2] = t[4 * i + 3] = 1 } this.mMao = this.so_.malha({ v: Float32Array.from(q, x => x / 64), n: Float32Array.from(dado(m.n, Int8Array)), t, o: Float32Array.from(dado(m.o, Uint8Array)), w: Float32Array.from(pesos, (x, i) => { const j = i - i % 3; return x / (pesos[j] + pesos[j + 1] + pesos[j + 2]) }), f: dado(m.f, Uint16Array), linha: m.linha });
    this.pose = { E: null, D: null }; this.corpo = { x: 0, y: 0, a: 0 };
  }
  tem(p) { return !this.so || this.so === p }   /* o encaixador olha uma peça de cada vez */
  pt(X, Y, Z, c) { const s = Math.sin(c.a), o = Math.cos(c.a), z = X * s + Z * o; return [(X * o - Z * s) * M + c.x, (ALTO - Y + z * INC) * M + c.y, z * M] }
  /* uma foto da folha: n, presa em (x, y), com a largura vezes lx; z = [no eixo, por ponto para o lado]; s = a elipse [largura, fundura] */
  poe(nome, n, x, y, lx, tam, z, s) { const { g, U, d } = this, f = d[nome], P = this.fo[nome], por = P.length > 1 ? 60 : 1e9, i = Math.floor(n / por), m = n % por; g.bindTexture(g.TEXTURE_2D, P[i].x); g.uniform4f(U.A, 1, 0, x, y); g.uniform2f(U.P, f.x, f.y); g.uniform4f(U.L, f.w, f.h, M / d.PX * tam, lx); g.uniform4f(U.F, m % f.col, Math.floor(m / f.col), f.w / P[i].W, f.h / P[i].H); g.uniform3f(U.z, z[0], z[1], 0); g.uniform4f(U.s, s[0], 0, s[1], 0); g.drawArrays(g.TRIANGLE_STRIP, 0, 4) }
  fotos(r) { const { g, U } = this; g.useProgram(this.pr); g.bindVertexArray(this.quad); g.enable(g.BLEND); g.blendFunc(g.ONE, g.ONE_MINUS_SRC_ALPHA); g.uniform2f(U.T, r.W, r.H); g.uniform2f(U.O, r.ox, r.oy) }
  /* as juntas do braço l (1: esquerdo dela; -1: direito, o mesmo no espelho): a conta uma vez por quadro */
  junta(l) { const { d, B } = this, g = this.pose[l > 0 ? 'E' : 'D'] || Braco.SOLTO, e = d.encaixe.mao, q = B.pose({ ...g, pulso: g.pulso - e.abre * (1 - g.solta), quina: g.quina + e.frente * (1 - g.solta) }), { q: forma, m: malha } = this.manga_[l], k = .138 / 328 * e.s, mk = q.mao.map((x, i) => i % 3 === 1 ? -x * k : x * k); q.dobra = B.molda(g, forma, q); this.so_.muda(malha, forma); q.dedos = MaoOssos.pele(g).map(([G, v]) => [J3.mul(mk, G), J3.ap(mk, v).map((x, i) => x + q.W[i])]); return q }
  braco(l, q, r, fundo) {
    const n = l > 0 ? 'E' : 'D', c = this.corpo, s = Math.sin(c.a), up = Math.pow(q.baixo, 6);
    if (this.tem('braco' + n)) this.so_.tinta(this.manga_[l].m, q.ossos, l, c, r, { textura: this.manga, dobra: q.dobra, linha: LINHA, h: [1.8, 1.2], fundo, folga: fundo ? [-60, 0].map(v => v - 190 * J3.suave(-Math.cos(c.a), -.1, .6)) : [s * l < 0 ? 34 * Math.max(0, 1 - 2.2 * Math.abs(s)) : 34, -22 * up] });
    if (this.tem('mao' + n)) this.so_.tinta(this.mMao, q.dedos, l, c, r, { pele: this.d.pele, linha: this.d.pele.linha, h: [1.5, 1.4], fundo, folga: [0, -22 * up] })
  }
  desenha(ox, oy, W, H) {
    const { cv, g, U, d, telaCabelo: T } = this, C = this.corpo, { cabeca: K, saia: S, blusa: B } = d.encaixe, sn = Math.sin(C.a), cs = Math.cos(C.a), t = ((C.a * 180 / Math.PI) % 360 + 360) % 360, r = { ox, oy, W, H, M, ALTO, INC }, bra = [1, -1].map(l => this.junta(l)), cabelo = f => { if (this.tem('cabeca')) T.desenha((ox - K.z * M * sn) / K.s, (oy + (ALTO - K.y) * M) / K.s, W / K.s, H / K.s, f, K.s / 600) };
    const an = d.blusa.ang, n = an.reduce((b, v, i) => { const e = Math.abs((t - v + 540) % 360 - 180); return e < b[1] ? [i, e] : b }, [0, 999])[0], L = Math.sqrt((116 * cs) ** 2 + (104 * sn) ** 2), D = 116 * 104 / L, x = (116 * 116 - 104 * 104) * sn * cs / L / L, q = this.pt(0, B.y, B.z, C), lx = Math.sqrt((B.l * 116 * cs) ** 2 + (B.f * 104 * sn) ** 2) / L / B.h, blusa = (p, k = 1, f = 0) => this.poe(p, n, q[0], q[1], lx, B.h, [q[2] + 6 + f, x], [L * k, D]);
    g.viewport(0, 0, cv.width, cv.height); g.depthMask(true); g.clearColor(0, 0, 0, 0); g.clearDepth(1); g.clear(g.COLOR_BUFFER_BIT | g.DEPTH_BUFFER_BIT); g.depthFunc(g.LEQUAL);
    cabelo(0); if (this.tem('blusa')) { this.fotos(r); g.disable(g.DEPTH_TEST); g.uniform2f(U.c, .004, 2); blusa('gola') } cabelo(1);   /* ela veste a roupa: o fundo da gola, o pescoço dentro dela, a frente da gola por cima */
    g.enable(g.DEPTH_TEST); if (this.tem('saia')) this.telaSaia.desenha((ox - S.z * M * sn) / S.s, (oy + (ALTO - S.y) * M) / S.s - this.saia.o.V0, W / S.s, H / S.s, S.s / 600); g.enable(g.DEPTH_TEST); this.braco(1, bra[0], r); this.braco(-1, bra[1], r);
    if (this.tem('blusa')) { this.fotos(r); for (const v of [0, 1]) { g.depthMask(!v); g.uniform2f(U.c, v ? .03 : .7, v ? .7 : 2); blusa('blusa') } g.depthMask(true) }   /* primeiro o miolo, depois a beirada macia: o fundo não vaza entre duas partes */
    const so = fn => { g.depthMask(true); g.clear(g.DEPTH_BUFFER_BIT); g.colorMask(false, false, false, false); fn(); g.colorMask(true, true, true, true) }, bracos = () => { this.braco(1, bra[0], r, 1); this.braco(-1, bra[1], r, 1) };
    if (!this.so && T.passaDeLa) { so(() => { bracos(); this.fotos(r); g.uniform2f(U.c, .7, 2); blusa('blusa', 1.25, 45) }); cabelo(3) }   /* a mecha do lado de lá passa na frente do braço de lá, e por trás dela */
    if (!this.so) so(bracos); cabelo(2); g.depthMask(true);   /* cabelo x braço: em cada ponto aparece quem está mais perto */
    g.bindVertexArray(null)
  }
}
Object.assign(R, { Montada, REGUA: { M, ALTO, INC } });
})(window);
