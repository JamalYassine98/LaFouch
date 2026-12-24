import numpy as np,cv2
from scipy import ndimage as nd
z=np.load('/home/claude/lafouch/work/esbocos/stella-pecas/modelo/cranio.npz');V=z['V'].astype(np.float32);P,x0,y0=float(z['passo']),float(z['x0']),float(z['y0'])
def vista(yaw,pitch,E=2.,piv=(0,437,0)):   # yaw: mostra o lado esquerdo dela; pitch + olha para cima. devolve fundura e normal
    U=np.arange(-230,231,E);W=np.arange(-40,520,E);D=np.arange(260,-261,-3.);u,w=np.meshgrid(U,W);best=np.full(u.shape,np.nan,np.float32)
    cy,sy=np.cos(yaw),np.sin(yaw);cp,sp=np.cos(pitch),np.sin(pitch);ant=np.zeros(u.shape,np.float32)
    for dd in D:
        # tela -> corpo: primeiro desfaz o giro do corpo, depois o do pescoco (olha para cima: o rosto sobe)
        X=u*cy+dd*sy;Z=-u*sy+dd*cy;Y=w-piv[1];Z0=Z-piv[2];y=Y*cp+Z0*sp;zc=-Y*sp+Z0*cp
        v=nd.map_coordinates(V,[(y+piv[1]-y0)/P,(X-x0)/P,(zc+piv[2]-x0)/P],order=1,cval=0)
        hit=(v>.5)&np.isnan(best);t=np.where(v>ant,(v-.5)/np.maximum(v-ant,1e-3),0);best[hit]=dd+3*np.clip(t[hit],0,1);ant=v
        if not np.isnan(best).any(): break
    return best
def barro(b,E=2.):
    m=~np.isnan(b);f=np.where(m,b,0);k=cv2.GaussianBlur(m.astype(np.float32),(0,0),2);s=cv2.GaussianBlur(f.astype(np.float32),(0,0),2)/np.maximum(k,1e-3);gx=cv2.Sobel(s,cv2.CV_32F,1,0,ksize=3)/8/E;gy=cv2.Sobel(s,cv2.CV_32F,0,1,ksize=3)/8/E;n=np.dstack([-gx,-gy,np.ones_like(gx)]);n/=np.linalg.norm(n,axis=2,keepdims=True)
    l=np.clip(n@np.array([-.35,-.62,.70]),0,1);c=np.float32([176,200,226])*(.42+.62*l)[...,None];o=np.full(b.shape+(3,),207,np.float32);a=cv2.GaussianBlur(m.astype(np.float32),(0,0),.7)[...,None];o=o*(1-a)+c*a
    bo=cv2.morphologyEx(m.astype(np.uint8),cv2.MORPH_GRADIENT,np.ones((3,3),np.uint8));o[bo>0]=(52,40,44);return o.clip(0,255).astype(np.uint8)
if __name__=='__main__':
    R=np.radians;L=[('frente',0,0),('meio',45,0),('lado',90,0),('cima',0,24),('baixo',0,-18),('meio cima',45,24)]
    T=[]
    for n,a,p in L: i=barro(vista(R(a),R(p)));cv2.putText(i,n,(8,18),0,.55,(40,30,60),1,cv2.LINE_AA);T.append(i)
    cv2.imwrite('/tmp/z.jpg',np.vstack([np.hstack(T[:3]),np.hstack(T[3:])]))
