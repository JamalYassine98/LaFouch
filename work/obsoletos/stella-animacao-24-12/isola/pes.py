# onde cada pe esta em cada desenho, e quando ele esta parado no chao
import cv2,numpy as np,json
def pes(n):
    S=np.load('silhueta-%s.npz'%n)['s']; v=cv2.VideoCapture('../desenhos/cenas/%s.mp4'%n); R=[]
    for i in range(len(S)):
        ok,f=v.read(); m=S[i]>127
        if m.sum()<500: R.append([]); continue
        ys,xs=np.where(m); b=ys.max(); hsv=cv2.cvtColor(f,cv2.COLOR_BGR2HSV); meia=(m&(hsv[...,1]<62)&(hsv[...,2]>95)).astype(np.uint8); meia[:b-95]=0; meia=cv2.morphologyEx(meia,cv2.MORPH_OPEN,np.ones((3,3)))
        k,L,st,ce=cv2.connectedComponentsWithStats(meia); p=[]
        for q in range(1,k):
            if st[q,4]<250: continue
            yy,xx=np.where(L==q); bb=yy.max(); lo=xx[yy>bb-12]; p.append((round(float(lo.mean()),1),int(bb),int(st[q,4])))
        R.append(p)
    return R
if __name__=='__main__':
    for n in ('volta',):
        for i,p in enumerate(pes(n)):
            if i%3==0: print(i,p,end=' | ')
