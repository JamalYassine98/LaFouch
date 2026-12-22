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
Am=np.clip(bl(cv2.erode(am,k(1)).astype(f32),1.8),0,1)
# O BRACO COMO NO VIDEO ORIGINAL (dono 22/12 02:57): nao estica; GIRA no cotovelo (escondido atras do cabelo) e a manga desliza por tras dele; no punho, a mao gira pouco
alem=hX>694; ex=np.where(alem,694+(hX-694)*.27,hX)+qx;   # a manga continua, lisa, por baixo do cabelo
M=cv2.remap(M,ex.astype(f32),(hY+qy).astype(f32),cv2.INTER_LINEAR); Am=np.where(alem,cv2.remap(Am,ex.astype(f32),(hY+qy).astype(f32),cv2.INTER_LINEAR),Am)*(hX<830)
# MEDIDO no stella-anotando.mp4 (a ponta, a mao e a manga, quadro a quadro): a ponta anda 10, a mao 8, a manga 5 - o braco acompanha cada vez menos ate
# o cotovelo, a 675 pontos da ponta. No ar, a mao sobe com o punho e o lapis deita.
PT=np.array([304.,492.]); PUNHO=np.array([585.,425.]); BR=np.array([.965,-.262]); COTOVELO=675.
def braco(alvo,alto):
    fi=.26*alto; r_=PT-PUNHO; d=np.array(alvo)-PUNHO-[r_[0]*math.cos(fi)-r_[1]*math.sin(fi),r_[0]*math.sin(fi)+r_[1]*math.cos(fi)]; x,y=hX,hY
    for _ in range(3): w_=np.clip(1-((x-PT[0])*BR[0]+(y-PT[1])*BR[1])/COTOVELO,0,1); x,y=hX-d[0]*w_,hY-d[1]*w_
    g=fi*(1-sm(500,650,x)); k0,k1=np.cos(g),np.sin(g); u,v=x-PUNHO[0],y-PUNHO[1]; return (PUNHO[0]+u*k0+v*k1+qx).astype(f32),(PUNHO[1]-u*k1+v*k0+qy).astype(f32)
# --- a pagina: u anda na linha, v desce a pagina; a ponta do lapis na pintura esta em (304,492)
pag=lambda u,v:(140+290*u+310*v,428-125*u+245*v-20*math.sin(math.pi*min(1,max(0,u)))*.45); PONTA=(304,492)
rng=np.random.RandomState(11); NOAR=(62,-150)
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
def onde(t):
    """(a ponta do lapis, o quanto a mao esta no ar: 0 a 1)"""
    if t<R_[0][0]: return risco(*R_[0][3][:2]),0.
    a,b,tipo,x=next(r for r in R_ if t<=r[1]); k_=(t-a)/(b-a); e=sm(0,1,k_)
    if tipo=='escreve': v,u0,u1=x; k_=.75*k_+.25*e; return risco(v,u0+(u1-u0)*k_),0.
    if tipo=='pula': al=x[2]*math.sin(math.pi*e)**.8; p=[p0+(p1-p0)*e for p0,p1 in zip(*x[:2])]; return p,al
    if tipo=='sobe': return x[0],.72*e
    if tipo=='para': return x[0],.72+.03*math.sin(1.7*(t-a))
    return [p0+(p1-p0)*e for p0,p1 in zip(*x)],.72*(1-e)
def quadro(t):
    f=o.astype(f32).copy(); v=2*math.pi*t/T; Q.folhas(f,v)
    # 1) o que ela ja escreveu
    ink=np.zeros((hh*R,hw*R),np.uint8)
    for t0,t1,lv,x,y in [(-2,-1,lv,x,y) for lv,p_ in FEITAS for x,y in p_]+PAL:
        if t<=t0: break
        e=min(1,(t-t0)/(t1-t0)); e=.75*e+.25*sm(0,1,e); p=np.array([risco(lv,z) for z in np.arange(x,x+(y-x)*e+.002,.003)]); cv2.polylines(ink,[np.int32((p+[qx,qy])*16)],False,255,4,cv2.LINE_AA,4)
    ink=cv2.resize(ink,(hw,hh),interpolation=cv2.INTER_AREA).astype(f32)[...,None]/255*.6; g=f[hy:hy+hh,hx:hx+hw]; g[:]=g*(1-ink)+np.array([112,122,140],f32)*ink
    # 2) a mao: vai para onde a ponta do lapis esta; o punho acompanha menos, porque o cotovelo fica atras do cabelo
    (px,py),alto=onde(t); mx,my=braco((px+NOAR[0]*alto,py+NOAR[1]*alto),alto); a1=cv2.remap(Am,mx,my,cv2.INTER_CUBIC,borderValue=0).clip(0,1); m1=cv2.remap(M,mx,my,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    so=cv2.warpAffine(bl(cv2.resize(a1,(hw,hh),interpolation=cv2.INTER_AREA),1.8+2.4*alto),np.float32([[1,0,1.2+3*alto],[0,1,2.6+15*alto]]),(hw,hh))[...,None]; g[:]=g*(1-so*(1-.45*min(1,alto))*np.array([.36,.31,.27],f32))
    pre=cv2.resize(m1*a1[...,None],(hw,hh),interpolation=cv2.INTER_AREA); ap=cv2.resize(a1,(hw,hh),interpolation=cv2.INTER_AREA)[...,None]; mao=(hx,hy,pre,ap)
    # 3) ela, por cima da mao: respira, acompanha a escrita com a cabeca e, na pausa, levanta o rosto para o quadro
    r=math.sin(5*v); olha=sm(PAUSA[0],PAUSA[0]+.9,t)*(1-sm(PAUSA[1]-.8,PAUSA[1]+.1,t)); vira=.052*olha+(1-olha)*(-.004+.008*(px-330)/120)+.003*math.sin(3*v)
    dY=-3.6*wt*r-1.5*wp*math.sin(5*v-.7)+(X-430)*vira*wp; dX=-(Y-560)*vira*wp+wc*(2.4*np.sin(3*v-Y/170)+1.1*np.sin(7*v-Y/95+1)-60*(vira-.0)*.22)+wt*1.2*math.sin(2*v)
    mv=lambda i:cv2.remap(i,(xx-dX).astype(f32),(yy-dY).astype(f32),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE); A2=np.clip(mv(A),0,1); C2=mv(C)
    z=f[Y0:Y0+h,X0:X0+w]; tr1=cv2.resize(tr,(w,h),interpolation=cv2.INTER_AREA)[...,None]; TRm=cv2.resize(TR,(w,h),interpolation=cv2.INTER_AREA); z=z*(1-tr1)+(TRm+(z-o[Y0:Y0+h,X0:X0+w])*(1-cv2.resize(a.astype(f32),(w,h),interpolation=cv2.INTER_AREA)[...,None]))*tr1
    f[Y0:Y0+h,X0:X0+w]=z; g=f[hy:hy+hh,hx:hx+hw]; g[:]=g*(1-ap)+pre; z=f[Y0:Y0+h,X0:X0+w]
    As=cv2.resize(A2,(w,h),interpolation=cv2.INTER_AREA); z=z*(1-As[...,None])+cv2.resize(C2*A2[...,None],(w,h),interpolation=cv2.INTER_AREA)
    pivo=((262+757)/2-430,52-560); topo=(ox+430+pivo[0]-pivo[1]*vira,oy+560+pivo[1]+pivo[0]*vira-3.6*r-1.5*math.sin(5*v-.7)-2.4*math.sin(5*v-1.3))
    I.H,I.W=h,w; z=I.o_aro(z,As,np.float32([[1,0,0],[0,1,0]]),dict(cabeca=495/S,topo=(topo[0]/S,topo[1]/S)),-v); f[Y0:Y0+h,X0:X0+w]=z; Q.luz(f,v); return f.clip(0,255).astype(np.uint8)
if __name__=='__main__': grava(quadro,T,sys.argv[1])
