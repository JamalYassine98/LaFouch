import cv2,numpy as np,math,sys
f32=np.float32; bl=lambda a,s:cv2.GaussianBlur(a,(0,0),s)
S=2; H,W=540*S,960*S; up=lambda i:cv2.resize(i,(W,H),interpolation=cv2.INTER_CUBIC).astype(f32)
Q=up(cv2.imread('quarto-vazio.png'))
def recorta(p):
    d=cv2.imread(p); m=(d.min(2)>=254).astype(np.uint8); n,l,s,c=cv2.connectedComponentsWithStats(m,connectivity=4); fu=np.zeros(m.shape,bool)
    for k in range(1,n):
        x,y,w,h,ar=s[k]
        if x==0 or y==0 or x+w==m.shape[1] or y+h==m.shape[0] or (ar>1500 and h>90 and y>560): fu|=l==k      # fora, e o vao entre as pernas
        elif ar>25 and 150<y<620 and w<30: fu|=l==k                                    # vaos finos (cabelo, braco)
    for _ in range(3): fu|=(cv2.dilate(fu.astype(np.uint8),np.ones((3,3)))>0)&(d.min(2)>195)   # a franja branca da borda
    fig=(~fu).astype(np.uint8); fig=cv2.morphologyEx(fig,cv2.MORPH_OPEN,np.ones((2,2)))
    n,l,s,c=cv2.connectedComponentsWithStats(fig); fig=(l==1+s[1:,4].argmax()).astype(np.uint8)
    # tira o halo branco da borda: a cor da borda vem de dentro do desenho
    nu=cv2.erode(fig,np.ones((3,3)),iterations=2); dd,ix=cv2.distanceTransformWithLabels(1-nu,cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL)
    T=np.zeros((ix.max()+1,3),np.uint8); T[ix[nu>0]]=d[nu>0]; g=T[ix]; claro=(d.min(2)>150)&(nu==0); d=np.where(claro[...,None],np.minimum(d,g),d)
    return d.astype(f32), bl(cv2.erode(fig,np.ones((2,2))).astype(f32),.7)
def poe(d,a,pe,alt):   # os pes em pe=(x,y) do quarto, altura em pontos do quarto
    ys,xs=np.where(a>.5); y0,y1=ys.min(),ys.max(); xm=(xs[ys>y1-40].min()+xs[ys>y1-40].max())/2; e=alt*S/(y1-y0)
    M=np.array([[e,0,pe[0]*S-xm*e],[0,e,pe[1]*S-y1*e]],f32); return cv2.warpAffine(d,M,(W,H),flags=cv2.INTER_AREA),cv2.warpAffine(a,M,(W,H),flags=cv2.INTER_AREA),M
def luz(D,A,P):
    """a luz do quarto na Stella: a janela (direita, em cima) acende a borda desse lado; o outro lado esfria e escurece"""
    n=A; vol=bl(A,16*S/2); gx=cv2.Sobel(vol,cv2.CV_32F,1,0,ksize=3); gy=cv2.Sobel(vol,cv2.CV_32F,0,1,ksize=3); k=1/(np.abs(np.hypot(gx,gy)).max()+1e-6)
    lado=(-gx*.86+gy*.5)*0+(-gx*.86*k+gy*.5*k)      # +1 = virado para a janela
    s=np.clip(.5+lado*.62,0,1)[...,None]
    sombra=np.array(P['sombra'],f32); aceso=np.array(P['aceso'],f32); D=D*(sombra*(1-s)+aceso*s)
    des=D.mean(2,keepdims=True); D=des+(D-des)*P['sat']
    # o fio de luz na borda da janela
    desl=np.float32([[1,0,-2.4*S],[0,1,1.5*S]]); fio=np.clip(A-cv2.warpAffine(A,desl,(W,H)),0,1); fio=bl(fio,.9*S)*A
    D=D+fio[...,None]*np.array([178,214,232],f32)*P['fio']
    # em baixo ela recebe menos luz; o chao dourado devolve um pouco de quente nas meias
    return D
def monta(fig,pe,alt,P,aro=True,ang=.42):
    d,a=recorta(fig); D,A,M=poe(d,a,pe,alt); out=Q.copy(); px,py=pe[0]*S,pe[1]*S
    # 1) o reflexo no chao encerado
    R=cv2.warpAffine(D,np.float32([[1,0,0],[0,-1,2*py-3*S]]),(W,H)); RA=cv2.warpAffine(A,np.float32([[1,0,0],[0,-1,2*py-3*S]]),(W,H))
    yy=np.mgrid[0:H,0:W][0].astype(f32); cai=np.clip(1-(yy-py)/(62*S),0,1)**1.4*(yy>py-14*S); r=(bl(RA,1.6*S)*cai*.20)[...,None]; out=out*(1-r)+bl(R,1.6*S)*np.array([.75,.68,.64],f32)*r
    # 2) as sombras: a do corpo, longe da janela, e a de contato nos pes
    sh=cv2.warpAffine(A,np.float32([[1,.62,-.62*py],[0,.26,py-.26*py]]),(W,H)); fora=np.clip(1-(py-yy)*0,0,1); sh=cv2.warpAffine(A,np.float32([[1,.95,-.95*py],[0,-.30,py+.30*py-2*S]]),(W,H)); sh=bl(sh,4.5*S)*.50
    out*=(1-sh[...,None]*np.array([.72,.86,.95],f32))
    pes=(A*(yy>py-15*S)); ct=bl(cv2.warpAffine(pes,np.float32([[1,0,-1*S],[0,.55,.45*py+1.5*S]]),(W,H)),2.0*S)*.75; out*=(1-np.clip(ct,0,.8)[...,None])
    # 3) a luz do quarto nela, a mesma nitidez do quarto, e a luz do fundo entrando pela borda
    D=luz(D,A,P); D=bl(D,.3*S); fundo=bl(Q,9*S); wrap=np.clip(bl(1-A,3.2*S)*A,0,1)[...,None]*P['wrap']; D=D*(1-wrap*.55)+fundo*wrap*.62
    Aa=bl(A,.42*S)[...,None]; out=out*(1-Aa)+D*Aa
    if aro: out=o_aro(out,A,M,P,ang)
    # 4) o raio da janela e a poeira passam tambem na FRENTE dela
    X,Y=np.meshgrid(np.arange(W)/S,np.arange(H)/S); t=(X-840)*.62+(Y-40)*.78; w=(X-840)*.78-(Y-40)*.62
    raio=np.exp(-((w+72)/38)**2)*np.clip(1-t/300,0,1)*np.clip(t/60+1,0,1); out+=raio[...,None].astype(f32)*np.array([42,58,60],f32)*.16*Aa
    return out
def o_aro(out,A,M,P,ang):
    cx=M[0,0]*P['topo'][0]+M[0,2]; cy=M[1,1]*P['topo'][1]+M[1,2]; rx,ry,inc=37*S,11.5*S,-.12
    pt=lambda t:(cx+rx*math.cos(t)*math.cos(inc)-ry*math.sin(t)*math.sin(inc),cy+rx*math.cos(t)*math.sin(inc)+ry*math.sin(t)*math.cos(inc))
    at=1-A; um=np.ones_like(A)
    for t0,t1,m in((math.pi,2*math.pi,at),(0,math.pi,um)):
        f=np.zeros((H*2,W*2),np.uint8); p=np.array([pt(t) for t in np.linspace(t0,t1,120)])*2*16; cv2.polylines(f,[p.astype(np.int32)],False,255,3,cv2.LINE_AA,4); f=cv2.resize(f,(W,H),interpolation=cv2.INTER_AREA).astype(f32)/255
        out=out+(np.minimum(f*.75+bl(f,2.2*S)*.7,1.1)*m)[...,None]*np.array([185,228,250],f32)
    X,Y=np.meshgrid(np.arange(W),np.arange(H))
    for i,c in enumerate([(120,200,255),(195,140,255),(120,200,255),(195,140,255),(120,200,255),(255,236,222)]):   # SEIS: 3 douradas, 2 rosa, 1 branca
        t=ang+i*math.pi/3; x,y=pt(t); r=np.hypot(X-x,Y-y)/S; g=np.exp(-(r/1.7)**2)[...,None]*250+np.exp(-(r/4.6)**2)[...,None]*np.array(c)*.75
        out=out+(g*(um if math.sin(t)>0 else at)[...,None]).astype(f32)
        # a luz de cada ponta cai no cabelo
        out=out+(np.exp(-(r/13)**2)*A*.10)[...,None].astype(f32)*np.array(c,f32)
    return out
P=dict(sombra=(.60,.60,.62),aceso=(.88,.91,.93),sat=1.08,fio=.30,wrap=.42,topo=(440,52))
if __name__=='__main__':   # python3 integra.py desenhos/de-costas.png saida.png
    cv2.imwrite(sys.argv[2],monta(sys.argv[1],(733,411),250,P).clip(0,255).astype(np.uint8))
