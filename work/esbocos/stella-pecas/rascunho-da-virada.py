"""Os rascunhos da virada: entre dois desenhos do Flow, a cabeca no lugar exato do meio do caminho; o Flow passa a limpo.
python3 rascunho-da-virada.py pasta"""
import sys,os,numpy as np,cv2
import ossos as O
from scipy.interpolate import RBFInterpolator
P=dict(zip(O.VIRADA,[(O.cc,O.ac),O.MEIO_['comeco'],O.MEIO_['quase-perfil'],(O.cp_,O.ap_),O.MEIO_['depois-do-perfil'],O.MEIO_['quase-frente'],(O.cf_,O.af_)]))
QUANTOS=[3,3,3,2,3,3]   # quantos entram em cada vao: 7 + 17 = 24
gy,gx=np.mgrid[0:901:20,0:1601:20].astype(float); G=np.stack([gx,gy],-1).reshape(-1,2)
def leva(q,s):   # o desenho q levado para a altura s da virada
    c,a=P[O.VIRADA[q]]; u=slice(0,len(O.CABELO_) if q==0 else None); de=O.MARCAS[u,q]; para=O.marca_em(s)[u]
    m=(G+RBFInterpolator(para,de-para,kernel='thin_plate_spline',smoothing=2.)(G)).reshape(*gx.shape,2).astype(np.float32)
    yy,xx=np.mgrid[0:900,0:1600].astype(np.float32); m=cv2.remap(m,xx/20,yy/20,cv2.INTER_LINEAR); f=lambda i:cv2.remap(i.astype(np.float32),m[...,0],m[...,1],cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    a=f(a).clip(0,1); return f(c),a
if __name__=='__main__':
    d=sys.argv[1]; os.makedirs(d,exist_ok=True); n=0
    for v,k in enumerate(QUANTOS):
        for i in range(1,k+1):
            n+=1; r=i/(k+1); s=O.LUG[v]*(1-r)+O.LUG[v+1]*r; (c0,a0),(c1,a1)=leva(v,s),leva(v+1,s)
            p=lambda c,a:c*a[...,None]+np.array([0,255,0.])*(1-a[...,None])
            for nome,o in(('',p(c0,a0) if r<=.5 else p(c1,a1)),('m',p(c0,a0)*(1-r)+p(c1,a1)*r)): cv2.imwrite(f'{d}/{n:02d}{nome}.png',o.clip(0,255).astype(np.uint8))
            print(n,round(s,3),O.VIRADA[v],'->',O.VIRADA[v+1])
