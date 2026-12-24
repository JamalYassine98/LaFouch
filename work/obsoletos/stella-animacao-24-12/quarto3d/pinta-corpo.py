import struct,json,io,numpy as np
from PIL import Image,ImageDraw,ImageFilter
b=open(sys.argv[1],'rb').read(); n=struct.unpack('<I',b[12:16])[0]
j=json.loads(b[20:20+n]); B=bytearray(b[28+n:28+n+struct.unpack('<I',b[20+n:24+n])[0]])
T=lambda i:np.asarray(Image.open(f'tex/{i}.png').convert('RGBA')).astype(np.float32)
hexa=lambda h:np.array([int(h[k:k+2],16) for k in(0,2,4)],np.float32)
def lum(a): return a[...,:3]@np.array([.3,.59,.11],np.float32)
def ramp(l,stops):   # l 0..1 -> cores
    xs=[s[0] for s in stops]; cs=np.array([hexa(s[1]) for s in stops])
    return np.stack([np.interp(l,xs,cs[:,k]) for k in range(3)],-1)
novo={}
def poe(i,a): novo[i]=Image.fromarray(np.clip(a,0,255).astype(np.uint8))
# iris desenhada: elipse em cada metade, cinza-violeta, escura em cima, clara embaixo
a=T(3);H,W=a.shape[:2];yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
al=a[...,3]
o=np.zeros_like(a)
for m0,m1 in((0,W//2),(W//2,W)):
    ys,xs=np.where(al[:,m0:m1]>128);xs=xs+m0
    cx,cy=(xs.min()+xs.max())/2,(ys.min()+ys.max())/2;rx,ry=(xs.max()-xs.min())/2,(ys.max()-ys.min())/2
    print('iris',cx,cy,rx,ry)
    u=(xx-cx)/rx;v=(yy-cy)/ry;r=np.hypot(u,v)
    c=ramp((v+1)/2,[(0,'453f50'),(.3,'625c72'),(.55,'938fa9'),(.8,'c3bfd3'),(1,'dbd7e4')])
    raio=.5+.5*np.sin(np.arctan2(v,u)*46+3*np.sin(np.arctan2(v,u)*7)); c*= (1-.10*raio*np.clip((r-.35)*3,0,1))[...,None]
    s=lambda e0,e1,x:np.clip((x-e0)/(e1-e0),0,1)
    p=1-s(.30,.40,np.hypot(u,(v+.02)*.95)); c=c*(1-p[...,None])+hexa('2c2738')*p[...,None]
    e=s(.84,.93,r); c=c*(1-e[...,None])+hexa('352e3f')*e[...,None]
    cr=np.exp(-((u/.5)**2+((v-.62)/.2)**2)); c=c+(hexa('eeeafa')-c)*(.55*cr)[...,None]
    k=1-s(.96,1.0,r); reg=(xx>=m0)&(xx<m1)
    o[reg]=np.dstack([c,k*255])[reg]
poe(3,o)
# brilho: dois pontos brancos, sem o dourado
o=np.zeros_like(o)
sup=4;I=Image.new('L',(W*sup//2,H*sup//2),0);d=ImageDraw.Draw(I);q=sup//2
a4=T(4)
for m0,m1 in((0,W//2),(W//2,W)):
    ys,xs=np.where(al[:,m0:m1]>128);xs=xs+m0;cx,cy=(xs.min()+xs.max())/2,(ys.min()+ys.max())/2;rx,ry=(xs.max()-xs.min())/2,(ys.max()-ys.min())/2
    for (u,v,s) in((-.33,-.40,.25),(.36,.36,.11)):
        d.ellipse([q*(cx+(u-s)*rx),q*(cy+(v-s)*ry),q*(cx+(u+s)*rx),q*(cy+(v+s)*ry)],fill=245)
o[...,:3]=255;o[...,3]=np.asarray(I.resize((W,H),Image.LANCZOS));poe(4,o)
# sobrancelha, cilios, linha do olho
for i,cor,f in((8,'8d8086',1),(10,'4a3a3f',1)):
    a=T(i);a[...,:3]=hexa(cor)*(0.8+.4*(lum(a)/255))[...,None];poe(i,a)
a=T(9);l=lum(a);a[...,3]*=(l<110);a[...,:3]=hexa('4a3a3f');a[...,3]*=.6;poe(9,a)
a=T(7);l=lum(a)/255;a[...,:3]=ramp(l,[(0,'8f8796'),(.6,'b9b2bf'),(.97,'fbf8fa'),(1,'fdfbfc')]);poe(7,a)
# rosto: sem ponto no nariz, bochecha, boca
a=T(5);S=1024;yy,xx=np.mgrid[0:S,0:S].astype(np.float32)
base=np.median(a[600:760,440:480].reshape(-1,4),0)[:3];print('pele',base)
def cobre(cx,cy,rx,ry):
    g=np.clip(1.6-1.6*np.hypot((xx-cx)/rx,(yy-cy)/ry),0,1)[...,None];a[...,:3]=a[...,:3]*(1-g)+base*g
cobre(512,640,60,60)
for x in(330,695):cobre(x,600,110,90)
a[...,:3]*=np.array([1.0,.985,.965])
for x in(300,724):
    g=np.exp(-(((xx-x)/62)**2+((yy-668)/50)**2))[...,None]*.34;a[...,:3]=a[...,:3]*(1-g)+hexa('f39a90')*g
I=Image.new('L',(S*2,S*2),0);d=ImageDraw.Draw(I);d.ellipse([1016,1290,1030,1298],fill=150)
I=np.asarray(I.resize((S,S),Image.LANCZOS)).astype(np.float32)[...,None]/255;a[...,:3]=a[...,:3]*(1-I)+hexa('d98d7c')*I
poe(5,a)
# saia azul-marinho
a=T(13);l=lum(a)/255
r0,r1=int(.88*512),int(.965*512)
fx=l[int(.82*512):int(.87*512)].mean(0);l[r0:r1]=fx
l=np.clip((l-.45)/.5,0,1);a[...,:3]=ramp(l,[(0,'161b30'),(.5,'2b3452'),(1,'46517a')]);poe(13,a)
# blusa creme
a=T(14);l=lum(a)/255;l=np.clip((l-.8)/.2,0,1);a[...,:3]=ramp(l,[(0,'c9b8a4'),(.5,'eadfce'),(1,'fbf4e8')])
poe(14,a)
# cabelo prata (o rosa vem pelos vertices)
a=T(18);l=lum(a);L=(l-l.min())/(l.max()-l.min())
fio=l-np.asarray(Image.fromarray(l).filter(ImageFilter.GaussianBlur(14))) if False else l-np.array(Image.fromarray(l.astype(np.uint8)).filter(ImageFilter.GaussianBlur(14)),np.float32)
L=np.clip(.62+.25*(L-.5)+fio/45,0,1);a[...,:3]=ramp(L,[(0,'b3acac'),(.4,'dad4d3'),(.7,'f1ecea'),(1,'fffdfb')]);poe(18,a)
a=T(15);a[...,:3]=ramp(np.clip(.35+(lum(a)-lum(a)[a[...,3]>200].mean())/60,0,1),[(0,'a59e9f'),(.4,'ccc6c5'),(1,'eee8e6')]);poe(15,a)
im=io.BytesIO
def junta(d):
    while len(B)%4:B.append(0)
    of=len(B);B.extend(d);j['bufferViews'].append({'buffer':0,'byteOffset':of,'byteLength':len(d)});return len(j['bufferViews'])-1
for i,I in novo.items():
    f=im();I.save(f,'PNG');j['images'][i]['bufferView']=junta(f.getvalue());j['images'][i]['mimeType']='image/png';I.save(f'tex/n{i}.png')
# rosa nas pontas, pela altura do cabelo
def pos(ai):
    A=j['accessors'][ai];v=j['bufferViews'][A['bufferView']];st=v.get('byteStride',12);of=v.get('byteOffset',0)+A.get('byteOffset',0)
    return np.ndarray((A['count'],3),'<f4',bytes(B),of,(st,4)).copy()
for m in j['meshes']:
    p=pos(m['primitives'][0]['attributes']['POSITION']);print(m['name'],p.min(0),p.max(0))
    if 'Hair' in m['name']:
        y=p[:,1];t0,t1=y.max(),y.min();f=(t0-y)/(t0-t1);f=f+.03*np.sin(p[:,0]*90)+.02*np.sin(p[:,2]*70)
        t=np.clip((f-.60)/.26,0,1);t=t*t*(3-2*t)
        c=(1-t)[:,None]*np.array([1,1,1])+t[:,None]*np.array([.93,.40,.53]) # linear
        c=c.astype('<f4');bv=junta(c.tobytes());j['accessors'].append({'bufferView':bv,'componentType':5126,'count':len(c),'type':'VEC3'})
        for q in m['primitives']:q['attributes']['COLOR_0']=len(j['accessors'])-1
# manga: solta no antebraco e junta no punho (os bracos estao abertos na horizontal)
def grava(ai,p):
    A=j['accessors'][ai];v=j['bufferViews'][A['bufferView']];of=v.get('byteOffset',0)+A.get('byteOffset',0);st=v.get('byteStride',12)
    np.ndarray((A['count'],3),'<f4',B,of,(st,4))[:]=p
for m in j['meshes']:
    if 'Body' not in m['name']:continue
    q=[q for q in m['primitives'] if 'Tops' in j['materials'][q['material']]['name']][0]
    A=j['accessors'][q['indices']];v=j['bufferViews'][A['bufferView']]
    ix=np.unique(np.frombuffer(bytes(B),{5125:'<u4',5123:'<u2'}[A['componentType']],A['count'],v.get('byteOffset',0)+A.get('byteOffset',0)))
    p=pos(q['attributes']['POSITION']);ax=np.abs(p[:,0]);xm=ax[ix].max();print('manga ate',xm)
    corpo=[r for r in m['primitives'] if 'Body_00_SKIN' in j['materials'][r['material']]['name']][0]
    for s in(-1,1):
        k=ix[(p[ix,0]*s>xm-.17)];x=ax[k];u=(x-(xm-.17))/.17
        fim=k[x>xm-.01];c0=p[fim,1:].mean(0);ini=k[u<.12];c1=p[ini,1:].mean(0);c=c1+(c0-c1)*u[:,None]
        R0=np.linalg.norm(p[fim,1:]-c0,axis=1).mean();R1=np.linalg.norm(p[ini,1:]-c1,axis=1).mean();print('raios',R0,R1)
        f=np.interp(u,[0,.35,.68,.80,.86,1],[1,1.02,.92,.60,.56,.58]);p[k,1:]=c+(p[k,1:]-c)*f[:,None]
    # peito reto, de crianca: a frente da blusa cai lisa da gola ate a cintura
    ym=p[ix,1].min();print('cintura',ym);t=ix[(ax[ix]<.12)&(p[ix,2]>0)&(p[ix,1]<.90)&(p[ix,1]>ym+.02)];y=p[t,1]
    top=p[ix[(ax[ix]<.03)&(p[ix,1]>.88)&(p[ix,1]<.92)],2].max();bx=p[ix[(ax[ix]<.03)&(p[ix,1]<ym+.05)&(p[ix,2]>0)],2].max();print('frente',top,bx,p[t,2].max())
    lim=(bx+(top-bx)*(y-ym)/(.90-ym)+.012)*np.sqrt(np.clip(1-(p[t,0]/.13)**2,.15,1));z=p[t,2];p[t,2]=np.where(z>lim,lim+(z-lim)*.45,z)
    grava(q['attributes']['POSITION'],p)
    qs=corpo;ps=pos(qs['attributes']['POSITION']);Aq=j['accessors'][qs['indices']];vq=j['bufferViews'][Aq['bufferView']]
    iq=np.unique(np.frombuffer(bytes(B),{5125:'<u4',5123:'<u2'}[Aq['componentType']],Aq['count'],vq.get('byteOffset',0)+Aq.get('byteOffset',0)))
    k=iq[(np.abs(ps[iq,0])<.13)&(ps[iq,1]<.92)&(ps[iq,1]>.6)&(ps[iq,2]>0)];ps[k,2]*=.6;grava(qs['attributes']['POSITION'],ps)
for m in j['materials']:
    e=m['extensions']['VRMC_materials_mtoon'];nm=m['name']
    e['outlineColorFactor']=[.09,.055,.06]
    if 'HAIR' in nm: e['outlineWidthMode']='worldCoordinates';e['outlineColorFactor']=[.13,.10,.13];e['shadeColorFactor']=[.56,.52,.57]
    if e.get('outlineWidthMode')!='none': e['outlineWidthFactor']=.0011
    if 'Tops' in nm:e['shadeColorFactor']=[.66,.56,.50]
    if 'Bottoms' in nm:e['shadeColorFactor']=[.40,.40,.52]
    if 'SKIN' in nm:e['shadeColorFactor']=[.86,.60,.56]
    print(nm,{k:e.get(k) for k in('shadingShiftFactor','shadingToonyFactor','giEqualizationFactor')})
for m in j['meshes']: m['primitives']=[q for q in m['primitives'] if 'Tie' not in j['materials'][q['material']]['name']]
# tira o que nao se usa (mapas de relevo e a miniatura) e refaz o arquivo enxuto
for m in j['materials']:m.pop('normalTexture',None)
p1=io.BytesIO();Image.new('RGB',(4,4),(128,128,255)).save(p1,'PNG');bv=junta(p1.getvalue())
for i in(2,6,12,16,20,21):j['images'][i]['bufferView']=bv;j['images'][i]['mimeType']='image/png'
us=set(I['bufferView'] for I in j['images'])|set(A['bufferView'] for A in j['accessors'] if 'bufferView' in A)
N=bytearray();mp={}
for i in sorted(us):
    v=j['bufferViews'][i]
    while len(N)%4:N.append(0)
    o=v.get('byteOffset',0);mp[i]=len(mp);v2=dict(v);v2['byteOffset']=len(N);N+=B[o:o+v['byteLength']];j['bufferViews'][i]=v2
j['bufferViews']=[j['bufferViews'][i] for i in sorted(us)]
for I in j['images']:I['bufferView']=mp[I['bufferView']]
for A in j['accessors']:
    if 'bufferView' in A:A['bufferView']=mp[A['bufferView']]
B=N
j['buffers'][0]['byteLength']=len(B)
while len(B)%4:B.append(0)
J=json.dumps(j).encode();J+=b' '*(-len(J)%4)
open('stella.vrm','wb').write(struct.pack('<4sII',b'glTF',2,28+len(J)+len(B))+struct.pack('<I4s',len(J),b'JSON')+J+struct.pack('<I4s',len(B),b'BIN\0')+B)
print(28+len(J)+len(B))
