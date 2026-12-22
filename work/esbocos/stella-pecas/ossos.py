"""A STELLA COM OSSOS (dono 22/12 04:25: "parece um conjunto de PNG onde o braco estica"; 04:26: "existem FERRAMENTAS que permitem animar").
Aqui se monta o arquivo do OpenBone (MIT, github.com/UXCentury/open-bone): as pinturas do Flow viram malha, a malha segue os ossos e o cabelo tem fisica.
TODAS AS PARTES SAO DA MESMA PINTURA (dono 04:50: "por que nao pede ao flow todas as partes?"): desenhos/corpo/ela-grande.png e desenhos/corpo/partes/.
NENHUMA FIGURA E TROCADA: a mao e uma so; o pulso curva a pele, o indicador dobra nas duas juntas dele e o lapis rola entre o indicador e o polegar.
   python3 ossos.py saida.obone      (depois: pnpm -s cli export saida.obone --format mp4 ...)"""
import cv2,numpy as np,math,json,base64,sys,os
import mesa as V,mao as M,quarto as QT,aro as I
from comum import *
FPS=30; CX,CY=922.,900.; AX,AY,AW,AH=2,0,1600,900   # a origem do esqueleto e o pedaco do quarto que se ve (pontos do quarto)
_v,_r=QT.LAPIS['vermelho'],QT.LAPIS['roxo']; QT.LAPIS['vermelho'],QT.LAPIS['roxo']=(*_v[:2],*_r[2:]),(*_r[:2],*_v[2:])   # o vermelho mora do lado dela: no lado de la, a palma atravessava o copo
QT.LAPIS['marrom']=(*QT.LAPIS['marrom'][:2],(950.9,554.),-.02,*QT.LAPIS['marrom'][4:])   # o vao livre entre o verde e o amarelo
rad=math.radians; from corpos import COPO,BOCA   # o corpo de cada coisa do quarto mora em corpos.py
# ---------------------------------------------------------------- o documento
IMG=[]; BONES=[]; SLOTS=[]; ANEXOS={}; FIS=[]; TL=[]; W={}
def imagem(nome,cor,a=None):
    c=cor.clip(0,255).astype(np.uint8); ok,b=cv2.imencode('.webp',c if a is None else np.dstack([c,(a.clip(0,1)*255+.5).astype(np.uint8)]),[cv2.IMWRITE_WEBP_QUALITY,92]); IMG.append(dict(id='i-'+nome,name=nome,src='data:image/webp;base64,'+base64.b64encode(b).decode(),width=c.shape[1],height=c.shape[0])); return 'i-'+nome
def osso(nome,pai,x,y,r=0.,comp=0.):
    """(x,y) no quarto e r em graus na tela (para baixo = positivo)"""
    W[nome]=(x,y,r); px,py,pr=W[pai] if pai else (CX,CY,0.); c,s=math.cos(rad(pr)),math.sin(rad(pr)); dx,dy=x-px,y-py
    BONES.append(dict(id=nome,name=nome,parent=pai,length=comp,x=dx*c+dy*s,y=-(-dx*s+dy*c),rotation=-(r-pr),scaleX=1,scaleY=1,shearX=0,shearY=0,inherit='normal'))
def no_osso(b,x,y): bx,by,r=W[b]; c,s=math.cos(rad(r)),math.sin(rad(r)); dx,dy=x-bx,y-by; return dx*c+dy*s,-(-dx*s+dy*c)
def slot(nome,b,anexo,cor='#ffffff'): SLOTS.append(dict(id='s-'+nome,name=nome,bone=b,color=cor,attachment=anexo['name'],blend='normal')); ANEXOS['s-'+nome]={anexo['name']:anexo}
def quadro_(nome,img,b,x,y,w,h,r=0.):   # uma imagem presa num osso; (x,y) = o centro, no quarto
    X,Y=no_osso(b,x,y); return dict(type='region',name=nome,image=img,x=X,y=Y,rotation=-(r-W[b][2]),scaleX=1,scaleY=1,width=w,height=h,color='#ffffff')
def malha(nome,img,x,y,w,h,nx,ny,pesos):
    """grade nx por ny sobre a imagem; pesos(X,Y) -> {osso: peso}, com X,Y no quarto"""
    borda=[(i,0) for i in range(nx)]+[(nx,j) for j in range(ny)]+[(i,ny) for i in range(nx,0,-1)]+[(0,j) for j in range(ny,0,-1)]; pts=borda+[(i,j) for j in range(1,ny) for i in range(1,nx)]; ix={p:q for q,p in enumerate(pts)}
    uv=np.array([(i/nx,j/ny) for i,j in pts]); P=uv*[w,h]+[x,y]; tri=[q for j in range(ny) for i in range(nx) for q in(ix[i,j],ix[i,j+1],ix[i+1,j],ix[i+1,j],ix[i,j+1],ix[i+1,j+1])]; pw=pesos(P[:,0],P[:,1]); ps=[]
    for q,(X,Y) in enumerate(P):
        v=[(b,float(np.broadcast_to(z,len(P))[q])) for b,z in pw.items()]; v=[z for z in v if z[1]>.004]; s=sum(z[1] for z in v); ps.append([dict(zip('bone x y weight'.split(),(b,*map(lambda k_:round(float(k_),4),no_osso(b,X,Y)),round(z/s,5)))) for b,z in v])
    return dict(type='mesh',name=nome,image=img,uvs=[round(float(q),5) for q in uv.ravel()],triangles=tri,vertices=[round(float(q),4) for X,Y in P for q in(X-CX,CY-Y)],weights=ps,hull=len(borda),color='#ffffff')
# ---------------------------------------------------------------- os ossos (pintura da mao: 10 pontos = 1 do quarto)
mp=lambda x,y:(M.OR[0]+x/10,M.OR[1]+y/10); PULSO=mp(750,556)
PINCA_=np.array(mp(424,546)); PIP,DIP=(425,408),(365,468)
K_=900/330.; R=lambda px,py:(710+px/K_,505+py/K_)   # um ponto da pintura grande dela, no quarto
osso('raiz',None,CX,CY); osso('tronco','raiz',*R(860,800),-97,145); osso('cabeca','tronco',*R(775,400),-90,95)
CAB_X={'frente':[(655,285),(655,335),(652,385),(645,440)],'nuca':[(708,330),(700,385),(675,430),(640,475)],'a':[(745,300),(738,410),(738,510),(760,625)],'b':[(850,310),(850,430),(850,545),(870,655)],'c':[(935,300),(968,400),(978,495),(985,590)]}
for n,q in CAB_X.items():
    for i in range(3): (x0,y0),(x1,y1)=q[i],q[i+1]; osso(f'cabelo-{n}{i+1}',f'cabelo-{n}{i}' if i else 'cabeca',*R(x0,y0),math.degrees(math.atan2(y1-y0,x1-x0)),math.hypot(x1-x0,y1-y0)/K_)
osso('aro','cabeca',*R(770,70),-90,20); osso('cabeca-b','cabeca',*R(775,400),90,20)   # a mesma cabeca, virada para baixo como as mechas: assim a malha se dobra sem torcer
MX=lambda px,py:(mp(800,551)[0]+(px-568)/K_,mp(800,551)[1]+(py-455)/K_)   # a manga encosta na mao pelo punho
COTO,OMB=np.array(MX(815,500)),np.array(MX(962,335)); FBR=float(np.hypot(*(COTO-PULSO))); UBR=float(np.hypot(*(OMB-COTO))); A0,B0=[math.atan2(*(q-p)[::-1]) for p,q in((np.array(PULSO),COTO),(COTO,OMB))]
OMBRO=np.array(R(925,455)); QUADRIL=np.array(R(860,800))
for s in('','sombra-'):
    osso(s+'pulso','raiz',*PULSO); osso(s+'antebraco',s+'pulso',*PULSO,math.degrees(A0),FBR); osso(s+'mao',s+'pulso',*PULSO,180,40)
osso('braco','antebraco',*COTO,math.degrees(B0),UBR)
DEDOS={'medio':((445,560),(434,606),(427,640)),'anelar':((490,565),(496,612),(500,652)),'minimo':((530,560),(540,606),(546,642))}   # no, meio, ponta
osso('polegar','mao',*mp(590,515),175,10); osso('polegar-2','polegar',*mp(492,524),172,8)
for n,(a_,m_,b_) in DEDOS.items(): osso(n,'mao',*mp(*a_),90,4.5); osso(n+'-2',n,*mp(*m_),90,4)
osso('indicador-0','mao',*mp(548,392),172,12)
osso('indicador-1','indicador-0',*mp(*PIP),135,8.5); osso('indicador-2','indicador-1',*mp(*DIP),140,8.5); LAP=('marrom','vermelho'); LUGAR={n:np.array(QT.LAPIS[n][2])+COPO for n in QT.LAPIS}; COMPR=61.8; OUTROS=('laranja','verde','amarelo','turquesa','roxo'); PE={n:LUGAR[n]+COMPR*np.array([math.sin(QT.LAPIS[n][3]),math.cos(QT.LAPIS[n][3])]) for n in QT.LAPIS}
for n in OUTROS: osso('pe-'+n,'raiz',*PE[n],-90-math.degrees(QT.LAPIS[n][3]),COMPR)
for n in LAP: osso('lapis-'+n,'raiz',*LUGAR[n],90-math.degrees(QT.LAPIS[n][3]),60)
# ---------------------------------------------------------------- as pecas
PT='desenhos/corpo/'; GR=cv2.imread(PT+'ela-grande.png').astype(f32)
def tira_verde(i):   # um recorte so, para todas as partes: tira do pixel a parcela de verde e devolve a cor que era dele
    i=i.astype(f32); rb=np.maximum(i[...,0],i[...,2]); a=1-np.clip((i[...,1]-rb-6)/236,0,1); c=(i-(1-a[...,None])*np.array([0,250,0],f32))/np.maximum(a,.15)[...,None]; c=c.clip(0,255); bz=bl(cv2.dilate((a<.985).astype(f32),k(2)),1.); c[...,1]=np.minimum(c[...,1],np.maximum(c[...,0],c[...,2])*.97+1); c[...,1]=c[...,1]*(1-bz)+np.minimum(c[...,1],.42*c[...,0]+.55*c[...,2])*bz; a=sm(.30,.92,a).astype(f32); g=cv2.dilate(a,k(3)); dentro=(a>.55).astype(f32); m=bl(dentro,1.6); fora=bl(c*dentro[...,None],1.6)/np.maximum(m,.004)[...,None]; q=sm(.2,.75,a)[...,None]; return (c*q+fora*(1-q)).clip(0,255).astype(f32),a
parte=lambda n:tira_verde(cv2.imread(PT+f'partes/{n}.png'))
(cc,ac),(cq,aq),(ce,ae),(cd,ad)=[parte(n) for n in('cabelo','corpo','braco-esquerdo','braco-direito')]; po=lambda p:cv2.fillPoly(np.zeros((900,1600),np.uint8),[np.int32(p)],1).astype(f32)
CAD=bl(po([(782,900),(812,800),(838,728),(862,704),(958,668),(1050,624),(1112,572),(1130,567),(1144,584),(1137,640),(1112,750),(1072,900)]),.8)
visto=lambda *c:1-bl(cv2.dilate(np.maximum.reduce(c),k(4)),1.5)[...,None]   # onde a pintura grande mostra a parte, a cor e a dela mesma
miolo=lambda a:bl(cv2.erode((a>.9).astype(f32),k(3)),1.2)[...,None]; yq,xq=np.mgrid[0:900,0:1600]
v_=miolo(ac); cc=cc*(1-v_)+GR*v_; v_=visto(ac)*miolo(ae); ce=ce*(1-v_)+GR*v_; onde_ve=bl((((xq<664)&(yq<372))|((xq>670)&(xq<706)&(yq>272)&(yq<352))).astype(f32),2)[...,None]; v_=visto(ac,ae,CAD)*miolo(aq)*onde_ve; cq=cq*(1-v_)+GR*v_
# o quarto: o de sempre, com o pedaco da mesa em tamanho grande
SA=cv2.imread(PT+'partes/quarto-sem-ela.png').astype(f32); pg=bl(po([(352,452),(515,372),(690,494),(515,585)]),2)[...,None]; SA=SA*(1-pg)+cv2.morphologyEx(SA,cv2.MORPH_CLOSE,k(7))*pg
f=V.monta({'cadeira':(0,0,0),'lapis':(0,0,0),'copo':(0,0,0),'planta':(0,0,0),'plantinha':(0,0,0)},0.,0.)
for n in('planta','plantinha'): p=QT.P[n]; h_,w_=p['a'].shape; y_,x_=max(p['y'],0),p['x']; g=f[y_:p['y']+h_,x_:x_+w_]; g*=p['s'][y_-p['y']:y_-p['y']+g.shape[0],:g.shape[1]]
V.poe_(f,V.P_['sentada']); Z3=2; fundo=cv2.resize(f[AY:AY+AH,AX:AX+AW],None,fx=Z3,fy=Z3,interpolation=cv2.INTER_LANCZOS4)
def no_fundo(i,b=cv2.BORDER_CONSTANT): e=Z3/K_; return cv2.warpAffine(i.astype(f32),np.float32([[e,0,(710-AX)*Z3],[0,e,(505-AY)*Z3]]),(AW*Z3,AH*Z3),flags=cv2.INTER_LINEAR,borderMode=b)
ma=np.zeros((900,1600),f32); ma[34:,34:]=1; ma=bl(ma,12); desce=1-sm(790,858,np.mgrid[0:900,0:1600][0]).astype(f32); ma=ma*desce; aq=aq*desce*(1-CAD*sm(778,790,yq)).astype(f32); CAD=CAD*desce; m3=no_fundo(ma)[...,None]; so_=np.clip(1-GR.mean(2)/np.maximum(SA.mean(2),1),0,.6)*bl(po([(430,640),(540,500),(720,480),(760,600),(690,730),(480,770)]),6)*(1-cv2.dilate(np.maximum(ae,aq),k(1))); SA=SA*(1-bl(np.maximum(so_,cv2.dilate(so_,k(5))*cv2.dilate(ae,k(3))),2.5)[...,None]); fundo=fundo*(1-m3)+no_fundo(SA,cv2.BORDER_REPLICATE)*m3
c_=QT._c; hc,wc_=c_['a'].shape; X3,Y3=(c_['x']+COPO[0]-AX)*Z3,(c_['y']+COPO[1]-AY)*Z3; e3=lambda i:cv2.resize(i,(wc_*Z3,hc*Z3),interpolation=cv2.INTER_CUBIC); g=fundo[Y3:Y3+hc*Z3,X3:X3+wc_*Z3]; a_=e3(c_['a']).clip(0,1)[...,None]; g[:]=g*e3(c_['s'])*(1-a_)+e3(c_['cor'])*a_
slot('quarto','raiz',quadro_('quarto',imagem('quarto',fundo),'raiz',AX+AW/2,AY+AH/2,AW,AH))
# O QUARTO VIVO: a planta balanca, as estrelas piscam, a luz da janela respira e a poeira flutua nela (particulas do proprio OpenBone)
VIDA=[]; soma_=lambda nome,img,x,y,w,h,b='raiz',cor='#ffffff00':(slot(nome,b,quadro_(nome,img,b,x,y,w,h),cor),SLOTS[-1].update(blend='additive'))
def verde(n,topo,base,meio):
    p=QT.P[n]; h_,w_=p['a'].shape; X,Y=p['x'],p['y']; e2=lambda i:cv2.resize(i,None,fx=2,fy=2,interpolation=cv2.INTER_CUBIC); hb=(base-topo)/2
    osso(n+'-1','raiz',X+meio,Y+base,-90,hb); osso(n+'-2',n+'-1',X+meio,Y+base-hb,-90,hb); osso(n+'-e',n+'-1',X+meio,Y+base-hb*.7,-165,w_*.4); osso(n+'-d',n+'-1',X+meio,Y+base-hb*.7,-15,w_*.4)
    def pesos(x,y): u=1-sm(topo+hb*1.1,base+4,y-Y); c=1-sm(topo+hb*.2,topo+hb*1.2,y-Y); l=(1-c)*u; e=l*sm(0,w_*.42,X+meio-x); d=l*sm(0,w_*.42,x-X-meio); return {'raiz':1-u,n+'-2':u*c,n+'-e':e,n+'-d':d,n+'-1':np.clip(u-u*c-e-d,0,1)}
    slot(n,'raiz',malha(n,imagem(n,e2(p['cor']),e2(p['a'])),X,Y,w_,h_,16,22,pesos))
verde('planta',8,176,113); verde('plantinha',6,62,70)
yq,xq=np.mgrid[0:900,0:1600].astype(f32); feixe=np.exp(-(((xq-1235)*.80-(yq-60)*.60+130)/70)**2)*sm(90,230,yq)*(1-sm(470,640,yq))*(1-sm(1230,1300,xq)); cx0,cy0,cx1,cy1=900,80,1310,650; soma_('feixe',imagem('feixe',np.zeros((285,205,3),f32)+[150,205,240],cv2.resize(feixe[cy0:cy1,cx0:cx1],(205,285))*.5),2+(cx0+cx1)/2,(cy0+cy1)/2,410,570)
qd_=GQ=V.o[45:605,205:975].astype(f32); br=np.clip((GQ[...,0]-GQ[...,2]-62)/90,0,1)*(GQ[...,0]>120); br=np.clip(bl(br.astype(f32),1.5)+.55*bl(br.astype(f32),9),0,1); soma_('quadro-luz',imagem('quadro-luz',np.zeros((*br.shape,3),f32)+[235,185,90],br*.8),2+205+385,45+280,770,560)
g_=np.hypot(*np.mgrid[-16:17,-16:17]); br=np.clip(np.exp(-(g_/2.6)**2)+.35*np.exp(-(g_/7)**2),0,1).astype(f32); cz=np.minimum(1,sm(16,9,np.zeros(1))) if 0 else 1; im_e=imagem('estrela',np.zeros((33,33,3),f32)+[255,238,225],br*(g_<15.5)); EST=sorted(V.Q.EST,key=lambda e:-float(V.o[e[1]-1:e[1]+2,e[0]-1:e[0]+2].mean()))[:34]
for i,(x,y,fa,kk) in enumerate(EST): soma_(f'estrela-{i}',im_e,x+2,y,9+5*(i%4==0),9+5*(i%4==0)); VIDA.append((f'estrela-{i}',fa,.55+.16*kk,.75 if i%4==0 else .5))
cad_=np.exp(-((np.mgrid[0:9,0:80][0]-4)/1.3)**2)*np.linspace(0,1,80)**1.6; osso('cadente','raiz',1536,36); soma_('cadente',imagem('cadente',np.zeros((9,80,3),f32)+[255,240,225],cad_.astype(f32)),1536,36,36,4,'cadente'); ANEXOS['s-cadente']['cadente']['rotation']=-152
osso('poeira','raiz',1122,330,0); slot('poeira','poeira',dict(type='particles',name='poeira',emitting=True,rate=9,bursts=[],maxParticles=110,duration=1,loop=True,prewarm=True,shape='box',x=0,y=0,rotation=-143,angle=40,radius=10,width=105,height=420,space='world',lifetime=[6,11],speed=[2,8],gravity=.4,drag=0,startSize=[1.1,2.2],endSize=[.9,1.8],startRotation=[0,0],endRotation=[0,0],angularVelocity=[0,0],colors=[dict(t=0,color='#ffe9c000'),dict(t=.25,color='#ffe9c0b0'),dict(t=.7,color='#ffe2b080'),dict(t=1,color='#ffe2b000')],blend='additive',look='circle',stretch=.05,seed=7))
# a tinta: nasce onde a ponta passou
WA,WB=V.PAL[-2],V.PAL[-1]; TA,TB=(.10,.10+WA[1]-WA[0]),(.86,.86+WB[1]-WB[0]); LENTO=1.24; REAL=lambda x:x if x<1.42 else 1.42+(x-1.42)*LENTO if x<7.46 else x+6.04*(LENTO-1); TC=(REAL(7.46),REAL(7.46)+2.1); GT=5; bx,by,bw,bh=832,630,140,95; NT=24
def tinta(t):
    a=np.zeros((bh*GT,bw*GT),np.uint8); c=np.zeros_like(a); L=lambda im,p,es:cv2.polylines(im,[np.int32((np.array(p)-[bx,by])*GT*16)],False,255,es,cv2.LINE_AA,4); q=[(lv,x,y,1.) for lv,p_ in V.FEITAS for x,y in p_]+[(p[2],p[3],p[4],1.) for p in V.PAL[:-2]]+[(p[2],p[3],p[4],float(np.clip((t-z[0])/(z[1]-z[0]),0,1))) for p,z in((WA,TA),(WB,TB))]
    for lv,x,y,e in q:
        if e>0: L(a,[V.nat(V.risco(lv,z)) for z in np.arange(x,x+(y-x)*e+.002,.003)],3)
    e=np.clip((t-TC[0])/(TC[1]-TC[0]),0,1)
    if e>0: L(c,[V.coracao(z) for z in np.linspace(0,e,70)],6)
    A_=np.maximum(a*.40,c*.86)/255; cor=np.where((c>0)[...,None],np.array((62,58,205),f32),np.array((92,100,116),f32)); return cor,A_.astype(f32)
TQ=sorted({*np.round(np.arange(0,TB[1]+.08,1/NT),4),*np.round(np.arange(TC[0],TC[1]+.08,1/NT),4)}); slot('tinta','raiz',dict(type='sequence',name='tinta',frames=[dict(image=imagem(f'tinta-{i}',*tinta(t))) for i,t in enumerate(TQ)],x=bx+bw/2-CX,y=CY-by-bh/2,rotation=0,scaleX=1,scaleY=1,width=bw,height=bh,color='#ffffff',fps=0.0001,mode='holdLast',offset=0))
TL.append(dict(target='sequence',id='s-tinta',attachment='tinta',property='frame',keys=[dict(time=float(t),value=i,curve='stepped') for i,t in enumerate(TQ)]))
# o braco: a mesma pintura (meia.png) em tres camadas - a mao com a manga, o indicador e o polegar
LAB=lambda i:cv2.cvtColor((i/255).clip(0,1).astype(f32),cv2.COLOR_BGR2LAB)
def da_pele_dela(n):   # a mao delicada do Flow, com os tons da mao da pintura grande
    c,a=tira_verde(cv2.resize(cv2.imread(f'desenhos/mao/{n}.png'),(800,450),interpolation=cv2.INTER_AREA)); ref=LAB(GR[392:478,450:566]).reshape(-1,3); ref=ref[(ref[:,1]>5)&(ref[:,1]<23)&(ref[:,2]<27)&(ref[:,0]>48)]; l=LAB(c); m=a>.95; m[:,392:]=False; src=l[m]; P_=np.linspace(4,97,9); q=np.percentile(src[:,0],P_); r=np.percentile(ref[:,0],P_); cor=[np.array([z[np.abs(z[:,0]-v)<4][:,j].mean() for v in q_]) for z,q_ in((src,q),(ref,r)) for j in(1,2)]
    q=np.maximum.accumulate(q+np.arange(9)*1e-3); r=.35*q+.65*r; da,db=cor[2]-cor[0],cor[3]-cor[1]; o=l.copy(); o[...,0]=np.interp(l[...,0],np.r_[0,q,100],np.r_[8,r,100]); pe=sm(3,9,l[...,1]); o[...,1]+=np.interp(l[...,0],q,da)*pe*.8; o[...,2]+=np.interp(l[...,0],q,db)*pe*.8; c=cv2.cvtColor(o.astype(f32),cv2.COLOR_LAB2BGR)*255; b=bl(a,.6); return bl(c*a[...,None],.6)/np.maximum(b,.02)[...,None],b
cm,am=da_pele_dela('delicada'); yy,xx=np.mgrid[0:450,0:800].astype(f32)*2; pol=lambda p,s=.7:bl(cv2.fillPoly(np.zeros((450,800),np.uint8),[np.int32(np.array(p)/2)],1).astype(f32),s); HX,HY=mp(0,0)
IND=[(560,325),(410,355),(272,480),(272,550),(340,550),(402,492),(440,449),(470,438),(520,431),(530,392),(560,385)]; POL=[(396,548),(406,520),(440,503),(490,486),(545,480),(592,474),(562,520),(512,572),(470,588),(425,586),(400,570)]
dv=np.array([-.707,.707]); no_dedo=lambda x,y,p:(x-p[0])*dv[0]+(y-p[1])*dv[1]   # quanto andou pelo dedo
ind=pol(IND); base=am*(1-ind*(no_dedo(xx,yy,PIP)>-6)); xc=lambda y:np.interp(y,M._yc*2,np.array([846,826,808,794,794,803,814.]))
xe=np.interp(yy[:,0],M._yc*2,np.array([846,826,808,794,794,803,814.]))[:,None].astype(f32)-8; esp=np.minimum(xx,xe)/2
def entra(c,a): d=(xx>xe)&(xx<xe+56)&(yy>478)&(yy<628); return np.where(d[...,None],cv2.remap(c,esp.astype(f32),yy/2,cv2.INTER_LINEAR),c),np.where(d,cv2.remap(a.astype(f32),esp.astype(f32),yy/2,cv2.INTER_LINEAR),a*(xx<=xe)).astype(f32)
no_do_indicador=lambda x,y:(1-sm(500,575,x))*(1-sm(436,462,y-.12*(x-430)))
def pesos_braco(s):
    def q(X,Y):
        x,y=(X-HX)*10,(Y-HY)*10; e=sm(-125,-4,x-xc(y)); r={s+'mao':1-e,s+'antebraco':e}
        if s: return r
        po=(1-sm(470,600,x))*sm(484,520,y+.10*(x-400))*(1-sm(572,592,y))*sm(385,405,x); ba=sm(566,606,y)*(1-sm(566,596,x)); g=lambda a,b,c,d:sm(a,b,x)*(1-sm(c,d,x)); de={'medio':1-sm(446,470,x),'anelar':g(446,470,512,532),'minimo':sm(512,532,x)}
        pt=sm(596,626,y); po2=sm(0,1,(512-x)/44.)
        for n,z in de.items(): r[n]=ba*z*(1-po)*(1-pt); r[n+'-2']=ba*z*(1-po)*pt
        r['polegar']=po*(1-po2); r['polegar-2']=po*po2; no=no_do_indicador(x,y)*(1-po)*(1-ba); r['indicador-0']=no; r['mao']=np.clip(1-e-po-ba*(1-po)-no,0,1); return r   # o pulso: a pele curva aos poucos; o punho da manga nao entorta
    return q
def pesos_ind(X,Y):
    x,y=(X-HX)*10,(Y-HY)*10; a1=sm(-24,24,no_dedo(x,y,PIP)); a2=sm(-20,20,no_dedo(x,y,DIP)); no=no_do_indicador(x,y); return {'mao':(1-a1)*(1-no),'indicador-0':(1-a1)*no,'indicador-1':a1*(1-a2),'indicador-2':a1*a2}
cm,base=entra(cm,base)
def recorte(nome,a,x0,y0,x1,y1,nx,ny,pesos): i=imagem(nome,cm[y0//2:y1//2,x0//2:x1//2],a[y0//2:y1//2,x0//2:x1//2]); return malha(nome,i,*mp(x0,y0),(x1-x0)/10,(y1-y0)/10,nx,ny,pesos)
so=np.zeros((450,800),f32); a_=M._le('fechada')[1]; so[:]=a_*(xx<800); so=np.maximum(so,cv2.warpAffine(ad,np.float32([[5/K_,0,400-568*5/K_],[0,5/K_,275.5-455*5/K_]]),(800,450))); so=bl(so,10); sb=malha('sombra',imagem('sombra',np.zeros((450,800,3),f32)+[34,40,52],so),*mp(0,0),160,90,40,22,pesos_braco('sombra-')); slot('sombra','raiz',sb,'#ffffff55')
def lapis_(n,b): c,a=QT.LAPIS[n][:2]; e=QT.NOC/6; x,y,an=*QT.LAPIS[n][2],QT.LAPIS[n][3]; h,w=a.shape; x,y=x+COPO[0],y+COPO[1]; k_=(h/2-6)*e; return quadro_(n,imagem('lapis-'+n,c*(M.TOM if n in LAP else 1),a),b,x+math.sin(an)*k_,y+math.cos(an)*k_,w*e,h*e,-math.degrees(an))
for n in OUTROS: slot('copo-'+n,'pe-'+n,lapis_(n,'pe-'+n))
cf,af=np.tile(np.median(cm[222:236,222:250].reshape(-1,3),0),(450,800,1)),M._le('fechada')[1]; dent=pol([(404,392),(440,380),(530,395),(528,470),(480,500),(420,540),(404,520)],2.); i_=imagem('dentro',cf[140:300,180:290],dent[140:300,180:290]); slot('dentro','mao',malha('dentro',i_,*mp(360,280),22,32,10,14,pesos_braco('')))
slot('mao','mao',recorte('mao',base,340,280,900,700,56,42,pesos_braco(''))); slot('indicador','mao',recorte('indicador',am*ind,260,310,580,560,32,25,pesos_ind))
for n in LAP: slot('lapis-'+n,'lapis-'+n,lapis_(n,'lapis-'+n))
slot('polegar','mao',recorte('polegar',am*pol(POL,.5),380,460,610,600,23,14,pesos_braco('')))
c_=QT._c; slot('copo-frente','raiz',quadro_('copo-frente',imagem('copo-frente',c_['cor'],QT._fr*(1-((np.abs(QT._dx)>17.5)&(QT._yy+c_['y']<597)))),'raiz',c_['x']+COPO[0]+c_['a'].shape[1]/2,c_['y']+COPO[1]+c_['a'].shape[0]/2,c_['a'].shape[1],c_['a'].shape[0]))
# ela: o tronco, a cabeca e o cabelo na mesma pintura; os pesos dizem quem segue quem
def camada(nome,c,a,b,x0,y0,x1,y1,nx,ny,pesos,onde_=R): slot(nome,b,malha(nome,imagem(nome,c[y0:y1,x0:x1],a[y0:y1,x0:x1]),*onde_(x0,y0),(x1-x0)/K_,(y1-y0)/K_,nx,ny,lambda X,Y:pesos((X-onde_(0,0)[0])*K_,(Y-onde_(0,0)[1])*K_)))
uA=np.array([math.cos(A0)+math.cos(B0),math.sin(A0)+math.sin(B0)]); uA/=np.hypot(*uA)
def pesos_manga(x,y): e=sm(-48,48,(x-815)*uA[0]+(y-500)*uA[1]); return dict(antebraco=1-e,braco=e)
am_=ad*sm(565.5,567,np.mgrid[0:900,0:1600][1]+np.interp(np.arange(900),[415,430,445,470,490,500],[-12,-6,-1,2,0,-6])[:,None]).astype(f32)*(np.mgrid[0:900,0:1600][1]>562)
# a manga acaba redonda no ombro: o que passava dele aparecia por tras do cabelo quando ela vira com o braco esticado
_yo,_xo=np.mgrid[0:900,0:1600]; _al=((_xo-962)*147-(_yo-335)*165)/221; _pe=((_xo-962)*165+(_yo-335)*147)/221
am_=am_*(1-sm(66,70,np.hypot(np.maximum(_al,0)*2.6,_pe)*(_al>0))).astype(f32)
camada('manga',cd,am_,'antebraco',556,228,1012,556,46,34,pesos_manga,MX)
def pesos_corpo(x,y): h=1-sm(372,418,y); r_=sm(640,815,y); return dict(cabeca=h,tronco=(1-h)*(1-r_),raiz=(1-h)*r_)
# a blusa numa cor so: a da pintura com ela olhando para o dono, onde o ombro aparece inteiro; a emenda da manga nas costas some
OL_=cv2.imread('desenhos/rosto/olha-para-o-dono.png').astype(f32); cab_=tira_verde(cv2.imread('desenhos/rosto/olha-verde.png'))[1]; ve_=1-bl(cv2.dilate(np.maximum(cab_,CAD),k(13)),6); ve_=ve_*sm(425,455,yq); so_corpo=ve_*(1-bl(cv2.dilate(ae,k(3)),2))*bl(cv2.erode((aq>.9).astype(f32),k(3)),2)
tom_=[float(np.median(OL_[...,c_][so_corpo>.9])/np.median(cq[...,c_][so_corpo>.9])) for c_ in range(3)]; bl_=sm(398,415,yq)[...,None]; cq=cq*(1-bl_)+cq*np.array(tom_,f32)*bl_; w_c=bl(so_corpo,5)[...,None]; cq=cq*(1-w_c)+OL_*w_c
w_m=(ve_*sm(640,665,xq)*bl(cv2.erode((ae>.9).astype(f32),k(2)),1.5))[...,None]; ce=ce*(1-w_m)+OL_*w_m; ae=ae*(1-sm(0,1,(xq-(700-.0*yq))/26.)*(yq>455)*(yq<650)*(xq>690)).astype(f32)
camada('corpo',cq,aq*sm(380,392,yq),'tronco',420,60,1030,900,40,56,pesos_corpo); camada('cabeca-nua',cq,aq*(1-sm(396,408,yq)),'cabeca',560,60,960,420,24,24,lambda x,y:dict(cabeca=1-sm(372,418,y),tronco=sm(372,418,y)))
def pesos_esq(x,y): e=sm(575,705,x-.15*(y-600)); return dict(raiz=1-e,tronco=e)
camada('braco-esquerdo',ce,ae,'raiz',450,452,752,744,30,28,pesos_esq)
def pesos_cabelo(x,y):
    cen={'frente':(652,38,278,300),'nuca':(690,34,330,350),'a':(742,52,290,330),'b':(850,60,290,340),'c':(965,55,280,330)}; tot=0; w={}
    for n,(q,s_,y0,y1) in cen.items(): z=np.exp(-((x-q)/s_)**2)+1e-6; z=z*(sm(395,440,y)*(1-sm(700,722,x)) if n=='nuca' else 1)*(1-sm(395,440,y)*.85*(x>668) if n=='frente' else 1)*(1-sm(400,440,y)*(1-sm(690,715,x)) if n=='a' else 1); w[n]=z; tot=tot+z
    r={'cabeca-b':0.}
    for n,z in w.items():
        q=CAB_X[n]; z=z/tot; e=sm(q[0][1]-20,q[0][1]+70,y); a=sm(q[1][1]-28,q[1][1]+28,y); b=sm(q[2][1]-28,q[2][1]+28,y); r['cabeca-b']=r['cabeca-b']+z*(1-e); r[f'cabelo-{n}1']=z*e*(1-a); r[f'cabelo-{n}2']=z*e*a*(1-b); r[f'cabelo-{n}3']=z*e*a*b
    return r
# o cabelo encosta nela: a sombra de cada mecha cai na blusa, anda com a mecha e nunca sai do corpo
ct_=max(cv2.findContours(((np.maximum(aq,ae)>.5)&(yq>398)).astype(np.uint8),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)[0],key=cv2.contourArea); ct_=cv2.approxPolyDP(ct_,2.5,True)[:,0]
slot('corpo-limite','tronco',dict(type='clipping',name='corpo-limite',vertices=[round(float(v),3) for q in ct_ for v in no_osso('tronco',*R(*q))],end='s-sombra-rosto',color='#ffffff'))
sc_=bl(cv2.warpAffine(ac,np.float32([[1,0,-9],[0,1,15]]),(1600,900)),6)*.36; x0,y0,x1,y1=580,56,1030,700; slot('sombra-cabelo','cabeca',malha('sombra-cabelo',imagem('sombra-cabelo',np.zeros(((y1-y0)//2,(x1-x0)//2,3),f32)+[62,44,58],cv2.resize(sc_[y0:y1,x0:x1],((x1-x0)//2,(y1-y0)//2),interpolation=cv2.INTER_AREA)),*R(x0,y0),(x1-x0)/K_,(y1-y0)/K_,27,37,lambda X,Y:pesos_cabelo((X-R(0,0)[0])*K_,(Y-R(0,0)[1])*K_)))
# O ROSTO (dono 22/12 08:07; mais suave, 12:03 e 12:25): sete desenhos do Flow; cada marca do rosto anda numa linha curva unica, e as malhas se dobram por ela
le_r=lambda n:cv2.imread(f'desenhos/rosto/{n}.png').astype(f32)
def do_rosto(n,verde): c,a=tira_verde(le_r(verde)); v_=miolo(a); return c*(1-v_)+le_r(n)*v_,a
(cp_,ap_),(cf_,af_)=do_rosto('perfil','perfil-verde'),do_rosto('olha-para-o-dono','olha-verde'); MEIO_={n:do_rosto(n,n+'-verde') for n in('comeco','quase-perfil','depois-do-perfil','quase-frente')}
def pesos_rosto(x,y): r=pesos_cabelo(x,y); m=sm(610,634,x)*(1-sm(800,842,x))*(1-sm(392,428,y)); r={b:z*(1-m) for b,z in r.items()}; r['cabeca-b']=r['cabeca-b']+m; return r
sf_=bl(cv2.warpAffine(af_,np.float32([[1,0,-9],[0,1,15]]),(1600,900)),6)*.36; camada('sombra-rosto',np.zeros((900,1600,3),f32)+[62,44,58],sf_,'cabeca',560,56,1040,700,20,26,pesos_rosto)
LUA_=[(702,40),(700,86),(684,118),(676,150),(672,180),(664,196),(659,226),(666,238),(680,246),(694,248),(708,244),(717,258),(840,262),(840,40)]   # a lua e o alto da cabeca, a partir da linha escura
def ouro_(c,so_cabelo=False):   # a lua e a estrela, com o contorno escuro delas
    m=(((c[...,2]-c[...,0]>50)&(c[...,1]-c[...,0]>20) if so_cabelo else (c[...,2]-c[...,0]>66)&(c[...,1]-c[...,0]>.52*(c[...,2]-c[...,0]))&(c[...,0]<175))&(yq>165)&(yq<270)&(xq>640)&(xq<900)).astype(np.uint8); n_,lb,st,_=cv2.connectedComponentsWithStats(m); m=np.isin(lb,[q for q in range(1,n_) if st[q,4]>60]).astype(np.uint8); return cv2.dilate(cv2.morphologyEx(m,cv2.MORPH_CLOSE,k(1)),k(4))
def sem_lua(c,so_cabelo=False):   # a lua sai da pintura: ela e uma peca so
    z=np.clip(c,0,255).astype(np.uint8); m=cv2.dilate(cv2.morphologyEx(ouro_(c,so_cabelo),cv2.MORPH_CLOSE,k(6)),k(6)); q=(slice(150,290),slice(630,910)); z[q]=cv2.inpaint(z[q],m[q],5,cv2.INPAINT_TELEA); return z.astype(f32)
def corta(c,a,l):   # o desenho acaba logo depois da linha escura; dali para tras e a bola
    li=np.interp(np.arange(900),[86,118,150,180,230],[700,684,676,672,668])+(120*l)*np.interp(np.arange(900),[60,120,200],[.5,.85,1.]); return sem_lua(c),(a*(1-sm(18,26,xq-li[:,None])*sm(88,108,yq)*(1-sm(228,240,yq)))*(1-(1-sm(88,116,yq))*sm(0,1,(xq-divisa(0.)-4)/np.maximum(divisa(l)-divisa(0.)-10,3)))).astype(f32)
CHAVES=['cabelo','comeco','quase-perfil','perfil','depois-do-perfil','quase-frente','rosto']; LUG7=[0.,.15,.33,.52,.63,.81,1.]   # os sete desenhos-chave e em que altura da virada cada um esta
CABELO_=[   # a mesma marca nos sete desenhos: de costas, comeco, quase perfil, perfil, depois do perfil, quase de frente, de frente
 (775,62,768,64,770,64,770,62,768,63,765,62,760,62),(690,75,685,85,690,77,690,78,690,78,690,76,690,75),(640,110,640,112,640,110,640,110,640,110,637,110,635,110),(600,160,600,165,602,160,603,160,602,160,600,157,598,155),
 (588,205,585,205,588,205,590,205,587,205,587,205,586,205),(620,263,607,260,597,263,600,255,595,258,590,250,588,252),(860,90,860,90,860,92,860,92,860,92,855,91,850,90),(900,140,900,140,897,150,905,150,903,150,902,150,900,150),
 (925,230,926,230,922,230,929,230,927,230,925,230,924,230),(925,300,925,290,921,300,927,300,926,300,926,300,925,300),(975,400,980,390,970,400,966,400,968,400,966,400,966,400),(1008,450,1003,450,998,450,998,450,1000,450,1000,450,1000,450),
 (1028,527,1023,527,1020,540,1020,540,1021,538,1021,538,1022,537),(988,592,990,588,988,600,988,600,990,600,990,600,992,600),(940,632,943,630,953,640,955,640,956,640,957,640,958,640),(860,660,863,660,890,668,890,668,890,668,890,668,890,668),
 (805,648,808,647,850,660,850,658,852,660,850,658,850,658),(780,625,780,625,825,638,820,638,824,638,824,638,825,638),(710,580,713,580,763,602,765,598,766,598,765,597,765,598),(705,490,716,490,752,490,768,490,770,490,775,490,776,490),
 (730,430,728,430,762,430,785,430,790,430,793,430,795,430),(687,217,718,216,716,221,768,220,776,219,806,222,832,225),(722,210,755,206,749,206,806,207,814,206,839,212,862,214),(636,478,638,480,643,478,648,475,647,477,653,470,655,468),
 (700,440,702,440,725,440,745,440,748,440,765,440,775,440),(653,300,683,300,705,300,745,300,755,305,775,308,790,312),(655,390,672,390,718,390,758,390,768,390,786,390,802,390),(800,300,808,300,820,300,850,300,855,300,868,300,880,300),
 (850,430,855,430,868,430,880,430,883,430,887,430,890,430),(860,540,862,540,885,545,890,545,890,545,890,545,890,545),
 *[(x,y)*7 for x in(440,1180) for y in(-40,200,450,800)]]
FACE_=[   # orelha, olho de ca (meio e canto), sobrancelha, nariz, boca (dois cantos), queixo, olho de la, mecha de la: de costas nao aparecem
 (688,315,717,315,755,312,800,316,808,317,827,320,840,325),(638,293,643,288,655,292,682,285,693,286,722,290,752,297),(658,289,661,285,678,288,710,288,724,288,758,298,785,305),(626,243,637,235,645,243,683,232,690,232,724,235,752,240),
 (610,320,606,308,613,320,610,305,613,308,637,316,663,318),(634,364,630,350,640,364,636,352,637,351,650,351,664,352),(642,362,642,350,650,362,657,352,663,352,680,355,695,359),(655,398,650,387,660,400,645,391,652,393,665,393,704,397),
 (622,272,622,272,623,272,628,268,629,270,638,272,650,272),(618,350,618,350,620,350,620,350,612,355,588,370,585,370),(640,440,640,440,640,440,640,440,632,455,615,475,612,475)]
MARCAS=np.array(CABELO_+FACE_,float).reshape(-1,7,2)
from scipy.interpolate import RBFInterpolator
_s=np.array(LUG7); _B=np.stack([_s*(1-_s),_s*_s*(1-_s)],1); _r=MARCAS-(MARCAS[:,:1]+(MARCAS[:,-1:]-MARCAS[:,:1])*_s[None,:,None]); CURVA=np.linalg.lstsq(_B,_r.transpose(1,0,2).reshape(7,-1),rcond=None)[0].reshape(2,-1,2)
marca_em=lambda a:MARCAS[:,0]+(MARCAS[:,-1]-MARCAS[:,0])*a+a*(1-a)*(CURVA[0]+CURVA[1]*a)   # uma curva so do comeco ao fim: nao para em cada desenho; os desenhos e que se ajustam a ela
# os do meio (dono 22/12 12:43, "24 desenhos"): cada um nasce no lugar exato (rascunho-da-virada.py) e o Flow passa a limpo
PINT=dict(zip(CHAVES,[(cc,ac),MEIO_['comeco'],MEIO_['quase-perfil'],(cp_,ap_),MEIO_['depois-do-perfil'],MEIO_['quase-frente'],(cf_,af_)])); QUANTOS=[3,3,3,2,3,3]
MEIOS=[(v,i/(k_+1)) for v,k_ in enumerate(QUANTOS) for i in range(1,k_+1)]; lugar_=lambda v,r:LUG7[v]*(1-r)+LUG7[v+1]*r
GR_=np.stack(np.meshgrid(np.arange(0,1601,20.),np.arange(0,901,20.)),-1)
def entorta(c,a,de,para):   # a pintura com as marcas levadas de um lugar para o outro
    p_=GR_.reshape(-1,2); m=(p_+RBFInterpolator(para,de-para,kernel='thin_plate_spline',smoothing=2.)(p_)).reshape(GR_.shape).astype(f32); m=cv2.remap(m,(xq/20).astype(f32),(yq/20).astype(f32),cv2.INTER_LINEAR)
    f=lambda i:cv2.remap(i.astype(f32),m[...,0],m[...,1],cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE); return f(c).clip(0,255),f(a).clip(0,1)
def leva(q,s_): u_=slice(0,len(CABELO_) if q==0 else None); return entorta(*PINT[CHAVES[q]],MARCAS[u_,q],marca_em(s_)[u_])   # o desenho-chave q na altura s_ da virada
def luz(c,w,q=12): return bl(c*w[...,None],q)/np.maximum(bl(w,q),1e-3)[...,None]   # a luz de uma parte da pintura, sem os fios
def pele(c): c=c.astype(f32); return bl(cv2.dilate((((c[...,2]-c[...,0])>30)&((c[...,1]-c[...,0])>5)).astype(f32),k(2)),1.5)   # o rosto e a presilha: nao sao cabelo
# O CABELO DE TRAS E UMA PINTURA SO (dono 22/12 13:34: "repara no segundo 8 a 11 o cabelo dela"): cada desenho do Flow refazia as mechas; agora elas sao as mesmas do comeco ao fim, com ossos, e so o rosto, a franja e a mecha da frente trocam por cima
_e0,_e1=[np.array(z,float) for z in([(795,40),(768,130),(744,210),(734,300),(730,350),(724,395),(712,430),(697,470),(690,492)],[(805,40),(882,130),(887,210),(857,300),(848,350),(818,392),(796,428),(772,470),(764,492)])]   # a divisa: do alto da cabeca, por tras da presilha e da orelha, ate a mecha da frente
FICA=[i for i in range(len(CABELO_)) if i not in(21,22,25,26)]   # presilha e orelha correm por cima; as mechas de tras quase nao saem do lugar
def divisa(s_): from scipy.interpolate import PchipInterpolator as P_; e=_e0+(_e1-_e0)*(marca_em(s_)[22][0]-722)/140.; return P_(e[:,1],e[:,0])(np.clip(np.arange(900.),40,492))[:,None]
def da_frente(s_,recuo=0.,mole=4.): return (sm(-mole,mole,divisa(s_)-recuo-xq)*(1-sm(484,494,yq))).astype(f32)
def alvo(s_): m=marca_em(s_)[:len(CABELO_)].copy(); m[27]=(m[27]+MARCAS[27,0])/2; return m[FICA]
def encosta(c,a,s_):   # no alto da cabeca a franja chega na divisa com a luz do cabelo de tras: a emenda some
    ct,at=entorta(cc,ac,MARCAS[FICA,0],alvo(s_)); w=a*at*(1-pele(c))*(1-pele(ct)); d=divisa(s_)-xq; ga=(luz(ct,w,20)/np.maximum(luz(c,w,20),1.)).clip(.6,1.5)
    f_=((1-sm(0,95,d))*(1-sm(225,285,yq))*np.minimum(bl(w,20)*5,1)*(1-pele(c)))[...,None]; return (c*(1+(ga-1)*f_)).clip(0,255),a*da_frente(s_)
def do_meio(n,v,r,nome=None):   # a pintura do Flow; o rosto com a cor que os dois vizinhos teriam ali
    s_=lugar_(v,r); c,a=tira_verde(cv2.imread(f'desenhos/rosto/virada/{nome or format(n,"02d")}.png')); (c0,a0),(c1,a1)=leva(v,s_),leva(v+1,s_); w=a0*(1-r)+a1*r; ab=a*np.minimum(w*4,1)
    ga=(luz((c0*(a0*(1-r))[...,None]+c1*(a1*r)[...,None])/np.maximum(w,1e-3)[...,None],ab,16)/np.maximum(luz(c,ab,16),1.)).clip(.72,1.35); c=(c*(1+(ga-1)*np.minimum(bl(ab,16)*6,1)[...,None])).clip(0,255)
    if n==3: o_=sm(612,622,xq)*(1-sm(664,672,xq))*sm(258,266,yq)*(1-sm(306,314,yq)); c[...,1]=c[...,1]*(1-o_)+np.minimum(c[...,1],(c[...,0]+c[...,2])/2)*o_   # o olho saiu verde
    return c,a
TODOS=sorted([(l,n,PINT[n],MARCAS[:,q]) for q,(n,l) in enumerate(zip(CHAVES,LUG7))]+[(lugar_(v,r),f'virada-{i+1:02d}',do_meio(i+1,v,r),marca_em(lugar_(v,r))) for i,(v,r) in enumerate(MEIOS) if os.path.exists(f'desenhos/rosto/virada/{i+1:02d}.png')],key=lambda z:z[0])
# o rosto que vai embora (dono 22/12 13:45, "ele deforma"): ela pisca no meio da virada e depois so os cilios e a ponta do nariz aparecem na beirada; dois desenhos do Flow, nada entortado
PASSO={'virada-02':.132,'virada-03':.148,'comeco':.164}   # aqui ela pisca: a palpebra desce em tres desenhos, com o mesmo rosto
TODOS=sorted([(PASSO.get(n,l),n,p_,m) for l,n,p_,m in TODOS]+[(l,'virada-'+n,do_meio(0,0,.5,n),marca_em(.075)) for l,n in((.116,'02-desce'),(.100,'02-quase'),(.082,'02-pisca'))]+[(.575,'virada-10-olho',do_meio(0,3,2/3,'10-olho'),marca_em(lugar_(3,2/3))),(.742,'virada-13-nariz',do_meio(0,4,.5,'13-nariz'),marca_em(lugar_(4,.5)))]+[(.061,'virada-01-cilios',do_meio(0,0,.35,'01-cilios'),marca_em(.0375))],key=lambda z:z[0])
TODOS=[(l,n,encosta(*p_,l),m) for l,n,p_,m in TODOS]; VIRADA=[z[1] for z in TODOS]; LUG=[z[0] for z in TODOS]; MARCA={z[1]:z[3] for z in TODOS}
# A MECHA DO OUTRO LADO E UMA SO (dono 22/12 15:25, "repare como o rosto dela corta"): cada desenho trazia um pedaco dela, que crescia aos saltos; agora e a do desenho 14, atras do rosto, e sai de la deslizando
ate_=lambda ps:np.interp(np.arange(900),*np.array(ps,float).T[::-1])[:,None]   # a linha do rosto: o x em cada altura
def sem_mecha(c,a,face,franja): f=(1-sm(-1.6,-.4,xq-ate_(face)))*sm(-.6,.8,yq-np.interp(xq,*np.array(franja,float).T)); return c,(a*(1-f*(yq<=face[-1][1]))).astype(f32)
_f12=[(624,264),(628,280),(627,295),(624,303),(618,308),(618,315),(620,325),(620,335)]; _f13=[(625,266),(626,285),(624,297),(620,307),(620,325),(622,335),(626,345),(632,355),(638,365),(645,380),(650,392)]; _fn=[(625,266),(625,292),(623.5,302),(622,312),(622,322),(623.3,332),(626.5,342),(631,352),(636.3,362),(642,372),(647,382),(651,392),(652,425),(646,448)]; _f14=[(621,262),(620,285),(617,305),(616.5,320),(619,330),(624.5,340),(630.5,350),(637,362),(637,380),(640,400),(644,420),(649,442),(645,466)]
TODOS=[(l,n,sem_mecha(*p_,_f12,[(607,257),(624,267)]) if n=='virada-12' else sem_mecha(*p_,_f13,[(607,262),(622,269)]) if n=='virada-13' else sem_mecha(*p_,_fn,[(607,262),(622,269)]) if n=='virada-13-nariz' else p_,m) for l,n,p_,m in TODOS]
TODOS=[(l,n,corta(*p_,l),m) for l,n,p_,m in TODOS]
_c14,_a14=TODOS[VIRADA.index('virada-14')][2]; MECHA_LA=(_c14,(_a14*(1-sm(-.5,1.,xq-ate_(_f14)))*sm(252,260,yq)*(1-sm(466,469,yq))).astype(f32))
_c1,_a1=entorta(*TODOS[1][2],TODOS[1][3],marca_em(0.)); camada('rosto-de-costas',_c1,_a1*sm(262,276,yq)*(1-sm(404,416,yq)),'cabeca',590,250,760,420,10,10,pesos_rosto)   # de costas, a mesma bochecha e a mesma orelha do desenho seguinte
camada('cabelo-tras',cc,ac*(1-da_frente(0.,12.,1.5)),'cabeca',580,56,1030,668,40,54,pesos_cabelo); camada('cabelo',*TODOS[0][2],'cabeca',580,56,1030,668,40,54,pesos_cabelo)
# UMA CABECA SO, UM ANGULO SO (dono 22/12 15:49 e 16:18, "o movimento nao acompanha totalmente… tem uma forma ainda mais simples"): a lua, o alto da cabeca e o cabelo de tras sao a mesma pintura, pregados na mesma bola; vida.js da o angulo
# o rosto e a franja ficam por baixo e trocam de desenho escondidos: a emenda e a linha escura ao lado da lua, que existe em todos os desenhos
GX,GY,GW,GH,GNX,GNY=580,56,450,612,60,54
_fino=lambda i:cv2.resize(i.astype(f32)[GY:GY+GH,GX:GX+GW],(int(GW*.7),GH),interpolation=cv2.INTER_AREA)
_cl=sem_lua(cc,True)
def na_bola(nome,m,cor=None): g=(ac*m).astype(f32); q=_fino(g); slot(nome,'raiz',malha(nome,imagem(nome,_fino((_cl if cor is None else cor)*g[...,None])/np.maximum(q,.02)[...,None],q),*R(GX,GY),GW/K_,GH/K_,GNX,GNY,lambda x,y:{'raiz':1.+0*x}))
na_bola('cabelo-gira',1-sm(-34.,-8.,divisa(0.)-xq)*(1-sm(484,520,yq)))
_gy=GY+np.arange(GNY+1)*GH/GNY; _gc=np.interp(_gy,[62,80,110,160,230,300,400,490,560,668],[765,765,766,764,762,762,780,812,838,845]); _gr=np.interp(_gy,[56,62,80,110,160,230,300,400,490,560,668],[1,28,82,119,150,165,166,164,152,142,140])
_dir=np.array([next((x for x in range(int(c_),1100) if ac[min(int(y_),899),x]<.6),1100) for y_,c_ in zip(_gy,_gc)]); _gr=np.maximum(np.minimum(_gr,_dir-_gc-5),1.)   # nunca passa do contorno: a beirada e a da pintura
GIRA=dict(lua=int(round((215-GY)/GH*GNY)),nx=GNX,ny=GNY,x0=GX,w=GW,c=_gc.round(1).tolist(),r=_gr.round(1).tolist(),linha=[-89/165,28/165],forca=(sm(72,125,_gy)*(1-sm(390,640,_gy))).round(3).tolist())
camada('mecha-de-la',*MECHA_LA,'cabeca',584,246,656,474,12,30,pesos_rosto)
for _,n,(c_v,a_v),_ in TODOS[1:]: camada(n,c_v,a_v,'cabeca',570,50,930,506,16,20,pesos_rosto)
na_bola('cabelo-cima',bl(po(LUA_),.8)*(1-sm(752,800,xq))*(1-sm(716,722,xq)*sm(222,258,yq))*sm(88,108,yq)); na_bola('lua',bl(ouro_(cc,True).astype(f32),.7),cc)
olho_,boca_=le_r('fecha'),le_r('fala'); dif_=lambda q,x0,y0,x1,y1,e:bl(cv2.dilate(((np.abs(q-le_r('olha-para-o-dono')).max(2)>13)&(xq>x0)&(xq<x1)&(yq>y0)&(yq<y1)).astype(f32),k(e)),1.6)
camada('olhos',olho_,dif_(olho_,612,232,805,335,3),'cabeca',600,215,820,350,16,10,lambda x,y:{'cabeca-b':1.+0*x}); camada('boca',boca_,dif_(boca_,664,328,718,386,4),'cabeca',636,320,726,396,10,10,lambda x,y:{'cabeca-b':1.+0*x})
def nos_(slot_): at=ANEXOS['s-'+slot_][slot_]; return (np.array(at['vertices']).reshape(-1,2)*[1,-1]+[CX,CY]-R(0,0))*K_   # os nos da malha, na pintura grande
def empurra_nos(slot_,d):   # d: quanto cada no anda (pontos do quarto) -> na conta de cada osso
    o=[]
    for v,w in zip(d,ANEXOS['s-'+slot_][slot_]['weights']):
        M_=np.zeros((2,2))
        for z in w: r=rad(W[z['bone']][2]); M_+=z['weight']*np.array([[math.cos(r),math.sin(r)],[math.sin(r),-math.cos(r)]])
        o+=[round(float(x),2) for x in np.linalg.solve(M_,v)]
    return o
TROCA=[LUG[k_]+.47*(LUG[k_+1]-LUG[k_]) for k_ in range(len(LUG)-1)]; ENCONTRO=[]   # na hora da troca, cada fio de um desenho encontra o mesmo fio do outro: o quanto falta entre eles
for k_,s_ in enumerate(TROCA):
    par=[]
    for q in(k_,k_+1): u_=slice(0,len(CABELO_) if q==0 else None); c,a=entorta(*TODOS[q][2],TODOS[q][3][u_],marca_em(s_)[u_]); par.append(((c*a[...,None]+128*(1-a[...,None])).astype(np.uint8),a))
    d_=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); fl=d_.calc(*[cv2.cvtColor(i,cv2.COLOR_BGR2GRAY) for i,_ in par],None); w=par[0][1]*par[1][1]*(np.hypot(fl[...,0],fl[...,1])<22); ENCONTRO.append(np.stack([bl(fl[...,z]*w,9)/np.maximum(bl(w,9),.05) for z in(0,1)],-1))
def dobra(slot_,quem,alt):   # a malha do desenho 'quem' na altura 'alt' da virada
    u_=slice(0,len(CABELO_) if quem==0 else None); n_=nos_(slot_); de=MARCA[VIRADA[quem]][u_]; f=lambda z:RBFInterpolator(de,marca_em(z)[u_]-de,kernel='thin_plate_spline',smoothing=2.)(n_); d=f(alt)
    for k_,lado in((quem,1),(quem-1,-1)):
        if 0<=k_<len(TROCA) and (alt-LUG[quem])*lado>0: p_=(n_+f(TROCA[k_])).astype(f32); x_=cv2.remap(ENCONTRO[k_].astype(f32),p_[:,:1],p_[:,1:],cv2.INTER_LINEAR).reshape(-1,2); d=d+lado*.5*x_*sm(0,1,(alt-LUG[quem])/(TROCA[k_]-LUG[quem]))
    return empurra_nos(slot_,d/K_)
slot('cadeira','raiz',quadro_('cadeira',imagem('cadeira',SA[560:900,770:1150],CAD[560:900,770:1150]),'raiz',*R(960,730),380/K_,340/K_))
# o aro: seis pontas, sempre
FO=24; I.H,I.W=(V.h+FO)*2,V.w*2; A2=np.pad(cv2.resize(V.A,(V.w*2,V.h*2),interpolation=cv2.INTER_AREA),((FO*2,0),(0,0))); Pa=dict(cabeca=495/V.S,topo=((V.ox+509.5)/V.S,(V.oy+52)/V.S+FO)); M2=np.float32([[2,0,0],[0,2,0]]); FA=12; DUR=20.1
SEM=np.zeros_like(A2); tela_=((V.h+FO)*2,V.w*2); ponto_aro=lambda X,Y:(V.X0+2+X/2,V.Y0-FO+Y/2)   # da imagem do aro para o quarto
def solta(f):   # o que f desenha, sem fundo: a cor e o quanto cobre
    z0,z1=[f(np.full((*tela_,3),q,f32)) for q in(0.,255.)]; a=np.maximum((1-(z1-z0)/255).max(2),z0.max(2)/255).clip(0,1); a[a<.006]=0; return z0/np.maximum(a,.01)[...,None],a
lc_,volta_=I.lugar(M2,Pa); al_=180+FO*2; rp=int(lc_*.2)   # UM anel (a metade de tras passa atras do cabelo) e SEIS pontas que correm nele
def meio_aro(nome,m):   # o anel e fino: desenhado no dobro, para a linha sair lisa
    global tela_; tela_=((V.h+FO)*4,V.w*4); I.H,I.W=tela_; c,a=solta(lambda o:I.o_aro(o,np.zeros(tela_,f32),M2*2,Pa,0.,(m,),())); slot(nome,'aro',quadro_(nome,imagem(nome,c[:al_*2],a[:al_*2]),'aro',*ponto_aro(V.w,al_/2),V.w,al_/2))
im_p=[]
for i,c0 in enumerate(I.CORES):
    r_p=np.hypot(*np.mgrid[-rp:rp+1,-rp:rp+1])/lc_; c0=np.array(c0,f32); fim_p=(1-sm(.15,.195,r_p))[...,None]
    def pinta_p(o): nu=np.exp(-(r_p/.034)**4)[...,None]; return (o+np.exp(-(r_p/.075)**2)[...,None]*c0*.5*fim_p)*(1-nu)+(c0*.35+255*.65)*nu
    z0,z1=[pinta_p(np.full((*r_p.shape,3),q,f32)) for q in(0.,255.)]; a=np.maximum((1-(z1-z0)/255).max(2),z0.max(2)/255).clip(0,1).astype(f32); im_p.append(imagem(f'ponta-{i}',z0/np.maximum(a,.01)[...,None],a)); osso(f'ponta-{i}','aro',*ponto_aro(*volta_(i*math.pi/3)),-90)
def pontas_(m):
    for i in range(6): n=f'ponta-{i}-'+('tras','frente')[m]; slot(n,f'ponta-{i}',quadro_(n,im_p[i],f'ponta-{i}',*W[f'ponta-{i}'][:2],(2*rp+1)/2,(2*rp+1)/2))
meio_aro('aro-tras',0); pontas_(0); meio_aro('aro',1); pontas_(1)
SOLTURA={'frente':.42,'nuca':.12,'a':.45,'b':.62,'c':.85}   # quem esta deitado no ombro ou nas costas balanca pouco e sente menos o vento; a mecha de fora e a mais solta
for n,s_ in SOLTURA.items():
    for i in range(3): FIS.append(dict(id=f'f-{n}{i}',name=f'cabelo-{n}{i+1}',bone=f'cabelo-{n}{i+1}',x=0,y=0,rotate=1,scaleX=0,inertia=[.45,.6,.75][i]*(.12+.88*s_),strength=[60,38,26][i]*(2.2 if n in('frente','nuca') else 1),damping=[2.6,1.9,1.5][i]*(1+2.2*(1-s_)),mass=1,gravity=0,wind=0,mix=1,fps=60))
FIS.append(dict(id='f-aro',name='aro',bone='aro',x=.35,y=.35,rotate=.5,scaleX=0,inertia=.5,strength=70,damping=4,mass=1,gravity=0,wind=0,mix=1,fps=60))
# ---------------------------------------------------------------- O MOVIMENTO: cada gesto comeca antes de o outro acabar; o corpo sai primeiro, a mao depois
t=np.arange(int(DUR*FPS)+1)/FPS; mj=lambda a,b:(lambda u:u**3*(10-15*u+6*u*u))(1-(1-np.clip((t-REAL(a))/(REAL(b)-REAL(a)),0,1))**1.28); suave=lambda q,s:cv2.GaussianBlur(np.asarray(q,np.float64).reshape(-1,1),(1,0) if 0 else (1,2*int(4*s*FPS)+1),0,sigmaY=s*FPS,borderType=cv2.BORDER_REPLICATE)[:,0]; lomba=lambda a,b:np.sin(math.pi*mj(a,b)); atras=lambda q,d:np.interp(t-d,t,q)
def mola(alvo,f,am_):   # chega, passa um nadinha e assenta
    y=np.empty_like(alvo); y[0]=alvo[0]; v_=0.; w=2*math.pi*f; n=8; d=1/FPS/n; x=y[0]
    for i in range(1,len(alvo)):
        for j in range(n): u=alvo[i-1]+(alvo[i]-alvo[i-1])*(j+1)/n; v_+=(w*w*(u-x)-2*am_*w*v_)*d; x+=v_*d
        y[i]=x
    return y
ESC=-51.3; r_=lambda a:np.stack([np.cos(a),np.sin(a)],-1); RP=(PINCA_-PULSO)
# OS PONTOS DO GESTO (dono 22/12 05:32: "por que tem essa pausa e essa forca?"): a mao passa por eles sem parar; o lapis e solto no ar e escorrega sozinho
T_SOLTA,T_FUNDO,T_PEGA=4.12,4.30,5.20
def passa(ps):   # curva unica pelos pontos (Hermite, tangente de vizinho a vizinho, como na CharAI); (tempo, ponto, parado?)
    T=np.array([REAL(p[0]) for p in ps]); P=np.array([p[1] for p in ps],float); V_=np.zeros_like(P)
    for i in range(1,len(P)-1):
        if not ps[i][2]: a_,b_=T[i]-T[i-1],T[i+1]-T[i]; V_[i]=((P[i]-P[i-1])/a_*b_+(P[i+1]-P[i])/b_*a_)/(a_+b_)
    i=np.clip(np.searchsorted(T,t,'right')-1,0,len(T)-2); h_=(T[i+1]-T[i]); u=np.clip((t-T[i])/h_,0,1)[:,None]; h_=h_[:,None]
    return (2*u**3-3*u**2+1)*P[i]+(u**3-2*u**2+u)*h_*V_[i]+(3*u**2-2*u**3)*P[i+1]+(u**3-u**2)*h_*V_[i+1]
# o que cada junta faz (graus)
dobra0=6*mj(1.5,2.)-9*mj(2.7,3.7)+5*mj(4.0,4.5)-5*mj(4.6,5.15)+4*mj(5.2,5.7)+5*mj(5.9,6.7)-6*mj(6.9,7.4)+1.2*np.sin(1.7*t)*mj(1.5,1.9)*(1-mj(7.,7.4)); dobra_=dobra0; solto=mj(1.5,1.9)*(1-mj(7.05,7.45))
rola=mj(2.7,3.55)-mj(5.55,6.75); abre=mj(T_SOLTA-.10,T_SOLTA+.22)-mj(T_PEGA-.40,T_PEGA+.03); fim_=REAL(7.46)+2.14-6.04*(LENTO-1); I1=-31+4*rola+mola(33*abre,2.6,.62); I2=-21*rola+mola(atras(22*abre,.07),2.4,.55); S_=16.6+11.2*rola; an={n:QT.LAPIS[n][3] for n in LAP}; copo_=lambda n:np.array(LUGAR[n]); eixo=lambda n:np.array([math.sin(an[n]),math.cos(an[n])])
def junta(G):   # do lugar da pinca para o pulso, o antebraco e o giro da mao
    h=np.zeros(len(t)); 
    for _ in range(12):
        c,s=np.cos(h),np.sin(h); P_=G-np.stack([RP[0]*c-RP[1]*s,RP[0]*s+RP[1]*c],-1); D=OM-P_; d=np.hypot(D[:,0],D[:,1]); U=np.maximum(59+48*sm(150,205,d),(d-FBR)*1.012); al=(d*d+FBR**2-U*U)/(2*d); hh=np.sqrt(np.maximum(FBR**2-al*al,1.)); e=D/d[:,None]; E_=P_+e*al[:,None]+np.stack([-e[:,1],e[:,0]],-1)*hh[:,None]
        a=np.arctan2(*(E_-P_).T[::-1])-A0; br=np.arctan2(*(OM-E_).T[::-1])-B0; U_=U; h=.55*a+np.radians(dobra_)
    return P_,a,h,br,U_
lean=np.zeros(len(t)); OM=np.tile(OMBRO,(len(t),1)); esc=lambda h:np.radians(ESC)+h
# O QUE E SOLIDO (dono 22/12 05:05: "hitbox"): o copo tem boca e parede; os pontos da mao nunca atravessam a parede
frente=lambda x:np.where(np.abs(x-BOCA[0])<21.5,BOCA[1]+8.6*np.sqrt(np.clip(1-((x-BOCA[0])/18.6)**2,0,1)),1e4)
CORPO_MAO=[(427,645),(500,657),(546,646),(600,612),(650,634),(700,642),(750,634),(800,640),(812,684),(860,700)]
def bate(P_,h):   # quanto cada quadro entrou na parede do copo (pontos do quarto)
    c,s_=np.cos(h),np.sin(h); m=np.full(len(h),-99.)
    for q in CORPO_MAO: d=np.array(mp(*q))-PULSO; X=P_[:,0]+d[0]*c-d[1]*s_; Y=P_[:,1]+d[0]*s_+d[1]*c; m=np.maximum(m,Y+1.6-frente(X))
    return m
def pega_de(n,q0,q1): # onde da para apertar o lapis sem a mao bater no copo
    for p in np.arange(27.8,8,-.2):
        g=copo_(n)+eixo(n)*p; hh=h[q0:q1+1]; c,s_=np.cos(hh),np.sin(hh); W_=g-np.stack([RP[0]*c-RP[1]*s_,RP[0]*s_+RP[1]*c],-1)
        if bate(W_,hh).max()<=0: return float(p)
    return 8.
# A VIDA (dono 22/12 14:37, "pode fazer O QUE quiser"): nada disto e uma fita. Saem daqui movimentos separados, e quem manda em cada um, na hora, e vida.js:
#   mesa = o que as maos fazem (o relogio dela para e continua: o caderno e os lapis ficam como estao) - olhar e corpo = o quanto ela ja virou, de 0 a 1 - quarto = o que nao espera por ninguem - fala e pisca = o quanto abriu, o quanto fechou
# a ponta no papel: a letra e o coracao mandam; no ar, a soma dos gestos
tip=np.full((len(t),2),np.nan)
for i,ti in enumerate(t):
    if ti<TA[0]: tip[i]=V.nat(V.risco(WA[2],WA[3]))
    elif ti<=TA[1]: tip[i]=V.nat(V.risco(WA[2],WA[3]+(WA[4]-WA[3])*(ti-TA[0])/(TA[1]-TA[0])))
    elif ti<TB[0]: e=float(sm(TA[1],TB[0],ti)); a_,b_=V.nat(V.risco(WA[2],WA[4])),V.nat(V.risco(WB[2],WB[3])); tip[i]=a_+(b_-a_)*e+np.array([.3,-1.6])*math.sin(math.pi*e)
    elif ti<=TB[1]: tip[i]=V.nat(V.risco(WB[2],WB[3]+(WB[4]-WB[3])*(ti-TB[0])/(TB[1]-TB[0])))
FIMB,INI=V.nat(V.risco(WB[2],WB[4])),V.coracao(0); PEG={n:27.8 for n in LAP}
sobe_=np.zeros(len(t)); qd=lambda v:int(REAL(v)*FPS)
for volta in range(6):
    if volta==0: h=np.zeros(len(t))
    e=esc(h); g_esc=lambda p,i:np.array(p)+16.6*np.array([math.cos(e[i]),math.sin(e[i])]); i0,i1=int(TB[1]*FPS)+1,int(TC[0]*FPS); G0,G9=g_esc(FIMB,i0),g_esc(INI,i1); gm,gv=copo_('marrom')+eixo('marrom')*PEG['marrom'],copo_('vermelho')+eixo('vermelho')*PEG['vermelho']
    P1=G0+[6,-14]; em_=eixo('marrom'); ev_=eixo('vermelho')
    G=passa([(1.42,G0,1),(1.52,G0+[-.3,.7],0),(2.0,P1,0),(2.55,P1+[1.5,-1],0),(3.14,gm+[21,-52],0),(3.62,gm-em_*54+[1.5,0],0),(T_SOLTA,gm-em_*21,0),(4.34,gm-em_*17+[5,0],0),(4.72,(gm+gv)/2+[8,-31],0),(T_PEGA-.24,gv-ev_*11+[1.2,0],0),(T_PEGA+.02,gv,1),(5.62,gv-ev_*29+[1,0],0),(6.08,gv-ev_*29+(G9+[8,-16]-gv+ev_*29)*.38+[5,-3],0),(6.72,G9+[7,-13],0),(7.44,G9,1)])
    G[:,1]+=1.2*np.sin(1.7*t+.5)*(mj(1.5,1.95)-mj(2.4,2.9)); ok=~np.isnan(tip[:,0]); G[ok]=tip[ok]+16.6*r_(e[ok])
    for i,ti in enumerate(t):
        if ti>=TC[0]: G[i]=V.coracao(min(1,(ti-TC[0])/(TC[1]-TC[0])))+16.6*r_(e[i])
    G=G+mj(fim_,fim_+.5)[:,None]*np.array([6,-12]); ext=np.hypot(*(G-G0).T); ad=np.concatenate([ext[5:],np.repeat(ext[-1],5)]); lean=suave(ad,.16)/16.   # o tronco sai um instante antes da mao
    G[:,1]-=sobe_; no_ar=solto*(1-mj(T_PEGA-.4,T_PEGA-.06)*(1-mj(T_PEGA+.08,T_PEGA+.42))); mac=np.stack([suave(G[:,k_],.07) for k_ in(0,1)],-1); G=G+(mac-G)*no_ar[:,None]; PU,a,h,br,UU=junta(G); PEG={'marrom':22.,'vermelho':pega_de('vermelho',qd(T_PEGA-.1),qd(T_PEGA+.12))}; livre=1-mj(T_PEGA-.5,T_PEGA-.08)*(1-mj(T_PEGA+.1,T_PEGA+.5)); sobe_=np.maximum(sobe_*livre,suave(cv2.dilate(np.maximum(bate(PU,h)+sobe_*0,0.).reshape(-1,1),np.ones((13,1)))[:,0],.13)*livre+sobe_*livre*.0) if volta<4 else sobe_; vx,vy=[suave(np.gradient(PU[:,k_],1/FPS),.05) for k_ in(0,1)]; dobra_=dobra0+mola(np.clip(.085*vy-.02*vx,-11,11)*solto,2.2,.6)
    tq=np.radians(lean*.8); q_=OMBRO-QUADRIL; OM=QUADRIL+np.stack([q_[0]*np.cos(tq)+q_[1]*np.sin(tq)-lean*.6,-q_[0]*np.sin(tq)+q_[1]*np.cos(tq)-lean*.7],-1)
ar=mola(np.clip(.09*vy+.07*vx,-12,12)*solto,2.,.5); escreve=np.where((t<TB[1])|(t>TC[0]),1.,0.); vive=lambda f,p:np.sin(f*t+p)
DD={n:mola(atras(k1*abre+k2*solto,d),2.2,.55)-atras(ar,d)*k3+.9*vive(1.9,p)*(.4+solto)+1.1*escreve*vive(8.3,p) for n,(k1,k2,k3,d,p) in {'medio':(3,1,.35,.05,0.),'anelar':(6,3,.5,.10,.7),'minimo':(9,6,.7,.15,1.4)}.items()}; DP=-mola(7*abre,2.4,.6)-.6*vive(1.6,.4)*solto
D2={n:mola(atras(k1*abre+2*solto,.07),2.,.5)+.75*atras(DD[n]-suave(DD[n],.35),.07)-.5*atras(ar,.10+.04*i) for i,(n,k1) in enumerate((('medio',2),('anelar',6),('minimo',9)))}; DP2=mola(atras(-9*abre,.06),2.2,.5)+1.3*escreve*vive(8.3,.5)+.35*atras(ar,.05)*solto
I0=mola(6*abre,2.4,.6)-.25*ar*solto+.8*escreve*vive(8.3,.2); I1=I1-.35*atras(ar,.05)*solto*(.3+abre)+1.5*escreve*vive(8.3,-.2); I2=I2-.45*atras(ar,.09)*solto*(.3+abre)-1.8*escreve*vive(8.3,-.6)
olha=suave(mj(1.45,2.1)-mj(2.35,2.8),.05)
tr=lean*.8; cb=-2.6*olha+1.5*suave(lean,.2)/3.+suave(np.gradient(G[:,0],1/FPS),.12)*-.006
# ---------------------------------------------------------------- as chaves
arr=lambda q:[dict(time=round(float(x),5),value=round(float(y),4),curve='linear') for x,y in zip(t,q)]
def chave(b,prop,q): TL.append(dict(target='bone',id=b,property=prop,keys=arr(q)))
deg=np.degrees; BD={b['id']:b for b in BONES}
def leva(b,X,Y): chave(b,'x',X-CX); chave(b,'y',CY-Y)
leva('pulso',PU[:,0],PU[:,1]); chave('antebraco','rotation',BD['antebraco']['rotation']-deg(a)); chave('braco','rotation',BD['braco']['rotation']-deg(br-a)); chave('braco','scaleX',UU/UBR); chave('mao','rotation',BD['mao']['rotation']-deg(h)); chave('indicador-1','rotation',BD['indicador-1']['rotation']-I1); chave('indicador-2','rotation',BD['indicador-2']['rotation']-I2)
for n in DD: chave(n,'rotation',BD[n]['rotation']-DD[n])
for n in D2: chave(n+'-2','rotation',BD[n+'-2']['rotation']-D2[n])
chave('polegar-2','rotation',BD['polegar-2']['rotation']-DP2); chave('indicador-0','rotation',BD['indicador-0']['rotation']-I0)
chave('polegar','rotation',BD['polegar']['rotation']-DP)
alto=(mj(1.42,1.95)-mj(6.92,7.44)+mj(fim_,fim_+.5))*1.; leva('sombra-pulso',PU[:,0]+1+2*alto,PU[:,1]+2.4+13*alto); chave('sombra-antebraco','rotation',BD['antebraco']['rotation']-deg(a)); chave('sombra-mao','rotation',BD['mao']['rotation']-deg(h))
cor=lambda q:'#ffffff%02x'%int(q); TL.append(dict(target='slot',id='s-sombra',property='color',keys=[dict(time=float(x),value=cor(105-45*q),curve='linear') for x,q in zip(t[::3],alto[::3])]))
chave('tronco','rotation',BD['tronco']['rotation']+tr); chave('tronco','x',BD['tronco']['x']-lean*.6); chave('tronco','y',BD['tronco']['y']+lean*.7); chave('cabeca','rotation',BD['cabeca']['rotation']+cb)
# ---------------------------------------------------------------- TUDO TEM CORPO (dono 22/12 05:11: "nao apenas o copo, pense que todas as coisas tem hitbox")
SOLTA,PEGA=REAL(T_SOLTA),REAL(T_PEGA)
eixo_a=lambda x:np.stack([np.sin(x),np.cos(x)],-1); PTA_={}; ANG={}
for n in LAP:
    na_mao=(t<=SOLTA) if n=='marrom' else (t>=PEGA); fi=esc(h)+(math.pi/2-an[n]-esc(h))*np.clip(rola,0,1); PTA_[n]=np.where(na_mao[:,None],G-r_(fi)*(16.6+(PEG[n]-16.6)*rola)[:,None],copo_(n)); ANG[n]=np.where(na_mao,math.pi/2-fi,an[n])
q0=int(SOLTA*FPS); falta0=copo_('marrom')-PTA_['marrom'][q0]; vel0=(PTA_['marrom'][q0]-PTA_['marrom'][q0-2])*FPS/2; compr0=float(falta0@eixo('marrom')); v0=max(8.,float(vel0@eixo('marrom'))); tc_=np.clip(t-q0/FPS,0,None); anda=np.minimum(v0*tc_+230*tc_**2,compr0); T_BATE=q0/FPS+float(tc_[np.argmax(anda>=compr0-1e-6)]); de_lado=falta0-compr0*eixo('marrom'); cai=t>=q0/FPS
PTA_['marrom']=np.where(cai[:,None],PTA_['marrom'][q0]+eixo('marrom')*anda[:,None]+de_lado*sm(0,.16,tc_)[:,None],PTA_['marrom']); ANG['marrom']=np.where(cai,ANG['marrom'][q0]+(an['marrom']-ANG['marrom'][q0])*sm(0,.16,tc_),ANG['marrom'])
no_ar_perto={'marrom':(t>REAL(3.0))&(t<=SOLTA),'vermelho':(t>=PEGA)&(t<REAL(5.7))}; niveis=np.linspace(BOCA[1]-38,BOCA[1]-14,12)   # so perto das pontas: la embaixo, no copo, eles ja se encostam
def em(P_,A_,y): return P_[...,0]+(y-P_[...,1])*np.tan(A_)   # onde o lapis passa nessa altura
def empurra(j):   # quanto o vizinho tem de se inclinar para o lapis que passa caber ao lado dele
    th=np.zeros(len(t))
    for n in LAP:
        if n==j: continue
        lado=np.sign(LUGAR[j][0]-LUGAR[n][0])
        for y in niveis:
            xm=em(PTA_[n],ANG[n],y); y0,y1=PTA_[n][:,1],PTA_[n][:,1]+COMPR*np.cos(ANG[n]); xj=em(LUGAR[j],QT.LAPIS[j][3],y); ha=no_ar_perto[n]&(y>y0)&(y<y1)&(y>LUGAR[j][1]+3); falta=np.where(ha,4.6-lado*(xj-xm),0.); falta=np.where((falta>0)&(np.abs(xj-xm)<11),falta,0.); v=lado*falta/(PE[j][1]-y); th=np.where(np.abs(v)>np.abs(th),v,th)
    return np.clip(th,-.13,.13)
toque=np.zeros(len(t))
for q_,f_ in((T_BATE,.013),(PEGA+.05,.008)): u=np.clip(t-q_,0,None); toque+=np.where(t>=q_,f_*np.exp(-5.5*u)*np.sin(26*u),0.)   # o lapis bate no fundo: os outros tremem um nadinha
SAI={}
for k_,n in enumerate(OUTROS): SAI[n]=mola(suave(empurra(n),.02),3.6,.30)+toque*(1,-.8,.9,-1,.7)[k_]; chave('pe-'+n,'rotation',BD['pe-'+n]['rotation']+deg(SAI[n]))
def contatos():
    """cada par de coisas, em cada quadro: quanto um entrou no outro (0 = so encosta)"""
    R_={}; R_['mao x copo']=np.maximum(bate(PU,h),0)
    for n in LAP:
        x=em(PTA_[n],ANG[n],BOCA[1]+3); fundo=PTA_[n][:,1]+COMPR*np.cos(ANG[n]); R_[f'{n} x parede do copo']=np.where(no_ar_perto[n]&(fundo>BOCA[1]+6)&(np.abs(x-BOCA[0])<30),np.maximum(np.abs(x-BOCA[0])-16.5,0),0)
        for j in OUTROS:
            m=np.zeros(len(t))
            for y in niveis: lado=np.sign(LUGAR[j][0]-LUGAR[n][0]); y0,y1=PTA_[n][:,1],PTA_[n][:,1]+COMPR*np.cos(ANG[n]); xj=em(LUGAR[j],QT.LAPIS[j][3],y)+SAI[j]*(PE[j][1]-y); d=lado*(xj-em(PTA_[n],ANG[n],y)); m=np.maximum(m,np.where(no_ar_perto[n]&(y>y0)&(y<y1)&(y>LUGAR[j][1]+3)&(np.abs(d)<11),4.2-d,0))
            R_[f'{n} x {j}']=np.maximum(m,0)
    # o aro nao entra na lista: ele flutua em cima da cabeca, do lado de ca do braco (outra profundidade)
    th=np.radians(tr); q=np.array(R(612,280))-QUADRIL; fx=QUADRIL[0]+q[0]*np.cos(th)+q[1]*np.sin(th)-lean*.6; R_['rosto x copo']=np.maximum(BOCA[0]+21.5-fx,0); return R_
for n in LAP: leva('lapis-'+n,PTA_[n][:,0],PTA_[n][:,1]); chave('lapis-'+n,'rotation',-90+deg(ANG[n]))
TL.append(dict(target='slot',id='s-dentro',property='color',keys=[dict(time=float(x),value=cor(255*q),curve='linear') for x,q in zip(t,1-np.clip(abre*2.2,0,1))]))
_q0=len(TL); tw=t[::6]; volta_certa=lambda w_:max(1,round(w_*DUR/(2*math.pi)))*2*math.pi/DUR   # tudo no quarto da voltas inteiras: a emenda nao aparece
hexa=lambda q:'#ffffff%02x'%int(255*float(np.clip(q,0,1))); brilha=lambda n,q,tt=tw:TL.append(dict(target='slot',id='s-'+n,property='color',keys=[dict(time=float(x),value=hexa(y),curve='linear') for x,y in zip(tt,q)]))
for n,fa,w_,mx in VIDA: brilha(n,mx*np.clip(.35+.65*np.sin(volta_certa(w_*2*math.pi/2.6)*tw+fa),0,1)**1.5)
brilha('feixe',.20+.12*np.sin(tw*volta_certa(.9))+.05*np.sin(tw*volta_certa(2.1)+1)); brilha('quadro-luz',.10+.07*np.sin(tw*volta_certa(1.3)))
tc=t; uc=np.clip((tc-9.75)/.75,0,1); leva('cadente',1536-52*uc,36+27.6*uc); TL.append(dict(target='slot',id='s-cadente',property='color',keys=[dict(time=float(x),value=hexa(y),curve='linear') for x,y in zip(tc[::2],(np.sin(math.pi*uc)**.7*(uc>0)*(uc<1))[::2])]))
# O VENTO (dono 22/12 13:13): UM so, nasce na janela e atravessa o quarto; quem esta mais longe sente depois. E forca de verdade, do proprio OpenBone: cada coisa cede conforme o peso
JANELA=1480.; RAJ=((2.6,1.),(8.6,.75),(14.1,1.15)); w0_=2*math.pi/DUR
def sopro(x_):   # a forca do vento num lugar do quarto, em cada quadro (a volta fecha: o fim emenda no comeco)
    z=(t-abs(JANELA-x_)/520.)%DUR; v=.22+.10*np.sin(3*w0_*z)+.07*np.sin(7*w0_*z+1.)+.05*np.sin(13*w0_*z+2.)
    for q,f in RAJ: d=(z-q)%DUR; v=v+f*(1-np.exp(-d/.28))*np.exp(-d/1.05)*1.55*(1+.22*np.sin(7.5*d))
    return v
def no_vento(id_,x_,forca,sobe=0.):   # liga o vento num osso que ja tem fisica
    for p_,f in(('wind',-forca),('gravity',-sobe)):
        if f: TL.append(dict(target='physics',id=id_,property=p_,keys=[dict(time=round(float(q),4),value=round(float(v),2),curve='linear') for q,v in zip(t[::3],f*sopro(x_)[::3])]))
for n,x_,k1 in(('plantinha',1483.,1.),('planta',1115.,.62)):
    for b,(gr,rig,amo) in {'1':(1.5,30,2.2),'2':(3.2,20,1.5),'e':(3.6,26,1.3),'d':(4.2,24,1.2)}.items():   # quanto entorta na rajada (graus), a firmeza e o amortecimento
        L=BD[f'{n}-{b}']['length']; f_=math.tan(rad(gr*(1.5 if n=='plantinha' else 1)))*L*rig*k1; FIS.append(dict(id=f'f-{n}-{b}',name=f'{n}-{b}',bone=f'{n}-{b}',x=0,y=0,rotate=1,scaleX=0,inertia=1,strength=rig*k1,damping=amo,mass=1,gravity=0,wind=0,mix=1,fps=60)); no_vento(f'f-{n}-{b}',x_,f_,f_*.8 if b in'ed' else 0.)
for n in CAB_X:
    for i in range(3): z=next(q for q in FIS if q['id']==f'f-{n}{i}'); L=BD[f'cabelo-{n}{i+1}']['length']; no_vento(z['id'],R(CAB_X[n][i][0],0)[0],math.tan(rad((1.8,3.4,5.2)[i]*SOLTURA[n]))*L*z['strength'])
no_vento('f-aro',R(770,0)[0],55.)
QUARTO=TL[_q0:]; del TL[_q0:]; MESA=list(TL); TL.clear()
# o corpo: as costas giram por baixo da blusa (o meio anda mais que as beiradas) e o ombro de ca recua com a manga
def costas(n):
    q=nos_(n); x,y=q.T
    if n=='corpo': u_=np.clip((x-640)/335,0,1); f=np.sin(math.pi*u_)**.8*(1-sm(560,720,y)); return np.stack([36*f,12*f*(1-u_)],-1)/K_
    f=sm(585,715,x)*(1-sm(640,730,y)); return np.stack([24*f,7*f],-1)/K_
# o rosto: as malhas se dobram pela mesma linha, um desenho vai cobrindo o outro; as pontas do cabelo chegam depois e passam um pouco
dob=lambda n,ks:TL.append(dict(target='deform',id='s-'+n,attachment=n,property='offsets',keys=[dict(time=round(float(a_),4),value=v_,curve=c_) for a_,v_,c_ in ks]))
TV=np.unique(np.r_[np.linspace(0,.2,41),np.linspace(.2,1,65)])   # as alturas da virada
_nt=nos_('cabelo-tras'); dob('cabelo-tras',[(a_,empurra_nos('cabelo-tras',RBFInterpolator(MARCAS[FICA,0],(alvo(a_)-MARCAS[FICA,0])/K_,kernel='thin_plate_spline',smoothing=2.)(_nt)),'linear') for a_ in TV])
for q_,n in enumerate(VIRADA):
    lo,hi=LUG[max(q_-1,0)],LUG[min(q_+1,len(LUG)-1)]; dob(n,[(a_,dobra(n,q_,a_),'linear') for a_ in np.unique(np.r_[lo,TV[(TV>lo)&(TV<hi)],hi])])
at_=ANEXOS['s-boca']['boca']; yb_=(CY-np.array(at_['vertices'])[1::2]-R(0,0)[1])*K_   # o osso aponta para baixo: abrir a boca e andar no x dele
boca=lambda o:[round(float(q),2) for v in (o-1)*(yb_-350)/K_ for q in(v,0.)]
alfa=lambda n,ks:TL.append(dict(target='slot',id='s-'+n,property='color',keys=[dict(time=float(a_),value='#ffffff%02x'%int(255*v_),curve='linear') for a_,v_ in ks])); en=lambda a,b,u:a+(b-a)*u
# a troca de um desenho pelo outro (dono 22/12 14:25, "ao vivo ela da uns flickers"): o de cima cobre TUDO primeiro, so depois o de baixo sai; caia onde cair o quadro do celular, nunca se ve atraves dela
no_vao=lambda k_,f_:LUG[k_-1]+f_*(LUG[k_]-LUG[k_-1])
def troca(q_): return ([(0.,0.),(no_vao(q_,.33),0.),(no_vao(q_,.63),1.)] if q_ else [(0.,1.)])+([(no_vao(q_+1,.63),1.),(no_vao(q_+1,.78),0.)] if q_<len(LUG)-1 else [])
for q_,n in enumerate(VIRADA): alfa(n,troca(q_))
for n in('cabeca-nua','rosto-de-costas'): alfa(n,troca(0))
_q=VIRADA.index('virada-14'); _nm=nos_('mecha-de-la'); LA0=.47   # a mecha do outro lado: escondida atras do rosto no perfil, encontra a do desenho 14 na hora da troca
dob('mecha-de-la',[(a_,(np.array(dobra('mecha-de-la',_q,a_))+np.array(empurra_nos('mecha-de-la',np.stack([(1-sm(LA0,LUG[_q],a_))*(30+40*sm(340,465,_nm[:,1]))/K_,0*_nm[:,0]],-1)))).round(2).tolist(),'linear') for a_ in np.unique(np.r_[LA0,TV[(TV>LA0)&(TV<LUG[_q+1])],LUG[_q],LUG[_q+1]])])
alfa('mecha-de-la',[(.53,0.),(.58,1.)]+troca(_q)[-2:])
alfa('sombra-rosto',[(0.,0.),(1.,1.)]); alfa('sombra-cabelo',[(0.,1.),(1.,0.)]); OLHAR=list(TL); TL.clear()
for n in('corpo','braco-esquerdo'): dob(n,[(0.,empurra_nos(n,costas(n)*0.),'linear'),(1.,empurra_nos(n,costas(n)),'linear')])
CORPO_=list(TL); TL.clear(); dob('boca',[(0.,boca(.35),'linear'),(1.,boca(1.),'linear')]); alfa('boca',[(0.,0.),(.05,0.),(.17,1.)]); FALA=list(TL); TL.clear(); alfa('olhos',[(0.,0.),(1.,1.)]); PISCA=list(TL); TL.clear()
# O ARO: gira por dentro e tem corpo (dono 05:11: tudo tem hitbox): e leve, entao quem cede e ele, que sobe um nada quando a mao chega perto
gi=-volta_certa(2*math.pi/V.T)*t; ta=t[::6]
for i in range(6):
    an_=gi[::6]+i*math.pi/3; X_,Y_=ponto_aro(*volta_(an_)); L_=[no_osso('aro',x,y) for x,y in zip(X_,Y_)]
    for k_,pr_ in enumerate('xy'): TL.append(dict(target='bone',id=f'ponta-{i}',property=pr_,keys=[dict(time=round(float(x),4),value=round(float(l[k_]),4),curve='linear') for x,l in zip(ta,L_)]))
    f_=np.sin(gi+i*math.pi/3)>0; mu=np.r_[0,np.flatnonzero(np.diff(f_.astype(int)))+1]
    for lado,q in(('tras',f_),('frente',~f_)): TL.append(dict(target='slot',id=f's-ponta-{i}-{lado}',property='color',keys=[dict(time=float(t[m]),value='#ffffffff' if q[m] else '#ffffff00',curve='stepped') for m in mu]))
CA_=np.array(W['cabeca'][:2]); gira=lambda d,x:np.stack([d[...,0]*np.cos(x)-d[...,1]*np.sin(x),d[...,0]*np.sin(x)+d[...,1]*np.cos(x)],-1); QUARTO+=TL; TL.clear(); cai_=np.radians(-tr); th_=cai_-np.radians(cb); base_=QUADRIL+gira(np.tile(CA_-QUADRIL,(len(t),1)),cai_)+np.stack([-lean*.6,-lean*.7],-1)
VOLTA=np.array([ponto_aro(*volta_(q)) for q in np.linspace(0,2*math.pi,72,endpoint=False)]); ar_=np.stack([base_+gira(np.tile(v-CA_,(len(t),1)),th_) for v in VOLTA],1)   # [quadro, ponto da volta, xy]
cols=np.arange(200,400,12); topo_=np.array([(x*2,2*float(np.argmax(am[:,x]>.5))) for x in cols if (am[:,x]>.5).any()]); mao_=np.stack([PU+gira(np.tile(np.array(mp(*q))-PULSO,(len(t),1)),h) for q in topo_],1)   # o contorno de cima da mao
def aperta_(L,folga=4.):   # quanto falta para o anel, L pontos mais alto, passar por cima da mao
    y_=ar_[...,1]-L[:,None]; d=np.abs(ar_[:,:,None,0]-mao_[:,None,:,0])<3; return np.where(d,y_[:,:,None]+folga-mao_[:,None,:,1],-99.).max((1,2))
cede=np.zeros(len(t)); encosta=aperta_(cede); cede=suave(cv2.dilate(np.clip(encosta,0,22).reshape(-1,1),np.ones((11,1)))[:,0],.14); chave('aro','x',BD['aro']['x']+cede)
print('aro: a mao entrava ate %.1f; ele sobe ate %.1f; sobra dentro %.1f'%(encosta.max()-4,cede.max(),max(0,aperta_(cede).max()-4)))
nomes=['s-'+s['name'] for s in SLOTS]; atras_=['s-aro-tras']+[f's-ponta-{i}-tras' for i in range(6)]; nomes=[n for n in nomes if n not in atras_]; k_=nomes.index('s-corpo'); nomes[k_:k_]=atras_
def ordem(cima):   # quem esta na mao passa entre o indicador e o polegar; quem ficou no copo fica com os outros
    o=[s for s in nomes if s not in('s-lapis-marrom','s-lapis-vermelho','s-copo-frente')]; k_=o.index('s-copo-amarelo')+1; fora=[n for n in LAP if n not in cima]
    for n in fora: o.insert(k_ if n=='marrom' else o.index('s-copo-laranja'),'s-lapis-'+n)
    p=o.index('s-polegar'); o[p:p]=['s-lapis-'+n for n in cima]; return o
def com_frente(o,na_frente): o=list(o); o.insert(o.index('s-polegar')+1 if na_frente else o.index('s-dentro'),'s-copo-frente'); return o
TL.append(dict(target='drawOrder',id='skeleton',property='order',keys=[dict(time=REAL(x),value=o,curve='stepped') for x,o in((0.,com_frente(ordem(['marrom']),False)),(3.6,com_frente(ordem(['marrom']),True)),(4.5,com_frente(ordem([]),False)),(4.78,com_frente(ordem(['vermelho']),True)),(5.75,com_frente(ordem(['vermelho']),False)))]))
SLOTS.sort(key=lambda s:com_frente(ordem(['marrom']),False).index(s['id']))
MESA+=TL; FIM_MESA=float(REAL(fim_+.5))+.1
def ate(L,fim):   # as chaves ate o fim deste movimento
    o=[]
    for z in L: k=[q for q in z['keys'] if q['time']<=fim+1e-6]; o.append({**z,'keys':k}) if k else None
    return o
anima=lambda n,L,d: dict(id=n,name=n,duration=d,timelines=L,events=[])
doc=dict(format='openbone',version=1,name='Stella',width=AW,height=AH,originX=CX-AX,originY=CY-AY,background='#0b1020',fps=FPS,images=IMG,skeleton=dict(bones=BONES,slots=SLOTS,skins=[dict(id='pele',name='default',attachments=ANEXOS)],ik=[],transform=[],path=[],physics=FIS),events=[],animations=[anima('quarto',ate(QUARTO,DUR),DUR),anima('mesa',ate(MESA,FIM_MESA),FIM_MESA),anima('olhar',OLHAR,1.),anima('corpo',CORPO_,1.),anima('fala',FALA,1.),anima('pisca',PISCA,1.)],stateMachines=[],scripts=[])
# o que o corpo precisa saber de si para se mexer sozinho (vida.js)
_o=no_osso('tronco',*OMBRO); _r=lambda q:round(float(q),4)
VIDA_=dict(gira=GIRA,ombro=[_r(v) for v in _o],cx=CX,cy=CY,antebraco=_r(FBR),braco=_r(UBR),A0=_r(A0),B0=_r(B0),solta=_r(SOLTA),pega=_r(PEGA),fim=_r(FIM_MESA),escreve=[[_r(v) for v in z] for z in(TA,TB,TC)],toca=_r(REAL(7.44)),olha=[_r(v) for v in atras(olha,.12)[::3]],pisca_em=.10,
    mechas={f'cabelo-{n}{i+1}':dict(a=_r(am*(.35 if n in('frente','nuca') else 1)),f=_r(1.9-.2*i),d=d_,folga=0 if n=='c' else (.10,.14,.18)[i]) for n in CAB_X for i,(am,d_) in enumerate(((5,.05),(9,.10),(13,.16)))})
if __name__=='__main__':
    json.dump(doc,open(sys.argv[1],'w')); json.dump(VIDA_,open(sys.argv[1].replace('.obone','')+'.vida.json','w')); pr=deg(h-a); v=np.hypot(*np.diff(PU,axis=0).T); [print('  contato',k_,'entra ate %.1f'%v.max(),'em',int((v>.4).sum()),'quadros, perto de',round(float(t[v.argmax()]),2),'s') for k_,v in contatos().items() if v.max()>.4]; print('pega o lapis a',{n:round(p,1) for n,p in PEG.items()},'| mao dentro da parede do copo: no maximo %.1f ponto'%max(0,bate(PU,h).max()),'em',int((bate(PU,h)>.3).sum()),'quadros | braco estica ate %.2f'%(UU.max()/UBR),'pulso dobra de %.0f a %.0f graus'%(pr.min(),pr.max()),'| maior giro da mao por quadro %.1f'%np.abs(np.diff(deg(h))).max(),'| maior passo do pulso %.1f'%v.max(),'| tronco',round(tr.min(),1),round(tr.max(),1),'| imagens',len(IMG))
