import numpy as np
from scipy.optimize import least_squares
C=np.array([802,451.])
X=[((710,687),(960,592)),((828,802),(1098,682)),((230,768),(1025,497)),((240,143),(935,68)),((328,583),(925,408)),((190,880),(575,765)),((545,652),(1025,470))]
Z=[((710,687),(828,802)),((965,592),(1098,680)),((1205,445),(1530,593)),((1145,468),(1470,625)),((1135,565),(1450,735)),((1275,415),(1480,500)),((1345,102),(1553,140)),((490,600),(570,685))]
Y=[((95,200),(230,790)),((235,155),(312,575)),((948,80),(935,400)),((1050,110),(1030,495)),((1310,150),(1272,415)),((1555,150),(1482,500)),((710,700),(722,885)),((1530,595),(1510,700)),((1470,625),(1452,735)),((830,820),(832,895))]
from scipy.spatial.transform import Rotation as Ro
def R(p):return Ro.from_euler('YXZ',p[1:4]).as_matrix()
def res(p):
    f=p[0]*1000;M=R(p);r=[]
    for ax,L,w in((0,X,1),(2,Z,1),(1,Y,1)):
        d=M.T@np.eye(3)[ax]      # direcao no olho da camera (olha para -z)
        for a,b in L:
            a=np.array(a)-C;b=np.array(b)-C;m=(a+b)/2
            v=np.array([f*d[0]+m[0]*d[2],-f*d[1]+m[1]*d[2]]) # direcao do ponto de fuga visto de m (y para baixo)
            t=(b-a);r.append(w*(t[0]*v[1]-t[1]*v[0])/np.linalg.norm(v)/np.linalg.norm(t)*100)
    return np.array(r)
best=min((least_squares(res,[1.2,y,-.4,0],loss='soft_l1') for y in(-.9,-.6,-.3,.3,.6)),key=lambda s:s.cost)
p=best.x;print(p[0]*1000,np.degrees(p[1:]),best.cost);print(np.round(res(p),1))
f=p[0]*1000;M=R(p)
ray=lambda x,y:M@np.array([(x-C[0])/f,-(y-C[1])/f,-1])
fl=lambda x,y,h=0:(lambda d:np.array([0,1.,0])+d*((1-h)/-d[1]))(ray(x,y))
for n,q in dict(canto=(1030,497),paredeE=(230,768),mesapeE=(722,890),pratE=(1135,565),pratD=(1450,735),cama=(580,797),camaE=(190,902),posteD=(1595,772),planta=(1093,535),cadeira=(890,905)).items():print(n,np.round(fl(*q),3))
np.save('cam.npy',np.r_[f,M.ravel()])
