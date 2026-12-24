"""O aro da Stella: so ele e desenhado por nos (gira em 3D); a pintura dela e do quarto e sempre do Flow."""
import cv2,numpy as np,math
f32=np.float32; bl=lambda a,s:cv2.GaussianBlur(a,(0,0),s)
H=W=None   # o tamanho da imagem: quem usa diz
# O ARO, copiado da base aprovada (medido ponto a ponto, dono 22/12 02:33 "o halo ta diferente"), em larguras da cabeca: centro, os dois eixos, e as
# SEIS pontas na volta, da esquerda para a de cima: rosa, dourada, dourada, branca, rosa, dourada (uma por robo)
ARO=dict(c=(0.0389, 0.0013),u=(-0.4981, -0.0582),v=(0.0493, -0.2087))
CORES=[(175,135,250),(120,205,255),(165,222,255),(250,238,228),(190,150,255),(115,205,255)]
def lugar(M,P):   # -> a largura da cabeca na imagem e onde fica cada angulo da volta
    lc=P['cabeca']*M[0,0]; cx=M[0,0]*P['topo'][0]+M[0,2]+ARO['c'][0]*lc; cy=M[1,1]*P['topo'][1]+M[1,2]+ARO['c'][1]*lc
    return lc,lambda t:(cx+(ARO['u'][0]*np.cos(t)+ARO['v'][0]*np.sin(t))*lc,cy+(ARO['u'][1]*np.cos(t)+ARO['v'][1]*np.sin(t))*lc)
def o_aro(out,A,M,P,ang,metades=(0,1),pontas=CORES):   # metades: 0 = a de tras, 1 = a da frente
    lc=P['cabeca']*M[0,0]; cx=M[0,0]*P['topo'][0]+M[0,2]+ARO['c'][0]*lc; cy=M[1,1]*P['topo'][1]+M[1,2]+ARO['c'][1]*lc
    e=-1 if P.get('espelho') else 1; cx-=0 if e>0 else 2*ARO['c'][0]*lc   # olhando para a direita, o aro espelha
    pt=lambda t:tuple(q+(ARO['u'][k]*math.cos(t)+ARO['v'][k]*math.sin(t))*lc*(e if k==0 else 1) for k,q in enumerate((cx,cy)))
    at=1-A; um=np.ones_like(A); X,Y=np.meshgrid(np.arange(W),np.arange(H))
    for t0,t1,m in[((0,math.pi,at),(math.pi,2*math.pi,um))[q] for q in metades]:   # a metade de tras passa atras do cabelo
        k=4; f=np.zeros((H*k//2,W*k//2),np.uint8); p=np.array([pt(t) for t in np.linspace(t0,t1,160)])*k/2*16; cv2.polylines(f,[p.astype(np.int32)],False,255,max(1,round(lc*.0105*k/2)),cv2.LINE_AA,4)
        f=cv2.resize(f,(W,H),interpolation=cv2.INTER_AREA).astype(f32)/255*m; f=np.clip(f*1.05,0,1)[...,None]
        out=out+(bl(f[...,0],lc*.022)*.55)[...,None]*np.array([95,135,165],f32); out=out*(1-f*.9)+np.array([206,230,249],f32)*f*.9
    for i,c in enumerate(pontas):
        t=ang+i*math.pi/3; x,y=pt(t); r=np.hypot(X-x,Y-y)/lc; m=(at if math.sin(t)>.02 else um)[...,None]; c=np.array(c,f32)
        out=out+np.exp(-(r/.075)**2)[...,None].astype(f32)*c*.50*m
        nu=(np.exp(-(r/.034)**4)[...,None].astype(f32))*m; out=out*(1-nu)+(c*.35+255*.65)*nu
    return out
