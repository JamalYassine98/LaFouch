import cv2,numpy as np,subprocess,sys
B='/home/claude/lafouch/work/esbocos/stella-pecas/';z=np.load(B+'desenhos/quarto/pecas.npz');S=np.load(B+'isola/silhueta-janela.npz')['s']
R=cv2.imread(B+'isola/R.png').astype(np.float32);H,W=R.shape[:2];oc=np.zeros((H,W),np.float32)
V=cv2.imread(B+'desenhos/cenarios/estrelas.png').astype(np.float32)
for n in('mesa','caderno','cadeira','lapis'):
    x,y=int(z[n+'.x']),int(z[n+'.y']);a=z[n+'.a'];h,w=a.shape;oc[y:y+h,x:x+w]=np.maximum(oc[y:y+h,x:x+w],a)
liso=lambda t:np.clip(t,0,1)**2*(3-2*np.clip(t,0,1));k=1184/1280;M=np.array([[k,0,420],[0,666/720,236]])
def ela(i):
    f=cv2.imread('/tmp/s3/cenas/g/%03d.png'%i).astype(np.float32);a=cv2.GaussianBlur(liso((S[i].astype(np.float32)/255-.36)/.4),(3,3),0);return cv2.warpAffine(np.dstack([f*a[...,None],a]),M,(W,H),flags=cv2.INTER_AREA),f
def sombra(q):   # o pe de apoio: a parte mais baixa dela
    a=q[...,3];ys,xs=np.where(a>.5);b=ys.max();p=a.copy();p[:b-26]=0;s=cv2.GaussianBlur(cv2.warpAffine(p,np.float32([[1,0,6],[0,1,5]]),(W,H)),(0,0),7);return np.clip(s*1.1,0,.6)
def cena(i):
    q,_=ela(i);so=sombra(q)*(1-oc);k=(1-oc)[...,None];return (R*(1-so[...,None])*(1-q[...,3:]*k)+q[...,:3]*k).clip(0,255).astype(np.uint8)
if len(sys.argv)>1:
    cv2.imwrite('/tmp/s3/cenas/m.jpg',cv2.resize(np.vstack([np.hstack([cena(int(j)) for j in l.split(',')]) for l in sys.argv[1:]]),None,fx=.55,fy=.55,interpolation=cv2.INTER_AREA));sys.exit()
P=[subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{w}x{h}','-r','24','-i','-','-c:v','libx264','-crf','15','-preset','veryfast','-pix_fmt','yuv420p','-movflags','+faststart',n],stdin=subprocess.PIPE) for n,w,h in(('/tmp/s3/cenas/janela-quarto.mp4',W,H),('/tmp/s3/cenas/janela-ela.mp4',1280,720))]
for i in range(240):
    P[0].stdin.write(cena(i).tobytes());f=cv2.imread('/tmp/s3/cenas/g/%03d.png'%i).astype(np.float32);a=cv2.GaussianBlur(liso((S[i].astype(np.float32)/255-.36)/.4),(3,3),0)[...,None]
    P[1].stdin.write((f*a+np.array([74,52,44])*(1-a)).astype(np.uint8).tobytes())
for p in P:p.stdin.close();p.wait()
