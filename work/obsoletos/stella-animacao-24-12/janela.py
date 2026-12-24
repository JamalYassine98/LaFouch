"""A Stella VIVA na janela: a pintura e a original (do Flow), sem retoque; aqui so se MEXE o que ja esta pintado, e se poe o aro (aro.py).
python3 janela.py saida.mp4   ·   16 s, comeca e termina igual (emenda sem trava)"""
import cv2,numpy as np,math,sys
import aro as I
from comum import *
T=16.
o=cv2.imread('desenhos/original-sem-aro.png')[:900,2:1602]; H,W=o.shape[:2]; q=cv2.resize(cv2.imread('quarto-vazio.png'),(1604,902),interpolation=cv2.INTER_CUBIC)[:900,2:1602]
S=3; X0,Y0,w,h=1198,206,250,340; K=lambda i:cv2.resize(i,None,fx=S,fy=S,interpolation=cv2.INTER_CUBIC); ox,oy=(1228-X0)*S,(250-Y0)*S   # os pontos do contorno foram tirados num recorte que comeca em (1228,250)
C=K(o[Y0:Y0+h,X0:X0+w]).astype(f32); P=[(330,28),(375,45),(408,78),(424,115),(418,140),(412,165),(416,195),(405,235),(397,245),(403,290),(418,325),(422,355),(416,348),(425,420),(445,500),(485,575),(492,615),(500,628),(545,616),(572,640),(575,655),(540,663),(500,662),(480,655),(440,640),(410,600),(375,555),(352,545),(345,560),(350,640),(362,730),(366,815),(330,830),(295,845),(225,848),(165,838),(100,808),(50,780),(42,760),(80,680),(110,610),(150,560),(175,530),(150,505),(140,470),(148,425),(125,400),(100,398),(122,388),(108,350),(118,320),(145,290),(135,270),(150,240),(180,205),(188,150),(192,110),(215,70),(260,38)]
yy,xx=np.mgrid[0:h*S,0:w*S].astype(f32); Y,X=yy-oy,xx-ox
a=recorta(C,np.int32(P)+[ox,oy],((0,oy+330),(oy+250,oy+560),(oy+500,h*S))); A=np.clip(bl(cv2.dilate(a,k(1)).astype(f32),1.3),0,1)
# o que fica atras dela: o quarto vazio, na cor daqui; da barra da saia para baixo nada muda (as pernas ficam paradas)
b=K(q[Y0:Y0+h,X0:X0+w]).astype(f32); lon=1-cv2.dilate(a,k(6)).astype(f32); n=bl(lon,30); b+=bl((C-b)*lon[...,None],30)/np.maximum(n,.03)[...,None]*np.clip(n*5,0,1)[...,None]
tr=bl(cv2.dilate(a,k(5)).astype(f32),2.5)*(1-sm(735,800,Y))*(1-sm(480,520,X)*sm(560,600,Y)); TR=C*(1-tr[...,None])+b.clip(0,255)*tr[...,None]
# quem se mexe, e quanto
l=cv2.cvtColor(C.clip(0,255).astype(np.uint8),cv2.COLOR_BGR2LAB).astype(int)-[0,128,128]; ca=(a>0)&(Y<485)&(((l[...,2]<5)&(l[...,1]<6)&(Y<400))|((l[...,1]>=9)&(l[...,2]<12)&(Y>280)))&~((X>345)&(Y>330)); ca=cv2.morphologyEx(cv2.morphologyEx(ca.astype(np.uint8),cv2.MORPH_OPEN,k(2)),cv2.MORPH_CLOSE,k(8))
nn,lb,s,_=cv2.connectedComponentsWithStats(ca); ca=bl((lb==1+s[1:,4].argmax()).astype(f32),5); fixo=1-sm(425,490,X)*sm(480,600,Y)
wc=ca*sm(150,460,Y)**1.25; wt=(1-sm(330,740,Y))*fixo; wp=(1-sm(230,430,Y)); ws=sm(600,780,Y)*(1-sm(800,850,Y))
Q=Quarto(o)
def quadro(t):
    f=o.astype(f32).copy(); v=2*math.pi*t/T   # tudo volta ao comeco em T
    Q.folhas(f,v)
    r=math.sin(4*v); vira=.011*(sm(.10,.22,t/T)-sm(.52,.66,t/T))+.004*math.sin(v)   # respira 4 vezes; uma vez, inclina a cabeca para as estrelas
    dy=-3.2*wt*r-1.4*wp*math.sin(4*v-.7)+(X-300)*vira*wp; dx=-(Y-330)*vira*wp+wc*(5.5*np.sin(3*v-Y/115)+2.6*np.sin(5*v-Y/65+1))+ws*2.2*np.sin(3*v-X/55)+wt*1.2*math.sin(2*v)
    mv=lambda i:cv2.remap(i,(xx-dx).astype(f32),(yy-dy).astype(f32),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE); Am=np.clip(mv(A),0,1); z=TR*(1-Am[...,None])+mv(C)*Am[...,None]
    z=cv2.resize(z,(w,h),interpolation=cv2.INTER_AREA); As=cv2.resize(Am,(w,h),interpolation=cv2.INTER_AREA); parada=cv2.resize(((np.abs(dx)+np.abs(dy))<.05).astype(f32)*(1-tr),(w,h),interpolation=cv2.INTER_AREA)[...,None]; z=z*(1-parada)+o[Y0:Y0+h,X0:X0+w]*parada
    cab=(X0+(ox+306)/S+(330-28)*vira/S+wt.max()*.4*math.sin(2*v),Y0+(oy+28)/S-(3.2*r+1.4*math.sin(4*v-.7))/S-.7*math.sin(4*v-1.2))
    I.H,I.W=h,w; z=I.o_aro(z,As,np.float32([[1,0,0],[0,1,0]]),dict(cabeca=236/S,topo=(cab[0]-X0,cab[1]-Y0),espelho=True),-v); f[Y0:Y0+h,X0:X0+w]=z
    Q.luz(f,v)
    return f.clip(0,255).astype(np.uint8)
if __name__=='__main__':
    grava(quadro,T,sys.argv[1])
