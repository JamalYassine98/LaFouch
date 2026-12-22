# separa as pinturas do quarto em pecas para o 3D (o que cada peca faz de sombra vai para o chao, sem o contorno dela)
import numpy as np,cv2,json
B='/home/claude/lafouch/work/esbocos/stella-pecas/';z=np.load(B+'desenhos/quarto/pecas.npz',allow_pickle=True);g=lambda n,k:z[n+'.'+k];f32=np.float32
F=z['fundo'].astype(f32);H,W=F.shape[:2];lug=lambda n:(int(g(n,'x')),int(g(n,'y')));bl=lambda i,s:cv2.GaussianBlur(i,(0,0),s)
def sombra(img,n,macia=5,larga=22):
    s=g(n,'s').astype(f32);a=g(n,'a');x,y=lug(n);h,w=a.shape;S=np.ones((H,W,3),f32);m=np.zeros((H,W),f32);S[y:y+h,x:x+w]=s;m[y:y+h,x:x+w]=(a>.01)
    m=cv2.dilate(m,np.ones((9,9)));p=1-m;q=bl(S*p[...,None],larga)/np.maximum(bl(p,larga),1e-3)[...,None];S=S*p[...,None]+q*m[...,None];img*=np.clip(bl(S,macia),.25,1.1)
fund=F.copy()
for n in z['nomes']:
    if n in('cama','planta','mesa','sentada'):sombra(fund,n,9 if n in('mesa','sentada') else 3,40 if n in('mesa','sentada') else 20)
est=fund.copy()
for n in('livros-de-pe','pilha-verde','plantinha','caixa','pilha-vermelha','livros-direita','livros-esquerda'):sombra(est,n,2,8)
up=lambda i:cv2.resize(i,None,fx=2,fy=2,interpolation=cv2.INTER_LANCZOS4)
nit=lambda i:np.clip(i+.45*(i-bl(i,1.6)),0,255)
P=np.int32([(1145,466),(1205,443),(1533,592),(1528,602),(1508,706),(1450,737),(1133,566)]);m=np.zeros((H,W),np.uint8);cv2.fillPoly(m,[P],255)
t=cv2.inpaint(np.clip(fund,0,255).astype(np.uint8),cv2.dilate(m,np.ones((9,9))),9,cv2.INPAINT_TELEA).astype(f32);mm=bl(cv2.dilate(m,np.ones((7,7))).astype(f32)/255,2)[...,None];t=t*(1-mm)+bl(t,7)*mm
cv2.imwrite('fundo.jpg',nit(up(t)).astype(np.uint8),[1,90]);info={}
def png(n,img,A,x,y,w,h):
    info[n]=[x,y,w,h];c=nit(up(img[y:y+h,x:x+w].astype(f32)));a=np.clip(up(A[y:y+h,x:x+w].astype(f32)),0,1)*255;cv2.imwrite(n+'.png',np.dstack([c,a]).astype(np.uint8),[16,9])
png('estante',est,bl(m.astype(f32),.7)/255,1125,435,420,310)
def cheia(n):
    I=np.zeros_like(F);A=np.zeros((H,W),f32);x,y=lug(n);c=g(n,'cor').astype(f32);h,w=c.shape[:2];I[y:y+h,x:x+w]=c;A[y:y+h,x:x+w]=g(n,'a');return I,A
I,A=cheia('mesa');s=np.ones((H,W,3),f32)
c,a=cheia('caderno');x,y=lug('caderno');q=g('caderno','s').astype(f32);s[y:y+q.shape[0],x:x+q.shape[1]]=q;I=I*s*(1-a[...,None])+c*a[...,None];sombra(I,'sentada',5,20)
x,y=lug('mesa');h,w=g('mesa','a').shape;png('mesa',I,A,x,y,w,h)
yy=np.mgrid[0:H,0:W][0]
for n in z['nomes']:
    if n in('mesa','caderno','lapis','copo'):continue
    I,A=cheia(n);x,y=lug(n);h,w=g(n,'a').shape
    if n=='sentada':A=A*np.clip((yy-772)/26,0,1)
    png(str(n),I,A,x,y,w,h)
c=np.load(B+'quarto3d/cam.npy');json.dump(dict(f=c[0],M=c[1:].tolist(),pecas=info),open('cena.json','w'))
