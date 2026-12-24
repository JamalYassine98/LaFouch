"""A MAO DELA, EM PARTES (dono 22/12 03:51-03:53: "todas as vezes que voce pediu para o google flow pintar... foi a ajuda necessaria"; "se nos dividirmos em
partes"; "que essa mao possa abrir, fechar, e pegar as coisas como os lapis"). O Flow pintou o mesmo braco com a mao em cada posicao (desenhos/mao/).
Aqui so o movimento. 10 pontos da pintura = 1 ponto da cena."""
import cv2,numpy as np,math
from comum import *
import quarto as QT
S5=5; OR=(838.,615.); PUNHO=np.array([80.,56.])   # o punho, na manga: por ele a mao gira
def _le(n):
    i=cv2.resize(cv2.imread(f'desenhos/mao/{n}.png'),(800,450),interpolation=cv2.INTER_AREA).astype(f32); rb=np.maximum(i[...,0],i[...,2]); a=1-np.clip((i[...,1]-rb-12)/150,0,1); a=np.where(a<.06,0,a); c=i.copy(); c[...,1]=np.minimum(i[...,1],rb+4); m=a[...,None]; c=np.where(m>.05,(c-(1-m)*np.array([0,0,0],f32))/np.maximum(m,.05),c).clip(0,255)
    d,ix=cv2.distanceTransformWithLabels((a<.9).astype(np.uint8),cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL); t=np.zeros((ix.max()+1,3),f32); t[ix[a>=.9]]=c[a>=.9]; return t[ix],a.astype(f32)   # a beirada leva a cor do contorno, nunca o verde
# CADA POSICAO E UMA PINTURA INTEIRA, com o lapis ja nos dedos (dono 22/12 04:10: "repara no dedao, como ta totalmente solto"): nada e colado por cima
# a junta do punho separa duas partes que nao entortam: a MAO (com o lapis) e a MANGA, que cobre o comeco do punho
_y,_x=np.mgrid[0:450,0:800].astype(f32); _yc=np.array([430,470,500,560,620,680,706])/2; _xc=np.interp(_y[:,0],_yc,np.array([846,826,808,794,794,803,814])/2)[:,None]; MANGA=(sm(-.8,.8,_x-_xc)*(_y>216)).astype(f32)
def _partes(n):
    c,a=_le(n); q=np.clip(_x-_xc+3,0,None); esp=np.minimum(_x,_xc-3).astype(f32); ey=(276+(_y-276)*(1+.022*q)).astype(f32); dentro=((q>0)&(_x<_xc+24)&(_y>232)&(_y<322)); cm=np.where(dentro[...,None],cv2.remap(c,esp,ey,cv2.INTER_LINEAR),c); am=np.where(dentro,cv2.remap(a,esp,ey,cv2.INTER_LINEAR),a*(1-(MANGA>.02))); return (cm,am.astype(f32)),(c,a*MANGA)   # o punho continua um pouco por dentro da manga
POSE={n:_partes(n) for n in('meia','aberta','escrevendo','escrevendo-vermelho','virando','virando-vermelho','em-pe','em-pe-vermelho')}
PONTA={'escrevendo':(32.6,67.6),'virando':(24.7,62.9),'em-pe':(41.8,25.8)}; PINCA={'escrevendo':(43.,54.6),'virando':(42.,54.6),'em-pe':(41.7,53.5),'meia':(40.5,54.),'aberta':(40.5,54.)}   # em cada pintura: a ponta do lapis e onde os dedos apertam
_pd=np.zeros((900,1600),np.uint8); _pd[574:,388:443]=255; PENDE=bl(cv2.resize(_pd,(800,450),interpolation=cv2.INTER_AREA).astype(f32)/255,.4)   # o lapis abaixo dos dedos: e so ele que entra atras da borda do copo
def _do_copo(n):   # o lapis que fica no copo e o mesmo que ela segura (o que o polegar tapava continua igual)
    i=cv2.resize(cv2.imread(f'desenhos/mao/{n}.png')[:,300:540],None,fx=.6,fy=.6,interpolation=cv2.INTER_AREA).astype(f32); gy,gx=np.mgrid[0:QT.COMP*6+24,0:72].astype(f32); c=gy-6; l=gx-36; y=258*.6+c; y=np.where((y>494*.6)&(y<582*.6),y-92*.6,y)
    cor=cv2.remap(i,((417-300)*.6+l).astype(f32),y.astype(f32),cv2.INTER_CUBIC); verde=(cor[...,1]-np.maximum(cor[...,0],cor[...,2]))>30; al=((~verde)&(c>-3)&(c<374)&(np.abs(l)<np.where(c<60,3+c*.23,15.4))).astype(np.uint8); al=bl(cv2.erode(al,k(1)).astype(f32),.8); cor[...,1]=np.minimum(cor[...,1],np.maximum(cor[...,0],cor[...,2])); return cor.clip(0,255),al
def _fino(q): gy,gx=np.mgrid[0:q.shape[0],0:72].astype(f32); return cv2.remap(q,(36+(gx-36)/.78).astype(f32),gy,cv2.INTER_LINEAR)
for _n in list(QT.LAPIS): _l=QT.LAPIS[_n]; QT.LAPIS[_n]=(_fino(_l[0]),_fino(_l[1]),*_l[2:])   # todos com a grossura do que ela segura
QT.LAPIS['vermelho']=(*_do_copo('em-pe-vermelho'),*QT.LAPIS['vermelho'][2:]); QT.LAPIS['marrom']=(*_do_copo('em-pe'),(953.5,556.),.03,(0,0),0.)   # no copo, entre o verde e o amarelo
gira=lambda p,f: np.array([PUNHO[0]+(p[0]-PUNHO[0])*math.cos(f)-(p[1]-PUNHO[1])*math.sin(f),PUNHO[1]+(p[0]-PUNHO[0])*math.sin(f)+(p[1]-PUNHO[1])*math.cos(f)])
def onde(p0,D,fi): return gira(p0,fi)+D+OR   # um ponto da mao, na cena
X0,Y0,WC,HC=740,520,270,220
OMBRO=np.array([1001.,652.]); COTOVELO=np.array([998.,696.]); DESCANSO=math.atan2(COTOVELO[1]-(PUNHO+OR)[1],COTOVELO[0]-(PUNHO+OR)[0])   # atras do cabelo
def antebraco(D):
    """O BRACO TEM UM TAMANHO SO (dono 22/12 04:02: "considere justamente o tamanho do braco"): o antebraco nao estica; ele gira no punho e aponta para o cotovelo
    quando ela escreve e, conforme a mao se afasta, para o ombro"""
    p=PUNHO+OR+D; q=float(sm(8,70,np.hypot(*D))); a_=COTOVELO+(OMBRO-COTOVELO)*q; return math.atan2(a_[1]-p[1],a_[0]-p[0])-DESCANSO
def braco(pose,D,fi):
    """a mao gira fi no punho; a manga aponta para o cotovelo; nenhuma das duas estica nem entorta"""
    def leva(cor,a,g):
        c_,s_=math.cos(g),math.sin(g); W=PUNHO*S5; d=(PUNHO+D+OR-[X0,Y0])*S5; M=np.float32([[c_,-s_,d[0]-c_*W[0]+s_*W[1]],[s_,c_,d[1]-s_*W[0]-c_*W[1]]]); r=lambda i,b:cv2.warpAffine(i,M,(WC*S5,HC*S5),flags=cv2.INTER_LINEAR,borderMode=b); return r(cor,cv2.BORDER_REPLICATE),r(a,cv2.BORDER_CONSTANT)[...,None],r
    (cm,am),(cs,as_)=POSE[pose]; cm,am,r=leva(cm,am,fi); cs,as_,_=leva(cs,as_,antebraco(D)); red=lambda i:cv2.resize(i,(WC,HC),interpolation=cv2.INTER_AREA); f=1-r(PENDE,cv2.BORDER_CONSTANT)[...,None] if pose.startswith('em-pe') else 1.
    cor=cm*am*(1-as_)+cs*as_; a=am*(1-as_)+as_; cf=cm*am*f*(1-as_)+cs*as_; af=am*f*(1-as_)+as_; return red(cor),red(a)[...,None],red(cf),red(af)[...,None]
TOM=np.array([.93,.945,.955],f32)   # a mesma luz do quarto
SL=(slice(Y0,Y0+HC),slice(X0,X0+WC))
def poe_mao(f,pose,D,fi,alto=0.,copo=None):
    """alto = o quanto a mao esta longe do papel (a sombra se afasta); copo = onde ele esta, se o lapis entra nele"""
    cor,a,cp,ap=braco(pose,D,fi); so=cv2.warpAffine(bl(a[...,0],1.6+2.6*alto),np.float32([[1,0,1+2.*alto],[0,1,2.4+13*alto]]),(WC,HC))[...,None]; g=f[SL]; g*=1-so*(.40-.17*min(1,alto))*np.array([1.04,1.,.94],f32); g[:]=g*(1-a)+cor*TOM
    if copo is not None: QT.frente_do_copo(f,*copo); g=f[SL]; g[:]=g*(1-ap)+cp*TOM
