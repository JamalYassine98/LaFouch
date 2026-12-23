/* A MÃO DELA COM CADA DEDO ARTICULADO. O corpo sólido medido no desenho dos 8 lados: a palma, quatro dedos de três ossos e o polegar; a tela calcula, ponto por ponto, onde a pele está. As cores e a linha são as do desenho.
   Medidas da mão esquerda, em pontos do desenho dela: x para as costas da mão, y para a ponta dos dedos, z para o polegar. */
(R => {
const { mul, ap, eixo, un } = J3;
const DEDOS = [[[12, 150, 42], [46, 32, 27], [14.5, 13, 12, 10.2], [.02, .16, .24], .09], [[16, 154, 13], [49, 35, 29], [15, 13.6, 12, 10.4], [.02, .14, .2], 0], [[13, 150, -17], [47, 33, 27], [14.5, 13, 12, 10.1], [.02, .18, .24], -.06], [[7, 142, -43], [38, 26, 23], [13, 11.6, 10.4, 9], [.05, .22, .26], -.17]];   /* raiz, ossos, grossuras, descanso, abertura */
const PALMA = [[[0, 0, 0], [0, 1, 0], 36, 36, 1, 0], [[0, 10, 0], [2, 62, 0], 31, 30, 10, 0], [[2, 55, 12], [12, 150, 42], 25, 19, 18, 1], [[2, 55, 4], [16, 154, 13], 27, 21, 18, 1], [[2, 55, -6], [13, 150, -17], 26, 20, 18, 1], [[1, 55, -14], [7, 142, -43], 24, 17, 18, 1]], UN = .138 / 328, POLEGAR = { solto: [[-8, 112, 48], [-7, 142, 66], [-7, 172, 84]], fechado: [[-26, 104, 44], [-55, 118, 32], [-59, 128, 0]], joinha: [[-2, 96, 64], [2, 108, 97], [6, 116, 130]] };
class Mao {
  /* p = { dedos: [indicador, médio, anelar, mínimo] de 0 (solto) a 1 (fechado); abre; polegar: 0 a 1 } */
  ossos(p) {
    const C = PALMA.map(c => [...c]); DEDOS.forEach(([K, L, r, desc, ab], i) => { const c = p.dedos[i], lim = [1.45, 1.75, 1.15], esp = ab * (1 - .75 * Math.max(0, c)) + (1.5 - i) * .11 * p.abre; let a = 0, q = K; for (let k = 0; k < 3; k++) { a += desc[k] * (1 - Math.max(0, c)) + lim[k] * c * (k ? 1 : .95); const d = [-Math.sin(a), Math.cos(a) * Math.cos(esp), Math.cos(a) * Math.sin(esp)], b = q.map((v, e) => v + d[e] * L[k]); C.push([q, b, r[k], r[k + 1], k ? 2.5 : 5, i + 2]); q = b } });
    const t = p.polegar, [de, para] = t < 0 ? [POLEGAR.solto, POLEGAR.joinha] : [POLEGAR.solto, POLEGAR.fechado], u = Math.min(1, Math.abs(t)), n = [[2, 62, 18]], comp = [59, 35, 34]; for (let k = 0; k < 3; k++) { const v = de[k].map((x, e) => x + (para[k][e] - x) * u + (e === 2 ? 14 * p.abre * (1 - u) * (k + 1) / 3 : 0) - (k ? n[k][e] : [2, 62, 18][e])), l = Math.hypot(...v); n.push(n[k].map((x, e) => x + v[e] / l * comp[k])) } C.push([n[0], n[1], 24, 18, 16, 6], [n[1], n[2], 16.5, 13.5, 4, 6], [n[2], n[3], 13.5, 10.5, 3, 6]);   /* o polegar: solto, por cima dos dedos fechados, ou para cima */
    const c = Math.max(0, (p.dedos[0] + p.dedos[1] + p.dedos[2] + p.dedos[3]) / 4), m = Math.max(0, p.dedos[3], p.dedos[2]) * c; C.push([[8 - 24 * m, 140, 8], [6 - 22 * m, 138, -30], 10 + 5 * m, 10 + 4 * m, 10, 1]); return C }
}
const VS = '#version 300 es\nin vec2 q;uniform vec4 R;uniform vec2 T;out vec2 p;void main(){p=R.xy+q*R.zw;gl_Position=T.x>0.?vec4(p.x/T.x*2.-1.,1.-p.y/T.y*2.,0.,1.):vec4(q*2.-1.,0.,1.);}';
const F1 = `#version 300 es
precision highp float;in vec2 p;out vec4 o;uniform vec4 a[22],b[22];uniform vec2 k[22];uniform vec2 zz;
float g[7];
float cap(int i,vec3 q){vec3 A=a[i].xyz,d=b[i].xyz-A;float t=clamp(dot(q-A,d)/dot(d,d),0.,1.);return length(q-A-d*t)-mix(a[i].w,b[i].w,t);}
float sm(float x,float y,float r){float h=max(r-abs(x-y),0.);return min(x,y)-h*h/(4.*r);}
float mapa(vec3 q,out float id){for(int i=0;i<7;i++)g[i]=1e5;for(int i=0;i<22;i++){float d=cap(i,q);int j=int(k[i].y+.5);g[j]=g[j]>9e4?d:sm(g[j],d,k[i].x);}
 float u=sm(g[1],g[0],14.*zz.x),m=1e5;id=1.;for(int j=2;j<7;j++){float e=sm(u,g[j],(j==6?14.:7.)*zz.x);if(e<m){m=e;id=g[j]<u?float(j):1.;}}return m;}
void main(){float z=zz.y,id;vec3 q;for(int s=0;s<46;s++){q=vec3(p,z);float d=mapa(q,id);if(d<.12){float e=.35,i2;vec3 n=normalize(vec3(mapa(q+vec3(e,0,0),i2)-mapa(q-vec3(e,0,0),i2),mapa(q+vec3(0,e,0),i2)-mapa(q-vec3(0,e,0),i2),mapa(q+vec3(0,0,e),i2)-mapa(q-vec3(0,0,e),i2)));o=vec4(n.xy*.5+.5,.5+z/(2.*zz.y+1.),(id+1.)/8.);return;}z-=d*.96;if(z<-zz.y)break;}o=vec4(0);}`;
const F2 = `#version 300 es
precision highp float;in vec2 p;out vec4 o;uniform sampler2D t;uniform vec4 R;uniform vec3 luz,sombra,linha;uniform vec4 w;/* pontos por medida, meia fundura, z, tamanho */
vec4 pega(ivec2 c){if(min(c.x,c.y)<0||max(c.x,c.y)>=int(R.z*w.x+.5))return vec4(0);return texelFetch(t,c,0);}
void main(){vec2 f=(p-R.xy)*w.x;vec4 s=vec4(0);float zm=-1e5;for(int i=0;i<4;i++){ivec2 c=ivec2(floor(f+vec2(i%2,i/2)-.5));vec4 v=pega(c);if(v.a<.05){continue;}
 vec3 n=vec3(v.xy*2.-1.,0.);n.z=sqrt(max(0.,1.-dot(n.xy,n.xy)));float z=(v.z-.5)*(2.*w.y+1.);zm=max(zm,z);
 float e=dot(n,vec3(-.42,-.28,.86));vec3 c3=mix(luz,mix(luz,sombra,.75),clamp((.52-e)*7.,0.,1.));c3=mix(c3,min(luz+vec3(.02,.04,.055),1.),clamp((n.x*-.6+n.z*.8-.93)*10.,0.,1.)*.25);
 float l=0.;int r=int(ceil(w.w));for(int j=-3;j<=3;j++)for(int h=-3;h<=3;h++){if(abs(j)>r||abs(h)>r)continue;float d=length(vec2(h,j));if(d>w.w+.5)continue;vec4 u=pega(c+ivec2(h,j));float peso=clamp(w.w+.5-d,0.,1.);if(u.a<.05)l=max(l,peso);else if(d<w.w*.75+.5&&(u.z-.5)*(2.*w.y+1.)-z>w.z)l=max(l,peso*.9);}
 s+=vec4(mix(c3,linha,l*.95),1.);}
 if(s.a<.5)discard;o=s/4.;gl_FragDepth=clamp(.5-(zm+R.z*0.+w.y*0.)/1200.-DZ,0.,1.);}`.replace('-DZ', '').replace('zm+R.z*0.+w.y*0.', 'zm+cz').replace('uniform vec4 w;', 'uniform vec4 w;uniform float cz;');
class TelaMao {
  constructor(g, pele, programa) { this.g = g; this.pele = pele; this.m = new Mao(); this.p1 = programa(VS, F1); this.p2 = programa(VS, F2); this.f = [0, 1].map(() => { const t = g.createTexture(), f = g.createFramebuffer(); g.bindTexture(g.TEXTURE_2D, t); for (const [k, v] of [[g.TEXTURE_MIN_FILTER, g.NEAREST], [g.TEXTURE_MAG_FILTER, g.NEAREST], [g.TEXTURE_WRAP_S, g.CLAMP_TO_EDGE], [g.TEXTURE_WRAP_T, g.CLAMP_TO_EDGE]]) g.texParameteri(g.TEXTURE_2D, k, v); g.texImage2D(g.TEXTURE_2D, 0, g.RGBA8, 512, 512, 0, g.RGBA, g.UNSIGNED_BYTE, null); g.bindFramebuffer(g.FRAMEBUFFER, f); g.framebufferTexture2D(g.FRAMEBUFFER, g.COLOR_ATTACHMENT0, g.TEXTURE_2D, t, 0); return { t, f } }); g.bindFramebuffer(g.FRAMEBUFFER, null) }
  u(p, n) { return (p.u || (p.u = {}))[n] || (p.u[n] = this.g.getUniformLocation(p.p, n)) }
  /* q: a mao na pose do braço; primeiro a pele e a fundura de cada ponto, depois a cor e a linha */
  calcula(i, q, l, dedos, corpo, M, ALTO, INC, px, tam) {
    const { g, p1 } = this, C = this.m.ossos(dedos), s = Math.sin(corpo.a), c = Math.cos(corpo.a), e = UN * tam, na = v => { const r = ap(q.mao, [v[0] * e, -v[1] * e, v[2] * e]), X = (r[0] + q.W[0] + q.O[0]) * l, Y = r[1] + q.W[1] + q.O[1], Z = r[2] + q.W[2] + q.O[2], z = X * s + Z * c; return [(X * c - Z * s) * M + corpo.x, (ALTO - Y + z * INC) * M + corpo.y, z * M] }, k = e * M;
    const A = [], B = [], K = []; let x0 = 1e9, x1 = -1e9, y0 = 1e9, y1 = -1e9, z0 = 1e9, z1 = -1e9; for (const o of C) { const a = na(o[0]), b = na(o[1]), r = o[2] * k, r2 = o[3] * k; for (const [v, w] of [[a, r], [b, r2]]) { x0 = Math.min(x0, v[0] - w); x1 = Math.max(x1, v[0] + w); y0 = Math.min(y0, v[1] - w); y1 = Math.max(y1, v[1] + w); z0 = Math.min(z0, v[2] - w); z1 = Math.max(z1, v[2] + w) } A.push([...a, r]); B.push([...b, r2]); K.push([o[4] * k, o[5]]) }
    x0 -= 4; y0 -= 4; x1 += 4; y1 += 4; const cz = (z0 + z1) / 2, mz = (z1 - z0) / 2 + 3, dens = Math.min(2 * px, 510 / Math.max(x1 - x0, y1 - y0)), n = Math.ceil(Math.max(x1 - x0, y1 - y0) * dens), lado = n / dens;
    g.useProgram(p1.p); g.bindFramebuffer(g.FRAMEBUFFER, this.f[i].f); g.viewport(0, 0, n, n); g.disable(g.BLEND); g.disable(g.DEPTH_TEST); g.uniform4f(this.u(p1, 'R'), x0, y0, lado, lado); g.uniform2f(this.u(p1, 'T'), 0, 0); g.uniform2f(this.u(p1, 'zz'), k, mz); g.uniform4fv(this.u(p1, 'a'), A.flatMap(v => [v[0], v[1], v[2] - cz, v[3]])); g.uniform4fv(this.u(p1, 'b'), B.flatMap(v => [v[0], v[1], v[2] - cz, v[3]])); g.uniform2fv(this.u(p1, 'k'), K.flat()); g.drawArrays(g.TRIANGLE_STRIP, 0, 4); g.bindFramebuffer(g.FRAMEBUFFER, null); return { x0, y0, lado, dens, cz, mz, k } }
  poe(i, r, ox, oy, W, H) { const { g, p2, pele } = this; g.useProgram(p2.p); g.bindTexture(g.TEXTURE_2D, this.f[i].t); g.uniform4f(this.u(p2, 'R'), r.x0 + ox, r.y0 + oy, r.lado, r.lado); g.uniform2f(this.u(p2, 'T'), W, H); g.uniform4f(this.u(p2, 'w'), r.dens, r.mz, 8 * r.k, Math.max(1.1, 1.15 * r.dens)); g.uniform1f(this.u(p2, 'cz'), r.cz); for (const n of ['luz', 'sombra', 'linha']) g.uniform3f(this.u(p2, n), ...pele[n]); g.drawArrays(g.TRIANGLE_STRIP, 0, 4) }
}
R.TelaMao = TelaMao;
})(window);
