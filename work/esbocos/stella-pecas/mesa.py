"""A Stella VIVA anotando na mesa: a pintura original (do Flow). Em baixo a pagina e a MAO DO VIDEO ORIGINAL; por cima ela, que respira e, quando para
para pensar, levanta o rosto para o quadro.   python3 mesa.py saida.mp4"""
import cv2,numpy as np,math,sys
import aro as I
from comum import *
from quarto import monta,poe as poe_,P as P_
o=cv2.imread('desenhos/anotando-sem-mao.png')[:900,2:1602]; m_=cv2.imread('desenhos/anotando-sem-aro.png')[:900,2:1602]; Q=Quarto(o)
# --- ela (cabelo, tronco, braco esquerdo): contorno em 4x a partir de (858,515)
S=4; X0,Y0,w,h=818,490,290,320; K=lambda i:cv2.resize(i,None,fx=S,fy=S,interpolation=cv2.INTER_CUBIC); ox,oy=(858-X0)*S,(515-Y0)*S
P=[(530,52),(600,65),(680,110),(730,170),(752,240),(758,320),(755,370),(775,420),(815,455),(835,495),(832,535),(860,570),(880,610),(872,650),(852,700),(865,740),(890,745),(865,758),(835,740),(822,790),(845,830),(815,825),(800,850),(808,935),(760,950),(640,1000),(600,1060),(575,1150),(560,1190),(500,1180),(440,1150),(385,1100),(390,1030),(375,950),(320,970),(240,1030),(150,1038),(95,1000),(72,930),(85,880),(130,830),(170,785),(190,745),(230,718),(290,715),(310,685),(345,650),(332,640),(340,610),(335,560),(340,490),(322,470),(306,430),(312,380),(318,350),(285,345),(264,290),(266,220),(300,150),(360,95),(440,62)]
Cp=K(cv2.imread('desenhos/anotando-sem-aro.png')[:900,2:1602][Y0:Y0+h,X0:X0+w]).astype(f32); C=K(o[Y0:Y0+h,X0:X0+w]).astype(f32); yy,xx=np.mgrid[0:h*S,0:w*S].astype(f32); Y,X=yy-oy,xx-ox
a=recorta(C,np.int32(P)+[ox,oy],((0,oy+420),(oy+330,oy+720),(oy+640,h*S)),8); A=np.clip(bl(cv2.dilate(a,k(1)).astype(f32),1.4),0,1)
pr=(bl(((X>355)&(X<485)&(Y>215)&(Y<335)).astype(f32),7)*(a>0))[...,None]; C=C*(1-pr)+Cp*pr   # a lua e a estrela, que o Flow tirou junto com a mao
l=cv2.cvtColor(C.clip(0,255).astype(np.uint8),cv2.COLOR_BGR2LAB).astype(int)-[0,128,128]; ca=(a>0)&(Y<935)&(((l[...,2]<6)&(l[...,1]<7)&(Y<640))|((l[...,1]>=7)&(l[...,2]<13)&(Y>560)))&~((X<430)&(Y>600)); ca=cv2.morphologyEx(cv2.morphologyEx(ca.astype(np.uint8),cv2.MORPH_OPEN,k(3)),cv2.MORPH_CLOSE,k(12))
nn,lb,s,_=cv2.connectedComponentsWithStats(ca); ca=bl((lb==1+s[1:,4].argmax()).astype(f32),7); wc=ca*sm(330,900,Y)**1.2; wt=(1-sm(700,960,Y))*(1-(1-sm(330,470,X))*sm(560,680,Y)); wp=1-sm(470,800,Y)
# --- A MAO E A DO VIDEO ORIGINAL, quadro a quadro (dono 22/12 03:08: "sua mao parece 2d, enquanto o dela parece uma mao normal"): la ela e repintada a cada
# momento, com o peso e a sombra no papel. Aqui so se acerta a cor e se tira o rosto do video, para ela (a camada de cima) poder olhar para o quadro.
hx,hy,hw,hh=800,560,185,160; V_=[]; v_=cv2.VideoCapture('../mapa-unico/stella-estudando/base/stella-anotando.mp4')
while True:
    ok,q_=v_.read()
    if not ok: break
    V_.append(cv2.resize(q_,(1604,902),interpolation=cv2.INTER_LANCZOS4)[:900,2:1602])
def cabeca():   # o quanto a cabeca dela anda no video (a presilha), para a nossa andar junto
    g=lambda f:cv2.resize(cv2.cvtColor(f[540:640,900:1010],cv2.COLOR_BGR2GRAY),None,fx=4,fy=4,interpolation=cv2.INTER_CUBIC); T0=g(V_[0])[4*28:4*66,4*38:4*80]; p=[]
    for f in V_: x,y=cv2.minMaxLoc(cv2.matchTemplate(g(f),T0,cv2.TM_CCOEFF_NORMED))[3]; p.append((x/4-38,y/4-28))
    p=np.array(p); n=cv2.getGaussianKernel(9,2)[:,0]; return np.array([np.convolve(np.pad(p[:,i],4,'edge'),n,'valid') for i in(0,1)]).T
CAB=cabeca(); sl=(slice(hy,hy+hh),slice(hx,hx+hw)); limpa=o[sl].astype(f32); acerto=bl(m_[sl].astype(f32)-V_[0][sl],14); gY,gX=np.mgrid[0:hh,0:hw].astype(f32)
corpo=np.zeros((900,1600),f32); corpo[Y0:Y0+h,X0:X0+w]=cv2.resize(a.astype(f32),(w,h),interpolation=cv2.INTER_AREA)
regiao=cv2.fillPoly(np.zeros((900,1600),np.uint8),[np.int32([[836,690],[850,636],[905,585],[985,585],[985,716],[930,716],[880,697]])],1)[sl]
def reta():   # onde o lapis esta em cada quadro: a reta mais laranja que os dois lados dela (ponta de tras x,y e angulo)
    ex,ey,an=[q.ravel() for q in np.meshgrid(np.arange(96,146,1.5),np.arange(38,80,1.5),np.radians(np.arange(24,66,2)),indexing='ij')]; d_=np.arange(4,38,2.); R=[]
    for f in V_:
        p=bl(f[sl].astype(f32)+acerto,.6); rb=p[...,2]-p[...,0]; le=lambda d,l:cv2.remap(rb,(ex[:,None]-np.cos(an)[:,None]*d+np.sin(an)[:,None]*l).astype(f32),(ey[:,None]+np.sin(an)[:,None]*d+np.cos(an)[:,None]*l).astype(f32),cv2.INTER_LINEAR)
        n=le(d_[None],0)-.5*(le(d_[None],5.5)+le(d_[None],-5.5)); i=(np.minimum(n,60).mean(1)-.35*le(np.array([[-7.,-9.]]),0).mean(1)).argmax(); R.append((ex[i],ey[i],an[i]))
    R=np.array(R); return np.array([np.median(np.pad(R[:,j],2,'edge')[i:i+5]) for i in range(len(R)) for j in range(3)]).reshape(-1,3)
RETA=reta()
# A MAO DE CADA QUADRO: so ela, a manga e o lapis (a pagina e a do nosso caderno), a sombra que faz no papel e onde esta a ponta
# o contorno da mao e da manga, feito a mao no primeiro quadro; ele segue a mao do video (a costa da mao e o punho, achados em cada quadro)
PM=np.array([(300,494),(316,470),(330,455),(318,440),(320,400),(343,330),(362,316),(400,312),(425,306),(470,296),(495,300),(560,345),(610,372),(640,364),(690,360),(735,358),(800,358),(860,360),(860,500),(780,520),(735,520),(690,534),(640,512),(590,492),(575,472),(520,474),(470,457),(446,480),(400,484),(370,472),(352,454),(325,482),(308,497)])/6+[818-hx,600-hy]
DEDO=np.array([PM[2]+[.6,0],PM[3]+[1,0],PM[4]+[1.2,0],PM[5]+[.8,.6],PM[6],PM[7],PM[8],(87.5,92.2),(77.9,105.9)]); NO_DEDO=np.array([PM[4]+[2.6,-4],PM[5]+[1.2,.6],PM[6]+[.8,.2],PM[7]+[0,.2],PM[8]+[.5,.4]])
# a mao NO AR: o contorno inteiro (indicador, costa, punho, manga, palma, dedos dobrados) e a ponta do lapis, feitos a mao em 6 quadros do video; os do meio saem deles
NOAR_={35:([(78.6,101.5),(81,87.5),(85.2,80.8),(99.3,80),(107.2,80.4),(116.2,87.8),(125,93.4),(134.3,95.4),(142.9,96.6),(149,107),(137.1,124.3),(130.7,120),(120.6,116.6),(119.8,113.1),(112.9,113.3),(102.1,106),(99.3,110.3),(94.3,112.8),(86.4,106.2),(83.6,102.6)],(76.2,109.6)),
 36:([(79.6,96.6),(81.7,87.4),(86.6,78.5),(101.4,77.7),(108.8,77.8),(117.6,87),(125.3,92.5),(135.7,93.9),(142.9,96.6),(149,106),(137.9,124.3),(130.7,118.8),(120.5,115.8),(119.8,112.4),(112.9,112.4),(102.1,103.9),(98.6,107.5),(94.3,109.5),(86.4,102.4),(83.6,99.4)],(75.7,106.2)),
 37:([(80,94.3),(82.6,86.4),(87.1,76.2),(102.9,75.2),(109.3,75.6),(118.3,85),(128.6,90.6),(136.4,93.2),(143.6,97.5),(149,106),(137.1,124.3),(132.1,117.4),(121.1,114.6),(120.3,109.9),(113.6,109.9),(102.9,100.6),(99.3,104.8),(94.3,105.3),(87.9,99.4),(84.3,96)],(76.2,102.4)),
 39:([(80.7,89.3),(83.2,83),(90.5,70.4),(105,70.9),(112.4,75),(121.8,85),(129.3,88.1),(136.4,90.3),(144.3,94.6),(150,105),(138.6,124.7),(132.1,115.4),(121.6,111.2),(121.2,107.8),(113.6,107.8),(103.6,97),(100,102),(95.7,102.6),(89.3,96.4),(85.7,94.6)],(77,96.6)),
 41:([(81,87),(84.6,76.6),(94.1,65.3),(107.9,66.1),(114.4,72.3),(123.3,82.3),(130,85.9),(137.1,87.4),(144.3,91.7),(150,105),(139,122.1),(132.1,113.3),(121.8,109.8),(121.8,104.2),(115,104.2),(105,93.5),(100.7,97.8),(96.4,99.7),(89.3,92.8),(85,89.6)],(79.2,89.8)),
 44:([(80.7,85.4),(83.9,75.9),(94.8,64.6),(109.3,64.9),(115.4,70.8),(124.7,80.8),(130.7,85.2),(138.6,86.7),(145.7,91),(151,105),(140.7,121.4),(133.6,111.1),(123.3,108.4),(123,102),(115,100.6),(106.4,90),(102.9,93.5),(98.6,96),(91.4,90),(86.4,86.4)],(79.6,87.3))}
LAP_={35:((126.4,57.9),(100,84.3)),36:((128.6,57.6),(100.7,82.9)),37:((131.4,55.7),(102.9,80)),39:((135,55.7),(105,74.3)),41:((138,55),(108.6,71.4)),44:((138.8,55),(109.3,70))}   # o fim do lapis e um ponto do meio dele
def no_ar(n,NOAR_=NOAR_):
    ks=sorted(NOAR_); b=min(q for q in ks if q>=n); a_=max(q for q in ks if q<=n); u=0 if a_==b else (n-a_)/(b-a_); return tuple(np.array(NOAR_[a_][i])*(1-u)+np.array(NOAR_[b][i])*u for i in(0,1))
def segue():
    g=lambda f:cv2.resize(f[sl],None,fx=4,fy=4,interpolation=cv2.INTER_CUBIC); x0,y0,x1,y1=[int(4*q) for q in(98,96,124,126)]; T0=g(V_[0])[y0:y1,x0:x1]; r=[]
    for f in V_: q=cv2.matchTemplate(g(f)[y0-72:y1+48,x0-60:x1+60],T0,cv2.TM_CCOEFF_NORMED); _,c,_,(x,y)=cv2.minMaxLoc(q); r.append(((x-60)/4,(y-72)/4,c))
    return np.array(r)
SEG=segue(); _s=np.array([[np.convolve(np.pad(SEG[:35,j],2,'edge'),[.1,.2,.4,.2,.1],'valid')[i] for j in(0,1)] for i in range(35)]); SEG[:35,:2]=_s   # medido: a mao anda 8 quando a ponta anda 10
ponta_ao=lambda P,ex,ey,an:(P[0]-hx-ex)*math.cos(an)-(P[1]-hy-ey)*math.sin(an)
MAOS=[]; LISO=((cv2.dilate(limpa,np.ones((7,7),np.uint8))-cv2.erode(limpa,np.ones((7,7),np.uint8))).max(2)<45); CORPO_=cv2.dilate((corpo>.3).astype(np.uint8),k(3))[sl]; MIN_,MAX_=[fn(limpa,np.ones((5,5),np.uint8)) for fn in(cv2.erode,cv2.dilate)]; MIN9,MAX9=[fn(limpa,np.ones((11,9),np.uint8)) for fn in(cv2.erode,cv2.dilate)]
for nq,(f,(cx,cy),(ex,ey,an)) in enumerate(zip(V_,CAB,RETA)):
    if nq>44: break
    if nq>34: (ex,ey),mz=no_ar(nq,LAP_); an=math.atan2(mz[1]-ey,ex-mz[0])
    p=f[sl].astype(f32)+acerto; rz=bl((p+4)/(limpa+4),.6); dela=cv2.dilate((cv2.warpAffine(corpo,np.float32([[1,0,cx],[0,1,cy]]),(1600,900))>.3).astype(np.uint8),k(4))[sl]; p=p+(p-bl(p,1.2))*.35
    qx,qy=gX-ex,gY-ey; ao=qx*math.cos(an)-qy*math.sin(an); reta_=np.abs(qx*math.sin(an)+qy*math.cos(an)); lapis=(reta_<3.6)&(ao<6)&(ao>-95); papel=(limpa.min(2)>120)&(CORPO_==0)
    dl_=np.maximum(p-MAX_,MIN_-p).clip(0).max(2); dq=np.maximum(p-MAX9,MIN9-p).clip(0).max(2); lapis&=(ao>(-78 if 35<nq<54 or 92<nq<106 else -95))   # o que passa do que a pintura tem ali em volta: a beira da mesa e a do caderno, um ponto fora do lugar, nao contam
    m=np.where(papel,((rz[...,2]-rz[...,0]>.085)&(dl_>5)&((dq>4)|(p[...,2]-p[...,0]>62)))|(dq>50),dq>13)|(lapis&(dl_>16)); fundo_=cv2.warpAffine(corpo,np.float32([[1,0,cx],[0,1,cy]]),(1600,900)); dentro=(cv2.erode((fundo_>.3).astype(np.uint8),k(5))[sl]>0)
    m=(m&(regiao>0)&((dela==0)|(lapis&~dentro))).astype(np.uint8); m=cv2.morphologyEx(np.maximum(m,dela),cv2.MORPH_CLOSE,k(2)); ct,hi=cv2.findContours(m,cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE); n=np.zeros_like(m); g_=[q for q,z in zip(ct,hi[0]) if z[3]<0]; cv2.drawContours(n,[max(g_,key=cv2.contourArea)],-1,1,-1)
    for q,z in zip(ct,hi[0]):   # um buraco claro e a manga; um buraco escuro e a mesa que se ve pelo meio
        if z[3]>=0:
            b=cv2.drawContours(np.zeros_like(m),[q],-1,1,-1)&(1-m)
            if b.sum() and p.min(2)[b>0].mean()<135: n[b>0]=0
    m=cv2.morphologyEx(n,cv2.MORPH_OPEN,k(1)); m[(dela>0)&~(lapis&~dentro)]=0; nl,lb_,st_,_=cv2.connectedComponentsWithStats(m); m=(lb_==1+st_[1:,4].argmax()).astype(np.uint8)
    ponta=(p.mean(2)<135)&(reta_<3)&(ao<-45)&(m>0); d_=np.where(ponta,-ao,-1); iy,ix=np.unravel_index(d_.argmax(),d_.shape); PTA=(ix+hx-.3,iy+hy+.3)
    if nq<35: PTA=(870.6+SEG[nq,0]*1.25,682.4+SEG[nq,1]*1.25)
    if nq<35:   # escrevendo: o contorno a mao diz o que e mao; a cor so acerta a beirada
        ox_,oy_=SEG[nq][:2]; b=cv2.resize(cv2.fillPoly(np.zeros((hh*8,hw*8),np.uint8),[np.int32((PM+[ox_,oy_])*8)],255),(hw,hh),interpolation=cv2.INTER_AREA)>127; b=b.astype(np.uint8); lz=(lapis&(reta_<3.5)&(dl_>12)&(ao<3)&(qx*math.cos(an)-qy*math.sin(an)>ponta_ao(PTA,ex,ey,an)-1)).astype(np.uint8); lz=cv2.morphologyEx(lz,cv2.MORPH_CLOSE,k(2))
        m=np.maximum((m&cv2.dilate(b,k(1)))|cv2.erode(b,k(1)),lz)
        # a manga continua por baixo do cabelo, para nao aparecer cortada quando a mao vai para o comeco da linha
        xm=927-hx+ox_; s_=np.clip(gX-xm,0,None); mx_=(gX-s_*.92).astype(f32); alem=(s_>0)&(s_<44)&(np.abs(gY-(PTA[1]-hy)+9)<22); m=np.where(alem,cv2.remap(m.astype(f32),mx_,gY,cv2.INTER_LINEAR)>.5,m).astype(np.uint8); p=np.where(alem[...,None],cv2.remap(p,mx_,gY,cv2.INTER_LINEAR),p)
    if nq>34:
        q_,pt_=no_ar(nq); PTA=(pt_[0]+hx,pt_[1]+hy); cam=lambda *ps:cv2.resize(cv2.fillPoly(np.zeros((hh*8,hw*8),np.uint8),[np.int32(np.array(x)*8) for x in ps],255),(hw,hh),interpolation=cv2.INTER_AREA)>127
        m=(cam(q_)|cam([q_[0],pt_-[.6,.3],pt_+[.6,.5],q_[19]])|((reta_<2.7)&(ao<1.)&(ao>-40))).astype(np.uint8); m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,k(1)); u_=q_[19]-pt_; u_=u_/np.hypot(*u_); c_=(gX-pt_[0])*u_[0]+(gY-pt_[1])*u_[1]; g_=np.clip(c_+.7,0,1)*np.clip(3.4-c_,0,1)*np.clip((.75+.25*np.clip(c_,0,4)-np.abs((gX-pt_[0])*u_[1]-(gY-pt_[1])*u_[0]))*1.6+.5,0,1); p=p*(1-g_[...,None])+np.array([38,34,40],f32)*g_[...,None]; m=np.maximum(m,(g_>.5).astype(np.uint8))
    if nq<35:   # O INDICADOR (dono 22/12 03:40: "parece cortado"): no video ele tem quase a cor do papel e nao tem contorno em cima; aqui o dedo ganha a pele e se fecha
        W8=lambda q:np.int32((q+SEG[nq,:2])*16*8); im=cv2.fillPoly(np.zeros((hh*8,hw*8),np.uint8),[W8(DEDO)],255,cv2.LINE_AA,4); dd=cv2.resize(im,(hw,hh),interpolation=cv2.INTER_AREA).astype(f32)/255
        w8=dd*sm(120,190,p.min(2))*.8; p=p*(1-w8[...,None])+np.array([192,216,248],f32)*(.80+.20*sm(150,235,p.mean(2)))[...,None]*w8[...,None]
        im=cv2.polylines(np.zeros((hh*8,hw*8),np.uint8),[W8(NO_DEDO)],False,255,9,cv2.LINE_AA,4); tr_=cv2.resize(im,(hw,hh),interpolation=cv2.INTER_AREA).astype(f32)[...,None]/255*.85; p=p*(1-tr_)+np.array([44,52,74],f32)*tr_; m=np.maximum(m,((dd>.5)|(tr_[...,0]>.35)).astype(np.uint8))
        perto=(np.hypot(gX+hx-PTA[0],gY+hy-PTA[1])<13)&(dd<.3); m[perto&(p.min(2)>168)&(p[...,2]-p[...,0]<62)]=0; nl,lb_,st_,_=cv2.connectedComponentsWithStats(m); m=(lb_==1+st_[1:,4].argmax()).astype(np.uint8)   # em volta da ponta so fica o lapis: o papel do video taparia a letra nova
    so=np.where((cv2.dilate(m,k(2))>0)|(dela>0)|~papel|~LISO|(regiao==0),0,1).astype(f32); q=bl(rz.mean(2)*so,2)/np.maximum(bl(so,2),.02); q=np.where(bl(so,2)>.02,q,1); q=1-(1-q.clip(.5,1))*sm(.03,.12,1-q)*(gY>PTA[1]-hy-16)
    MAOS.append((p,bl(m.astype(f32),.55),q*1.,PTA))
TIP=np.array([m[3] for m in MAOS]); TIP=np.array([[np.median(np.pad(TIP[:,j],1,'edge')[i:i+3]) for j in(0,1)] for i in range(len(TIP))])
# --- a pagina: u anda na linha, v desce a pagina; a ponta do lapis na pintura esta em (304,492)
pag=lambda u,v:(140+290*u+310*v,428-125*u+245*v-20*math.sin(math.pi*min(1,max(0,u)))*.45)
rng=np.random.RandomState(11); NOAR=(10,-25)
def palavras(u,fim):
    pal=[]
    while u<fim-.04: c=rng.uniform(.06,.13); pal.append((u,min(u+c,fim+.02))); u+=c+.03
    return pal
def risco(v,u): x,y=pag(u,v); q=u*165+v*40; s_=.7+.3*math.sin(u*47+v*13); return x+2.6*math.sin(q+1.2),y+5.2*s_*math.sin(q)-1.8*math.sin(q*.5+v*9)   # letra corrida: sobe, desce e volta um pouco
FEITAS=[(v,palavras(.07,fim)) for v,fim in((.075,.52),(.145,.47),(.215,.50))]   # o que ja estava no alto da pagina, como na pintura
# o roteiro: (de, ate, o que, dados) - escreve uma palavra, pula para a outra, volta a linha com a mao no ar, para e olha o quadro
R_=[]; t=.5; PAUSA=None; ult=None; PAL=[]
def poe(dur,tipo,*x):
    global t; R_.append((t,t+dur,tipo,x)); t+=dur
for i,(v,fim) in enumerate([(.285,.47),(.355,.50),(.425,.43),(.495,.47)]):
    for j,(x,y) in enumerate(palavras(.13,fim)):
        alvo=risco(v,x)
        if ult is not None:
            if j: poe(.15,'pula',ult,alvo,.10)
            elif i==2: t0=t; poe(.42,'sobe',ult); poe(2.3,'para',ult); poe(.55,'desce',ult,alvo); PAUSA=(t0+.1,t-.35)
            else: poe(.62,'pula',ult,alvo,.62)
        d=(y-x)*9.5; PAL.append((t,t+d,v,x,y)); poe(d,'escreve',v,x,y); ult=risco(v,y)
poe(.42,'sobe',ult); poe(9,'para',ult)
# --- o que a mao faz em cada quadro: a ponta segue a letra; os dedos, o punho e a manga vem do video (0-34 escrevendo, 34-44 sobe e, ao contrario, desce)
FPS=24; T=round(R_[-1][1]-9+1.6,2); N=int(T*FPS); TI=[t for a_,b_,t in [(x[0],x[1],x[2]) for x in R_]]; nat=lambda p:np.array([p[0]/6+818,p[1]/6+600]); sobe1=next(x for x in R_ if x[2]=='sobe'); desce1=next(x for x in R_ if x[2]=='desce')
def volta(n,a_,b_): c=b_-a_; n=n%(2*c); return a_+(n if n<=c else 2*c-n)
limpo=lambda q:q if q<30 or q>33 else 29 if q<32 else 34   # nos quadros 30 a 33 o proprio video esta borrado na ponta
def passo(t):
    """(quadro do video, onde esta a ponta, o quanto a mao subiu, o lapis encosta?)"""
    x=next((r for r in R_ if t<=r[1]),R_[-1]); a_,b_,tipo,d=x; u=float(np.clip((t-a_)/(b_-a_),0,1)); e=float(sm(0,1,u)); i=t*FPS
    if tipo in('escreve','pula'):
        q=volta(27+(sobe1[0]*FPS-i),2,29) if t<=sobe1[0] else volta(27+i-desce1[1]*FPS,2,29); q=int(round(q))
        if t<R_[0][0]: return q,nat(risco(*R_[0][3][:2])),0.,q
        if tipo=='escreve': vv,u0,u1=d; k_=.75*u+.25*e; return q,nat(risco(vv,u0+(u1-u0)*k_)),0.,q
        p0,p1=nat(d[0]),nat(d[1]); al=d[2]*math.sin(math.pi*e)**.8; return q,p0+(p1-p0)*e+np.array(NOAR)*al*.5,al,q
    if tipo=='sobe': return limpo(int(round(29+15*e))),nat(d[0]),e,29
    if tipo=='para': return int(round(43+1.2*math.sin(1.7*(t-a_)))),nat(d[0]),1.,29
    return limpo(int(round(44-15*e))),nat(d[0])*(1-e)+nat(d[1])*e,1-e,29
def quadro(t):
    v=2*math.pi*t/T; f=monta({'cadeira':(0,0,0),'lapis':(0,0,0),'copo':(-151,42,1.)},0.,v)
    # 1) o que ela ja escreveu: cada letra nasce onde a ponta do lapis passou
    G=5; bx,by,bw,bh=832,630,140,95; ink=np.zeros((bh*G,bw*G),np.uint8)
    for t0,t1,lv,x,y in [(-2,-1,lv,x,y) for lv,p_ in FEITAS for x,y in p_]+PAL:
        if t<=t0: break
        e=min(1,(t-t0)/(t1-t0)); e=.75*e+.25*float(sm(0,1,e)); p=np.array([nat(risco(lv,z)) for z in np.arange(x,x+(y-x)*e+.002,.003)]); cv2.polylines(ink,[np.int32((p-[bx-2,by])*G*16)],False,255,3,cv2.LINE_AA,4)
    ink=cv2.resize(ink,(bw,bh),interpolation=cv2.INTER_AREA).astype(f32)[...,None]/255*.5; g=f[by:by+bh,bx:bx+bw]; g[:]=g*(1-ink)+np.array([92,100,116],f32)*ink
    poe_(f,P_['sentada']); f=f[:900,2:1602]
    # 2) a mao, levada pela ponta; o braco acompanha cada vez menos ate o cotovelo, atras do cabelo
    qd,alvo,alto,ref=passo(t); base_=TIP[ref]; d=alvo-[2,0]-base_; p,al,so,_=MAOS[qd]; t0=TIP[qd]-[hx,hy]; x,y=gX,gY
    for _ in range(3): w_=np.clip(1-np.clip((x-t0[0])*.965-(y-t0[1])*.262,0,None)/135,0,1); x,y=gX-d[0]*w_,gY-d[1]*w_
    x,y=x.astype(f32),y.astype(f32); g=f[sl]; so=cv2.remap(so.astype(f32),x,y,cv2.INTER_LINEAR,borderValue=1.)[...,None]; g*=so*np.array([1.,1.,1.])+(1-so)*np.array([-.04,0,.06]); al=cv2.remap(al,x,y,cv2.INTER_CUBIC).clip(0,1)[...,None]; g[:]=g*(1-al)+cv2.remap(p,x,y,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)*al
    # 3) ela, por cima: respira, acompanha a escrita com a cabeca e, na pausa, levanta o rosto para o quadro. Atras dela esta o quarto de verdade
    r=math.sin(2*math.pi*t/3.9); r2=math.sin(2*math.pi*t/3.9-.7); olha=float(sm(PAUSA[0],PAUSA[0]+.9,t)*(1-sm(PAUSA[1]-.8,PAUSA[1]+.1,t))); vira=.050*olha; cx,cy=CAB_[min(N-1,int(t*FPS))]*S*.6
    dY=-2.6*wt*r-.8*wp*r2+(X-430)*vira*wp+cy*wp; dX=-(Y-560)*vira*wp+wc*(1.7*np.sin(3*v-Y/170)+.8*np.sin(7*v-Y/95+1)-60*vira*.22)+cx*wp
    mv=lambda i:cv2.remap(i,(xx-dX).astype(f32),(yy-dY).astype(f32),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE); A2=np.clip(mv(A),0,1); C2=mv(C); z=f[Y0:Y0+h,X0:X0+w]
    As=cv2.resize(A2,(w,h),interpolation=cv2.INTER_AREA); z=z*(1-As[...,None])+cv2.resize(C2*A2[...,None],(w,h),interpolation=cv2.INTER_AREA)
    pivo=((262+757)/2-430,52-560); topo=(ox+430+pivo[0]-pivo[1]*vira+cx,oy+560+pivo[1]+pivo[0]*vira+cy-2.6*r-.8*r2-2.4*math.sin(2*math.pi*t/3.9-1.3))
    I.H,I.W=h,w; z=I.o_aro(z,As,np.float32([[1,0,0],[0,1,0]]),dict(cabeca=495/S,topo=(topo[0]/S,topo[1]/S)),-v); f=f.copy(); f[Y0:Y0+h,X0:X0+w]=z; Q.luz(f,v); return f.clip(0,255).astype(np.uint8)
CAB_=np.array([CAB[passo(i/FPS)[0]] for i in range(N)]); n_=cv2.getGaussianKernel(25,6)[:,0]; CAB_=np.stack([np.convolve(np.pad(CAB_[:,j],12,'edge'),n_,'valid') for j in(0,1)],1)
if __name__=='__main__': grava(quadro,T,sys.argv[1],FPS)
