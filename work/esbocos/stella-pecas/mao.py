"""A MAO DELA, EM PARTES (dono 22/12 03:51-03:53: "todas as vezes que voce pediu para o google flow pintar... foi a ajuda necessaria"; "se nos dividirmos em
partes"; "que essa mao possa abrir, fechar, e pegar as coisas como os lapis"). O Flow pintou o mesmo braco com a mao em cinco posicoes (desenhos/mao/), sem lapis.
Aqui: a mao, o lapis que ela segura e o polegar, que passa por cima do lapis. 10 pontos da pintura = 1 ponto da cena."""
import cv2,numpy as np,math
from comum import *
import quarto as QT
S5=5; OR=(838.,615.); PUNHO=np.array([80.,56.])   # o punho, na manga: por ele a mao gira
def _le(n):
    i=cv2.resize(cv2.imread(f'desenhos/mao/{n}.png'),(800,450),interpolation=cv2.INTER_AREA).astype(f32); rb=np.maximum(i[...,0],i[...,2]); a=1-np.clip((i[...,1]-rb-12)/150,0,1); a=np.where(a<.06,0,a); c=i.copy(); c[...,1]=np.minimum(i[...,1],rb+4); m=a[...,None]; c=np.where(m>.05,(c-(1-m)*np.array([0,0,0],f32))/np.maximum(m,.05),c).clip(0,255)
    d,ix=cv2.distanceTransformWithLabels((a<.9).astype(np.uint8),cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL); t=np.zeros((ix.max()+1,3),f32); t[ix[a>=.9]]=c[a>=.9]; return t[ix],a.astype(f32)   # a beirada leva a cor do contorno, nunca o verde
POSE={n:_le(n) for n in('pinca','meia','aberta','fechada')}
_p=cv2.fillPoly(np.zeros((900,1600),np.uint8),[np.int32([(404,548),(413,527),(440,509),(480,494),(540,486),(600,470),(600,560),(520,565),(455,582),(422,574),(408,562)])],255); POLEGAR=bl(cv2.resize(_p,(800,450),interpolation=cv2.INTER_AREA).astype(f32)/255,.8)
# o lapis marrom, inteiro (o que o polegar tapava continua igual), no mesmo jeito dos lapis de cor do quarto
def _marrom():
    i=cv2.resize(cv2.imread('desenhos/mao/escrevendo.png'),None,fx=.6,fy=.6,interpolation=cv2.INTER_AREA).astype(f32); t,b=np.float32([326,676])*.6,np.float32([763,104])*.6; L=np.linalg.norm(b-t); e=(b-t)/L; q=np.array([-e[1],e[0]]); gy,gx=np.mgrid[0:QT.COMP*6+24,0:72].astype(f32); c=gy-6; l=36-gx
    c2=np.where((c>58)&(c<175),175+np.abs(((c-58)%80)-40),c); cor=cv2.remap(i,(t[0]+e[0]*c2+q[0]*l).astype(f32),(t[1]+e[1]*c2+q[1]*l).astype(f32),cv2.INTER_CUBIC); verde=(cor[...,1]-np.maximum(cor[...,0],cor[...,2]))>30; al=((~verde)&(c>-3)&(c<L+3)&(np.abs(l)<17)).astype(np.uint8); al=cv2.morphologyEx(al,cv2.MORPH_OPEN,k(2)); al=bl(cv2.erode(al,k(1)).astype(f32),.8); cor[...,1]=np.minimum(cor[...,1],np.maximum(cor[...,0],cor[...,2])); return cor.clip(0,255),al
QT.LAPIS['marrom']=(*_marrom(),(953.5,556.),.03,(0,0),0.)   # no copo, entre o verde e o amarelo
TIP0=np.array([32.6,67.6]); GRIP0=np.array([43.,54.6]); RUMO=math.atan2(437,-572)   # onde ficam a ponta, a pinca e o rumo do lapis quando ela escreve
gira=lambda p,f: np.array([PUNHO[0]+(p[0]-PUNHO[0])*math.cos(f)-(p[1]-PUNHO[1])*math.sin(f),PUNHO[1]+(p[0]-PUNHO[0])*math.sin(f)+(p[1]-PUNHO[1])*math.cos(f)])
def onde(p0,D,fi): return gira(p0,fi)+D+OR   # um ponto da mao, na cena
X0,Y0,WC,HC=740,520,270,220
_gy,_gx=np.mgrid[0:HC*S5,0:WC*S5].astype(f32); _gx=(_gx+.5)/S5+X0-OR[0]; _gy=(_gy+.5)/S5+Y0-OR[1]
OMBRO=np.array([1001.,652.]); COTOVELO=np.array([998.,696.]); DESCANSO=math.atan2(COTOVELO[1]-(PUNHO+OR)[1],COTOVELO[0]-(PUNHO+OR)[0])   # atras do cabelo
def antebraco(D):
    """O BRACO TEM UM TAMANHO SO (dono 22/12 04:02: "considere justamente o tamanho do braco"): o antebraco nao estica; ele gira no punho e aponta para o cotovelo
    quando ela escreve e, conforme a mao se afasta, para o ombro"""
    p=PUNHO+OR+D; q=float(sm(8,70,np.hypot(*D))); a_=COTOVELO+(OMBRO-COTOVELO)*q; return math.atan2(a_[1]-p[1],a_[0]-p[0])-DESCANSO
def braco(pose,D,fi):
    """a mao numa posicao, levada por D e virada no punho"""
    x,y=_gx-D[0],_gy-D[1]; psi=antebraco(D); u,v=x-PUNHO[0],y-PUNHO[1]; m=sm(-5,9,u*math.cos(psi)+v*math.sin(psi)); g=-(fi*(1-m)+psi*m); c,s=np.cos(g),np.sin(g); mx,my=((PUNHO[0]+u*c-v*s)*S5-.5).astype(f32),((PUNHO[1]+u*s+v*c)*S5-.5).astype(f32)
    r=lambda i:cv2.remap(i,mx,my,cv2.INTER_LINEAR,borderValue=0); red=lambda i:cv2.resize(i,(WC,HC),interpolation=cv2.INTER_AREA); cor,a=POSE[pose]; a5=r(a)[...,None]; c5=r(cor); po=r(POLEGAR)[...,None]*a5; a1,p1=red(a5)[...,None],red(po)[...,None]; return red(c5*a5),a1,red(c5*po),p1
TOM=np.array([.93,.945,.955],f32)   # a mesma luz do quarto
SL=(slice(Y0,Y0+HC),slice(X0,X0+WC))
def poe_mao(f,pose,D,fi,alto=0.,lapis=None,copo=None):
    """alto = o quanto a mao esta longe do papel (a sombra se afasta); lapis=(qual,x,y da ponta,rumo,tamanho); copo = onde ele esta, se o lapis entra nele"""
    cor,a,cp,ap=braco(pose,D,fi); cor,cp=cor*TOM,cp*TOM; so=cv2.warpAffine(bl(a[...,0],1.6+2.6*alto),np.float32([[1,0,1+2.*alto],[0,1,2.4+13*alto]]),(WC,HC))[...,None]; g=f[SL]; g*=1-so*(.40-.17*min(1,alto))*np.array([1.04,1.,.94],f32); g[:]=g*(1-a)+cor*a
    if lapis: QT.poe_lapis(f,*lapis[:4],lapis[4])
    if copo is not None: QT.frente_do_copo(f,*copo)
    if lapis: g=f[SL]; g[:]=g*(1-ap)+cp*ap
