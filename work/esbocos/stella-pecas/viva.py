"""A Stella VIVA na janela: a pintura e a original (do Flow), sem retoque; aqui so se MEXE o que ja esta pintado, e se poe o aro (aro.py).
python3 viva.py saida.mp4   ·   16 s, comeca e termina igual (emenda sem trava)"""
import cv2,numpy as np,math,subprocess,sys
import aro as I
f32=np.float32; bl=lambda a,s:cv2.GaussianBlur(a,(0,0),s); sm=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1)); T=16.
o=cv2.imread('desenhos/original-sem-aro.png')[:900,2:1602]; H,W=o.shape[:2]; q=cv2.resize(cv2.imread('quarto-vazio.png'),(1604,902),interpolation=cv2.INTER_CUBIC)[:900,2:1602]
S=3; X0,Y0,w,h=1198,206,250,340; K=lambda i:cv2.resize(i,None,fx=S,fy=S,interpolation=cv2.INTER_CUBIC); ox,oy=(1228-X0)*S,(250-Y0)*S   # os pontos do contorno foram tirados num recorte que comeca em (1228,250)
C=K(o[Y0:Y0+h,X0:X0+w]).astype(f32); P=[(330,28),(375,45),(408,78),(424,115),(418,140),(412,165),(416,195),(405,235),(397,245),(403,290),(418,325),(422,355),(416,348),(425,420),(445,500),(485,575),(492,615),(500,628),(545,616),(572,640),(575,655),(540,663),(500,662),(480,655),(440,640),(410,600),(375,555),(352,545),(345,560),(350,640),(362,730),(366,815),(330,830),(295,845),(225,848),(165,838),(100,808),(50,780),(42,760),(80,680),(110,610),(150,560),(175,530),(150,505),(140,470),(148,425),(125,400),(100,398),(122,388),(108,350),(118,320),(145,290),(135,270),(150,240),(180,205),(188,150),(192,110),(215,70),(260,38)]
p=np.zeros(C.shape[:2],np.uint8); cv2.fillPoly(p,[np.int32(P)+[ox,oy]],1); k=lambda r:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,2*r+1))
yy,xx=np.mgrid[0:h*S,0:w*S].astype(f32); Y,X=yy-oy,xx-ox
# a borda certa: dentro do contorno e certeza; perto dele, o que nao se parece com o quarto vazio e dela
de,fo=cv2.erode(p,k(7)),cv2.dilate(p,k(7)); m=np.full(p.shape,cv2.GC_BGD,np.uint8); m[fo>0]=cv2.GC_PR_BGD; m[p>0]=cv2.GC_PR_FGD; m[de>0]=cv2.GC_FGD; a=np.zeros_like(p); c8=C.clip(0,255).astype(np.uint8)
for a0,a1 in((0,oy+330),(oy+250,oy+560),(oy+500,h*S)):
    mm=m[a0:a1].copy(); cv2.grabCut(c8[a0:a1],mm,None,np.zeros((1,65)),np.zeros((1,65)),5,cv2.GC_INIT_WITH_MASK); g=20 if a0 else 0; a[a0+g:a1]=((mm==1)|(mm==3))[g:]
a=np.maximum(cv2.morphologyEx(a,cv2.MORPH_OPEN,k(2)),de); A=np.clip(bl(cv2.dilate(a,k(1)).astype(f32),1.3),0,1)
# o que fica atras dela: o quarto vazio, na cor daqui; da barra da saia para baixo nada muda (as pernas ficam paradas)
b=K(q[Y0:Y0+h,X0:X0+w]).astype(f32); lon=1-cv2.dilate(a,k(6)).astype(f32); n=bl(lon,30); b+=bl((C-b)*lon[...,None],30)/np.maximum(n,.03)[...,None]*np.clip(n*5,0,1)[...,None]
tr=bl(cv2.dilate(a,k(5)).astype(f32),2.5)*(1-sm(735,800,Y))*(1-sm(480,520,X)*sm(560,600,Y)); TR=C*(1-tr[...,None])+b.clip(0,255)*tr[...,None]
# quem se mexe, e quanto
l=cv2.cvtColor(c8,cv2.COLOR_BGR2LAB).astype(int)-[0,128,128]; ca=(a>0)&(Y<485)&(((l[...,2]<5)&(l[...,1]<6)&(Y<400))|((l[...,1]>=9)&(l[...,2]<12)&(Y>280)))&~((X>345)&(Y>330)); ca=cv2.morphologyEx(cv2.morphologyEx(ca.astype(np.uint8),cv2.MORPH_OPEN,k(2)),cv2.MORPH_CLOSE,k(8))
nn,lb,s,_=cv2.connectedComponentsWithStats(ca); ca=bl((lb==1+s[1:,4].argmax()).astype(f32),5); fixo=1-sm(425,490,X)*sm(480,600,Y)
wc=ca*sm(150,460,Y)**1.25; wt=(1-sm(330,740,Y))*fixo; wp=(1-sm(230,430,Y)); ws=sm(600,780,Y)*(1-sm(800,850,Y))
# as folhas da planta
px,py,pw,ph=1010,285,180,200; pc=o[py:py+ph,px:px+pw]; hs=cv2.cvtColor(pc,cv2.COLOR_BGR2HSV); fo_=bl(cv2.dilate(((hs[...,0]>32)&(hs[...,0]<88)&(hs[...,1]>45)&(hs[...,2]>38)).astype(np.uint8),k(3)).astype(f32),3); gy,gx=np.mgrid[0:ph,0:pw].astype(f32); fo_*=1-sm(120,175,gy)
rng=np.random.RandomState(4); PO=[(rng.uniform(960,1240),rng.uniform(150,520),rng.uniform(.6,1.1),rng.uniform(0,6.28),rng.randint(1,4)) for _ in range(40)]
gr=cv2.cvtColor(o,cv2.COLOR_BGR2GRAY); EST=[(int(x),int(y),rng.uniform(0,6.28),rng.randint(3,9)) for x,y in cv2.goodFeaturesToTrack(gr,70,.12,9,mask=cv2.fillPoly(np.zeros_like(gr),[np.int32([[1375,20],[1540,20],[1530,140],[1375,110]]),np.int32([[1470,170],[1535,170],[1480,440],[1430,420]])],255)).reshape(-1,2)]
def quadro(t):
    f=o.astype(f32).copy(); v=2*math.pi*t/T   # tudo volta ao comeco em T
    fx=fo_*(1.5*np.sin(3*v+gx/45+gy/70)+.6*np.sin(5*v+gx/20)); f[py:py+ph,px:px+pw]=cv2.remap(pc.astype(f32),gx-fx,gy-fo_*.5*np.sin(3*v+gx/30).astype(f32),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    r=math.sin(4*v); vira=.011*(sm(.10,.22,t/T)-sm(.52,.66,t/T))+.004*math.sin(v)   # respira 4 vezes; uma vez, inclina a cabeca para as estrelas
    dy=-3.2*wt*r-1.4*wp*math.sin(4*v-.7)+(X-300)*vira*wp; dx=-(Y-330)*vira*wp+wc*(5.5*np.sin(3*v-Y/115)+2.6*np.sin(5*v-Y/65+1))+ws*2.2*np.sin(3*v-X/55)+wt*1.2*math.sin(2*v)
    mv=lambda i:cv2.remap(i,(xx-dx).astype(f32),(yy-dy).astype(f32),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE); Am=np.clip(mv(A),0,1); z=TR*(1-Am[...,None])+mv(C)*Am[...,None]
    z=cv2.resize(z,(w,h),interpolation=cv2.INTER_AREA); As=cv2.resize(Am,(w,h),interpolation=cv2.INTER_AREA); parada=cv2.resize(((np.abs(dx)+np.abs(dy))<.05).astype(f32)*(1-tr),(w,h),interpolation=cv2.INTER_AREA)[...,None]; z=z*(1-parada)+o[Y0:Y0+h,X0:X0+w]*parada
    cab=(X0+(ox+306)/S+(330-28)*vira/S+wt.max()*.4*math.sin(2*v),Y0+(oy+28)/S-(3.2*r+1.4*math.sin(4*v-.7))/S-.7*math.sin(4*v-1.2))
    I.H,I.W=h,w; z=I.o_aro(z,As,np.float32([[1,0,0],[0,1,0]]),dict(cabeca=236/S,topo=(cab[0]-X0,cab[1]-Y0),espelho=True),-v); f[Y0:Y0+h,X0:X0+w]=z
    for x,y,rr,ph_,kk in PO:
        x_,y_=x+10*math.sin(kk*v+ph_),y+15*math.cos(v+ph_); e=(x_-1235)*.80-(y_-60)*.60; br=max(0,.55+.45*math.sin(2*kk*v+ph_))*math.exp(-((e+130)/85)**2)*130; i,j=int(x_)-5,int(y_)-5; yg,xg=np.mgrid[j:j+11,i:i+11]; f[j:j+11,i:i+11]+=(np.exp(-((xg-x_)**2+(yg-y_)**2)/(2*rr*rr))*br)[...,None]*np.array([.70,.90,1.])
    for x,y,ph_,kk in EST: d=.45*math.sin(kk*v+ph_); u=o[y-3:y+4,x-3:x+4].astype(f32); f[y-3:y+4,x-3:x+4]+=(u-u.min((0,1)))*d
    return f.clip(0,255).astype(np.uint8)
if __name__=='__main__':
    ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s','1600x900','-r','30','-i','-','-c:v','libx264','-crf','12','-preset','fast','-tune','grain','-g','480','-pix_fmt','yuv420p','-movflags','+faststart',sys.argv[1]],stdin=subprocess.PIPE)
    for i in range(int(T*30)): ff.stdin.write(quadro(i/30).tobytes())
    ff.stdin.close(); ff.wait()
