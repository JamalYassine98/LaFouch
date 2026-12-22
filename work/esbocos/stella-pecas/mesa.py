"""A Stella VIVA anotando na mesa: a pintura original (do Flow). Em baixo a pagina e a MAO DO VIDEO ORIGINAL; por cima ela, que respira e, quando para
para pensar, levanta o rosto para o quadro.   python3 mesa.py saida.mp4"""
import cv2,numpy as np,math,sys
import aro as I
from comum import *
o=cv2.imread('desenhos/anotando-sem-mao.png')[:900,2:1602]; m_=cv2.imread('desenhos/anotando-sem-aro.png')[:900,2:1602]; Q=Quarto(o)
# --- ela (cabelo, tronco, braco esquerdo): contorno em 4x a partir de (858,515)
S=4; X0,Y0,w,h=818,490,290,320; K=lambda i:cv2.resize(i,None,fx=S,fy=S,interpolation=cv2.INTER_CUBIC); ox,oy=(858-X0)*S,(515-Y0)*S
P=[(530,52),(600,65),(680,110),(730,170),(752,240),(758,320),(755,370),(775,420),(815,455),(835,495),(832,535),(860,570),(880,610),(872,650),(852,700),(865,740),(890,745),(865,758),(835,740),(822,790),(845,830),(815,825),(800,850),(808,935),(760,950),(640,1000),(600,1060),(575,1150),(560,1190),(500,1180),(440,1150),(385,1100),(390,1030),(375,950),(320,970),(240,1030),(150,1038),(95,1000),(72,930),(85,880),(130,830),(170,785),(190,745),(230,718),(290,715),(310,685),(345,650),(332,640),(340,610),(335,560),(340,490),(322,470),(306,430),(312,380),(318,350),(285,345),(264,290),(266,220),(300,150),(360,95),(440,62)]
Cp=K(cv2.imread('desenhos/anotando-sem-aro.png')[:900,2:1602][Y0:Y0+h,X0:X0+w]).astype(f32); C=K(o[Y0:Y0+h,X0:X0+w]).astype(f32); yy,xx=np.mgrid[0:h*S,0:w*S].astype(f32); Y,X=yy-oy,xx-ox
a=recorta(C,np.int32(P)+[ox,oy],((0,oy+420),(oy+330,oy+720),(oy+640,h*S)),8); A=np.clip(bl(cv2.dilate(a,k(1)).astype(f32),1.4),0,1)
pr=(bl(((X>355)&(X<485)&(Y>215)&(Y<335)).astype(f32),7)*(a>0))[...,None]; C=C*(1-pr)+Cp*pr   # a lua e a estrela, que o Flow tirou junto com a mao
def enche(img,mask):   # o que fica atras da borda: a cor vizinha, amaciada
    d,ix=cv2.distanceTransformWithLabels(mask,cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL); t=np.zeros((ix.max()+1,3),f32); t[ix[mask==0]]=img[mask==0]; g=t[ix]; g=cv2.blur(g,(5,31)); g=bl(g,4); return np.where(mask[...,None]>0,g,img)
gros=cv2.dilate(a,k(20)); fixa=(sm(930,1010,Y)+(1-sm(300,430,X))*sm(620,700,Y)).clip(0,1); TR=enche(C,gros); beira=(sm(150,190,Y)*(1-sm(520,580,Y))*(1-sm(400,440,X)))[...,None]*(gros[...,None]>0); TR=TR*(1-beira)+cv2.remap(C,xx-110,yy+110*.37,cv2.INTER_LINEAR)*beira; tr=bl(cv2.dilate(a,k(16)).astype(f32),2)*(1-fixa); TR=C*(1-tr[...,None])+TR*tr[...,None]
l=cv2.cvtColor(C.clip(0,255).astype(np.uint8),cv2.COLOR_BGR2LAB).astype(int)-[0,128,128]; ca=(a>0)&(Y<935)&(((l[...,2]<6)&(l[...,1]<7)&(Y<640))|((l[...,1]>=7)&(l[...,2]<13)&(Y>560)))&~((X<430)&(Y>600)); ca=cv2.morphologyEx(cv2.morphologyEx(ca.astype(np.uint8),cv2.MORPH_OPEN,k(3)),cv2.MORPH_CLOSE,k(12))
nn,lb,s,_=cv2.connectedComponentsWithStats(ca); ca=bl((lb==1+s[1:,4].argmax()).astype(f32),7); wc=ca*sm(330,900,Y)**1.2; wt=(1-sm(700,960,Y))*(1-(1-sm(330,470,X))*sm(560,680,Y)); wp=1-sm(470,800,Y)
# --- A MAO E A DO VIDEO ORIGINAL, quadro a quadro (dono 22/12 03:08: "sua mao parece 2d, enquanto o dela parece uma mao normal"): la ela e repintada a cada
# momento, com o peso e a sombra no papel. Aqui so se acerta a cor e se tira o rosto do video, para ela (a camada de cima) poder olhar para o quadro.
FPS=24; hx,hy,hw,hh=800,560,185,160; V_=[]; v_=cv2.VideoCapture('../mapa-unico/stella-estudando/base/stella-anotando.mp4')
while True:
    ok,q_=v_.read()
    if not ok: break
    V_.append(cv2.resize(q_,(1604,902),interpolation=cv2.INTER_LANCZOS4)[:900,2:1602])
def cabeca():   # o quanto a cabeca dela anda no video (a presilha), para a nossa andar junto
    g=lambda f:cv2.resize(cv2.cvtColor(f[540:640,900:1010],cv2.COLOR_BGR2GRAY),None,fx=4,fy=4,interpolation=cv2.INTER_CUBIC); T0=g(V_[0])[4*28:4*66,4*38:4*80]; p=[]
    for f in V_: x,y=cv2.minMaxLoc(cv2.matchTemplate(g(f),T0,cv2.TM_CCOEFF_NORMED))[3]; p.append((x/4-38,y/4-28))
    p=np.array(p); n=cv2.getGaussianKernel(9,2)[:,0]; return np.array([np.convolve(np.pad(p[:,i],4,'edge'),n,'valid') for i in(0,1)]).T
CAB=cabeca(); sl=(slice(hy,hy+hh),slice(hx,hx+hw)); limpa=o[sl].astype(f32); acerto=bl(m_[sl].astype(f32)-V_[0][sl],14)
corpo=cv2.resize(a.astype(f32),(w,h),interpolation=cv2.INTER_AREA); cp=np.zeros((900,1600),f32); cp[Y0:Y0+h,X0:X0+w]=corpo; gY,gX=np.mgrid[hy:hy+hh,hx:hx+hw]
onde_=cv2.fillPoly(np.zeros((900,1600),np.uint8),[np.int32([[838,668],[850,640],[905,585],[985,585],[985,712],[905,718],[868,690]])],1)[sl].astype(f32); onde_=bl(onde_,2.5)
MAOS=[]
def reta():   # onde o lapis esta em cada quadro: a reta mais laranja que os dois lados dela (ponta de tras x,y e angulo)
    ex,ey,an=[q.ravel() for q in np.meshgrid(np.arange(96,146,1.5),np.arange(38,80,1.5),np.radians(np.arange(24,66,2)),indexing='ij')]; d_=np.arange(4,38,2.); R=[]
    for f in V_:
        p=bl(f[sl].astype(f32)+acerto,.6); rb=p[...,2]-p[...,0]; le=lambda d,l:cv2.remap(rb,(ex[:,None]-np.cos(an)[:,None]*d+np.sin(an)[:,None]*l).astype(f32),(ey[:,None]+np.sin(an)[:,None]*d+np.cos(an)[:,None]*l).astype(f32),cv2.INTER_LINEAR)
        n=le(d_[None],0)-.5*(le(d_[None],5.5)+le(d_[None],-5.5)); i=(np.minimum(n,60).mean(1)-.35*le(np.array([[-7.,-9.]]),0).mean(1)).argmax(); R.append((ex[i],ey[i],an[i]))
    R=np.array(R); return np.array([np.median(np.pad(R[:,j],2,'edge')[i:i+5]) for i in range(len(R)) for j in range(3)]).reshape(-1,3)
RETA=reta()
for f,(cx,cy),(ex,ey,an) in zip(V_,CAB,RETA):
    rosto=(cv2.dilate((cv2.warpAffine(cp,np.float32([[1,0,cx],[0,1,cy]]),(1600,900))>.3).astype(np.uint8),k(11))[sl]>0)&(gY<646)
    p=f[sl].astype(f32)+acerto; p=p+(p-bl(p,1.2))*.35; qx,qy=gX-hx-ex,gY-hy-ey; lapis=(np.abs(qx*math.sin(an)+qy*math.cos(an))<4.6)&(qx*math.cos(an)-qy*math.sin(an)<6)
    al=onde_*(1-bl((rosto&~lapis).astype(f32),.8)); MAOS.append((p,al[...,None]))
# o roteiro: o video escreve (0-34), levanta (35-55), escreve (56-90), levanta e volta (91-119); a mao no ar pode esperar o quanto ela pensar
ROT=[]
def toca_(a_,b_,olha=0.):
    for i in range(a_,b_): ROT.append((i,olha))
def espera(i,n):
    for j in range(n): ROT.append((i+int(round(2*math.sin(2*math.pi*j/n))),1.))
toca_(0,45); toca_(45,120); toca_(0,45); espera(45,62); toca_(45,120); toca_(0,45); toca_(45,120); N=len(ROT); T=N/FPS
OLHA=np.array([r[1] for r in ROT]); OLHA=np.convolve(np.pad(OLHA,14,'edge'),np.hanning(29)/np.hanning(29).sum(),'valid')
def quadro(t):
    i=int(round(t*FPS))%N; qd=ROT[i][0]; f=o.astype(f32).copy(); v=2*math.pi*t/T; Q.folhas(f,v)
    # 3) ela, por cima da mao: respira, acompanha a escrita com a cabeca e, na pausa, levanta o rosto para o quadro
    r=math.sin(5*v); olha=OLHA[i]; vira=.050*olha; cx,cy=CAB[qd]*S
    dY=-2.6*wt*r-.8*wp*math.sin(5*v-.7)+(X-430)*vira*wp+cy*wp; dX=-(Y-560)*vira*wp+wc*(1.7*np.sin(3*v-Y/170)+.8*np.sin(7*v-Y/95+1)-60*(vira-.0)*.22)+cx*wp
    mv=lambda i:cv2.remap(i,(xx-dX).astype(f32),(yy-dY).astype(f32),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE); A2=np.clip(mv(A),0,1); C2=mv(C)
    z=f[Y0:Y0+h,X0:X0+w]; tr1=cv2.resize(tr,(w,h),interpolation=cv2.INTER_AREA)[...,None]; TRm=cv2.resize(TR,(w,h),interpolation=cv2.INTER_AREA); z=z*(1-tr1)+(TRm+(z-o[Y0:Y0+h,X0:X0+w])*(1-cv2.resize(a.astype(f32),(w,h),interpolation=cv2.INTER_AREA)[...,None]))*tr1
    f[Y0:Y0+h,X0:X0+w]=z; p_,a_=MAOS[qd]; g=f[sl]; g[:]=g*(1-a_)+p_*a_; z=f[Y0:Y0+h,X0:X0+w]
    As=cv2.resize(A2,(w,h),interpolation=cv2.INTER_AREA); z=z*(1-As[...,None])+cv2.resize(C2*A2[...,None],(w,h),interpolation=cv2.INTER_AREA)
    pivo=((262+757)/2-430,52-560); topo=(ox+430+pivo[0]-pivo[1]*vira+cx,oy+560+pivo[1]+pivo[0]*vira+cy-2.6*r-.8*math.sin(5*v-.7)-2.4*math.sin(5*v-1.3))
    I.H,I.W=h,w; z=I.o_aro(z,As,np.float32([[1,0,0],[0,1,0]]),dict(cabeca=495/S,topo=(topo[0]/S,topo[1]/S)),-v); f[Y0:Y0+h,X0:X0+w]=z; Q.luz(f,v); return f.clip(0,255).astype(np.uint8)
if __name__=='__main__': grava(quadro,T,sys.argv[1],FPS)
