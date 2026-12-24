# distancia nossa x Flow, em pontos dela, por regiao. usa /tmp/q1.jpg da compara (4 fotos)
import sys;sys.path.insert(0,__import__('os').path.dirname(__file__))
import cv2,numpy as np
from mede import mede
K=1.507;Y0=95
def nossas():
    q=cv2.imread('/tmp/q1.jpg');w=q.shape[1]//4;h=q.shape[0];c=min(w,h);return [cv2.resize(q[:c,k*w+(w-c)//2:k*w+(w-c)//2+c],(945,945),interpolation=cv2.INTER_AREA) for k in range(4)]
if __name__=='__main__':
    T=[]
    for a,n in zip(nossas(),('frente-baixo','frente-cima','lado-cima','lado-baixo')):
        c=cv2.imread(f'../desenhos/pescoco/ref-{n}.png')[:945,:945];o=mede(a,c);d=o[:,2:]-o[:,:2];k=(o[:,1]<560)&(np.hypot(*d.T)<60);o,d=o[k],d[k]
        # tira o que nao combina com os vizinhos
        ok=[]
        for i in range(len(o)):
            v=np.argsort(np.hypot(*(o[:,:2]-o[i,:2]).T))[1:7];ok.append(np.hypot(*(d[i]-np.median(d[v],0)))<9)
        o,d=o[ok],d[ok];print(n,'pontos',len(o),'erro do meio %.0f'%(np.median(np.hypot(*d.T))*K),'· 90%% abaixo de %.0f'%(np.percentile(np.hypot(*d.T),90)*K))
        for nome,m in(('topo',o[:,1]<190),('franja/olhos',(o[:,1]>=190)&(o[:,1]<340)),('boca/queixo',(o[:,1]>=340)&(o[:,1]<440)),('pontas',o[:,1]>=440)):
            if m.sum()>2: print('   %-13s x %+.0f  y %+.0f  (n %d)'%(nome,np.median(d[m,0])*K,np.median(d[m,1])*K,m.sum()))
        v=cv2.addWeighted(a,.5,c,.5,0)
        for (x,y,u,w) in o: cv2.line(v,(int(x),int(y)),(int(u),int(w)),(0,0,255),2);cv2.circle(v,(int(u),int(w)),2,(255,0,0),-1)
        T.append(v[60:600,210:720])
    cv2.imwrite('/tmp/z.jpg',np.hstack(T))
