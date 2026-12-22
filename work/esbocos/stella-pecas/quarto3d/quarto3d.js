// O QUARTO E 3D, A STELLA E DESENHO (dono 22/12 17:33: "ele e 2D. O cenario e 3D, exatamente o que eu imaginei").
// A camera da pintura foi achada pelas linhas dela; cada peca pintada volta para o lugar de onde foi vista.
import * as T from './three.module.js';
const diz=document.getElementById('fps'),erro=e=>{diz.textContent='Erro: '+(e&&e.message||e)};
addEventListener('error',e=>erro(e.message));addEventListener('unhandledrejection',e=>erro(e.reason));
const cena=await (await fetch('cena.json')).json(),M=cena.M,f=cena.f,CX=802,CY=451,OLHO=new T.Vector3(0,1,0);
// medidas do quarto (1 = uns 4 metros), tiradas da propria pintura
const Q={fundo:-1.485,direita:1.465,esquerda:.10},MESA=[.531,.830,.239,-1.002,-.803],EST=[1.341,1.464,.1463,-1.247,-.757],CAMA=[.09,.478,.078,-1.47,-1.222];
const raio=(x,y)=>{const a=(x-CX)/f,b=-(y-CY)/f;return new T.Vector3(M[0]*a+M[1]*b-M[2],M[3]*a+M[4]*b-M[5],M[6]*a+M[7]*b-M[8])};
const chao=(x,y,h=0)=>{const d=raio(x,y);return d.multiplyScalar((1-h)/-d.y).add(OLHO)};
// distancia, no raio, ate cada forma
const casca=d=>{const c=[d.y<0?1/-d.y:0,d.z<0?Q.fundo/d.z:0,d.x>0?Q.direita/d.x:0].filter(t=>t>0);if(c.length===0)return 3;const t=Math.min(...c),x=d.x*t;return x<Q.esquerda&&d.x>0?t:t};
const caixa=([x0,x1,h,z0,z1])=>d=>{let a=0,b=1e9;for(const[o,v,l,u]of[[0,d.x,x0,x1],[1,d.y,0,h],[0,d.z,z0,z1]]){let p=(l-o)/v,q=(u-o)/v;if(p>q)[p,q]=[q,p];a=Math.max(a,p);b=Math.min(b,q)}return a<=b?a:NaN};
const placa=(p,n)=>d=>{const k=d.dot(n);return p.clone().sub(OLHO).dot(n)/k};
const deFrente=p=>{const n=p.clone().sub(OLHO);n.y=0;return placa(p,n.normalize())};
const cola=(...fs)=>d=>{for(const g of fs){const t=g(d);if(t>0)return t}return 1};
const liso=(a,b,x)=>{const u=Math.min(1,Math.max(0,(x-a)/(b-a)));return u*u*(3-2*u)};
const R=new T.WebGLRenderer({antialias:true,powerPreference:'high-performance'}),S=new T.Scene(),cam=document.getElementById('cam');
R.setPixelRatio(Math.min(devicePixelRatio,2));cam.append(R.domElement);S.background=new T.Color(0x05070d);
const L=new T.TextureLoader(),pinta=async n=>{const t=await L.loadAsync(n);t.colorSpace=T.SRGBColorSpace;t.anisotropy=4;return t};
// uma malha fina: cada no da pintura pousa na forma, no ponto exato que a camera via
function pousa([x,y,w,h],passo,forma,tex,ordem,op={}){
  const nx=Math.ceil(w/passo),ny=Math.ceil(h/passo),P=[],U=[],X=[];
  for(let j=0;j<=ny;j++)for(let i=0;i<=nx;i++){const u=i/nx,v=j/ny,px=x+u*w,py=y+v*h,d=raio(px,py),t=forma(d,px,py);P.push(d.x*t,1+d.y*t,d.z*t);U.push(op.uv?op.uv(px,py)[0]:u,op.uv?op.uv(px,py)[1]:1-v)}
  for(let j=0;j<ny;j++)for(let i=0;i<nx;i++){const a=j*(nx+1)+i,b=a+nx+1;X.push(a,b,a+1,a+1,b,b+1)}
  const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(P,3));g.setAttribute('uv',new T.Float32BufferAttribute(U,2));g.setIndex(X);
  const m=new T.Mesh(g,new T.MeshBasicMaterial({map:tex,transparent:!op.cheia,depthTest:false,depthWrite:false,side:T.DoubleSide,...op.mat}));m.renderOrder=ordem;m.frustumCulled=false;S.add(m);return m;
}
const pc=cena.pecas,nomes=Object.keys(pc),tex={};await Promise.all(['fundo.jpg',...nomes.map(n=>n+'.png')].map(async n=>tex[n.split('.')[0]]=await pinta(n)));
// a casca passa da beira da pintura: a parede continua, espelhada, para a camera poder virar
tex.fundo.wrapS=tex.fundo.wrapT=T.MirroredRepeatWrapping;
pousa([-420,-260,2444,1440],14,casca,tex.fundo,0,{cheia:true,uv:(x,y)=>[x/1604,1-y/902]});
// uma caixa pintada: o tampo continua um pouco alem da beira, e os lados tambem, para o recorte da pintura nunca rasgar
const movel=B=>{const[x0,x1,h,z0,z1]=B,c=caixa(B),tam=d=>d.y<0?(1-h)/-d.y:-1;return d=>{const t=tam(d);if(t>0&&d.z*t<=z1&&d.x*t>=x0)return t;const u=c(d);if(u>0)return u;const l=x0/d.x;return d.z*l<z1&&d.z*l>z0-.3&&1+d.y*l<=h?l:z1/d.z}};
const formaCama=(()=>{const c=movel(CAMA),pe=caixa([.450,.482,.18,-1.50,-1.185]),cab=caixa([.085,.105,.20,-1.47,-1.205]);return d=>Math.min(...[c(d),pe(d),cab(d)].filter(a=>a>0))})();
pousa(pc.cama,6,formaCama,tex.cama,2);
pousa(pc.estante,6,movel(EST),tex.estante,3);
const dentro=placa(new T.Vector3(EST[0]+.012,0,0),new T.Vector3(1,0,0));for(const n of['livros-esquerda','pilha-vermelha','livros-direita','caixa'])pousa(pc[n],8,dentro,tex[n],4);
const planta=pousa(pc.planta,8,deFrente(chao(1093,532)),tex.planta,5);
for(const[n,x,y]of[['livros-de-pe',1260,505],['pilha-verde',1392,560],['plantinha',1463,592]])pousa(pc[n],8,deFrente(chao(x,y,EST[2])),tex[n],6);
pousa(pc.mesa,4,movel(MESA),tex.mesa,7);
// A LUZ: o facho da janela em folhas no ar, e a poeira dentro dele
const tela=(w,h,g)=>{const c=document.createElement('canvas');c.width=w;c.height=h;g(c.getContext('2d'));const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;return t};
const facho=tela(128,128,c=>{for(let i=0;i<128;i++){const g=c.createLinearGradient(0,0,0,128),a=Math.sin(Math.PI*i/127)**1.6;g.addColorStop(0,`rgba(255,226,170,${.5*a})`);g.addColorStop(.6,`rgba(255,214,150,${.26*a})`);g.addColorStop(1,'rgba(255,205,140,0)');c.fillStyle=g;c.fillRect(i,0,1.5,128)}});
const JAN=[new T.Vector3(1.45,.80,-1.13),new T.Vector3(1.45,.80,-.90)],PISO=[chao(1125,650),chao(1290,745)],folhas=[];
for(let k=0;k<5;k++){const a=k/4-.5,g=new T.BufferGeometry(),q=(p,s)=>[p.x,p.y+s*.10*(p.y>.1?1:0),p.z+a*.05];g.setAttribute('position',new T.Float32BufferAttribute([...q(JAN[0],a),...q(JAN[1],a),...q(PISO[0],a),...q(PISO[1],a)],3));g.setAttribute('uv',new T.Float32BufferAttribute([0,1,1,1,0,0,1,0],2));g.setIndex([0,2,1,1,2,3]);
  const m=new T.Mesh(g,new T.MeshBasicMaterial({map:facho,transparent:true,opacity:.07,blending:T.AdditiveBlending,depthTest:false,depthWrite:false,side:T.DoubleSide}));m.renderOrder=6.5;m.frustumCulled=false;S.add(m);folhas.push(m)}
const bola=tela(64,64,c=>{const g=c.createRadialGradient(32,32,0,32,32,32);g.addColorStop(0,'rgba(255,240,210,1)');g.addColorStop(.35,'rgba(255,230,190,.45)');g.addColorStop(1,'rgba(255,225,180,0)');c.fillStyle=g;c.fillRect(0,0,64,64)});
const po=(n,tam,op,ordem,sorteia)=>{const D=Array.from({length:n},()=>({p:sorteia(),a:Math.random()*6.28,b:.15+Math.random()*.35})),A=new Float32Array(n*3),g=new T.BufferGeometry();g.setAttribute('position',new T.BufferAttribute(A,3));const m=new T.Points(g,new T.PointsMaterial({map:bola,size:tam,transparent:true,opacity:op,blending:T.AdditiveBlending,depthTest:false,depthWrite:false}));m.renderOrder=ordem;m.frustumCulled=false;S.add(m);return t=>{D.forEach((o,i)=>{A[i*3]=o.p.x+.02*Math.sin(t*o.b+o.a);A[i*3+1]=o.p.y+.025*Math.sin(t*o.b*.7+o.a*2);A[i*3+2]=o.p.z+.02*Math.cos(t*o.b*.8+o.a)});g.attributes.position.needsUpdate=true}};
const ac=Math.random,mix=(a,b,k)=>a.clone().lerp(b,k);
const poeira=[po(70,.0065,.75,6.6,()=>mix(mix(JAN[0],JAN[1],ac()),mix(PISO[0],PISO[1],ac()),.1+.85*ac())),po(26,.011,.28,9,()=>new T.Vector3(.45+ac()*.7,.12+ac()*.5,-1.1+ac()*.75))];
// A STELLA: o desenho vivo, no lugar dela. Do lado do caderno ele deita na mesa; o corpo fica de pe na cadeira.
const REC=[600,452,560,448],LARG=1792,corpoP=deFrente(new T.Vector3(.745,0,-.765)),mesaP=placa(new T.Vector3(0,MESA[2]+.004,0),new T.Vector3(0,1,0));
const copoP=deFrente(chao(857,655,MESA[2]));
for(const n of['sentada','cadeira'])pousa(pc[n],8,corpoP,tex[n],7.5);
// duas folhas, como no anime: a mao com o lapis e o copo ficam na mesa; ela fica na cadeira (e so o braco apoiado deita no tampo)
const junta=(a,b,k)=>1/((1-k)/a+k/b),namesa=(d,x,y)=>junta(Math.min(mesaP(d),copoP(d)),corpoP(d),liso(915,985,x)),nela=(d,x,y)=>junta(mesaP(d),corpoP(d),Math.max(liso(885,960,x),1-liso(690,730,y)));
const el=document.getElementById('ela'),dpr=()=>devicePixelRatio||1;el.style.width=LARG/dpr()+'px';el.style.height=LARG*REC[3]/REC[2]/dpr()+'px';
let vivo=null,ela=null,nTela=0;
const DAMESA=/^(tinta|sombra|lapis-.*|copo-.*|dentro|mao|indicador|polegar|manga)$/;let folha=0;const some=n=>DAMESA.test(n)!==(folha===0)||/^(quarto|feixe|quadro-luz|estrela-\d+|cadente|poeira|planta|plantinha)$/.test(n);
el.setAttribute('src','stella.bin');
(function espera(){const p=el.player;if(!p||!p.instance||!p.opts){setTimeout(espera,60);return}
  try{
    window.ela=ela=vida(p.instance,MEDIDAS);const sk=p.instance.skeleton,dl=sk.drawList.bind(sk),canvas=p.opts.canvas;p.opts.background='';p.opts.clip=false;p.setClip&&p.setClip(false);
    sk.drawList=()=>{const o=sk.drawOrder;sk.drawOrder=o.filter(s=>!some(s.name||s.data&&s.data.name||''));const r=dl();sk.drawOrder=o;return r};
    p.pause();const z=LARG/REC[2]/dpr(),ve=()=>{p.view={x:-(REC[0]-2)*z,y:-REC[1]*z,zoom:z}};
    const folha2=[namesa,nela].map((forma,i)=>{const t=new T.CanvasTexture(canvas);t.colorSpace=T.SRGBColorSpace;t.premultiplyAlpha=true;t.generateMipmaps=false;t.minFilter=T.LinearFilter;pousa(REC,7,forma,t,8+i*.2,{mat:{premultipliedAlpha:true}});return t});
    vivo=dt=>{p.instance.advance(dt);for(folha=0;folha<2;folha++){ve();p.draw();folha2[folha].needsUpdate=true;R.initTexture(folha2[folha])}};vivo(0);
  }catch(e){erro(e)}
})();
// A CAMERA: olha para um ponto e gira em volta dele; o dedo soma ao passeio
const c=new T.PerspectiveCamera(30,16/9,.02,20),q0=new T.Matrix4().set(M[0],M[1],M[2],0,M[3],M[4],M[5],0,M[6],M[7],M[8],0,0,0,0,1);
const VISTAS={longe:{alvo:new T.Vector3(.83,.27,-1.13),rec:.95,abre:24},perto:{alvo:new T.Vector3(.745,.275,-.86),rec:.52,abre:20}};
let vista='longe',passeia=true,mx=0,my=0,ax=0,ay=0,fecha=0;const est={k:0,gx:0,gy:0,p:1};
const bp=document.getElementById('passeio'),bc=document.getElementById('perto');
bp.onclick=()=>{passeia=!passeia;bp.setAttribute('aria-pressed',passeia)};bc.onclick=()=>{vista=vista==='longe'?'perto':'longe';bc.setAttribute('aria-pressed',vista==='perto');bc.textContent=vista==='perto'?'Ver o quarto':'Chegar perto'};
document.getElementById('chamar').onclick=()=>ela&&ela.chamar();
let ap=null;cam.onpointerdown=e=>{ap=[e.clientX,e.clientY,mx,my];cam.setPointerCapture(e.pointerId)};cam.onpointermove=e=>{if(ap){mx=Math.max(-1,Math.min(1,ap[2]-(e.clientX-ap[0])/cam.clientWidth*2));my=Math.max(-1,Math.min(1,ap[3]+(e.clientY-ap[1])/cam.clientHeight*2))}};cam.onpointerup=cam.onpointercancel=()=>ap=null;
const medir=()=>{const w=cam.clientWidth,h=cam.clientHeight;R.setSize(w,h,false);c.aspect=w/h};new ResizeObserver(medir).observe(cam);medir();
const calmo=matchMedia('(prefers-reduced-motion:reduce)').matches;if(calmo)bp.click();
function poe(t,dt){
  const s=1-Math.exp(-dt*1.6),r=1-Math.exp(-dt*5);est.k+=((vista==='perto'?1:0)-est.k)*s;est.p+=((passeia?1:0)-est.p)*s;ax+=(mx-ax)*r;ay+=(my-ay)*r;
  const k=liso(0,1,est.k),a=VISTAS.longe,b=VISTAS.perto,alvo=a.alvo.clone().lerp(b.alvo,k),base=OLHO.clone().sub(alvo),dist=base.length(),rec=a.rec+(b.rec-a.rec)*k;
  const gx=est.p*(.17*Math.sin(t*.22))+ax*.24,gy=est.p*(.045*Math.sin(t*.17+1))+ay*.12,zoom=1-est.p*.05*(1-Math.cos(t*.13));
  const sf=new T.Spherical().setFromVector3(base);sf.theta+=gx;sf.phi=Math.min(1.38,Math.max(.5,sf.phi+gy));sf.radius=dist*rec*zoom;
  c.position.setFromSpherical(sf).add(alvo);c.lookAt(alvo);c.rotateZ(-.006*Math.sin(t*.2));const ab=a.abre+(b.abre-a.abre)*k;c.fov=c.aspect<1?ab*1.15:ab;c.updateProjectionMatrix();
}
let t=0,ant=0,n=0,t0=0;window.quadro=(T_,dt)=>{t=T_;poe(t,dt);if(vivo)vivo(dt);folhas.forEach((m,i)=>m.material.opacity=.06+.018*Math.sin(t*.5+i*1.3));poeira.forEach(p=>p(t));planta.position.x=.0015*Math.sin(t*.8);R.render(S,c)};
window.palco={c,S,R,est,get pronto(){return !!vivo},vai(v){vista=v},parado:false,original(){c.position.copy(OLHO);c.quaternion.setFromRotationMatrix(q0);c.fov=2*Math.atan(CY/f)*180/Math.PI;c.aspect=1604/902;c.updateProjectionMatrix();R.render(S,c)}};
requestAnimationFrame(function roda(a){if(!palco.parado){const dt=Math.min(.05,(a-(ant||a))/1e3);ant=a;quadro(t+dt,dt);n++;if(!t0)t0=a;if(a-t0>1000){if(vivo)diz.textContent=Math.round(n*1000/(a-t0))+' por segundo';n=0;t0=a}}requestAnimationFrame(roda)});
