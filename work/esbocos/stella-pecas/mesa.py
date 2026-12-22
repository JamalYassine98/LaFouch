"""A Stella VIVA anotando na mesa: a pintura original (do Flow) em tres camadas - a pagina limpa, a mao com o lapis, e ela - e a linha NASCE
da ponta do lapis.   python3 mesa.py saida.mp4   ·   20 s: escreve, para, olha o quadro e volta a escrever"""
import cv2,numpy as np,math,sys
import aro as I
from comum import *
T=20.; o=cv2.imread('desenhos/anotando-sem-mao.png')[:900,2:1602]; m_=cv2.imread('desenhos/anotando-sem-aro.png')[:900,2:1602]; Q=Quarto(o)
# --- ela (cabelo, tronco, braco esquerdo): contorno em 4x a partir de (858,515)
S=4; X0,Y0,w,h=818,490,290,320; K=lambda i:cv2.resize(i,None,fx=S,fy=S,interpolation=cv2.INTER_CUBIC); ox,oy=(858-X0)*S,(515-Y0)*S
P=[(530,52),(600,65),(680,110),(730,170),(752,240),(758,320),(755,370),(775,420),(815,455),(835,495),(832,535),(860,570),(880,610),(872,650),(852,700),(865,740),(890,745),(865,758),(835,740),(822,790),(845,830),(815,825),(800,850),(808,935),(760,950),(640,1000),(600,1060),(575,1150),(560,1190),(500,1180),(440,1150),(385,1100),(390,1030),(375,950),(320,970),(240,1030),(150,1038),(95,1000),(72,930),(85,880),(130,830),(170,785),(190,745),(230,718),(290,715),(310,685),(345,650),(332,640),(340,610),(335,560),(340,490),(322,470),(306,430),(312,380),(318,350),(285,345),(264,290),(266,220),(300,150),(360,95),(440,62)]
Cp=K(cv2.imread('desenhos/anotando-sem-aro.png')[:900,2:1602][Y0:Y0+h,X0:X0+w]).astype(f32); C=K(o[Y0:Y0+h,X0:X0+w]).astype(f32); yy,xx=np.mgrid[0:h*S,0:w*S].astype(f32); Y,X=yy-oy,xx-ox
a=recorta(C,np.int32(P)+[ox,oy],((0,oy+420),(oy+330,oy+720),(oy+640,h*S)),8); A=np.clip(bl(cv2.dilate(a,k(1)).astype(f32),1.4),0,1)
pr=(bl(((X>355)&(X<485)&(Y>215)&(Y<335)).astype(f32),7)*(a>0))[...,None]; C=C*(1-pr)+Cp*pr   # a lua e a estrela, que o Flow tirou junto com a mao
def enche(img,mask):   # o que fica atras da borda: a cor vizinha, amaciada
    d,ix=cv2.distanceTransformWithLabels(mask,cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL); t=np.zeros((ix.max()+1,3),f32); t[ix[mask==0]]=img[mask==0]; g=t[ix]; g=cv2.blur(g,(5,31)); g=bl(g,4); return np.where(mask[...,None]>0,g,img)
gros=cv2.dilate(a,k(10)); fixa=(sm(930,1010,Y)+(1-sm(300,430,X))*sm(620,700,Y)).clip(0,1); TR=enche(C,gros); tr=bl(cv2.dilate(a,k(8)).astype(f32),2)*(1-fixa); TR=C*(1-tr[...,None])+TR*tr[...,None]
l=cv2.cvtColor(C.clip(0,255).astype(np.uint8),cv2.COLOR_BGR2LAB).astype(int)-[0,128,128]; ca=(a>0)&(Y<935)&(((l[...,2]<6)&(l[...,1]<7)&(Y<640))|((l[...,1]>=7)&(l[...,2]<13)&(Y>560)))&~((X<430)&(Y>600)); ca=cv2.morphologyEx(cv2.morphologyEx(ca.astype(np.uint8),cv2.MORPH_OPEN,k(3)),cv2.MORPH_CLOSE,k(12))
nn,lb,s,_=cv2.connectedComponentsWithStats(ca); ca=bl((lb==1+s[1:,4].argmax()).astype(f32),7); wc=ca*sm(330,900,Y)**1.2; wt=(1-sm(700,960,Y))*(1-(1-sm(330,470,X))*sm(560,680,Y)); wp=1-sm(470,800,Y)
# --- a mao com o lapis: contorno em 6x a partir de (818,600)
R=6; hx,hy,hw,hh=800,580,175,125; Kr=lambda i:cv2.resize(i,None,fx=R,fy=R,interpolation=cv2.INTER_CUBIC); qx,qy=(818-hx)*R,(600-hy)*R
PM=[(300,494),(316,470),(330,455),(318,440),(320,400),(343,330),(362,316),(400,312),(440,260),(543,146),(570,140),(584,160),(502,270),(495,300),(560,345),(610,372),(640,364),(690,360),(735,358),(800,340),(860,360),(860,470),(780,520),(735,520),(690,534),(640,512),(590,492),(575,472),(520,474),(470,457),(446,480),(400,484),(370,472),(352,454),(325,482),(308,497)]
M=Kr(m_[hy:hy+hh,hx:hx+hw]).astype(f32); L=Kr(o[hy:hy+hh,hx:hx+hw]).astype(f32); pm=np.zeros(M.shape[:2],np.uint8); cv2.fillPoly(pm,[np.int32(PM)+[qx,qy]],1); dif=bl(np.abs(M-L).max(2),1.2)
am=(cv2.dilate(pm,k(1))*(dif>24)).astype(np.uint8); am=np.maximum(cv2.morphologyEx(am,cv2.MORPH_CLOSE,k(5)),cv2.erode(pm,k(4))); am=cv2.morphologyEx(am,cv2.MORPH_OPEN,k(2)); hY,hX=np.mgrid[0:hh*R,0:hw*R].astype(f32); hX-=qx; hY-=qy
Am=np.clip(bl(cv2.erode(am,k(1)).astype(f32),1.8),0,1); peso=1-.62*sm(560,800,hX); peso_e=1-sm(585,735,hX)   # para a esquerda a manga ESTICA (o cotovelo fica); para a direita, entra atras do cabelo
# --- a pagina: u anda na linha, v desce a pagina; a ponta do lapis na pintura esta em (304,492)
pag=lambda u,v:(140+290*u+310*v,428-125*u+245*v-20*math.sin(math.pi*min(1,max(0,u)))*.45); PONTA=(304,492)
rng=np.random.RandomState(11); LIN=[]; t=.7
for i,(v,fim) in enumerate([(.10,.80),(.19,.86),(.28,.74),(.37,.80),(.46,.62)]):
    if i==3: t+=3.1   # para e olha o quadro
    u=.05; pal=[]
    while u<fim: c=rng.uniform(.07,.17); pal.append((u,min(u+c,fim+.03))); u+=c+.032
    dur=2.5*(fim/.8); LIN.append((t,t+dur,v,pal,fim)); t+=dur+.42
PAUSA=(LIN[2][1]+.3,LIN[3][0]-.25)
def risco(v,u): return pag(u,v+.013*math.sin(u*165+v*40)+.009*math.sin(u*71+v*9))
def onde(t):
    """(a ponta do lapis, levantado 0-1): escreve palavra por palavra, levanta entre elas e volta para a linha de baixo"""
    ant=None
    for (t0,t1,v,pal,fim) in LIN:
        if t<t0:
            if ant is None: ini=(pag(.10,.2)); k_=sm(0,t0,t)
            else: ini=risco(ant[2],ant[3][-1][1]); k_=sm(max(ant[1],t0-.42),t0,t)
            f=risco(v,pal[0][0]); return (ini[0]+(f[0]-ini[0])*k_,ini[1]+(f[1]-ini[1])*k_),math.sin(math.pi*k_)*.9+(.8*(1-k_) if t0-(ant[1] if ant else 0)>1 else 0)
        if t<=t1:
            u=pal[0][0]+(pal[-1][1]-pal[0][0])*(t-t0)/(t1-t0); no=any(x<=u<=y for x,y in pal); return risco(v,u),0. if no else .35
        ant=(t0,t1,v,pal,fim)
    e=risco(ant[2],ant[3][-1][1]); k_=sm(ant[1],ant[1]+.8,t); return (e[0]+14*k_,e[1]-6*k_),.7*k_
def quadro(t):
    f=o.astype(f32).copy(); v=2*math.pi*t/T; Q.folhas(f,v)
    # 1) o que ela ja escreveu
    ink=np.zeros((hh*R,hw*R),np.uint8)
    for (t0,t1,lv,pal,fim) in LIN:
        if t<=t0: break
        ug=pal[0][0]+(pal[-1][1]-pal[0][0])*min(1,(t-t0)/(t1-t0))
        for x,y in pal:
            if x>=ug: break
            p=np.array([risco(lv,z) for z in np.arange(x,min(y,ug)+.002,.004)]); cv2.polylines(ink,[np.int32((p+[qx,qy])*16)],False,255,4,cv2.LINE_AA,4)
    ink=cv2.resize(ink,(hw,hh),interpolation=cv2.INTER_AREA).astype(f32)[...,None]/255*.6; g=f[hy:hy+hh,hx:hx+hw]; g[:]=g*(1-ink)+np.array([112,122,140],f32)*ink
    # 2) a mao: vai para onde a ponta do lapis esta; o punho acompanha menos, porque o cotovelo fica atras do cabelo
    (px,py),alto=onde(t); dx,dy=px-PONTA[0],py-PONTA[1]-10*alto; gi=.05*alto+.02*math.sin(9*t)*(alto<.1); rx,ry=hX-PONTA[0],hY-PONTA[1]
    pe=peso_e if dx<0 else peso; mx,my=(hX-dx*pe+ry*gi*pe+qx).astype(f32),(hY-dy*pe-rx*gi*.5*pe+qy).astype(f32); a1=cv2.remap(Am,mx,my,cv2.INTER_CUBIC,borderValue=0).clip(0,1); m1=cv2.remap(M,mx,my,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    so=cv2.warpAffine(bl(cv2.resize(a1,(hw,hh),interpolation=cv2.INTER_AREA),1.8),np.float32([[1,0,1.2+alto],[0,1,2.6+1.5*alto]]),(hw,hh))[...,None]; g[:]=g*(1-so*np.array([.36,.31,.27],f32))
    pre=cv2.resize(m1*a1[...,None],(hw,hh),interpolation=cv2.INTER_AREA); ap=cv2.resize(a1,(hw,hh),interpolation=cv2.INTER_AREA)[...,None]; mao=(hx,hy,pre,ap)
    # 3) ela, por cima da mao: respira, acompanha a escrita com a cabeca e, na pausa, levanta o rosto para o quadro
    r=math.sin(5*v); olha=sm(PAUSA[0],PAUSA[0]+.9,t)*(1-sm(PAUSA[1]-.8,PAUSA[1]+.1,t)); vira=.052*olha+(1-olha)*(-.006+.010*(px-300)/200)+.003*math.sin(3*v)
    dY=-3.6*wt*r-1.5*wp*math.sin(5*v-.7)+(X-430)*vira*wp; dX=-(Y-560)*vira*wp+wc*(5*np.sin(3*v-Y/170)+2.6*np.sin(7*v-Y/95+1)-60*(vira-.0)*.22)+wt*1.2*math.sin(2*v)
    mv=lambda i:cv2.remap(i,(xx-dX).astype(f32),(yy-dY).astype(f32),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE); A2=np.clip(mv(A),0,1); C2=mv(C)
    z=f[Y0:Y0+h,X0:X0+w]; tr1=cv2.resize(tr,(w,h),interpolation=cv2.INTER_AREA)[...,None]; TRm=cv2.resize(TR,(w,h),interpolation=cv2.INTER_AREA); z=z*(1-tr1)+(TRm+(z-o[Y0:Y0+h,X0:X0+w])*(1-cv2.resize(a.astype(f32),(w,h),interpolation=cv2.INTER_AREA)[...,None]))*tr1
    f[Y0:Y0+h,X0:X0+w]=z; g=f[hy:hy+hh,hx:hx+hw]; g[:]=g*(1-ap)+pre; z=f[Y0:Y0+h,X0:X0+w]
    As=cv2.resize(A2,(w,h),interpolation=cv2.INTER_AREA); z=z*(1-As[...,None])+cv2.resize(C2*A2[...,None],(w,h),interpolation=cv2.INTER_AREA)
    pivo=((262+757)/2-430,52-560); topo=(ox+430+pivo[0]-pivo[1]*vira,oy+560+pivo[1]+pivo[0]*vira-3.6*r-1.5*math.sin(5*v-.7)-2.4*math.sin(5*v-1.3))
    I.H,I.W=h,w; z=I.o_aro(z,As,np.float32([[1,0,0],[0,1,0]]),dict(cabeca=495/S,topo=(topo[0]/S,topo[1]/S)),-v); f[Y0:Y0+h,X0:X0+w]=z; Q.luz(f,v); return f.clip(0,255).astype(np.uint8)
if __name__=='__main__': grava(quadro,T,sys.argv[1])
