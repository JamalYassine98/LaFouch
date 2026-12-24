import cv2,numpy as np,sys
D='../desenhos/pescoco/'
def par(b,r):
    a=cv2.resize(cv2.imread(D+f'base-{b}.png'),(945,945),interpolation=cv2.INTER_AREA);c=cv2.imread(D+f'ref-{r}.png')[:945,:945];return a,c
def mede(a,c):
    A,C=[cv2.createCLAHE(2,(8,8)).apply(cv2.cvtColor(x,cv2.COLOR_BGR2GRAY)) for x in(a,c)]
    s=cv2.SIFT_create(6000,contrastThreshold=.01);ka,da=s.detectAndCompute(A,None);kc,dc=s.detectAndCompute(C,None)
    pa=np.array([k.pt for k in ka]);pc=np.array([k.pt for k in kc]);M=cv2.BFMatcher().knnMatch(da,dc,k=8);o=[]
    for m in M:
        q=[x for x in m if np.hypot(*(pc[x.trainIdx]-pa[x.queryIdx]))<90]
        if len(q)>1 and q[0].distance<.8*q[1].distance or len(q)==1 and q[0].distance<220:o.append((*pa[q[0].queryIdx],*pc[q[0].trainIdx]))
    return np.array(o)
if __name__=='__main__':
    T=[]
    for b,r in(('frente','frente-cima'),('frente','frente-baixo'),('lado','lado-cima'),('lado','lado-baixo')):
        a,c=par(b,r);o=mede(a,c);k=o[:,1]<470;o=o[k];print(r,len(o));v=c.copy()
        for x,y,u,w in o: cv2.line(v,(int(x),int(y)),(int(u),int(w)),(0,0,255),1);cv2.circle(v,(int(u),int(w)),2,(255,0,0),-1)
        T.append(v[60:600,210:720])
    cv2.imwrite('/tmp/z.jpg',np.hstack(T))
