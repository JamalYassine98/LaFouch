"""A STELLA COM OSSOS (dono 22/12 04:25: "parece um conjunto de PNG onde o braco estica"; 04:26: "existem FERRAMENTAS que permitem animar").
Aqui se monta o arquivo do OpenBone (MIT, github.com/UXCentury/open-bone): as pinturas do Flow viram malha, a malha segue os ossos e o cabelo tem fisica.
NENHUMA FIGURA E TROCADA: a mao e uma so; o pulso curva a pele, o indicador dobra nas duas juntas dele e o lapis rola entre o indicador e o polegar.
   python3 ossos.py saida.obone      (depois: pnpm -s cli export saida.obone --format mp4 ...)"""
import cv2,numpy as np,math,json,base64,sys
import mesa as V,mao as M,quarto as QT,aro as I
from comum import *
FPS=30; CX,CY=922.,900.; AX,AY,AW,AH=682,360,480,540   # a origem do esqueleto e o pedaco do quarto que se ve (pontos do quarto)
rad=math.radians
# ---------------------------------------------------------------- o documento
IMG=[]; BONES=[]; SLOTS=[]; ANEXOS={}; FIS=[]; TL=[]; W={}
def imagem(nome,cor,a=None):
    c=cor.clip(0,255).astype(np.uint8); ok,b=cv2.imencode('.png',c if a is None else np.dstack([c,(a.clip(0,1)*255+.5).astype(np.uint8)])); IMG.append(dict(id='i-'+nome,name=nome,src='data:image/png;base64,'+base64.b64encode(b).decode(),width=c.shape[1],height=c.shape[0])); return 'i-'+nome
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
mp=lambda x,y:(M.OR[0]+x/10,M.OR[1]+y/10); PULSO=mp(750,556); PINCA_=np.array(mp(424,546)); PIP,DIP,PTA=(425,408),(365,468),(300,522)
B=lambda px,py:(860+px/4,515+py/4)   # um ponto da pintura dela (mesa.py)
osso('raiz',None,CX,CY); osso('tronco','raiz',1004,806,-94,150); osso('cabeca','tronco',*B(560,440),-90,95)
CAB_X={'a':430,'b':610,'c':780}; NIV=[430,610,775,930]
for n,x in CAB_X.items():
    for i in range(3): xx_=x+(12 if n=='c' else -8 if n=='a' else 0)*i; osso(f'cabelo-{n}{i+1}',f'cabelo-{n}{i}' if i else 'cabeca',*B(xx_,NIV[i]),90,(NIV[i+1]-NIV[i])/4)
osso('aro','cabeca',*B(510,60),-90,20)
for s in('','sombra-'):
    osso(s+'pulso','raiz',*PULSO); osso(s+'antebraco',s+'pulso',*PULSO,M.DESCANSO*180/math.pi,72); osso(s+'mao',s+'pulso',*PULSO,180,40)
osso('indicador-1','mao',*mp(*PIP),135,8.5); osso('indicador-2','indicador-1',*mp(*DIP),140,8.5); LAP=('marrom','vermelho')
for n in LAP: osso('lapis-'+n,'raiz',*V.LUGAR[n],90-math.degrees(QT.LAPIS[n][3]),60)
# ---------------------------------------------------------------- as pecas
f=V.monta({'cadeira':(0,0,0),'lapis':(0,0,0),'copo':(*V.COPO,1.)},0.,0.,no_copo=[]); V.poe_(f,V.P_['sentada']); g=f[:900,2:1602].copy(); V.Q.luz(g,0.); f[:900,2:1602]=g
slot('quarto','raiz',quadro_('quarto',imagem('quarto',cv2.resize(f[AY:AY+AH,AX:AX+AW],None,fx=2,fy=2,interpolation=cv2.INTER_LANCZOS4)),'raiz',AX+AW/2,AY+AH/2,AW,AH))
# a tinta: nasce onde a ponta passou
WA,WB=V.PAL[-2],V.PAL[-1]; TA,TB=(.10,.10+WA[1]-WA[0]),(.86,.86+WB[1]-WB[0]); TC=(7.46,9.56); GT=5; bx,by,bw,bh=832,630,140,95; NT=24
def tinta(t):
    a=np.zeros((bh*GT,bw*GT),np.uint8); c=np.zeros_like(a); L=lambda im,p,es:cv2.polylines(im,[np.int32((np.array(p)-[bx,by])*GT*16)],False,255,es,cv2.LINE_AA,4); q=[(lv,x,y,1.) for lv,p_ in V.FEITAS for x,y in p_]+[(p[2],p[3],p[4],1.) for p in V.PAL[:-2]]+[(p[2],p[3],p[4],float(np.clip((t-z[0])/(z[1]-z[0]),0,1))) for p,z in((WA,TA),(WB,TB))]
    for lv,x,y,e in q:
        if e>0: L(a,[V.nat(V.risco(lv,z)) for z in np.arange(x,x+(y-x)*e+.002,.003)],3)
    e=np.clip((t-TC[0])/(TC[1]-TC[0]),0,1)
    if e>0: L(c,[V.coracao(z) for z in np.linspace(0,e,70)],6)
    A_=np.maximum(a*.5,c*.86)/255; cor=np.where((c>0)[...,None],np.array((62,58,205),f32),np.array((92,100,116),f32)); return cor,A_.astype(f32)
TQ=sorted({*np.round(np.arange(0,TB[1]+.08,1/NT),4),*np.round(np.arange(TC[0],TC[1]+.08,1/NT),4)}); slot('tinta','raiz',dict(type='sequence',name='tinta',frames=[dict(image=imagem(f'tinta-{i}',*tinta(t))) for i,t in enumerate(TQ)],x=bx+bw/2-CX,y=CY-by-bh/2,rotation=0,scaleX=1,scaleY=1,width=bw,height=bh,color='#ffffff',fps=0.0001,mode='holdLast',offset=0))
TL.append(dict(target='sequence',id='s-tinta',attachment='tinta',property='frame',keys=[dict(time=float(t),value=i,curve='stepped') for i,t in enumerate(TQ)]))
# o braco: a mesma pintura (meia.png) em tres camadas - a mao com a manga, o indicador e o polegar
cm,am=M._le('meia'); cm=cm*M.TOM; yy,xx=np.mgrid[0:450,0:800].astype(f32)*2; pol=lambda p,s=.7:bl(cv2.fillPoly(np.zeros((450,800),np.uint8),[np.int32(np.array(p)/2)],1).astype(f32),s); HX,HY=mp(0,0)
IND=[(560,325),(410,355),(272,480),(272,550),(340,550),(402,492),(440,449),(470,438),(520,431),(530,392),(560,385)]; POL=[(396,548),(406,520),(440,503),(490,486),(545,480),(592,474),(562,520),(512,572),(470,588),(425,586),(400,570)]
dv=np.array([-.707,.707]); no_dedo=lambda x,y,p:(x-p[0])*dv[0]+(y-p[1])*dv[1]   # quanto andou pelo dedo
ind=pol(IND); base=am*(1-ind*(no_dedo(xx,yy,PIP)>-6)); xc=lambda y:np.interp(y,M._yc*2,np.array([846,826,808,794,794,803,814.]))
def pesos_braco(s):
    def q(X,Y): x,y=(X-HX)*10,(Y-HY)*10; e=sm(-125,-4,x-xc(y)); return {s+'mao':1-e,s+'antebraco':e}   # o pulso: a pele curva aos poucos; o punho da manga nao entorta
    return q
def pesos_ind(X,Y):
    x,y=(X-HX)*10,(Y-HY)*10; a1=sm(-24,24,no_dedo(x,y,PIP)); a2=sm(-20,20,no_dedo(x,y,DIP)); return {'mao':1-a1,'indicador-1':a1*(1-a2),'indicador-2':a1*a2}
def recorte(nome,a,x0,y0,x1,y1,nx,ny,pesos): i=imagem(nome,cm[y0//2:y1//2,x0//2:x1//2],a[y0//2:y1//2,x0//2:x1//2]); return malha(nome,i,*mp(x0,y0),(x1-x0)/10,(y1-y0)/10,nx,ny,pesos)
so=bl(am,9); sb=malha('sombra',imagem('sombra',np.zeros((450,800,3),f32)+[16,10,8],so),*mp(0,0),160,90,40,22,pesos_braco('sombra-')); slot('sombra','raiz',sb,'#ffffff55')
def lapis_(n,b): c,a=QT.LAPIS[n][:2]; e=QT.NOC/6; x,y,an=*QT.LAPIS[n][2],QT.LAPIS[n][3]; h,w=a.shape; x,y=x+V.COPO[0],y+V.COPO[1]; k_=(h/2-6)*e; return quadro_(n,imagem('lapis-'+n,c*(M.TOM if n in LAP else 1),a),b,x+math.sin(an)*k_,y+math.cos(an)*k_,w*e,h*e,-math.degrees(an))
for n in('laranja','verde','amarelo','turquesa','roxo'): slot('copo-'+n,'raiz',lapis_(n,'raiz'))
cf,af=M._le('fechada'); dent=af*pol([(404,392),(440,380),(530,395),(528,470),(480,500),(420,540),(404,520)],2.); i_=imagem('dentro',(cf*M.TOM)[140:300,180:290],dent[140:300,180:290]); slot('dentro','mao',malha('dentro',i_,*mp(360,280),22,32,10,14,pesos_braco('')))
slot('mao','mao',recorte('mao',base,340,280,1600,900,63,31,pesos_braco(''))); slot('indicador','mao',recorte('indicador',am*ind,260,310,580,560,32,25,pesos_ind))
for n in LAP: slot('lapis-'+n,'lapis-'+n,lapis_(n,'lapis-'+n))
slot('polegar','mao',recorte('polegar',am*pol(POL,.5),380,460,610,600,12,8,pesos_braco('')))
c_=QT._c; slot('copo-frente','raiz',quadro_('copo-frente',imagem('copo-frente',c_['cor'],QT._fr),'raiz',c_['x']+V.COPO[0]+c_['a'].shape[1]/2,c_['y']+V.COPO[1]+c_['a'].shape[0]/2,c_['a'].shape[1],c_['a'].shape[0]))
# ela: o tronco, a cabeca e o cabelo na mesma pintura; os pesos dizem quem segue quem
pc,pa=cv2.resize(V.C*V.A[...,None],None,fx=.75,fy=.75,interpolation=cv2.INTER_AREA),cv2.resize(V.A,None,fx=.75,fy=.75,interpolation=cv2.INTER_AREA); m=np.maximum(pa,.02)[...,None]
def pesos_corpo(X,Y):
    x,y=(X-860)*4,(Y-515)*4; px=np.clip(x+V.ox,0,V.w*V.S-1).astype(int); py=np.clip(y+V.oy,0,V.h*V.S-1).astype(int); cab=V.wp[py,px]; tro=V.wt[py,px]; ca=bl(V.ca.astype(f32),14)[py,px]*sm(380,640,y); r=dict(raiz=(1-ca)*(1-cab)*(1-tro),tronco=(1-ca)*(1-cab)*tro,cabeca=(1-ca)*cab); d={n:np.exp(-((x-q)/95.)**2)+1e-4 for n,q in CAB_X.items()}; T_=sum(d.values())
    for n in CAB_X: a=sm(NIV[1]-60,NIV[1]+60,y); b=sm(NIV[2]-60,NIV[2]+60,y); u=ca*d[n]/T_; r[f'cabelo-{n}1']=u*(1-a); r[f'cabelo-{n}2']=u*a*(1-b); r[f'cabelo-{n}3']=u*a*b
    return r
slot('ela','cabeca',malha('ela',imagem('ela',pc/m,pa),V.X0+2,V.Y0,V.w,V.h,36,40,pesos_corpo))
# o aro: seis pontas, sempre
FO=24; I.H,I.W=(V.h+FO)*2,V.w*2; A2=np.pad(cv2.resize(V.A,(V.w*2,V.h*2),interpolation=cv2.INTER_AREA),((FO*2,0),(0,0))); Pa=dict(cabeca=495/V.S,topo=((V.ox+509.5)/V.S,(V.oy+52)/V.S+FO)); M2=np.float32([[2,0,0],[0,2,0]]); FA=12; DUR=10.2
def aro_(v): z0,z1=[I.o_aro(np.full(((V.h+FO)*2,V.w*2,3),q,f32),A2,M2,Pa,-v)[:180+FO*2] for q in(0.,255.)]; a=np.maximum((1-(z1-z0)/255).max(2),z0.max(2)/255).clip(0,1); a[a<.006]=0; return z0/np.maximum(a,.01)[...,None],a
NA=int(DUR*FA)+2; hx,hy=no_osso('aro',V.X0+2+V.w/2,V.Y0+45-FO/2); slot('aro','aro',dict(type='sequence',name='aro',frames=[dict(image=imagem(f'aro-{i}',*aro_(2*math.pi*i/FA/V.T))) for i in range(NA)],x=hx,y=hy,rotation=-90,scaleX=1,scaleY=1,width=V.w,height=90+FO,color='#ffffff',fps=FA,mode='holdLast',offset=0))
for n in CAB_X:
    for i in range(3): FIS.append(dict(id=f'f-{n}{i}',name=f'cabelo-{n}{i+1}',bone=f'cabelo-{n}{i+1}',x=0,y=0,rotate=1,scaleX=0,inertia=[.45,.6,.75][i],strength=[85,60,45][i],damping=[3.2,2.4,2.][i],mass=1,gravity=0,wind=0,mix=1,fps=60))
FIS.append(dict(id='f-aro',name='aro',bone='aro',x=.35,y=.35,rotate=.5,scaleX=0,inertia=.5,strength=70,damping=4,mass=1,gravity=0,wind=0,mix=1,fps=60))
# ---------------------------------------------------------------- O MOVIMENTO: cada gesto comeca antes de o outro acabar; o corpo sai primeiro, a mao depois
t=np.arange(int(DUR*FPS)+1)/FPS; mj=lambda a,b:(lambda u:u**3*(10-15*u+6*u*u))(np.clip((t-a)/(b-a),0,1)); suave=lambda q,s:cv2.GaussianBlur(np.asarray(q,np.float64).reshape(-1,1),(1,0) if 0 else (1,2*int(4*s*FPS)+1),0,sigmaY=s*FPS,borderType=cv2.BORDER_REPLICATE)[:,0]; lomba=lambda a,b:np.sin(math.pi*mj(a,b))
ESC=-51.3; r_=lambda a:np.stack([np.cos(a),np.sin(a)],-1); RP=(PINCA_-PULSO)
# o que cada junta faz (graus)
dobra_=7*mj(1.5,2.)-13*mj(2.75,3.6)+4*mj(4.3,4.7)-4*mj(4.9,5.4)+13*mj(6.2,6.9)-7*mj(7.,7.4)+1.2*np.sin(2*t)*mj(1.5,1.9)*(1-mj(7.,7.4))
rola=mj(2.75,3.65)-mj(6.1,7.05); abre=mj(4.12,4.34)-mj(5.42,5.64); I1=-31+4*rola+36*abre; I2=-21*rola+(24)*abre; S_=16.6+11.2*rola; an={n:QT.LAPIS[n][3] for n in LAP}; copo_=lambda n:np.array(V.LUGAR[n]); eixo=lambda n:np.array([math.sin(an[n]),math.cos(an[n])])
def junta(G):   # do lugar da pinca para o pulso, o antebraco e o giro da mao
    h=np.zeros(len(t)); 
    for _ in range(12):
        c,s=np.cos(h),np.sin(h); P_=G-np.stack([RP[0]*c-RP[1]*s,RP[0]*s+RP[1]*c],-1); D=P_-PULSO; q=sm(8,75,np.hypot(D[:,0],D[:,1])); ob=np.array(M.OMBRO)+np.stack([-lean*2.6,-lean*1.1],-1); co=np.array(M.COTOVELO)+(ob-M.COTOVELO)*q[:,None]; a=np.arctan2(co[:,1]-P_[:,1],co[:,0]-P_[:,0])-M.DESCANSO; h=.6*a+np.radians(dobra_)
    return P_,a,h
lean=np.zeros(len(t)); esc=lambda h:np.radians(ESC)+h
# a ponta no papel: a letra e o coracao mandam; no ar, a soma dos gestos
tip=np.full((len(t),2),np.nan)
for i,ti in enumerate(t):
    if ti<TA[0]: tip[i]=V.nat(V.risco(WA[2],WA[3]))
    elif ti<=TA[1]: tip[i]=V.nat(V.risco(WA[2],WA[3]+(WA[4]-WA[3])*(ti-TA[0])/(TA[1]-TA[0])))
    elif ti<TB[0]: e=float(sm(TA[1],TB[0],ti)); a_,b_=V.nat(V.risco(WA[2],WA[4])),V.nat(V.risco(WB[2],WB[3])); tip[i]=a_+(b_-a_)*e+np.array([.3,-1.6])*math.sin(math.pi*e)
    elif ti<=TB[1]: tip[i]=V.nat(V.risco(WB[2],WB[3]+(WB[4]-WB[3])*(ti-TB[0])/(TB[1]-TB[0])))
FIMB,INI=V.nat(V.risco(WB[2],WB[4])),V.coracao(0); PEG=27.8
for volta in range(3):
    if volta==0: h=np.zeros(len(t))
    e=esc(h); g_esc=lambda p,i:np.array(p)+16.6*np.array([math.cos(e[i]),math.sin(e[i])]); i0,i1=int(TB[1]*FPS)+1,int(TC[0]*FPS); G0,G9=g_esc(FIMB,i0),g_esc(INI,i1); gm,gv=copo_('marrom')+eixo('marrom')*PEG,copo_('vermelho')+eixo('vermelho')*PEG
    P0=G0; P1=P0+[7,-15]; P2=gm-eixo('marrom')*47; P3=gm; P4=gm+[5,-43]; P5=gv-eixo('vermelho')*30+[2,0]; P6=gv; P7=gv-eixo('vermelho')*46; P8=G9+[8,-17]
    G=P0+0*tip+0; G=np.tile(P0,(len(t),1)); soma=lambda a,b,d:mj(a,b)[:,None]*np.asarray(d); G=G+soma(1.42,1.95,P1-P0)+soma(2.62,3.72,P2-P1)+lomba(2.62,3.72)[:,None]*[4,-7]+soma(3.5,4.14,P3-P2)+soma(4.24,4.72,P4-P3)+soma(4.5,5.12,P5-P4)+lomba(4.5,5.12)[:,None]*[0,-5]+soma(4.98,5.5,P6-P5)+soma(5.62,6.2,P7-P6)+soma(5.98,7.12,P8-P7)+lomba(5.98,7.12)[:,None]*[3,-5]+soma(6.92,7.44,G9-P8)
    G[:,1]+=1.2*np.sin(1.7*t+.5)*(mj(1.5,1.95)-mj(2.5,2.9)); ok=~np.isnan(tip[:,0]); G[ok]=tip[ok]+16.6*r_(e[ok])
    for i,ti in enumerate(t):
        if ti>=TC[0]: G[i]=V.coracao(min(1,(ti-TC[0])/(TC[1]-TC[0])))+16.6*r_(e[i])
    G+=soma(9.6,10.1,[6,-12]); ext=np.hypot(*(G-G0).T); ad=np.concatenate([ext[5:],np.repeat(ext[-1],5)]); lean=suave(ad,.16)/16.   # o tronco sai um instante antes da mao
    PU,a,h=junta(G)
olha=suave(mj(1.45,2.1)-mj(2.35,2.8),.05); res=np.sin(2*math.pi*t/3.9)
tr=lean*.95+.25*res; cb=-2.6*olha+1.5*suave(lean,.2)/3.+.35*np.sin(2*math.pi*t/3.9-.7)+suave(np.gradient(G[:,0],1/FPS),.12)*-.006
# ---------------------------------------------------------------- as chaves
arr=lambda q:[dict(time=round(float(x),5),value=round(float(y),4),curve='linear') for x,y in zip(t,q)]
def chave(b,prop,q): TL.append(dict(target='bone',id=b,property=prop,keys=arr(q)))
deg=np.degrees; BD={b['id']:b for b in BONES}
def leva(b,X,Y): chave(b,'x',X-CX); chave(b,'y',CY-Y)
leva('pulso',PU[:,0],PU[:,1]); chave('antebraco','rotation',BD['antebraco']['rotation']-deg(a)); chave('mao','rotation',BD['mao']['rotation']-deg(h)); chave('indicador-1','rotation',BD['indicador-1']['rotation']-I1); chave('indicador-2','rotation',BD['indicador-2']['rotation']-I2)
alto=(mj(1.42,1.95)-mj(6.92,7.44)+mj(9.6,10.1))*1.; leva('sombra-pulso',PU[:,0]+1+2*alto,PU[:,1]+2.4+13*alto); chave('sombra-antebraco','rotation',BD['antebraco']['rotation']-deg(a)); chave('sombra-mao','rotation',BD['mao']['rotation']-deg(h))
cor=lambda q:'#ffffff%02x'%int(q); TL.append(dict(target='slot',id='s-sombra',property='color',keys=[dict(time=float(x),value=cor(105-45*q),curve='linear') for x,q in zip(t[::3],alto[::3])]))
chave('tronco','rotation',BD['tronco']['rotation']+tr); chave('tronco','x',BD['tronco']['x']-lean*.5); chave('tronco','y',BD['tronco']['y']+lean*.7+.5*res); chave('cabeca','rotation',BD['cabeca']['rotation']+cb)
SOLTA,PEGA=4.14,5.6
for n in LAP:
    na_mao=(t<=SOLTA) if n=='marrom' else (t>=PEGA); fc=math.pi/2-an[n]; rl=rola if n=='marrom' else rola; fi=esc(h)+(fc-esc(h))*np.clip(rl,0,1); pt=G-r_(fi)*S_[:,None]; pt=np.where(na_mao[:,None],pt,copo_(n)); fi=np.where(na_mao,fi,fc); leva('lapis-'+n,pt[:,0],pt[:,1]); chave('lapis-'+n,'rotation',-deg(fi))
TL.append(dict(target='slot',id='s-dentro',property='color',keys=[dict(time=float(x),value=cor(255*q),curve='linear') for x,q in zip(t,1-np.clip(abre*2.2,0,1))]))
nomes=['s-'+s['name'] for s in SLOTS]
def ordem(cima):   # quem esta na mao passa entre o indicador e o polegar; quem ficou no copo fica com os outros
    o=[s for s in nomes if s not in('s-lapis-marrom','s-lapis-vermelho','s-copo-frente')]; k_=o.index('s-copo-amarelo')+1; fora=[n for n in LAP if n not in cima]
    for n in fora: o.insert(k_ if n=='marrom' else o.index('s-copo-laranja'),'s-lapis-'+n)
    p=o.index('s-polegar'); o[p:p]=['s-lapis-'+n for n in cima]; return o
def com_frente(o,na_frente): o=list(o); o.insert(o.index('s-polegar')+1 if na_frente else o.index('s-dentro'),'s-copo-frente'); return o
TL.append(dict(target='drawOrder',id='skeleton',property='order',keys=[dict(time=x,value=o,curve='stepped') for x,o in((0.,com_frente(ordem(['marrom']),False)),(3.62,com_frente(ordem(['marrom']),True)),(4.7,com_frente(ordem([]),False)),(4.98,com_frente(ordem(['vermelho']),True)),(6.12,com_frente(ordem(['vermelho']),False)))]))
SLOTS.sort(key=lambda s:com_frente(ordem(['marrom']),False).index(s['id']))
doc=dict(format='openbone',version=1,name='Stella',width=AW,height=AH,originX=CX-AX,originY=CY-AY,background='#0b1020',fps=FPS,images=IMG,skeleton=dict(bones=BONES,slots=SLOTS,skins=[dict(id='pele',name='default',attachments=ANEXOS)],ik=[],transform=[],path=[],physics=FIS),events=[],animations=[dict(id='lapis',name='lapis',duration=DUR,timelines=TL,events=[])],stateMachines=[],scripts=[])
if __name__=='__main__':
    json.dump(doc,open(sys.argv[1],'w')); pr=deg(h-a); v=np.hypot(*np.diff(PU,axis=0).T); print('pulso dobra de %.0f a %.0f graus'%(pr.min(),pr.max()),'| maior giro da mao por quadro %.1f'%np.abs(np.diff(deg(h))).max(),'| maior passo do pulso %.1f'%v.max(),'| tronco',round(tr.min(),1),round(tr.max(),1),'| imagens',len(IMG))
