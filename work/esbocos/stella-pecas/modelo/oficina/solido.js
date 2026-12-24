/* OS CORPOS SÓLIDOS DELA (manga, mão, perna e pé): malha parada na placa de vídeo; a cada quadro só vão os ossos. A cor é de desenho (luz, sombra e linha), nunca de 3D.
   Régua da tela: 1000 pontos = 1 m; x para a direita, y para baixo, z para quem olha. */
(R => {
const VS = `#version 300 es
${R.INCLINA.u}
in vec3 q;in vec3 n;in vec4 t;in vec3 o;in vec3 w;uniform highp vec4 B[48];uniform highp vec4 T;uniform highp vec2 F;uniform highp vec2 h;uniform highp vec4 modo;uniform highp vec3 chao;out vec3 N;out vec3 V;
void main(){int a=int(o.x+.5)*3,b=int(o.y+.5)*3,c=int(o.z+.5)*3;vec4 r0=B[a]*w.x+B[b]*w.y+B[c]*w.z,r1=B[a+1]*w.x+B[b+1]*w.y+B[c+1]*w.z,r2=B[a+2]*w.x+B[b+2]*w.y+B[c+2]*w.z,p=vec4(q,1.);vec3 s=vec3(dot(r0,p),dot(r1,p),dot(r2,p)+mix(F.x,F.y,t.w));float zc=dot(r2,p);s.y+=s.z*chao.z*smoothstep(chao.x,chao.y,s.y);
N=normalize(vec3(dot(r0.xyz,n),dot(r1.xyz,n),dot(r2.xyz,n)));V=t.xyz;vec2 e=s.xy+T.xy;if(h.x>0.){e+=N.xy*h.x;s.z-=(1.-t.z)*modo.z;}gl_Position=vec4(e.x/T.z*2.-1.,1.-e.y/T.w*2.,clamp((h.y-s.z)/600.,-1.,1.),1.);${R.INCLINA.faz('zc')}}`;
const FS = `#version 300 es
precision highp float;in vec3 N;in vec3 V;layout(location=0) out vec4 cor;${R.INCLINA.f}uniform sampler2D tx;uniform highp vec2 h;uniform highp vec4 modo;uniform vec3 luz,sombra,linha;uniform float longe;
void tinta(){if(h.x>0.){cor=vec4(modo.x>1.5&&modo.x<2.5&&V.y>modo.w?sombra*.41:linha,1.);return;}vec3 n=normalize(N);
if(modo.x>1.5){bool pe=modo.x>2.5;float e=dot(n,vec3(-.42,-.28,.86)),k=clamp((.34-e)*4.,0.,1.);if(pe&&n.z>0.)k*=smoothstep(.62,.20,n.z*.5+max(-n.y,0.)*.9);k=max(k,longe);vec3 c=pe?luz:texture(tx,V.xy).rgb,s=pe||V.y>modo.w?sombra/luz:vec3(.93,.855,.865);c*=mix(vec3(1.),s,k);if(pe){c=mix(c,sombra,.60*smoothstep(.05,.9,V.y));c=mix(c,linha,.34*(1.-smoothstep(.3,1.,abs(V.x)/max(fwidth(V.x),.02)))*step(n.y,.5));}cor=vec4(c,1.);return;}
if(modo.x>.5){float e=dot(n,vec3(-.42,-.28,.86));float k=max(clamp((.50-e)*6.,0.,1.),.85*smoothstep(.13,.07,V.y));vec3 c=mix(luz,mix(luz,sombra,.62),k);c=mix(c,min(luz+vec3(.02,.04,.055),1.),clamp((n.x*-.6+n.z*.8-.93)*10.,0.,1.)*.25);cor=vec4(c,1.);return;}
if(V.y>.986){cor=vec4(linha,1.);return;}float dk=min(floor(modo.w),4.),dy=clamp(V.y,.002,.998),dx=(V.x*720.+8.)/736.;vec3 c=mix(texture(tx,vec2(dx,(dk+dy)/6.)).rgb,texture(tx,vec2(dx,(dk+1.+dy)/6.)).rgb,modo.w-dk);if(gl_FrontFacing!=(modo.y>.5)){cor=vec4(c*.72,1.);return;}float s=(clamp((n.x-.62)*6.,0.,1.)*.10+clamp((-n.x-.8)*7.,0.,1.)*.06)*V.z;cor=vec4(c*(1.-s*vec3(.95,1.15,1.05)),1.);}void main(){tinta();${R.INCLINA.sai('cor.a')}}`;
class Solidos {
  constructor(g, programa) { this.g = g; const p = this.p = programa(VS, FS).p; this.U = {}; for (const n of ['B', 'T', 'F', 'h', 'modo', 'chao', 'longe', 'inclina', 'luz', 'sombra', 'linha']) this.U[n] = g.getUniformLocation(p, n) }
  /* v, n: 3 por ponto; t: ângulo e altura na pintura, quanto de linha, quanto de folga; o, w: 3 ossos e pesos */
  malha({ v, n, t, o, w, f, linha, viva }) { const { g, p } = this, B = {}, a = g.createVertexArray(); g.bindVertexArray(a); [['q', 3, v], ['n', 3, n], ['t', 4, t], ['o', 3, o], ['w', 3, w]].forEach(([k, m, d]) => { const i = g.getAttribLocation(p, k); if (i < 0) return; g.bindBuffer(g.ARRAY_BUFFER, B[k] = g.createBuffer()); g.bufferData(g.ARRAY_BUFFER, d, viva ? g.DYNAMIC_DRAW : g.STATIC_DRAW); g.enableVertexAttribArray(i); g.vertexAttribPointer(i, m, g.FLOAT, false, 0, 0) }); g.bindBuffer(g.ELEMENT_ARRAY_BUFFER, g.createBuffer()); g.bufferData(g.ELEMENT_ARRAY_BUFFER, f, g.STATIC_DRAW); g.bindVertexArray(null); return { a, B, n: f.length, l: linha || f.length } }
  muda(m, { v, n }) { const { g } = this; for (const [k, d] of [['q', v], ['n', n]]) { g.bindBuffer(g.ARRAY_BUFFER, m.B[k]); g.bufferSubData(g.ARRAY_BUFFER, 0, d) } }   /* a forma que muda a cada quadro */
  /* ossos: [[giro 3x3, passo], …] em metros, no corpo dela (x do lado esquerdo dela, y para cima, z para a frente); l = -1 espelha */
  tinta(m, ossos, l, c, r, { textura, pele, linha, h, dobra = 0, folga = [0, 0], fundo, modo = pele ? 1 : 0, chao = [0, 1, 0], longe = 0 }) {   /* fundo: só a profundidade; a casca da linha cobre tudo num desenho só */
    const { g, U, p } = this, { M, ALTO, INC } = r, s = Math.sin(c.a) * M, k = Math.cos(c.a) * M, B = new Float32Array(ossos.length * 12); let det = 0;
    ossos.forEach(([G, q], i) => { const L = (a, b, d) => [a * l * k - d * s, -b * M + (a * l * s + d * k) * INC, a * l * s + d * k]; const e = 12 * i, x = L(G[0], G[3], G[6]), y = L(G[1], G[4], G[7]), z = L(G[2], G[5], G[8]), o = L(q[0], q[1], q[2]); for (let j = 0; j < 3; j++) { B[e + 4 * j] = x[j]; B[e + 4 * j + 1] = y[j]; B[e + 4 * j + 2] = z[j]; B[e + 4 * j + 3] = o[j] + (j === 0 ? c.x : j === 1 ? ALTO * M + c.y : 0) } if (!i) det = x[0] * (y[1] * z[2] - y[2] * z[1]) - y[0] * (x[1] * z[2] - x[2] * z[1]) + z[0] * (x[1] * y[2] - x[2] * y[1]) });
    const reta = det < 0; g.useProgram(p); g.bindVertexArray(m.a); g.uniform4fv(U.B, B); g.uniform4f(U.T, r.ox, r.oy, r.W, r.H); g.uniform2f(U.F, ...folga); g.uniform3f(U.chao, ...chao); g.uniform1f(U.longe, longe); g.uniform4fv(U.inclina, R.INCLINA.valor); g.uniform4f(U.modo, modo, reta ? 1 : 0, fundo ? 0 : 240, dobra); g.uniform3f(U.linha, ...linha); if (pele) { g.uniform3f(U.luz, ...pele.luz); g.uniform3f(U.sombra, ...pele.sombra) } if (textura) g.bindTexture(g.TEXTURE_2D, textura);
    if (fundo) { g.uniform2f(U.h, ...h); g.drawElements(g.TRIANGLES, m.n, g.UNSIGNED_SHORT, 0); return }
    g.disable(g.BLEND); g.uniform2f(U.h, 0, 0); g.drawElements(g.TRIANGLES, m.n, g.UNSIGNED_SHORT, 0); g.enable(g.CULL_FACE); g.cullFace(reta ? g.FRONT : g.BACK); g.uniform2f(U.h, ...h); g.drawElements(g.TRIANGLES, m.l, g.UNSIGNED_SHORT, 0); g.disable(g.CULL_FACE); g.enable(g.BLEND) }
}
R.Solidos = Solidos;
})(window);
