"""As camadas da cabeca (dono 23/12 13:15): cabelo de tras inteiro + a cabeca por cima (de lado e de costas, o cabelo por cima da cabeca). Folhas em desenhos/partes/flow/. Mostra: python3 cabeca_camadas.py saida.jpg"""
import sys;sys.path.insert(0,'.')
import cv2,numpy as np
from peca import solta,LADOS
D='../desenhos/partes/flow/'
T=solta(cv2.imread(D+'cabelo-tras.jpg'),15000);print(len(T),[t[2].shape for t in T])
C=np.load('pecas/cabeca.npz');o=[]
def larg(q,y0,y1): m=q[y0:y1,:,3]>128; x=np.where(m.any(0))[0]; return x.min(),x.max()
def poe(b,q,x,y):
    x,y=int(round(x)),int(round(y)); h,w=q.shape[:2]; X0,Y0=max(x,0),max(y,0); X1,Y1=min(x+w,b.shape[1]),min(y+h,b.shape[0]); s=q[Y0-y:Y1-y,X0-x:X1-x].astype(np.float32); a=s[...,3:]/255; b[Y0:Y1,X0:X1]=b[Y0:Y1,X0:X1]*(1-a)+s[...,:3]*a
E=1.22
for l,(x,y,q) in zip(LADOS,T):
    q=cv2.resize(q,None,fx=E,fy=E,interpolation=cv2.INTER_CUBIC); h=C[l]; b=np.full((860,680,3),205,np.float32); hx=340-h.shape[1]/2; hy=30
    a0,a1=larg(h,60,190); 
    b0,b1=larg(q,70,200); qx=(hx+(a0+a1)/2)-(b0+b1)/2
    if l in('esquerda','direita','costas34','costas34d'):   # de lado casa pela nuca
        qx = hx+a1+6-b1 if l in('esquerda','costas34') else hx+a0-6-b0
    qy=hy-6
    if l in('costas','costas34','costas34d','esquerda','direita'): poe(b,h,hx,hy); poe(b,q,qx,qy)
    else: poe(b,q,qx,qy); poe(b,h,hx,hy)
    o.append(b.clip(0,255).astype(np.uint8))
cv2.imwrite(sys.argv[1],np.vstack([np.hstack(o[:4]),np.hstack(o[4:])]))
