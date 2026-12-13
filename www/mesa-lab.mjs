import * as THREE from './lib/three.module.min.js';
// A MESA DE COMANDO da S.T.E.L.L.A dentro do app (esboço montável, ESBOCO 02/12; visual v15 aprovado 11:20). Carrega só ao abrir a Stella
// (dono 12:52): monta(caixa, {robos, rotulos, foto}) → {atualiza, envia, destroi}. Para sozinha fora da tela; reduzir movimento = parada.
export function monta(caixa, op) {
const REDUZ = matchMedia('(prefers-reduced-motion: reduce)').matches;
let W = caixa.clientWidth || 390, H = caixa.clientHeight || 600, medida = !!(caixa.clientWidth && caixa.clientHeight); const P = 16;   // mais calmo: o ciclo emenda a cada 16 s (dono 10:23: "rápido demais")
const r = new THREE.WebGLRenderer({ antialias: true, powerPreference: 'low-power' })   // sem preserveDrawingBuffer: no celular ele trava a placa a cada quadro;
r.setPixelRatio(Math.min(2, devicePixelRatio || 1)); r.setSize(W, H); r.setClearColor(0x040a15, 1); caixa.prepend(r.domElement);
r.toneMapping = THREE.ACESFilmicToneMapping; r.outputColorSpace = THREE.SRGBColorSpace;
const cena = new THREE.Scene(); cena.fog = new THREE.Fog(0x040a15, 17, 30);   // a névoa só apaga o chão lá no fundo (não a mesa nem a cruz)
// o enquadramento do v15 (390 × 844, 28°) guardado pela LARGURA: em caixa mais baixa a cena não encolhe nem achata (dono 02/12 13:29)
const FOV_H = 2 * Math.atan(Math.tan(14 * Math.PI / 180) * 390 / 844);
const fovV = () => 2 * Math.atan(Math.tan(FOV_H / 2) * H / W) * 180 / Math.PI;
// A CENA NO LUGAR LIVRE (ajuste 12/12 21:34, dono 21:13): a imagem inteira 15% menor por igual, com a MESMA câmera — a janela dela fica
// maior em volta do mesmo centro (o globo e a mesa idênticos, só menores), entre o título e o cartão da conversa
const MENOR = 0.85;
let SUBIDA = 0;   // quantos px a cena sobe para ficar acima do cartão/caixa (A MESA ACIMA DO QUE ESTÁ EMBAIXO, no quadro)
let ENC = 1;   // o quanto a cena encolhe a mais quando não cabe entre o título e a caixa (o teclado aberto; A MESA ACIMA DO QUE ESTÁ EMBAIXO)
const janela = () => { const m = MENOR * ENC; cam.setViewOffset(W, H, -(W / m - W) / 2, -70 * W / 390 - (H / m - H) / 2 + SUBIDA, W / m, H / m); };
const cam = new THREE.PerspectiveCamera(fovV(), W / H, 0.1, 100); cam.position.set(0, 6.8, 17.2); cam.lookAt(0, 0.6, 0); janela();
// o tamanho de verdade da caixa (e quando ela muda: girar o celular, abrir o teclado): um lugar só
// SÓ DESENHA COM A CAIXA MEDIDA (dono 12/12 21:48: "a mesa é menor, às vezes pisca" ao abrir — a cena nascia com a tela ainda escondida,
// num tamanho de mentira, e pulava para o certo): sem medida não há quadro; a 1ª medida de verdade começa a cena
const tamanho = () => { const w = caixa.clientWidth, h = caixa.clientHeight; if (!w || !h || (medida && w === W && h === H)) return; W = w; H = h;
  if (!medida) { medida = true; r.setSize(W, H, false); cam.aspect = W / H; cam.fov = fovV(); janela(); cam.updateProjectionMatrix(); if (pronta) anda(); return; }
  r.setSize(W, H, false); cam.aspect = W / H; cam.fov = fovV(); janela(); cam.updateProjectionMatrix();
  if (pronta) quadro((performance.now() - t0) / 1000); };   // desenha NA HORA no tamanho novo (sem esperar o próximo quadro: nunca esticado)
let pronta = false; const ro = new ResizeObserver(tamanho); ro.observe(caixa);   // tudo um pouco mais baixo: a órbita longe do texto (dono 10:16)
const AZUL = new THREE.Color(0x5cc8ff), AZUL2 = new THREE.Color(0x2f7fd6);
const LUZ = new THREE.Color(0xfff1d6);               // a cor da luz — a cruz nunca muda dela
const ADD = THREE.AdditiveBlending;
const sx = 1.0, sz = 1.75;                           // a mesa é oval (o celular é estreito)
const TOPO = -0.45;                                  // a altura do tampo
// ── o laboratório: chão de grade que some na névoa e uma luz azul de teto ──
cena.add(new THREE.AmbientLight(0x6688aa, 0.55));
const luzP = new THREE.PointLight(0x7fd4ff, 18, 9, 1.6); luzP.position.set(0, 1.2, 0); cena.add(luzP);
const luzT = new THREE.DirectionalLight(0xbfd8ff, 0.9); luzT.position.set(2, 6, 5); cena.add(luzT);
const grade = new THREE.GridHelper(30, 60, 0x1a4a78, 0x0d2440); grade.position.y = -1.6; grade.material.transparent = true; grade.material.opacity = 0.55; cena.add(grade);
// ── A MESA ──
const mesa = new THREE.Group(); mesa.scale.set(sx, 1, sz); cena.add(mesa);
const RM = 1.75;
// A PISCADA DA MESA (dono 12/12 23:49–00:11, gravação quadro a quadro: num quadro só o tampo some e aparece a tampa de metal de baixo,
// acesa pela luz): o tampo de vidro e a tampa de cima do corpo ficavam NO MESMO PLANO (1 mm) — no celular a profundidade tem pouca
// precisão e às vezes a tampa de metal "ganhava" do vidro. O corpo agora é só a lateral (sem tampas: openEnded) e o tampo é opaco
// (alfa 1, desenhado com os opacos): não há mais nada disputando o lugar do vidro.
const corpo = new THREE.Mesh(new THREE.CylinderGeometry(RM, RM * 0.92, 0.22, 128, 1, true), new THREE.MeshStandardMaterial({ color: 0x1b2533, metalness: 0.85, roughness: 0.35, side: THREE.DoubleSide }));
corpo.position.y = TOPO - 0.11; mesa.add(corpo);
const pe = new THREE.Mesh(new THREE.CylinderGeometry(0.5, 0.75, 1.0, 64), new THREE.MeshStandardMaterial({ color: 0x121a26, metalness: 0.8, roughness: 0.5 }));
pe.position.y = TOPO - 0.72; mesa.add(pe);
// o tampo de vidro escuro com painéis: anéis concêntricos, raios finos e "telas" pequenas acesas
const tampo = new THREE.Mesh(new THREE.CircleGeometry(RM - 0.02, 128), new THREE.ShaderMaterial({ transparent: false,
  uniforms: { t: { value: 0 }, c: { value: AZUL } },
  vertexShader: 'varying vec2 u; void main(){u=uv; gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
  fragmentShader: `varying vec2 u; uniform float t; uniform vec3 c;
    void main(){ vec2 p=(u-.5)*2.; float d=length(p), a=atan(p.y,p.x);
      vec3 base=vec3(.035,.06,.10)+vec3(.02,.05,.09)*(1.-d);
      float anel=0.; for(int i=1;i<=5;i++){ float rr=float(i)*.18; anel+=smoothstep(.006,0.,abs(d-rr))*(i==5?1.:.45);}
      float raio=smoothstep(.004,0.,abs(sin(a*12.))*d)*step(.2,d)*step(d,.92)*.35;
      float tela=step(.62,d)*step(d,.86)*step(.8,fract(a*6./6.2832+.04))*(.5+.5*sin(t*1.3+floor(a*6./6.2832*6.)*2.));
      float brilho=pow(max(0.,1.-d*1.4),2.)*.55;
      vec3 col=base + c*(anel*.55+raio+tela*.18+brilho);
      gl_FragColor=vec4(col, 1.); }` }));
tampo.rotation.x = -Math.PI / 2; tampo.position.y = TOPO + 0.001; mesa.add(tampo);
// a borda: anel de metal e o anel de luz azul
const borda = new THREE.Mesh(new THREE.TorusGeometry(RM, 0.045, 16, 192), new THREE.MeshStandardMaterial({ color: 0x9fb4cc, metalness: 1, roughness: 0.25 }));
borda.rotation.x = Math.PI / 2; borda.position.y = TOPO; mesa.add(borda);
const anelLuz = new THREE.Mesh(new THREE.TorusGeometry(RM + 0.035, 0.012, 8, 192), new THREE.MeshBasicMaterial({ color: AZUL, transparent: true, opacity: 0.9, blending: ADD }));
anelLuz.rotation.x = Math.PI / 2; anelLuz.position.y = TOPO - 0.06; mesa.add(anelLuz);
// ── O PROJETOR no centro e o cone de luz que sobe ──
const proj = new THREE.Mesh(new THREE.CylinderGeometry(0.2, 0.26, 0.06, 48), new THREE.MeshStandardMaterial({ color: 0x8fa6c2, metalness: 1, roughness: 0.2, emissive: 0x1d6fae, emissiveIntensity: 0.6 }));
proj.position.y = TOPO + 0.03; cena.add(proj);
const lente = new THREE.Mesh(new THREE.CircleGeometry(0.14, 48), new THREE.MeshBasicMaterial({ color: 0xbfeaff, transparent: true, opacity: 0.95, blending: ADD }));
lente.rotation.x = -Math.PI / 2; lente.position.y = TOPO + 0.065; cena.add(lente);
const CENTRO = new THREE.Vector3(0, 3.45, 0);   // mais alto: o cabeçalho da Stella ficou compacto (dono 13/12 01:07–01:10)   // mais baixo: o globo não toca a descrição (dono 12/12 22:16)   // um pouco mais baixo (ajuste 12/12 21:34, dono 21:25)   // mais alto ainda (dono 03/12 08:34: as falas não cobrem a esfera)   // bem mais alto: espaço largo entre o globo e os robôs (dono 09:49 e 09:52)   // a luz NO ALTO, acima de todos (dono 09:30)
const ALT = CENTRO.y - TOPO;
const cone = new THREE.Mesh(new THREE.CylinderGeometry(0.85, 0.13, ALT, 64, 1, true), new THREE.ShaderMaterial({ transparent: true, depthWrite: false, blending: ADD, side: THREE.DoubleSide,
  uniforms: { t: { value: 0 }, c: { value: AZUL } },
  vertexShader: 'varying vec2 u; void main(){u=uv; gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
  fragmentShader: 'varying vec2 u; uniform float t; uniform vec3 c; void main(){ float l=0.5+0.5*sin(u.y*90.-t*6.); float a=(1.-u.y)*.22*(.75+.25*l)*(.6+.4*sin(u.x*6.2832*8.)); gl_FragColor=vec4(c, a*(.4+.6*(1.-u.y)));}' }));
cone.position.y = TOPO + ALT / 2; cena.add(cone);
// ── O HOLOGRAMA: o globo de luz azul, com linhas de varredura (sem tremor: o globo nunca pula) ──
const GLOBO = 1.6;   // o globo maior (dono 10:13; e mais 14%, 12/12 21:25)
const holo = new THREE.Group(); holo.position.copy(CENTRO); cena.add(holo);
const scan = (op) => new THREE.ShaderMaterial({ transparent: true, depthWrite: false, blending: ADD,
  uniforms: { t: { value: 0 }, c: { value: AZUL }, k: { value: op }, bY: { value: -99 }, bC: { value: new THREE.Color() }, bK: { value: 0 }, tK: { value: 0 } },
  vertexShader: 'varying vec3 n; varying vec3 v; varying float y; void main(){n=normalize(normalMatrix*normal); vec4 p=modelViewMatrix*vec4(position,1.); v=normalize(-p.xyz); y=(modelMatrix*vec4(position,1.)).y; gl_Position=projectionMatrix*p;}',
  fragmentShader: 'varying vec3 n; varying vec3 v; varying float y; uniform float t; uniform vec3 c; uniform float k; uniform float bY; uniform vec3 bC; uniform float bK; uniform float tK; void main(){ float f=1.-max(dot(n,v),0.); float s=.65+.35*step(.5,fract(y*42.-t*1.5)); float faixa=smoothstep(.12,0.,abs(y-bY))*bK; vec3 base=mix(c, bC, tK*.2); vec3 cor=mix(base, bC, clamp(faixa,0.,1.)); float a=(pow(f,2.4)*.9+.06)*s*k + faixa*.55*k; gl_FragColor=vec4(cor*(.9+f*.6+faixa*.8), a);}' });   // a Stella COMPILANDO: a faixa na cor do dado sobe pela esfera e o globo inteiro ganha um TOQUE leve (20%) dessa cor e volta ao azul
const nucleo = new THREE.Mesh(new THREE.SphereGeometry(0.4, 96, 64), scan(1)); holo.add(nucleo);
const casca = new THREE.Mesh(new THREE.SphereGeometry(0.66, 64, 48), scan(0.35)); holo.add(casca);
const fios = new THREE.LineSegments(new THREE.WireframeGeometry(new THREE.IcosahedronGeometry(0.66, 2)), new THREE.LineBasicMaterial({ color: 0x7fd4ff, transparent: true, opacity: 0.28, blending: ADD })); holo.add(fios);
const pts = new THREE.Points(new THREE.BufferGeometry().setAttribute('position', new THREE.IcosahedronGeometry(0.66, 3).getAttribute('position')),
  new THREE.PointsMaterial({ color: 0xbfeaff, size: 0.02, transparent: true, opacity: 0.85, blending: ADD, depthWrite: false })); holo.add(pts);
// três anéis do holograma e SEIS ORBES, um por robô, na cor dele (dono 10:19): quando a Stella compila o dado de um robô, o orbe dele
// acende e acelera; fora do ar = cinza e parado; urgência = halo vermelho até o dono resolver.
const aneis = [[0.92, 1.25, 0.25], [1.0, 1.75, -0.45], [0.84, 0.4, 1.15]].map(([rr, ix, iz]) => {
  const o = new THREE.Mesh(new THREE.TorusGeometry(rr, 0.004, 8, 256), new THREE.MeshBasicMaterial({ color: 0x9fe0ff, transparent: true, opacity: 0.45, blending: ADD, depthWrite: false }));
  o.rotation.set(ix, 0, iz); holo.add(o); return { o, rr };
});
const orbes = [];   // preenchido depois dos robôs (precisa das cores)
// A CRUZ: no alto, no centro do holograma, na cor da LUZ (não fica azul), à frente de tudo, nunca muda e não é botão
const cruz = new THREE.Group(); holo.add(cruz);
const mc = new THREE.MeshBasicMaterial({ color: 0xffffff,   // a luz pura (sem o tom do holograma por cima)
  transparent: true, depthWrite: false, depthTest: false, toneMapped: false });
const vt = new THREE.Mesh(new THREE.PlaneGeometry(0.032, 0.56), mc), tr = new THREE.Mesh(new THREE.PlaneGeometry(0.34, 0.032), mc);
tr.position.y = 0.1; cruz.add(vt, tr); vt.renderOrder = tr.renderOrder = 999;
function halo(tam, op, cor) {
  const c = document.createElement('canvas'); c.width = c.height = 256; const g = c.getContext('2d'); const rg = g.createRadialGradient(128, 128, 0, 128, 128, 128);
  rg.addColorStop(0, 'rgba(255,255,255,1)'); rg.addColorStop(.25, 'rgba(255,255,255,.35)'); rg.addColorStop(1, 'rgba(255,255,255,0)'); g.fillStyle = rg; g.fillRect(0, 0, 256, 256);
  const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: new THREE.CanvasTexture(c), color: cor, transparent: true, opacity: op, blending: ADD, depthWrite: false })); s.scale.set(tam, tam, 1); return s;
}
const hCruz = halo(0.9, 0.5, LUZ); holo.add(hCruz);           // o calor da luz em volta da cruz
const hAzul = halo(2.6, 0.22, AZUL); holo.add(hAzul);
// ── OS SEIS em volta da mesa (ordem S.T.E.L.L.A no sentido do relógio a partir do fundo; ninguém atrás do holograma) ──
//   estado: ativo (de pé, mandando coisas) · urgente · quieto (de pé, sem nada agora) · fora (fora do ar: linha tracejada)
//   pulsos: lista de [cor, sentido] — 'r' normal (a cor dele), 'a' atenção, 'u' urgente, 'o' ordem do dono (para fora)
const R = op.robos;   // [{id, nome, n, urg, cor, estado: ativo|urgente|atencao|quieto|fora}] — dados de verdade do app

// TODOS OS ROBÔS NO AZUL DO HOLOGRAMA (dono 10:56–11:01: o branco não ficou bom; a referência é o azulado do globo):
// o azul é o normal; só o AVISO tem cor — amarelo atenção, vermelho urgente.
const COR_P = { a: new THREE.Color(0xffd24a), u: new THREE.Color(0xff4a4a), o: new THREE.Color(0xffffff) };
const Y0 = TOPO + 0.04;     // sentados na borda da mesa (o pé do retrato no tampo, dono 22:16), o fundo bem afastado do holograma
// OS LUGARES: NA PONTA DA OVAL, À MESMA DISTÂNCIA (dono 12/12 22:56–23:54, opção A: "eles precisam ficar na ponta da oval"; "uma
// distância perfeita entre eles"): os seis pousam na borda do tampo e a distância NA TELA de um retrato ao vizinho é a mesma (115 px em
// 412×828; o mesmo desenho em 360×780 e 768×1024), em espelho. Numa oval, 60° e distâncias iguais juntos só fora da ponta (esboço
// mesa-hexagono). [grau no tampo, fração do raio da borda]; ordem: Semp, Titan, Elia, Lulinet, Laulinet, Argus.
const LUGAR = [[-118.75, 1], [-61.25, 1], [8.25, 1], [68.25, 1], [111.75, 1], [171.75, 1]];
// O MODO CONVERSA (dono 05/12 22:31, prévia aprovada "gostei"): enquanto o dono fala, o GLOBO pulsa com a voz — uma aura e um anel de
// luz em volta dele, do tamanho do volume (ouve(nível, ligado)); sem fala, ficam apagados. Acompanham o globo como o botão dele.
const aura = document.createElement('span'); aura.className = 'msAura'; aura.innerHTML = '<i></i>'; aura.setAttribute('aria-hidden', 'true'); op.rotulos.appendChild(aura);
const gBt = document.createElement('button'); gBt.type = 'button'; gBt.className = 'msGlobo'; gBt.dataset.act = 'view'; gBt.dataset.id = 'central'; gBt.setAttribute('aria-label', 'Central Stella'); op.rotulos.appendChild(gBt);
const CIMA = new THREE.Vector3(), loader = new THREE.TextureLoader(), rots = op.rotulos, centroMesa = new THREE.Vector3(0, TOPO + 0.012, 0);
// O FIO COM A MESMA GROSSURA NA TELA (dono 12/12 23:16: "ta mais fino a espessura dos fios do Argus e da Elia"): a câmera vê o tampo
// deitado, então a largura que corre para o fundo (a dos fios dos lados) aparece FZ vezes menor — o fio compensa pela direção dele.
const FZ = (cam.position.y - TOPO) / Math.hypot(cam.position.y - TOPO, cam.position.z);
function canal(pA, pB, larg, cor, fora, curva) {
  // um canal no tampo, de pA a pB (curva = quanto ele se curva para o centro, ou o PONTO que ele contorna). A luz de base diz: acesa = de
  // pé · tracejada = fora do ar.
  const meio = curva && curva.isVector3 ? curva.clone() : pA.clone().lerp(pB, 0.5).multiplyScalar(curva ? (1 - curva) : 1); meio.y = pA.y;
  const c = new THREE.QuadraticBezierCurve3(pA, meio, pB); const N = 120, pos = [], uv = [], idx = [];
  for (let i = 0; i <= N; i++) {
    const t = i / N, p = c.getPoint(t), tg = c.getTangent(t), dir = new THREE.Vector3(-tg.z, 0, tg.x).normalize();
    const lado = dir.multiplyScalar(larg / Math.hypot(dir.x, dir.z * FZ));   // a MESMA grossura NA TELA em qualquer direção (o tampo é visto deitado: a largura que corre para o fundo encolhe FZ×)
    pos.push(p.x + lado.x, p.y, p.z + lado.z, p.x - lado.x, p.y, p.z - lado.z); uv.push(t, 0, t, 1);
    if (i < N) idx.push(i * 2, i * 2 + 1, i * 2 + 2, i * 2 + 1, i * 2 + 3, i * 2 + 2);
  }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2)); g.setIndex(idx);
  const m = new THREE.Mesh(g, new THREE.ShaderMaterial({ transparent: true, depthWrite: false, blending: ADD, side: THREE.DoubleSide,
    uniforms: { c: { value: fora ? new THREE.Color(0x4a5a70) : cor }, fora: { value: fora ? 1 : 0 } },
    vertexShader: 'varying vec2 u; void main(){u=uv; gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
    fragmentShader: 'varying vec2 u; uniform vec3 c; uniform float fora; void main(){ float borda=1.-abs(u.y-.5)*2.; float tr=fora>.5 ? step(.5,fract(u.x*28.)) : 1.; float b=(fora>.5?.4:.85)*smoothstep(0.,.5,borda)*tr; gl_FragColor=vec4(c*b, b);}' }));
  m.renderOrder = 5; m.material.toneMapped = false; cena.add(m); m.curva = c; return m;
}
// UM LUGAR SÓ para a cor, o brilho e o nome de cada robô: servem ao nascer e ao ATUALIZAR (dono 12/12 22:16: a cena nasce uma vez ao
// entrar na Stella; o que muda depois — a contagem, o aviso, "fora do ar" — muda no lugar, sem refazer nem reacender a mesa)
const corDe = b => new THREE.Color(b.estado === 'urgente' ? 0xff4a4a : b.estado === 'atencao' ? 0xffd24a : b.cor);
const brilho = b => b.fora ? 0.05 : (b.estado === 'urgente' ? 0.3 : b.estado === 'quieto' ? 0.07 : 0.16);
function rotulo(el, b) {
  const fora = !!b.fora, sub = b.sub || (fora ? 'fora do ar' : '');   // onde ele está, embaixo do nome ("na nuvem" · "fora do ar"), o app diz
  el.className = 'rot' + (b.estado === 'urgente' ? ' urg' : '') + (fora ? ' fora' : '');
  // SÓ O NOME NA MESA (dono 12/12 23:23–23:27: o número "atrapalha a estética"): a mesa é a VISÃO GERAL — o estado se lê pela luz
  // (vermelho = urgente, amarelo = atenção, a linha apagada = fora do ar) e a conta exata fica a um toque, no escritório dele
  // ("visão geral primeiro, detalhe quando pedir"). O leitor de tela continua ouvindo a conta (aria-label).
  el.innerHTML = '<b>' + b.nome + '</b>' + (sub ? '<i>' + sub + '</i>' : ''); el.setAttribute('aria-label', b.nome + (b.n ? ', ' + b.n : '') + (sub ? ', ' + sub : ''));
}
const canais = [], vidas = [];
let FALA = null; const BRANCO_FALA = new THREE.Color(0xffffff);   // quem está falando agora na conversa da Mesa (o balão dele está na tela)
const seats = R.map((b, i) => {
  const a = LUGAR[i][0] * Math.PI / 180, KR = LUGAR[i][1];   // o lugar na mesa (graus; 0 = direita, 90 = frente) e a fração do raio
  // O RETRATO LIGADO À SUA LINHA, COMO UM CIRCUITO (dono 12/12 22:16–23:01: "a linha conectar com o retrato, mas sem o nome tocar na
  // linha e ficar alinhado"): o retrato fica NA BORDA do tampo (o centro dele no tampo) e a linha sai do centro e faz a curva para chegar
  // DE LADO, por dentro — como uma trilha de circuito: entra no retrato e nunca passa embaixo dele, onde fica o nome.
  const px = Math.cos(a) * (RM - 0.1) * sx * KR, pz = Math.sin(a) * (RM - 0.1) * sz * KR;
  const chao = new THREE.Vector3(px, TOPO + 0.012, pz);   // onde o canal nasce: no centro do retrato
  const pos = new THREE.Vector3(px, Y0, pz);
  const cor = corDe(b), fora = !!b.fora;   // fora = sem notícia dele: só a LINHA fica tracejada; o retrato continua
  const tex = loader.load(op.foto(b.id)); tex.colorSpace = THREE.SRGBColorSpace;
  const ret = new THREE.Mesh(new THREE.PlaneGeometry(0.6, 0.6), new THREE.ShaderMaterial({ transparent: true,
    uniforms: { m: { value: tex }, c: { value: cor }, g: { value: 0 } },
    vertexShader: 'varying vec2 u; void main(){u=uv; gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
    fragmentShader: `varying vec2 u; uniform sampler2D m; uniform vec3 c; uniform float g;
      void main(){ float d=length(u-.5)*2.; if(d>1.) discard; vec3 t=texture2D(m,(u-.5)*1.12+.5).rgb;
        float cinza=dot(t,vec3(.3,.59,.11)); t=mix(t, vec3(cinza)*.55, g);
        
        float aro=smoothstep(.86,.9,d)*(1.-smoothstep(.97,1.,d)); gl_FragColor=vec4(mix(t, c*1.15, aro), smoothstep(1.,.97,d)); }` }));
  ret.material.depthTest = false; ret.renderOrder = 9; ret.position.copy(pos); cena.add(ret);   // o retrato por cima do tampo e da linha que entra nele
  // A VIDA (dono 02/12 13:34; as cenas do Flow por estado, 12/12 21:20 — regras aprovadas 29/11): o retrato respira em vídeo. Cada
  // cena começa e termina no MESMO quadro neutro: no fim de cada uma o app emenda a próxima — a fila (as de uma vez: ouvindo ao receber,
  // contente ao responder) e depois a base (parado; pensando enquanto trabalha), sorteada sem repetir. Um vídeo por cena: a troca é só
  // de textura no quadro neutro (nunca trocar o src, isso pisca). Só com a Stella aberta e a tela acesa; reduzir movimento = parado.
  const cenas = !REDUZ && op.vida ? op.vida(b.id) : null;
  if (cenas && cenas.parado && cenas.parado.length) {
    const lista = []; Object.keys(cenas).forEach(e => cenas[e].forEach(u => lista.push({ e, u })));
    const vs = lista.map(x => { const v = document.createElement('video'); v.src = x.u; v.muted = true; v.playsInline = true; v.preload = x.e === 'parado' ? 'auto' : 'metadata'; v.setAttribute('playsinline', ''); return v; });
    const ts = vs.map(v => { const t = new THREE.VideoTexture(v); t.colorSpace = THREE.SRGBColorSpace; return t; });
    const est = (op.estado && op.estado(b.id)) || {};
    // o vídeo só entra no retrato com um QUADRO de verdade (dono 21:48: "sombra estranha" — o vídeo ainda vazio pintava o rosto de
    // preto): até lá fica a foto; depois, cada cena entra no seu 1º quadro
    const poe = n => { const v = vs[n], f = () => { if (vida.cur === n) ret.material.uniforms.m.value = ts[n]; };
      if (v.requestVideoFrameCallback) v.requestVideoFrameCallback(f); else v.addEventListener('playing', f, { once: true }); };
    const vida = { id: b.id, vs, ts, cur: 0, base: est.base || 'parado', fila: (est.fila || []).slice(),
      toca() { const v = vs[this.cur]; if (v.paused) v.play().catch(() => {}); },
      para() { vs.forEach(v => v.pause()); },
      proxima() {   // o fim de uma cena: a próxima da fila, senão a base (sem repetir a que acabou, quando há outra)
        const e = this.fila.length ? this.fila.shift() : this.base;
        let ix = lista.map((x, i) => x.e === e ? i : -1).filter(i => i >= 0); if (!ix.length) ix = lista.map((x, i) => x.e === 'parado' ? i : -1).filter(i => i >= 0);
        const n = ix.length > 1 ? ix.filter(i => i !== this.cur)[Math.floor(Math.random() * (ix.length - 1))] : ix[0];
        this.cur = n; vs[n].currentTime = 0; poe(n); vs[n].play().catch(() => {});
      } };
    vs.forEach(v => v.addEventListener('ended', () => vida.proxima()));
    vida.proxima();
    vidas.push(vida);
  }
  const hal = halo(1.0, brilho(b), cor); hal.position.copy(pos); cena.add(hal);
  // o canal: pelo tampo até o projetor (a parte que sobe é a luz do projetor, comum a todos); grossura = assuntos abertos
  const larg = 0.05;   // a MESMA grossura (a dos fios mais grossos de antes) para todos (dono 12/12 23:11: "padronizar a espessura dos fios"); quantos assuntos, o número ao lado do nome diz
  const cn = canal(chao, centroMesa.clone(), larg, cor, fora, new THREE.Vector3(px * 0.35, 0, pz)); canais.push(cn);   // chega de lado (a v9, dono 12/12 23:27)
  const el = document.createElement('button'); el.type = 'button'; el.dataset.act = 'msVer'; el.dataset.id = b.id;
  rotulo(el, b); rots.appendChild(el);
  return { b, a, pos, ret, hal, el, chao, cn };
});
// os dois conversando (Titan pedindo um número ao Argus): a linha ENTRE os dois acende, com pulsos nos dois sentidos
const TEC = { r: 0, alvo: 0, t: 0, fundo: 0, topo: 0 };   // o teclado (ver quadro)
const varre = new THREE.Mesh(new THREE.TorusGeometry(0.75 * GLOBO, 0.012, 8, 128), new THREE.MeshBasicMaterial({ color: 0xbfeaff, transparent: true, opacity: 0, blending: ADD, depthWrite: false }));
varre.rotation.x = Math.PI / 2; varre.material.toneMapped = false; varre.visible = false; varre.renderOrder = 7; cena.add(varre);   // o anel de varredura do recolher
const conversa = null;   // a linha entre dois só nasce de uma conversa real entre robôs (central da Stella)
// A SUBIDA DO DADO (dono 09:52–10:13; 13/12 00:11: o feixe liso virou os 1 e 0, abaixo): quando um dado chega à mesa central, ele sobe da
// lente até o globo na cor dele; a ordem do dono desce do globo à lente. Como os envios vêm em fila, só sobe um por vez.
const BASE = TOPO + 0.07, TOPO_H = CENTRO.y - 0.42 * GLOBO;   // da lente do projetor até a base do globo
// OS DADOS EM SINERGIA: cada envio é um PACOTE que faz o caminho inteiro sem parar — do robô pela linha até a mesa central e, sem
// pausa, subindo pelo laser até o globo (a ordem do dono faz o contrário: desce do globo e vai até o robô). Os envios ficam numa FILA:
// cada um chega à mesa na SUA vez (1 s entre eles), então nunca dois andam no laser ao mesmo tempo — nenhum atropela o outro.
const TL = 2.0, TU = 1.4;                             // tempo na linha e tempo no laser (a mesma velocidade do começo ao fim)
const FILA = [];   // os envios de verdade entram por envia(id, tipo); a fila guarda 2,3 s entre eles (nenhum atropela o outro)

// a viagem de cada dado: pela linha (TL) → a lente do projetor toma a COR dele (LT) → o feixe acende e o dado sobe como um FLUXO de
// pedaços (FL) → a Stella compila (CP). Com 2,3 s entre os envios, cada fase acaba antes de a mesma fase do próximo começar.
const LT = 0.35, FL = 0.15, SOBE = 0.9, CP = 0.7;   // FL curto: o feixe não fica "carregando" (dono 11:16); a corrente toda ~0,7 s mais rápida   // em CORRENTE (dono 11:03): lente (LT) → feixe e fluxo (SOBE+FL) → compilação (CP) → orbe; tudo cabe nos 2,3 s até o próximo
const CONVERSA = [];   // Titan e Argus conversando (pela linha entre os dois, fora do laser)
function pacote(cor) {
  const g = new THREE.Group(); const k = halo(0.32, 0.95, cor); g.add(k);
  const n = new THREE.Mesh(new THREE.SphereGeometry(0.028, 12, 10), new THREE.MeshBasicMaterial({ color: 0xffffff, toneMapped: false })); g.add(n);
  const rasto = [1, 2, 3, 4, 5].map(i => { const h = halo(0.2 - i * 0.025, 0.5 - i * 0.08, cor); cena.add(h); return h; });
  g.visible = false; cena.add(g); g.renderOrder = 8; return { g, rasto };
}
const pacotes = [];
const conversas = CONVERSA.map(([quem, hora]) => Object.assign(pacote(new THREE.Color(0x9fe0ff)), { quem, hora }));
const ao = (x) => (x < 0 ? 1e9 : x);   // no app o tempo anda de verdade (sem o laço do esboço): antes de começar = longe
// os ORBES guardam os dados (dono 10:29–10:56, opção 1): todos começam NEUTROS; quando a Stella TERMINA de absorver o dado de um robô, o
// orbe DELE ganha a cor do dado (branco normal, amarelo atenção, vermelho urgente), suave (0,8 s) — o dado dele está guardado — e, passado um tempo sem dado novo (5 s), volta ao neutro devagar.
// Quem não mandou nada fica neutro (a Elia); fora do ar fica cinza e parado (a Laulinet).
const TROCA = 0.8, GUARDA = 5, NEUTRO = new THREE.Color(0x4f6a85);   // neutro = apagado (o azul aceso é o dado guardado)
// os orbes: dois em cada anel, em lados opostos, na ordem S.T.E.L.L.A
R.forEach((b, i) => { const anel = aneis[i % 3], fase = (i < 3 ? 0 : Math.PI) + i * 0.4;
  const cor = b.estado === 'fora' ? new THREE.Color(0x4a5a70) : new THREE.Color(b.cor);
  const n = new THREE.Mesh(new THREE.SphereGeometry(0.03, 14, 12), new THREE.MeshBasicMaterial({ color: cor, toneMapped: false })); anel.o.add(n);
  const h = halo(0.22, b.estado === 'fora' ? 0.05 : 0.5, cor); n.add(h);
  n.material.color.copy(b.estado === 'fora' ? cor : NEUTRO); h.material.color.copy(n.material.color);
  orbes.push({ id: b.id, n, h, anel, fase, fora: b.estado === 'fora', base: cor.clone() }); });
// o fluxo de dados no feixe: pedacinhos que sobem um atrás do outro
// OS DADOS SOBEM COMO 1 E 0 (dono 13/12 00:11: "em vez de ser um feixe vermelho quando sobe ao globo, e se for 1 e 0s, na cor que ele
// absorve"; 00:18: "toda a área do holograma"): o fluxo é uma chuva de dígitos — 1 ou 0, cada um no seu ponto do cone de luz — na cor do dado; sobem um
// atrás do outro, piscam de dígito no caminho e se apagam ao chegar ao globo, que então pega a cor. O feixe liso sai.
const DIG = ['0', '1'].map(ch => { const c = document.createElement('canvas'); c.width = c.height = 64; const g = c.getContext('2d');
  g.font = '700 44px ui-monospace, "Roboto Mono", monospace'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.shadowColor = '#fff'; g.shadowBlur = 10;
  g.fillStyle = '#fff'; g.fillText(ch, 32, 34); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return t; });
const NF = 72, fluxo = [...Array(NF)].map((_, j) => { const h = new THREE.Sprite(new THREE.SpriteMaterial({ map: DIG[j % 2], color: new THREE.Color(), transparent: true, blending: ADD, depthWrite: false, depthTest: false }));
  h.material.toneMapped = false; h.scale.setScalar(0.17); h.visible = false; h.renderOrder = 8;
  // espalhados por TODA a área do holograma (dono 13/12 00:18): cada dígito tem o seu ângulo e a sua fração do raio do cone de luz
  h.userData = { ang: j * 2.39996, fr: Math.sqrt(((j * 37) % NF + 0.5) / NF), atraso: ((j * 53) % NF) / NF, troca: 0.18 + (j * 13 % 7) / 7 * 0.25 }; cena.add(h); return h; });
const desfaz = [...Array(90)].map((_, j) => { const h = new THREE.Sprite(new THREE.SpriteMaterial({ map: DIG[j % 2], color: new THREE.Color(0xbfeaff), transparent: true, blending: ADD, depthWrite: false, depthTest: false }));
  const y = 1 - 2 * (j + 0.5) / 90, rr = Math.sqrt(1 - y * y), a = j * 2.39996, v = new THREE.Vector3(Math.cos(a) * rr, y, Math.sin(a) * rr);
  h.material.toneMapped = false; h.scale.setScalar(0.15); h.visible = false; h.renderOrder = 8; h.userData = { v, ini: (1 - y) / 2 * 0.5, d: j % 2 }; cena.add(h); return h; });   // os dígitos em que o globo se desfaz (a varredura passa de cima para baixo)
const RC0 = 0.13, RC1 = 0.85;   // o raio do cone de luz embaixo (na lente) e em cima (no globo) — o mesmo do cone
const noCone = (h, y, topo) => { const q = Math.max(0, Math.min(1, (y - TOPO) / Math.max(0.01, topo - TOPO))), r = (RC0 + (RC1 - RC0) * q) * h.userData.fr * 0.9;
  h.position.set(Math.cos(h.userData.ang) * r, y, Math.sin(h.userData.ang) * r); };
const digito = (h, j, q, cor) => {   // q: 0 = na lente, 1 = no globo; troca de dígito no caminho e some no fim
  h.visible = true; h.material.color.copy(cor).multiplyScalar(1.6); h.material.opacity = Math.min(1, q * 6) * (1 - Math.max(0, (q - 0.8) / 0.2));
  h.material.map = DIG[(j + Math.floor(q / h.userData.troca)) % 2]; };
function ondeEsta(pk, t) {          // onde o pacote está no tempo t (ou null se não está andando)
  if (pk.tipo === 'o') {            // a ordem: desce do globo (TU) e vai pela linha até o robô (TL)
    const d = ao(t - pk.hora); if (d > TU + TL) return null;
    if (d <= TU) return new THREE.Vector3(0, TOPO_H - (TOPO_H - BASE) * d / TU, 0);
    return pk.s.cn.curva.getPoint(1 - (d - TU) / TL);
  }
  const d = ao(t - (pk.hora - TL)); if (d > TL) return null;          // sai do robô TL antes de chegar à mesa; lá ele vira cor e fluxo
  return pk.s.cn.curva.getPoint(d / TL);
}
const v3 = new THREE.Vector3();
// RITMO: o relógio de tudo num lugar só (dono 10:23 e 11:10: "ainda tá rápido"): o ciclo de 16 s de dentro passa em 16 × RITMO s de verdade
const RITMO = 1.5;
const quadro = (t0) => { const t = t0 / RITMO;
  const w = (k) => (t / P) * Math.PI * 2 * k;
  // A MESA ACIMA DO QUE ESTÁ EMBAIXO, POR LÓGICA (dono 13/12 01:03: "mover um pouco a mesa (sem mover o globo) para cima, para a mensagem
  // não tocar no retrato ou nome dos robôs de baixo… considere o 'fora do ar'… que seja por lógica"): a cada quadro a cena mede o pé do
  // nome mais baixo (TEC.fundo, com a 2ª linha quando há) e o alto do que está embaixo (op.limite(): o cartão da conversa ou a caixa —
  // com o teclado aberto, a caixa em cima dele) e sobe o que falta para ficar 16 px acima; nada sobe à toa. O globo NÃO se move: desce no
  // mundo o tanto que a cena subiu. O TECLADO (aprovado 03/12; refeito 13/12 00:40) só decide o holograma: abre = ele se desfaz (TEC.r).
  const agoraS = performance.now() / 1000, dt = Math.min(0.1, agoraS - (TEC.t || agoraS)); TEC.t = agoraS;
  TEC.r += Math.sign(TEC.alvo - TEC.r) * Math.min(Math.abs(TEC.alvo - TEC.r), dt / 1.6);   // o holograma se desfaz com calma (1,6 s; dono 00:22: "extremamente rápida")
  const lisoT = (q) => { q = Math.max(0, Math.min(1, q)); return q * q * (3 - 2 * q); };
  // e, com o teclado aberto (o globo guardado), o retrato de cima não sobe além do título (op.teto() + 16 px): se a mesa não cabe entre
  // os dois, ela ENCOLHE por igual o que falta (dono 13/12 01:22: "ele ainda toca no Semp"); fechou o teclado, volta ao tamanho de sempre
  const lim = op.limite ? op.limite() : 0, teto = TEC.alvo && op.teto ? op.teto() : 0;
  const cabe = lim > 0 && teto > 0 && TEC.fundo > TEC.topo ? Math.min(1, ENC * ((lim - 16) - (teto + 16)) / (TEC.fundo - TEC.topo)) : 1;
  const encNova = ENC + (cabe - ENC) * Math.min(1, dt / 0.2); if (Math.abs(encNova - ENC) > 0.002) { ENC = encNova; janela(); cam.updateProjectionMatrix(); }
  const alvoPx = lim > 0 && TEC.fundo ? Math.max(0, SUBIDA + TEC.fundo - (lim - 16)) : 0;
  const sobeNova = SUBIDA + (alvoPx - SUBIDA) * Math.min(1, dt / 0.2);   // chega com calma (~0,6 s), na curva que freia
  if (Math.abs(sobeNova - SUBIDA) > 0.3) { SUBIDA = sobeNova; janela(); cam.updateProjectionMatrix(); }
  // O RECOLHER TECNOLÓGICO (dono 13/12 00:06–00:22: "mais tecnológico", "cartunesco" não): o globo se DESFAZ EM DADOS — um anel de
  // varredura desce por ele de cima para baixo e, por onde passa, a superfície vira 1 e 0 que caem na lente (os de cima primeiro); a
  // cruz se apaga primeiro, o globo some por igual (sem esticar) e a lente dá um clarão ao guardar. Ao voltar, tudo ao contrário: os
  // dígitos sobem da lente e montam o globo de baixo para cima, a cruz por último.
  const vz = lisoT(TEC.r), gs = 1 - lisoT((TEC.r - 0.2) / 0.75);
  // enquanto se desfaz, o globo fica NO MESMO LUGAR DA TELA (a cena sobe por baixo dele): desce no mundo o tanto que a câmera subiu
  const pxU = Math.abs(v3.copy(CENTRO).project(cam).y - v3.set(CENTRO.x, CENTRO.y + 1, CENTRO.z).project(cam).y) * H / 2, desce = pxU > 0 ? SUBIDA / pxU : 0;
  holo.position.y = CENTRO.y - desce + Math.sin(w(1)) * 0.02 * gs;
  holo.scale.setScalar(Math.max(0.001, GLOBO * gs));
  cruz.scale.setScalar(Math.max(0.001, lisoT((0.35 - TEC.r) / 0.35)));   // a cruz some primeiro e volta por último
  const altC = Math.max(0.001, holo.position.y - TOPO) * (1 - vz); cone.scale.y = Math.max(0.001, altC / ALT); cone.position.y = TOPO + altC / 2;   // o feixe vai do projetor até onde o globo está
  const topoV = holo.position.y + 0.7 * GLOBO, baseV = holo.position.y - 0.7 * GLOBO;
  varre.visible = TEC.r > 0.01 && TEC.r < 0.99; varre.position.y = topoV + (baseV - topoV) * Math.min(1, TEC.r / 0.8);
  varre.scale.setScalar(Math.max(0.05, Math.sqrt(Math.max(0, 1 - Math.pow((varre.position.y - holo.position.y) / (0.7 * GLOBO), 2))))); varre.material.opacity = 0.9 * Math.sin(Math.PI * Math.min(1, TEC.r / 0.8));
  desfaz.forEach(h => { const u = h.userData, p = lisoT((TEC.r - u.ini) / 0.45);   // u.ini: a hora em que a varredura passa por ele
    if (p <= 0 || p >= 1) { h.visible = false; return; } h.visible = true;
    const sx0 = u.v.x * 0.66 * GLOBO, sy0 = holo.position.y + u.v.y * 0.66 * GLOBO, sz0 = u.v.z * 0.66 * GLOBO;
    h.position.set(sx0 * (1 - p), sy0 + (BASE - sy0) * p, sz0 * (1 - p)); h.material.opacity = Math.sin(Math.PI * p);
    h.material.map = DIG[(u.d + Math.floor(p * 5)) % 2]; });
  lente.scale.setScalar(1 + 1.6 * Math.exp(-Math.pow((TEC.r - 0.95) / 0.05, 2)));   // o clarão da lente ao guardar
  fios.rotation.y = w(1) * 0.25; fios.rotation.x = 0.35; pts.rotation.copy(fios.rotation); casca.rotation.y = -w(1) * 0.125;
  aneis.forEach((o, i) => { o.o.rotation.y = w(1) * 0.125 * (i + 1); });
  [nucleo, casca].forEach(m => m.material.uniforms.t.value = t); cone.material.uniforms.t.value = t; tampo.material.uniforms.t.value = t;
  cruz.quaternion.copy(cam.quaternion); hCruz.material.opacity = 0.45 + Math.sin(w(2)) * 0.05;
  anelLuz.material.opacity = 0.75 + Math.sin(w(1)) * 0.15;
  let recebe = 0;
  const segue = (pk, onde) => { pk.g.visible = !!onde(t); if (!pk.g.visible) { pk.rasto.forEach(h => h.visible = false); return; }
    pk.g.position.copy(onde(t)); pk.rasto.forEach((h, i) => { const q = onde(t - (i + 1) * 0.035); h.visible = !!q; if (q) h.position.copy(q); }); };
  pacotes.forEach(pk => { segue(pk, (x) => ondeEsta(pk, x));
    if (pk.tipo !== 'o') { const d = ao(t - pk.hora - TU); if (d < 0.35) recebe = Math.max(recebe, 1 - d / 0.35); }   // chegou ao globo
    else { const d = ao(t - pk.hora); if (d < 0.3) recebe = Math.max(recebe, 1 - d / 0.3); } });                       // a ordem saiu do globo
  conversas.forEach(pk => segue(pk, (x) => { const d = ao(x - pk.hora); if (d > TL) return null; const u = d / TL; return conversa.curva.getPoint(pk.quem === 'titan' ? u : 1 - u); }));
  // quem está na vez (no máximo um: a fila garante)
  orbes.forEach(o => o.boost = 0);    // cada quadro calcula de novo (o vídeo emenda sem acumular nada)
  let vez = null;
  pacotes.forEach(pk => { const d = ao(t - pk.hora); if (d < LT + FL + SOBE + 0.4 && (!vez || d < vez.d)) vez = { pk, d }; });   // a lente e o feixe: o envio na vez
  // a compilação: começa NO INSTANTE em que o feixe toca o globo (dono 11:16) e vai até o fim
  let comp = null; pacotes.forEach(pk => { if (pk.tipo === 'o') return; const cq = (ao(t - pk.hora) - LT - SOBE) / CP; if (cq > 0 && cq < 1.25) comp = { pk, cq }; });   // a compilação: vai até o fim
  const cl = lente.material.color, AZ = new THREE.Color(0xbfeaff); let bK = 0, bY = -99;
  fluxo.forEach(h => h.visible = false);
  const topoG = Math.max(BASE, holo.position.y - 0.42 * holo.scale.y);   // a base do globo AGORA (com o teclado aberto ele está guardado: o dado vai até a lente)
  const yG0 = CENTRO.y - 0.66 * GLOBO, yG1 = CENTRO.y + 0.66 * GLOBO;
  if (vez) { const { pk, d } = vez, cor = pk.g.children[0].material.color;
    if (pk.tipo !== 'o') {
      // a lente toma a cor do dado (LT), depois o feixe acende e o fluxo sobe (FL + SOBE), e a Stella compila (CP)
      cl.copy(AZ).lerp(cor, Math.min(1, d / LT)); if (d > LT + FL + SOBE) cl.copy(cor).lerp(AZ, Math.min(1, (d - LT - FL - SOBE) / 0.1));
      const e = d - LT;
      fluxo.forEach((h, j) => { const te = h.userData.atraso * 0.6, q = (e - te) / SOBE; if (q > 0 && q < 1) { digito(h, j, q, cor); noCone(h, BASE + (topoG - BASE) * q, topoG); } });
    } else {
      // a ordem do dono: a Stella a envia — o feixe acende de cima para baixo e o fluxo desce; a lente fica branca e o ponto vai ao robô
      const e = d;
      fluxo.forEach((h, j) => { const te = h.userData.atraso * 0.6, q = (e - te) / SOBE; if (q > 0 && q < 1) { digito(h, j, q, cor); noCone(h, topoG - (topoG - BASE) * q, topoG); } });
      cl.copy(AZ).lerp(cor, Math.max(0, Math.min(1, (e - SOBE) / 0.3))); if (e > FL + SOBE + 0.3) cl.copy(cor).lerp(AZ, Math.min(1, (e - FL - SOBE - 0.3) / 0.4));
    }
  } else cl.copy(AZ);
  if (comp) { const { pk, cq } = comp, cor = pk.g.children[0].material.color;
    bK = cq < 1 ? 1 : 1 - (cq - 1) / 0.25; bY = yG0 + (yG1 - yG0) * Math.min(1, cq);   // a faixa sobe até o topo e só então some
    [nucleo, casca].forEach(m => m.material.uniforms.bC.value.copy(cor)); recebe = Math.max(recebe, 0.6 * bK);
  }   // o orbe não reage durante a compilação: ele só ganha a cor no FIM (corrente, dono 11:03)
  const tK = comp ? Math.sin(Math.min(1, comp.cq / 1.25) * Math.PI) : 0;   // sobe e desce suave: só um toque da cor
  [nucleo, casca].forEach(m => { m.material.uniforms.bK.value = bK; m.material.uniforms.bY.value = bY; m.material.uniforms.tK.value = tK; });
  orbes.forEach((o, i) => { const b = o.boost || 0;
    const a = o.fase + (o.fora ? 0 : w(2) * (i % 2 ? -1 : 1));   // parado se fora do ar; nunca pula (2 voltas no ciclo de 16 s)
    o.n.position.set(Math.cos(a) * o.anel.rr, Math.sin(a) * o.anel.rr, 0); o.n.scale.setScalar(1 + b * 0.35); o.h.material.opacity = o.fora ? 0.05 : 0.45 + b * 0.55;
    if (!o.fora) {   // há quanto tempo a Stella terminou de absorver o último dado DESTE robô → quanto de cor o orbe tem
      let h = Infinity, ult = null; pacotes.forEach(pk => { if (pk.tipo !== 'o' && pk.s.b.id === o.id) { const x = ao(t - (pk.hora + LT + SOBE + CP)); if (x < h) { h = x; ult = pk; } } });
      o.dado = ult ? (COR_P[ult.tipo] || o.base) : o.base;   // a cor do aviso (ou branco)
      const liso = (q) => { q = Math.max(0, Math.min(1, q)); return q * q * (3 - 2 * q); };
      const k = h === Infinity ? 0 : (h < GUARDA ? liso(h / TROCA) : 1 - liso((h - GUARDA) / 1.2));
      o.n.material.color.copy(NEUTRO).lerp(o.dado, k); o.h.material.color.copy(o.n.material.color); o.h.material.opacity = 0.3 + 0.35 * k + b * 0.3; }
  });
  hAzul.material.opacity = 0.22;   // fixo (dono 11:03: o brilho atrás do globo repetia o globo)
  let fundo = 0, topo = Infinity;
  seats.forEach((s, i) => {
    s.k = (s.k || 0) + (((FALA === s.b.id) ? 1 : 0) - (s.k || 0)) * 0.12;   // QUEM FALA CRESCE (dono 03/12 08:55): suave, e volta ao terminar
    s.ret.scale.setScalar(1 + s.k * 0.28); s.hal.scale.setScalar(1 + s.k * 0.5); s.ret.material.uniforms.c.value.copy(s.cor0 || (s.cor0 = s.ret.material.uniforms.c.value.clone())).lerp(BRANCO_FALA, s.k * 0.6);
    const y = Y0 + Math.sin(w(1) + i * 1.1) * 0.025 + s.k * 0.06; s.ret.position.y = y; s.hal.position.y = y;
    s.ret.quaternion.copy(cam.quaternion);
    const p = s.ret.position.clone(), dx = new THREE.Vector3(CENTRO.x - p.x, 0, CENTRO.z - p.z).normalize();
    const lado = new THREE.Vector3(1, 0, 0).applyQuaternion(cam.quaternion); s.ret.rotateY(Math.max(-1, Math.min(1, dx.dot(lado))) * 0.44);   // virado para a luz
    // O NOME EMBAIXO DO RETRATO (dono 12/12 22:56: "preferia que o nome ficasse embaixo do retrato"): o eixo é o centro do retrato NA
    // TELA e o nome começa 8 px abaixo da borda dele NA TELA (o retrato perto é maior; um recuo fixo no mundo deixava o nome torto).
    v3.copy(p).project(cam); const cx = (v3.x + 1) / 2 * W, cy = (1 - v3.y) / 2 * H;
    v3.copy(p).addScaledVector(CIMA.set(0, 1, 0).applyQuaternion(cam.quaternion), 0.3 * s.ret.scale.y).project(cam); const rr = cy - (1 - v3.y) / 2 * H + 8;
    s.el.style.left = cx + 'px'; s.el.style.top = (cy + rr) + 'px';
    fundo = Math.max(fundo, cy + rr + ((s.b.sub || s.b.fora) ? 30 : 16));   // o pé do nome mais baixo (o teclado usa)
    topo = Math.min(topo, cy - (rr - 8));   // o alto do retrato mais alto
  });
  TEC.fundo = fundo; TEC.topo = topo === Infinity ? 0 : topo;
  // o GLOBO é a porta da Central Stella (dono 03/12 07:51): um botão invisível do tamanho do globo, que acompanha o holograma
  { const c = holo.position.clone().project(cam), bd = holo.position.clone().add(new THREE.Vector3(0.66 * GLOBO, 0, 0)).project(cam), rr = Math.abs(bd.x - c.x) / 2 * 100;
    gBt.style.left = ((c.x + 1) / 2 * 100) + '%'; gBt.style.top = ((1 - c.y) / 2 * 100) + '%'; gBt.style.width = (2 * rr) + '%';
    aura.style.left = gBt.style.left; aura.style.top = gBt.style.top; aura.style.width = gBt.style.width; }
  r.render(cena, cam);
};
// o relógio de verdade; para fora da tela e com a tela apagada (dono 12:52); reduzir movimento = um quadro só
let t0 = performance.now(), raf = 0, vivo = true;
const anda = () => { raf = 0; if (!medida) return; if (!vivo || document.hidden || (op.ativo && !op.ativo())) { vidas.forEach(v => v.para()); return; } vidas.forEach(v => v.toca()); quadro((performance.now() - t0) / 1000); if (!REDUZ) raf = requestAnimationFrame(anda); };
// a volta do segundo plano: o celular pausou os vídeos; cada retrato segue a cena de onde parou (sem isso ficava parado até sair e entrar)
const vis = () => { if (document.hidden) return; vidas.forEach(v => { const x = v.vs[v.cur]; if (x && x.paused) x.play().catch(() => {}); }); if (!raf) anda(); };
// A CENA ACENDE PRONTA (dono 12/12 21:48: ao abrir, "a mesa é menor, às vezes pisca, tem sombra estranha"): ela nasce durante a troca de
// tela (a caixa ainda se mexendo) e com as fotos ainda carregando (os rostos pretos) — então só aparece com tudo carregado e o 1º quadro
// no tamanho certo, de uma vez, na curva do app (.msLab.acesa)
const acende = () => requestAnimationFrame(() => requestAnimationFrame(() => caixa.classList.add('acesa')));
document.addEventListener('visibilitychange', vis); THREE.DefaultLoadingManager.onLoad = () => { anda(); acende(); }; pronta = true; anda();
let prox = 0;   // a hora (no relógio da Mesa) em que o próximo envio pode chegar à mesa central
return {
  fala(id) { FALA = id || null; if (!raf) anda(); },
  teclado(aberto) { TEC.alvo = aberto ? 1 : 0; if (!raf) anda(); },   // o teclado só decide o holograma; a altura da mesa vem do op.limite()
  atualiza(lista) {   // os dados novos dos mesmos robôs: o nome, a cor e a linha mudam no lugar (a cena não nasce de novo)
    lista.forEach(b => { const s = seats.find(x => x.b.id === b.id); if (!s) return; s.b = b; rotulo(s.el, b); const cor = corDe(b);
      s.ret.material.uniforms.c.value.copy(cor); s.cor0 = null; s.hal.material.color.copy(cor); s.hal.material.opacity = brilho(b);
      s.cn.material.uniforms.c.value.copy(b.fora ? new THREE.Color(0x4a5a70) : cor); s.cn.material.uniforms.fora.value = b.fora ? 1 : 0; });
    if (!raf) anda();
  },
  estado(id, base, fila) { const v = vidas.find(x => x.id === id); if (v) { v.base = base || 'parado'; v.fila = (fila || []).slice(); } },   // a cena muda no fim da que está tocando (o quadro neutro)
  ouve(n, ligado) { aura.classList.toggle('on', !!ligado); aura.style.setProperty('--n', REDUZ ? (ligado ? 0.4 : 0) : Math.max(0, Math.min(1, n || 0)).toFixed(3)); },   // a conversa da Mesa: quem responde cresce; null = ninguém
  onde(id) { const s = seats.find(x => x.b.id === id); return s ? s.el : null; },   // o nome dele na tela (o balão nasce em cima do retrato)
  envia(id, tipo) {   // tipo: 'r' normal · 'a' atenção · 'u' urgente · 'o' ordem do dono
    const s = seats.find(x => x.b.id === id); if (!s || REDUZ) return;
    const agora = (performance.now() - t0) / 1000 / RITMO, hora = Math.max(agora + TL, prox); prox = hora + 2.3;
    pacotes.push(Object.assign(pacote(COR_P[tipo] || new THREE.Color(s.b.cor)), { s, tipo, hora }));
    while (pacotes.length > 12) { const v = pacotes.shift(); cena.remove(v.g); v.rasto.forEach(h => cena.remove(h)); }
    if (!raf) anda();
  },
  destroi() { vivo = false; ro.disconnect(); vidas.forEach(v => { v.para(); v.vs.forEach(x => x.removeAttribute('src')); v.ts.forEach(t => t.dispose()); }); if (raf) cancelAnimationFrame(raf); document.removeEventListener('visibilitychange', vis); r.dispose(); r.domElement.remove(); }
};
}
