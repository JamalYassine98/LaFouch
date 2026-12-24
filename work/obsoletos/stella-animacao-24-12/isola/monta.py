import cv2,numpy as np,subprocess,sys
from escala import chao,proj,altura
B='/home/claude/lafouch/work/esbocos/stella-pecas/';z=np.load(B+'desenhos/quarto/pecas.npz');S=np.load('silhueta-tv.npz')['s']
R=cv2.imread('R.png').astype(np.float32);H,W=R.shape[:2];oc=np.zeros((H,W),np.float32)
for n in('mesa','caderno','cadeira','lapis'):
    x,y=int(z[n+'.x']),int(z[n+'.y']);a=z[n+'.a'];h,w=a.shape;oc[y:y+h,x:x+w]=np.maximum(oc[y:y+h,x:x+w],a)
K=1070/1280
REF=101.5/proj(chao(885,525)+[0,.46,0])[2]          # o tamanho da cabeca dela no quarto (de pe na janela)
liso=lambda t:np.clip(t,0,1)**2*(3-2*np.clip(t,0,1))
pe=lambda i:np.array([np.interp(i,[0,30,48,88],[885,880,850,372]),np.interp(i,[0,30,48,88],[528,526,520,505])])
def alvo(p):return REF*proj(chao(*p)+[0,.46,0])[2]
cab=lambda i:np.interp(i,[0,20,48,80,94,120,239],[101.5,101.5,106,110.5,134.5,138,138])
def quadro(i):
    f=cv2.imread('f/%03d.png'%i).astype(np.float32);a=S[i].astype(np.float32)/255;a=liso((a-.42)/.4);a=cv2.GaussianBlur(a,(3,3),0);return np.dstack([f*a[...,None],a])
def poe(i,off=(0,0)):
    if i<89:src=pe(i);dst=pe(i);s=alvo(dst)/cab(i)
    else:src=np.array([750.,610.]);dst=pe(88)+np.array(off);s=alvo(pe(88))/cab(i)
    M=np.array([[s,0,dst[0]-s*src[0]],[0,s,dst[1]-s*src[1]]]);M[:]*=1
    M=np.array([[K,0,500],[0,602/720,300]])@np.vstack([M,[0,0,1]])
    return cv2.warpAffine(quadro(i),M,(W,H),flags=cv2.INTER_AREA if s<.8 else cv2.INTER_LINEAR),dst
def topo(q):
    ys,xs=np.where(q[...,3]>.5);t=ys.min();return np.array([xs[ys<t+6].mean(),t])
def cena(q,dst):
    a=q[...,3]
    u=dst[0]*K+500;v=dst[1]*602/720+300;so=np.zeros((H,W),np.float32);cv2.ellipse(so,(int(u*8),int(v*8)),(46*8,14*8),12,0,360,1.,-1,shift=3);so=cv2.GaussianBlur(so,(0,0),9)*.5
    o=R*(1-so*(1-oc))[...,None];k=(1-oc)[...,None];return (o*(1-a[...,None]*k)+q[...,:3]*k).clip(0,255).astype(np.uint8)
FIM=79;INI=94;N=7
ta=topo(poe(FIM)[0]);tb=topo(poe(INI)[0]);D=(ta-tb)/np.array([K,602/720]);print('degrau da cabeca',D.round(1))
seq=[('a',i) for i in range(0,FIM+1)]+[('m',k) for k in range(N)]+[('b',i) for i in range(INI+N,240)]
def fluxo(a,b):
    c=lambda q:cv2.cvtColor((q[...,:3]*(1)+120*(1-q[...,3:])).clip(0,255).astype(np.uint8),cv2.COLOR_BGR2GRAY)
    d=cv2.DISOpticalFlow_create(2);d.setFinestScale(1);d.setPatchSize(12);d.setPatchStride(4);d.setVariationalRefinementAlpha(60.);return cv2.GaussianBlur(d.calc(c(a),c(b),None),(0,0),7)
gy,gx=np.mgrid[0:H,0:W].astype(np.float32)
def funde(a,b,w):
    ab=fluxo(a,b);ba=fluxo(b,a);A=cv2.remap(a,gx-ab[...,0]*w,gy-ab[...,1]*w,1);Bb=cv2.remap(b,gx-ba[...,0]*(1-w),gy-ba[...,1]*(1-w),1);k=float(liso((w-.35)/.3))
    m=np.maximum(A[...,3],Bb[...,3]);r=A*(1-k)+Bb*k;return r
def faz(p):
    t,i=p
    if t=='a':return poe(i)
    j=INI+i if t=='m' else i;e=1-liso((j-INI)/22.);q,d=poe(j,D*e*np.array([1,1.]))
    if t=='m':
        w=(i+1)/(N+1);qa,_=poe(FIM);q=funde(qa,q,w)
    return q,d
if __name__=='__main__':
    if len(sys.argv)>1:
        cv2.imwrite('m.jpg',cv2.resize(np.vstack([np.hstack([cena(*faz(seq[int(k)]))[330:660,700:1000] for k in l.split(',')]) for l in sys.argv[1:]]),None,fx=1,fy=1,interpolation=cv2.INTER_AREA));sys.exit()
    P=[subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{w}x{h}','-r','24','-i','-','-c:v','libx264','-crf','15','-preset','veryfast','-pix_fmt','yuv420p','-movflags','+faststart',n],stdin=subprocess.PIPE) for n,w,h in(('quarto.mp4',W,H),('so-ela.mp4',720,720))]
    CX=cv2.GaussianBlur(np.array([[500+K*np.interp(i if t=='a' else 88,[0,30,48,88],[885,880,850,372]) for t,i in seq]],np.float32),(0,0),6,borderType=cv2.BORDER_REPLICATE)[0]
    for p in seq:
        q,d=faz(p);P[0].stdin.write(cena(q,d).tobytes())
        x0=int(np.clip(CX[seq.index(p)]-230,0,W-460));c=q[290:750,x0:x0+460];g=np.full((460,460,3),(74,52,44),np.float32);g=g*(1-c[...,3:])+c[...,:3];P[1].stdin.write(cv2.resize(g.clip(0,255).astype(np.uint8),(720,720),interpolation=cv2.INTER_CUBIC).tobytes())
    for p in P:p.stdin.close();p.wait()
