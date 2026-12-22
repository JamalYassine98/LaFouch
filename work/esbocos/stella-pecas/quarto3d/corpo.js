// O CORPO DA STELLA: um corpo so, com ossos. A cabeca quer (escolhe um lugar), o corpo vai (acha o caminho e anda), e nada e gravado.
import * as T from 'three';
import {GLTFLoader} from './lib/loaders/GLTFLoader.js';
import {VRMLoaderPlugin} from './lib/three-vrm.module.js';
const lim=(x,a,b)=>Math.min(b,Math.max(a,x)),volta=a=>Math.atan2(Math.sin(a),Math.cos(a)),liso=(a,b,x)=>{const u=lim((x-a)/(b-a),0,1);return u*u*(3-2*u)};
export async function mora({S,K,livre,LUGARES,camera,planta}){
  window.createImageBitmap=undefined;   // as pinturas dela abrem como imagem comum
  const L=new GLTFLoader();L.register(p=>new VRMLoaderPlugin(p));const g=await L.parseAsync(await(await fetch('corpo.bin')).arrayBuffer(),''),v=g.userData.vrm,rosto=[];
  v.scene.traverse(o=>{o.frustumCulled=false;if(o.isMesh){o.castShadow=true;o.receiveShadow=false}for(const m of [].concat(o.material||[]))if(/HAIR/.test(m.name)&&'ignoreVertexColor'in m){m.ignoreVertexColor=false;m.vertexColors=true;m.needsUpdate=true}if(o.morphTargetInfluences&&o.morphTargetInfluences.length)rosto.push(o)});
  S.add(v.scene);const H=v.humanoid,B=n=>H.getNormalizedBoneNode(n);
  // a lua e a estrela, do lado esquerdo dela
  {const q=new T.Group(),ouro=c=>new T.MeshBasicMaterial({color:c}),s=new T.Shape();s.absarc(0,0,.021,Math.PI*.30,Math.PI*1.86,false);s.absarc(.0095,.0045,.0165,Math.PI*1.80,Math.PI*.36,true);
   const e={depth:.004,bevelEnabled:true,bevelSize:.0012,bevelThickness:.0015,bevelSegments:2,curveSegments:20},t=new T.Shape();for(let i=0;i<10;i++){const r=i%2?.0045:.0105,a=Math.PI/2+i*Math.PI/5+.2;t[i?'lineTo':'moveTo'](.021+r*Math.cos(a),.008+r*Math.sin(a))}t.closePath();
   q.add(new T.Mesh(new T.ExtrudeGeometry(s,e),ouro(0xd9ad4e)));const m=new T.Mesh(new T.ExtrudeGeometry(t,e),ouro(0xe8c56a));m.position.z=.002;q.add(m);
   for(const c of [...q.children]){const k=new T.Mesh(c.geometry,new T.MeshBasicMaterial({color:0x4a3018,side:T.BackSide}));k.material.onBeforeCompile=z=>{z.vertexShader=z.vertexShader.replace('#include <begin_vertex>','vec3 transformed=position+normal*.0013;')};k.position.copy(c.position);q.add(k)}
   v.scene.updateMatrixWorld(true);const cab=[];v.scene.traverse(o=>{if(o.isSkinnedMesh&&/HAIR/.test([].concat(o.material)[0].name))cab.push(o)});const az=1.12,d=new T.Vector3(Math.sin(az),.12,Math.cos(az)).normalize(),a=new T.Vector3(0,1.1,0),h=new T.Raycaster(a.clone().addScaledVector(d,.6),d.clone().negate()).intersectObjects(cab,false)[0],P=h?h.point.addScaledVector(d,.009):a.clone().addScaledVector(d,.12);
   q.position.copy(P);q.lookAt(P.clone().add(d));q.rotateZ(-.1);H.getRawBoneNode('head').attach(q)}
  // a luz do quarto nela: a janela de um lado, o azul da noite no resto; a sombra cai no chao de verdade
  const sol=new T.DirectionalLight(0xfff1dc,2.1),noite=new T.AmbientLight(0xb9c2e2,1.25);sol.castShadow=true;sol.shadow.mapSize.set(1024,1024);Object.assign(sol.shadow.camera,{left:-1,right:1,top:1.2,bottom:-1.2,near:.1,far:8});sol.shadow.radius=5;S.add(sol,sol.target,noite);
  const piso=new T.Mesh(new T.PlaneGeometry(6,6),new T.ShadowMaterial({opacity:.55,color:0x05060c,depthWrite:false}));piso.rotation.x=-Math.PI/2;piso.position.y=.004;piso.receiveShadow=true;piso.renderOrder=1;S.add(piso);
  const pa=document.createElement('canvas');pa.width=pa.height=64;{const c=pa.getContext('2d'),r=c.createRadialGradient(32,32,2,32,32,32);r.addColorStop(0,'rgba(4,5,10,.75)');r.addColorStop(1,'rgba(4,5,10,0)');c.fillStyle=r;c.fillRect(0,0,64,64)}
  const pe=new T.Mesh(new T.PlaneGeometry(.42,.34),new T.MeshBasicMaterial({map:new T.CanvasTexture(pa),transparent:true,depthWrite:false}));pe.rotation.x=-Math.PI/2;pe.position.y=.005;pe.renderOrder=1.1;S.add(pe);
  // o caminho: uma grade do chao, a volta mais curta, e as curvas esticadas
  const G=.02,no=(i,j)=>i+','+j,reto=(a,b)=>{const n=Math.ceil(Math.hypot(b[0]-a[0],b[1]-a[1])/.01);for(let i=0;i<=n;i++)if(!livre(a[0]+(b[0]-a[0])*i/n,a[1]+(b[1]-a[1])*i/n))return false;return true};
  const perto=(x,z)=>{if(livre(x,z))return[x,z];let m=null,d=9;for(let i=5;i<70;i++)for(let j=-75;j<-28;j++){const a=i*G,b=j*G;if(livre(a,b)){const e=Math.hypot(a-x,b-z);if(e<d){d=e;m=[a,b]}}}return m};
  function caminho(a,b){
    if(reto(a,b))return[b];const s=[Math.round(a[0]/G),Math.round(a[1]/G)],f=[Math.round(b[0]/G),Math.round(b[1]/G)],D={[no(...s)]:0},de={},ab=[[0,s]],fim=no(...f);
    while(ab.length){let m=0;for(let i=1;i<ab.length;i++)if(ab[i][0]<ab[m][0])m=i;const[,[i,j]]=ab.splice(m,1)[0],c=no(i,j);if(c===fim)break;for(let p=-1;p<2;p++)for(let q=-1;q<2;q++)if(p||q){const x=i+p,y=j+q,k=no(x,y);if(k!==fim&&!livre(x*G,y*G))continue;const n=D[c]+Math.hypot(p,q);if(n<(D[k]??1e9)){D[k]=n;de[k]=[i,j];ab.push([n+Math.hypot(x-f[0],y-f[1]),[x,y]])}}}
    if(!de[fim])return[];let r=[b],c=de[fim];while(c){r.unshift([c[0]*G,c[1]*G]);c=de[no(...c)]}const o=[];let k=a,i=0;while(i<r.length){let u=i;for(let w=r.length-1;w>i;w--)if(reto(k,r[w])){u=w;break}k=r[u];o.push(k);i=u+1}return o}
  // o estado dela agora
  let x=1.0,z=-.95,yaw=-.9,vel=0,fase=0,rota=[],lugar=null,espera=1.5,aceno=0,toca=0,chama=0,olho=null,pisca=2,mp=0,ultimo='';const o3=new T.Vector3(),e=new T.Euler(),pos={};
  const vai=(p,l)=>{const q=perto(...p);if(!q)return;rota=caminho([x,z],q);lugar=l||null;aceno=0;olho=null};
  const escolhe=()=>{const n=Object.keys(LUGARES).filter(k=>k!==ultimo);const k=n[Math.random()*n.length|0];ultimo=k;vai(LUGARES[k].p,LUGARES[k]);espera=3.5+Math.random()*4.5};
  const osso=(n,rx,ry,rz,dt,r=9)=>{const a=pos[n]||(pos[n]=[rx,ry,rz]),k=1-Math.exp(-dt*r);a[0]+=(rx-a[0])*k;a[1]+=(ry-a[1])*k;a[2]+=(rz-a[2])*k;B(n)?.quaternion.setFromEuler(e.set(a[0],a[1],a[2],'XYZ'))};
  function vive(t,dt){
    // quer
    if(chama>0)chama-=dt;if(!rota.length&&vel<.02){espera-=dt;if(espera<=0&&chama<=0)escolhe()}
    // vai: vira antes de andar, freia antes de chegar
    let alvoYaw=yaw,quer=0;if(rota.length){const dx=rota[0][0]-x,dz=rota[0][1]-z,d=Math.hypot(dx,dz);let resta=d;for(let i=1;i<rota.length;i++)resta+=Math.hypot(rota[i][0]-rota[i-1][0],rota[i][1]-rota[i-1][1]);alvoYaw=Math.atan2(dx,dz);const f=Math.abs(volta(alvoYaw-yaw));quer=Math.min(.36,.10+resta*1.6)*liso(1.1,.25,f);if(d<(rota.length>1?.03:.012)){rota.shift();if(!rota.length)quer=0}}
    else if(lugar){const a=lugar.olha==='dono'?[camera.position.x/K,0,camera.position.z/K]:lugar.olha;alvoYaw=Math.atan2(a[0]-x,a[2]-z)}
    vel+=(quer-vel)*(1-Math.exp(-dt*6));const gira=lim(volta(alvoYaw-yaw)*5,-3.4,3.4);yaw+=gira*dt;if(rota.length){const dx=rota[0][0]-x,dz=rota[0][1]-z,d=Math.hypot(dx,dz)||1,p=Math.min(vel*dt,d);x+=dx/d*p;z+=dz/d*p}else vel*=Math.exp(-dt*12);
    const m=vel*K,an=liso(.05,.45,m),passinho=an<.3?liso(.5,2,Math.abs(gira))*.35:0,A=Math.max(an,passinho);fase+=dt*(m/.72+passinho*1.1)*6.283;const s=Math.sin(fase),c=Math.cos(fase),amp=.42*A,vento=Math.sin(t*1.7);
    // as pernas, os bracos e o tronco
    const coxa=q=>-amp*q,joelho=(q,w)=>A*(.12+.62*Math.max(0,w)**1.5);
    osso('leftUpperLeg',coxa(s),0,0,dt,30);osso('rightUpperLeg',coxa(-s),0,0,dt,30);osso('leftLowerLeg',joelho(s,c),0,0,dt,30);osso('rightLowerLeg',joelho(-s,-c),0,0,dt,30);
    osso('leftFoot',amp*s*.45-A*.12*Math.max(0,c),0,0,dt,30);osso('rightFoot',-amp*s*.45-A*.12*Math.max(0,-c),0,0,dt,30);
    const h=B('hips'),hy=h.userData.y??(h.userData.y=h.position.y);h.position.y=hy-.012*A+.012*A*Math.cos(2*fase)*-1;osso('hips',.02*A,.09*A*s,.025*A*c+(1-A)*.012*Math.sin(t*.45),dt,25);
    osso('spine',.02+.03*A,-.08*A*s,-.02*A*c,dt,20);osso('chest',.012*vento*(1-A*.5),-.06*A*s,0,dt,20);
    aceno=Math.max(0,aceno-dt);const ac=liso(0,.4,aceno);toca+=((lugar&&lugar.mao&&!rota.length&&vel<.03?1:0)-toca)*(1-Math.exp(-dt*2.5));const pega=toca*(1-ac)*(.85+.15*Math.sin(t*1.1));
    const D=B('rightUpperArm'),E=B('leftUpperArm'),baixa=1.24;
    const braco=(n,lado,sw,sobe,abre)=>{const a=pos[n]||(pos[n]=[0,0]);const k=1-Math.exp(-dt*9);a[0]+=(sw-a[0])*k;a[1]+=(abre-a[1])*k;n&&B(n).quaternion.setFromAxisAngle(new T.Vector3(1,0,0),a[0]).multiply(new T.Quaternion().setFromAxisAngle(new T.Vector3(0,0,1),lado*a[1]))};
    braco('leftUpperArm',-1,.45*A*s+.02*vento,0,baixa+.02*vento);braco('rightUpperArm',1,-.45*A*s-1.05*pega,0,(baixa+.02*vento)*(1-ac)+ac*-.35);
    osso('leftLowerArm',0,-.18-.25*A,0,dt);osso('rightLowerArm',0,(.18+.25*A+.25*pega)*(1-ac),ac*(-1.15+.38*Math.sin(t*9)),dt,16);osso('rightHand',0,0,ac*-.15*Math.sin(t*9+.6),dt,14);
    // para onde olha: a cabeca vai na frente, com limite de pescoco
    let ly=lim(gira*.12,-.5,.5),lp=.04;const alvo=lugar&&(rota.length===0||lugar.olha==='dono'&&rota.length<2)?lugar.olha:null;if(alvo){const a=alvo==='dono'?[camera.position.x/K,camera.position.y/K,camera.position.z/K]:alvo,dx=a[0]-x,dz=a[2]-z,d=Math.hypot(dx,dz);ly=lim(volta(Math.atan2(dx,dz)-yaw),-.9,.9);lp=lim(-Math.atan2(a[1]-.48,d),-.55,.6)}
    else if(!rota.length){ly=.28*Math.sin(t*.37)+.15*Math.sin(t*.91);lp=.05+.06*Math.sin(t*.53)}
    osso('neck',lp*.4,ly*.4,0,dt,4.5);osso('head',lp*.6,ly*.6,.05*Math.sin(t*.4)*(1-A)+ly*.06,dt,4.5);
    pisca-=dt;if(pisca<0)pisca=2.2+Math.random()*3.2;const pk=pisca<.16?Math.sin(Math.PI*pisca/.16):0;v.expressionManager.setValue('blink',pk);
    v.scene.position.set(x*K,0,z*K);v.scene.rotation.y=yaw;v.update(Math.max(dt,1e-4));mp+=((ac>.1||lugar&&lugar.olha==='dono'&&!rota.length?1:.5)-mp)*(1-Math.exp(-dt*4));for(const r of rosto){const i=r.morphTargetDictionary['Fcl_MTH_Fun']??32;r.morphTargetInfluences[i]=mp*.8}
    pe.position.x=x*K;pe.position.z=z*K;sol.target.position.set(x*K,.5,z*K);sol.position.set(x*K+2.2,3.0,z*K+.55);
    const nl=liso(.34,.10,Math.hypot((x-1.10)*.8,z+1.0));sol.intensity=1.9+.8*nl;
    planta.rotation.z=0;
  }
  const api={vive,onde:()=>({x,z}),ir:(a,b)=>{vai([a,b]);espera=5},chamar(){vai(LUGARES.dono.p,LUGARES.dono);chama=9;espera=4;const w=()=>{if(lugar===LUGARES.dono){if(!rota.length&&vel<.04)aceno=2.8;else setTimeout(w,120)}};w()},v,sol,noite,poe(a,b,c){x=a;z=b;yaw=c;rota=[];vel=0}};
  for(let i=0;i<40;i++)vive(i/60,1/60);espera=1.2;return api;
}
