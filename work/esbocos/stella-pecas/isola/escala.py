import numpy as np
d=np.load('/home/claude/lafouch/work/esbocos/stella-pecas/quarto3d/cam.npy');f=d[0];M=d[1:].reshape(3,3);C=np.array([802,451.])
k=1070/1280
def ray(u,v):x,y=500+u*k,300+v*602/720;return M@np.array([(x-C[0])/f,-(y-C[1])/f,-1])
def chao(u,v):r=ray(u,v);return np.array([0,1,0])+r*(1/-r[1])
def proj(P):q=M.T@(P-np.array([0,1,0]));x=C[0]+f*q[0]/-q[2];y=C[1]-f*q[1]/-q[2];return (x-500)/k,(y-300)*720/602,f/-q[2]/k
def altura(u,v,vt):
    P=chao(u,v);h=np.linspace(0,1.2,2401);return h[np.argmin([abs(proj(P+[0,a,0])[1]-vt) for a in h])]
if __name__=='__main__':
    for n,u,v,t,cab in(('12 de pe',880,525,5,105),('48 passo',830,520,35,108),('100 ajoelha',820,565,88,140),('180 sentada',840,590,146,150)):
        P=chao(u,v);h=altura(u,v,t);s=proj(P+[0,h-.05,0])[2];print(n,'chao',P.round(2),'altura %.3f = %.2f m'%(h,h*2.24),'px/un na cabeca %.0f'%s,'cabeca %.1f cm'%(cab/s*224))
