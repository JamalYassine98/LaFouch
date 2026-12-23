"""O cabelo SOLTO que ja existia no Flow (dono 23/12 13:02): solta do fundo e guarda em desenhos/partes/cabelo-solto-*.png"""
import cv2,numpy as np,pathlib
D=str(pathlib.Path(__file__).resolve().parent.parent/'desenhos/partes')+'/'
def L(k): return cv2.imread(D+'flow/cabelo-'+k+'.jpg')
def junta(a,b):
    s=641; o=np.vstack([a[:s+60],b[60:]]); d=np.abs(a[s:s+100].astype(int)-b[:100]).mean(); print('emenda',a.shape,round(d,2)); return o
def solta(I,verde,cx):
    f=I.astype(np.float32); bg=np.median(I[5:60,5:300].reshape(-1,3),0); d=np.linalg.norm(f-bg,axis=2)
    if verde: v=f[...,1]-np.maximum(f[...,0],f[...,2]); a=1-np.clip((v-25)/150,0,1)
    else:
        # so o que se liga a beirada e fundo; o vao entre as mechas entra pela cor lisa
        m=(d<13).astype(np.uint8); n,l,s,_=cv2.connectedComponentsWithStats(m,connectivity=4); fora=set(np.unique(np.r_[l[0],l[-1],l[:,0],l[:,-1]]))-{0}; g=np.isin(l,list(fora)); 
        # vao de verdade = o fundo cercado por traco escuro; brilho do cabelo nao tem traco em volta
        esc=f.max(2)
        for i in range(1,n):
            if i in fora or s[i,4]<250: continue
            r=(l==i).astype(np.uint8); an=(cv2.dilate(r,np.ones((15,15)))>0)&(cv2.dilate(r,np.ones((3,3)))==0); q=(esc[an]<150).mean(); md=np.median(d[l==i])
            if q>.42 and md<9.5: g|=l==i
        a=1-cv2.GaussianBlur(cv2.dilate(g.astype(np.uint8),np.ones((3,3))).astype(np.float32),(0,0),.9)
    n,l,s,_=cv2.connectedComponentsWithStats((a>.5).astype(np.uint8)); k=l[:, cx]; k=np.bincount(k[k>0]).argmax(); a=a*cv2.dilate((l==k).astype(np.uint8),np.ones((5,5)))
    if verde: f[...,1]=np.minimum(f[...,1],np.maximum(f[...,0],f[...,2])+4)
    # a cor da beirada vem de dentro, nao do fundo
    b=cv2.erode((a>.97).astype(np.uint8),np.ones((3,3))); f=np.clip(f,0,255).astype(np.uint8); G=cv2.inpaint(f,((a>0)&(b==0)).astype(np.uint8),3,cv2.INPAINT_TELEA) if not verde else f; o=np.where(b[...,None]>0,f,G)
    ys,xs=np.where(a>.02); return np.dstack([o,(a*255).astype(np.uint8)])[ys.min()-2:ys.max()+3,xs.min()-2:xs.max()+3]
P=dict(costas34=solta(junta(L('costas34-1'),L('costas34-2')),1,600),costas=solta(junta(L('costas-1'),L('costas-2')),0,560),porDentro=solta(junta(L('porDentro-1'),L('porDentro-2')),0,600))
for k,q in P.items(): cv2.imwrite(D+f'cabelo-solto-{k}.png',q); print(k,q.shape)
V=[]
for q in P.values():
    h=900; q=cv2.resize(q,None,fx=h/q.shape[0],fy=h/q.shape[0],interpolation=3); a=q[...,3:]/255.; t=np.full((h+80,q.shape[1]+80,3),(205,205,205),np.float32); t[40:-40,40:-40]=t[40:-40,40:-40]*(1-a)+q[...,:3]*a; V.append(t.astype(np.uint8))
cv2.imwrite('/tmp/cabs.png',np.hstack(V))
