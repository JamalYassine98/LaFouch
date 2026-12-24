// O QUARTO LIVRE (dono 22/12 17:47: "um quarto livre, onde ela se mexe de forma livre, sem deformacoes estranhas, sem flicker").
// O quarto e a pintura colada em formas de verdade; a Stella tem corpo e ossos (corpo.js): nenhuma foto por movimento.
// A camera da pintura foi achada pelas linhas dela; cada peca pintada volta para o lugar de onde foi vista.
import * as T from 'three';
import {mora} from './corpo.js';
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
const R=new T.WebGLRenderer({antialias:true,powerPreference:'high-performance'}),S=new T.Scene(),K=2.24,casa=new T.Group(),cam=document.getElementById('cam');
R.shadowMap.enabled=true;R.setPixelRatio(Math.min(devicePixelRatio,2));cam.append(R.domElement);S.background=new T.Color(0x05070d);casa.scale.setScalar(K);S.add(casa);   // K: metros por medida do quarto (a Stella pintada na janela tem 1,20 m)
const L=new T.TextureLoader(),pinta=async n=>{const t=await L.loadAsync(n);t.colorSpace=T.SRGBColorSpace;t.anisotropy=4;return t};
// uma malha fina: cada no da pintura pousa na forma, no ponto exato que a camera via
function pousa([x,y,w,h],passo,forma,tex,ordem,op={}){
  const nx=Math.ceil(w/passo),ny=Math.ceil(h/passo),P=[],U=[],X=[];
  for(let j=0;j<=ny;j++)for(let i=0;i<=nx;i++){const u=i/nx,v=j/ny,px=x+u*w,py=y+v*h,d=raio(px,py),t=forma(d,px,py);P.push(d.x*t,1+d.y*t,d.z*t);U.push(op.uv?op.uv(px,py)[0]:u,op.uv?op.uv(px,py)[1]:1-v)}
  for(let j=0;j<ny;j++)for(let i=0;i<nx;i++){const a=j*(nx+1)+i,b=a+nx+1;X.push(a,b,a+1,a+1,b,b+1)}
  const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(P,3));g.setAttribute('uv',new T.Float32BufferAttribute(U,2));g.setIndex(X);
  const m=new T.Mesh(g,new T.MeshBasicMaterial({map:tex,transparent:!op.cheia,alphaTest:op.cheia?0:.03,polygonOffset:!!op.sobe,polygonOffsetFactor:-(op.sobe||0),polygonOffsetUnits:-(op.sobe||0)*40,side:T.DoubleSide,...op.mat}));m.renderOrder=ordem;m.frustumCulled=false;casa.add(m);return m;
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
const dentro=placa(new T.Vector3(EST[0]-.004,0,0),new T.Vector3(1,0,0));for(const n of['livros-esquerda','pilha-vermelha','livros-direita','caixa'])pousa(pc[n],8,dentro,tex[n],4);
const planta=pousa(pc.planta,8,deFrente(chao(1093,541)),tex.planta,5,{sobe:6});
for(const[n,x,y]of[['livros-de-pe',1260,505],['pilha-verde',1392,560],['plantinha',1463,598]])pousa(pc[n],8,deFrente(chao(x,y,EST[2])),tex[n],6,{sobe:6});
pousa(pc.mesa,4,movel(MESA),tex.mesa,7);
pousa(pc.lapis,6,movel(MESA),tex.lapis,7.1,{sobe:4});pousa(pc.copo,8,deFrente(chao(951,634,MESA[2])),tex.copo,7.2,{sobe:6});pousa(pc.cadeira,8,deFrente(new T.Vector3(.745,0,-.765)),tex.cadeira,7.5);
// A LUZ: o facho da janela em folhas no ar, e a poeira dentro dele
const tela=(w,h,g)=>{const c=document.createElement('canvas');c.width=w;c.height=h;g(c.getContext('2d'));const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;return t};
const facho=tela(128,128,c=>{for(let i=0;i<128;i++){const g=c.createLinearGradient(0,0,0,128),a=Math.sin(Math.PI*i/127)**1.6;g.addColorStop(0,`rgba(255,226,170,${.5*a})`);g.addColorStop(.6,`rgba(255,214,150,${.26*a})`);g.addColorStop(1,'rgba(255,205,140,0)');c.fillStyle=g;c.fillRect(i,0,1.5,128)}});
const JAN=[new T.Vector3(1.45,.80,-1.13),new T.Vector3(1.45,.80,-.90)],PISO=[chao(1125,650),chao(1290,745)],folhas=[];
for(let k=0;k<5;k++){const a=k/4-.5,g=new T.BufferGeometry(),q=(p,s)=>[p.x,p.y+s*.10*(p.y>.1?1:0),p.z+a*.05];g.setAttribute('position',new T.Float32BufferAttribute([...q(JAN[0],a),...q(JAN[1],a),...q(PISO[0],a),...q(PISO[1],a)],3));g.setAttribute('uv',new T.Float32BufferAttribute([0,1,1,1,0,0,1,0],2));g.setIndex([0,2,1,1,2,3]);
  const m=new T.Mesh(g,new T.MeshBasicMaterial({map:facho,transparent:true,opacity:.07,blending:T.AdditiveBlending,depthWrite:false,side:T.DoubleSide}));m.renderOrder=6.5;m.frustumCulled=false;casa.add(m);folhas.push(m)}
const bola=tela(64,64,c=>{const g=c.createRadialGradient(32,32,0,32,32,32);g.addColorStop(0,'rgba(255,240,210,1)');g.addColorStop(.35,'rgba(255,230,190,.45)');g.addColorStop(1,'rgba(255,225,180,0)');c.fillStyle=g;c.fillRect(0,0,64,64)});
const po=(n,tam,op,ordem,sorteia)=>{const D=Array.from({length:n},()=>({p:sorteia(),a:Math.random()*6.28,b:.15+Math.random()*.35})),A=new Float32Array(n*3),g=new T.BufferGeometry();g.setAttribute('position',new T.BufferAttribute(A,3));const m=new T.Points(g,new T.PointsMaterial({map:bola,size:tam*K,transparent:true,opacity:op,blending:T.AdditiveBlending,depthWrite:false}));m.renderOrder=ordem;m.frustumCulled=false;casa.add(m);return t=>{D.forEach((o,i)=>{A[i*3]=o.p.x+.02*Math.sin(t*o.b+o.a);A[i*3+1]=o.p.y+.025*Math.sin(t*o.b*.7+o.a*2);A[i*3+2]=o.p.z+.02*Math.cos(t*o.b*.8+o.a)});g.attributes.position.needsUpdate=true}};
const ac=Math.random,mix=(a,b,k)=>a.clone().lerp(b,k);
const poeira=[po(70,.0065,.75,6.6,()=>mix(mix(JAN[0],JAN[1],ac()),mix(PISO[0],PISO[1],ac()),.1+.85*ac())),po(26,.011,.28,9,()=>new T.Vector3(.45+ac()*.7,.12+ac()*.5,-1.1+ac()*.75))];
// A STELLA, com corpo. O que e dela (andar, olhar, decidir) mora em corpo.js; daqui ela recebe o quarto: onde da para pisar e os lugares
const projeta=p=>{const d=p.clone().sub(OLHO),x=M[0]*d.x+M[3]*d.y+M[6]*d.z,y=M[1]*d.x+M[4]*d.y+M[7]*d.z,z=M[2]*d.x+M[5]*d.y+M[8]*d.z;return[CX+f*x/-z,CY-f*y/-z]};
const FECHADO=[[CAMA[0],.482,CAMA[3],CAMA[4]],[MESA[0],MESA[1],MESA[3],MESA[4]],[.66,.86,-.80,-.62],[EST[0],2,EST[3]-.2,EST[4]+.02],[1.28,1.42,-1.41,-1.27]],FOLGA=.055;
const livre=(x,z)=>x>.16&&x<1.33&&z>-1.425&&z<-.6&&projeta(new T.Vector3(x,0,z))[1]<872&&!FECHADO.some(([a,b,c,d])=>x>a-FOLGA&&x<b+FOLGA&&z>c-FOLGA&&z<d+FOLGA);
const LUGARES={janela:{p:[1.262,-1.00],olha:[1.47,.62,-1.02]},planta:{p:[1.235,-1.20],olha:[1.35,.17,-1.335],mao:true},tela:{p:[.86,-1.21],olha:[.80,.62,-1.48]},cama:{p:[.42,-1.155],olha:[.30,.10,-1.33]},estante:{p:[1.265,-.88],olha:[1.36,.16,-.87],mao:true},dono:{p:[1.0,-.90],olha:'dono'}};
const c=new T.PerspectiveCamera(34,16/9,.05,30),q0=new T.Quaternion().setFromRotationMatrix(new T.Matrix4().set(M[0],M[1],M[2],0,M[3],M[4],M[5],0,M[6],M[7],M[8],0,0,0,0,1));
diz.textContent='Chamando a Stella…';
const ela=window.ela=await mora({S,K,livre,LUGARES,camera:c,planta});
// A CAMERA: quase no lugar de onde a pintura foi feita; so olha, chega e desliza um pouco. No celular em pe ela acompanha a Stella
const bc=document.getElementById('perto');let perto=false;bc.onclick=()=>{perto=!perto;bc.setAttribute('aria-pressed',perto);bc.textContent=perto?'Ver o quarto':'Chegar perto'};
document.getElementById('chamar').onclick=()=>ela.chamar();
const medir=()=>{const w=cam.clientWidth,h=cam.clientHeight;R.setSize(w,h,false);c.aspect=w/h};new ResizeObserver(medir).observe(cam);medir();
const rc=new T.Raycaster();cam.onclick=e=>{const r=cam.getBoundingClientRect();rc.setFromCamera(new T.Vector2((e.clientX-r.left)/r.width*2-1,1-(e.clientY-r.top)/r.height*2),c);const o=rc.ray,p=ela.onde();const d=o.distanceToPoint(new T.Vector3(p.x*K,.75,p.z*K));if(d<.28){ela.chamar();return}const t=-o.origin.y/o.direction.y;if(t>0){const q=o.at(t,new T.Vector3()).divideScalar(K);ela.ir(q.x,q.z)}};
const F0=2*Math.atan(CY/f)*180/Math.PI*.93,seg=new T.Vector3(.8,.15,-1.1),qq=new T.Quaternion(),oo=new T.Object3D();let kp=0,ks=0;
function poe(t,dt){
  kp+=((perto?1:0)-kp)*(1-Math.exp(-dt*1.7));const k=liso(0,1,kp),p=ela.onde();seg.lerp(new T.Vector3(p.x,.26+.09*k,p.z),1-Math.exp(-dt*1.3));
  c.position.set(.03*Math.sin(t*.16),1+.012*Math.sin(t*.21+1),.0).lerp(seg,.18*k).multiplyScalar(K);
  oo.position.copy(c.position);oo.up.set(0,1,0);const alvo=seg.clone().multiplyScalar(K);oo.lookAt(c.position.clone().multiplyScalar(2).sub(alvo));
  const emPe=liso(1.5,.9,c.aspect);qq.copy(q0);if(emPe>0){const e0=new T.Euler().setFromQuaternion(q0,'YXZ'),e1=new T.Euler().setFromQuaternion(oo.quaternion,'YXZ');e0.y+=(e1.y-e0.y)*emPe*.92;e0.z*=1-emPe*.5;qq.setFromEuler(e0)}
  c.quaternion.copy(qq).slerp(oo.quaternion,k);c.fov=F0+(20-F0)*k;c.updateProjectionMatrix();
}
let t=0,ant=0,n=0,t0=0;const quadro=(T_,dt)=>{t=T_;ela.vive(t,dt);poe(t,dt);folhas.forEach((m,i)=>m.material.opacity=.06+.018*Math.sin(t*.5+i*1.3));poeira.forEach(p=>p(t));R.render(S,c)};
window.palco={c,S,R,quadro,parado:false,perto(v){perto=v;kp=v?1:0}};
requestAnimationFrame(function roda(a){if(!palco.parado){const dt=Math.min(.05,(a-(ant||a))/1e3);ant=a;quadro(t+dt,dt);n++;if(!t0)t0=a;if(a-t0>1000){diz.textContent=Math.round(n*1000/(a-t0))+' por segundo';n=0;t0=a}}requestAnimationFrame(roda)});
