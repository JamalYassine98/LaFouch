"""O QUE AS CENAS TEM EM COMUM: o recorte dela pela borda, o quarto que vive (folhas, estrelas, poeira na luz) e a gravacao do esboco."""
import cv2,numpy as np,math,subprocess
f32=np.float32; bl=lambda a,s:cv2.GaussianBlur(a,(0,0),s); sm=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1)); k=lambda r:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,2*r+1))
def recorta(C,P,faixas,b=7):
    """a borda certa: dentro do contorno e certeza; perto dele decide a cor, por faixas de altura"""
    p=np.zeros(C.shape[:2],np.uint8); cv2.fillPoly(p,[np.int32(P)],1); de,fo=cv2.erode(p,k(b)),cv2.dilate(p,k(b)); m=np.full(p.shape,cv2.GC_BGD,np.uint8); m[fo>0]=cv2.GC_PR_BGD; m[p>0]=cv2.GC_PR_FGD; m[de>0]=cv2.GC_FGD; a=np.zeros_like(p); c8=C.clip(0,255).astype(np.uint8)
    for a0,a1 in faixas:
        mm=m[a0:a1].copy(); cv2.grabCut(c8[a0:a1],mm,None,np.zeros((1,65)),np.zeros((1,65)),5,cv2.GC_INIT_WITH_MASK); g=20 if a0 else 0; a[a0+g:a1]=((mm==1)|(mm==3))[g:]
    return np.maximum(cv2.morphologyEx(a,cv2.MORPH_OPEN,k(2)),de)
class Quarto:
    """o quarto que vive em volta dela; o = a pintura da cena"""
    def __init__(self,o):
        self.o=o; px,py,pw,ph=self.pl=1010,285,180,200; pc=o[py:py+ph,px:px+pw]; hs=cv2.cvtColor(pc,cv2.COLOR_BGR2HSV); f=bl(cv2.dilate(((hs[...,0]>32)&(hs[...,0]<88)&(hs[...,1]>45)&(hs[...,2]>38)).astype(np.uint8),k(3)).astype(f32),3); self.gy,self.gx=np.mgrid[0:ph,0:pw].astype(f32); self.fo=f*(1-sm(120,175,self.gy)); self.pc=pc.astype(f32)
        rng=np.random.RandomState(4); self.PO=[(rng.uniform(960,1240),rng.uniform(150,520),rng.uniform(.6,1.1),rng.uniform(0,6.28),rng.randint(1,4)) for _ in range(40)]
        gr=cv2.cvtColor(o,cv2.COLOR_BGR2GRAY); jan=cv2.fillPoly(np.zeros_like(gr),[np.int32([[1375,20],[1540,20],[1530,140],[1375,110]]),np.int32([[1470,170],[1535,170],[1480,440],[1430,420]])],255); self.EST=[(int(x),int(y),rng.uniform(0,6.28),rng.randint(3,9)) for x,y in cv2.goodFeaturesToTrack(gr,70,.12,9,mask=jan).reshape(-1,2)]
    def folhas(self,f,v):
        px,py,pw,ph=self.pl; gx,gy=self.gx,self.gy; fx=self.fo*(1.5*np.sin(3*v+gx/45+gy/70)+.6*np.sin(5*v+gx/20)); f[py:py+ph,px:px+pw]=cv2.remap(self.pc,gx-fx,gy-self.fo*.5*np.sin(3*v+gx/30).astype(f32),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    def luz(self,f,v):
        for x,y,rr,ph_,kk in self.PO:
            x_,y_=x+10*math.sin(kk*v+ph_),y+15*math.cos(v+ph_); e=(x_-1235)*.80-(y_-60)*.60; br=max(0,.55+.45*math.sin(2*kk*v+ph_))*math.exp(-((e+130)/85)**2)*130; i,j=int(x_)-5,int(y_)-5; yg,xg=np.mgrid[j:j+11,i:i+11]; f[j:j+11,i:i+11]+=(np.exp(-((xg-x_)**2+(yg-y_)**2)/(2*rr*rr))*br)[...,None]*np.array([.70,.90,1.])
        for x,y,ph_,kk in self.EST: d=.45*math.sin(kk*v+ph_); u=self.o[y-3:y+4,x-3:x+4].astype(f32); f[y-3:y+4,x-3:x+4]+=(u-u.min((0,1)))*d
def grava(quadro,T,saida,fps=30):
    ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s','1600x900','-r',str(fps),'-i','-','-c:v','libx264','-crf','12','-preset','fast','-tune','grain','-g','480','-pix_fmt','yuv420p','-movflags','+faststart',saida],stdin=subprocess.PIPE)
    for i in range(round(T*fps)): ff.stdin.write(quadro(i/fps).tobytes())
    ff.stdin.close(); ff.wait()
