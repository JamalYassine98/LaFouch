"""A Stella VIVA anotando na mesa: a pintura original (do Flow). Escreve, guarda o lapis no copo, pega o vermelho e desenha.
Embaixo o quarto em pecas (quarto.py); depois a mao (mao.py); por cima ela, que respira e, quando para, levanta o rosto para o quadro.   python3 mesa.py saida.mp4"""
import cv2,numpy as np,math,sys
import aro as I
from comum import *
from quarto import monta,poe as poe_,P as P_
o=cv2.imread('desenhos/anotando-sem-mao.png')[:900,2:1602]; m_=cv2.imread('desenhos/anotando-sem-aro.png')[:900,2:1602]; Q=Quarto(o)
# --- ela (cabelo, tronco, braco esquerdo): contorno em 4x a partir de (858,515)
S=4; X0,Y0,w,h=818,490,290,320; K=lambda i:cv2.resize(i,None,fx=S,fy=S,interpolation=cv2.INTER_CUBIC); ox,oy=(858-X0)*S,(515-Y0)*S
P=[(530,52),(600,65),(680,110),(730,170),(752,240),(758,320),(755,370),(775,420),(815,455),(835,495),(832,535),(860,570),(880,610),(872,650),(852,700),(865,740),(890,745),(865,758),(835,740),(822,790),(845,830),(815,825),(800,850),(808,935),(760,950),(640,1000),(600,1060),(575,1150),(560,1190),(500,1180),(440,1150),(385,1100),(390,1030),(375,950),(320,970),(240,1030),(150,1038),(95,1000),(72,930),(85,880),(130,830),(170,785),(190,745),(230,718),(290,715),(310,685),(345,650),(332,640),(340,610),(335,560),(340,490),(322,470),(306,430),(312,380),(318,350),(285,345),(264,290),(266,220),(300,150),(360,95),(440,62)]
Cp=K(cv2.imread('desenhos/anotando-sem-aro.png')[:900,2:1602][Y0:Y0+h,X0:X0+w]).astype(f32); C=K(o[Y0:Y0+h,X0:X0+w]).astype(f32); yy,xx=np.mgrid[0:h*S,0:w*S].astype(f32); Y,X=yy-oy,xx-ox
a=recorta(C,np.int32(P)+[ox,oy],((0,oy+420),(oy+330,oy+720),(oy+640,h*S)),8); A=np.clip(bl(cv2.dilate(a,k(1)).astype(f32),1.4),0,1)
pr=(bl(((X>355)&(X<485)&(Y>215)&(Y<335)).astype(f32),7)*(a>0))[...,None]; C=C*(1-pr)+Cp*pr   # a lua e a estrela, que o Flow tirou junto com a mao
l=cv2.cvtColor(C.clip(0,255).astype(np.uint8),cv2.COLOR_BGR2LAB).astype(int)-[0,128,128]; ca=(a>0)&(Y<935)&(((l[...,2]<6)&(l[...,1]<7)&(Y<640))|((l[...,1]>=7)&(l[...,2]<13)&(Y>560)))&~((X<430)&(Y>600)); ca=cv2.morphologyEx(cv2.morphologyEx(ca.astype(np.uint8),cv2.MORPH_OPEN,k(3)),cv2.MORPH_CLOSE,k(12))
nn,lb,s,_=cv2.connectedComponentsWithStats(ca); ca=bl((lb==1+s[1:,4].argmax()).astype(f32),7); wc=ca*sm(330,900,Y)**1.2; wt=(1-sm(700,960,Y))*(1-(1-sm(330,470,X))*sm(560,680,Y)); wp=1-sm(470,800,Y)
from mao import poe_mao,onde,gira,TIP0,GRIP0,RUMO
import quarto as QT
# --- a pagina: u anda na linha, v desce a pagina; a ponta do lapis na pintura esta em (304,492)
pag=lambda u,v:(140+290*u+310*v,428-125*u+245*v-20*math.sin(math.pi*min(1,max(0,u)))*.45)
rng=np.random.RandomState(11); NOAR=(10,-25)
def palavras(u,fim):
    pal=[]
    while u<fim-.04: c=rng.uniform(.06,.13); pal.append((u,min(u+c,fim+.02))); u+=c+.03
    return pal
def risco(v,u): x,y=pag(u,v); q=u*165+v*40; s_=.7+.3*math.sin(u*47+v*13); return x+2.6*math.sin(q+1.2),y+5.2*s_*math.sin(q)-1.8*math.sin(q*.5+v*9)   # letra corrida: sobe, desce e volta um pouco
FEITAS=[(v,palavras(.07,fim)) for v,fim in((.075,.52),(.145,.47),(.215,.50))]   # o que ja estava no alto da pagina, como na pintura
# --- O ROTEIRO: escreve duas linhas, olha o quadro, guarda o lapis no copo, pega o vermelho, desenha um coracao e olha de novo
FPS=24; nat=lambda p:np.array([p[0]/6+820,p[1]/6+600]); EV=[]; PAL=[]; t=.5; COPO=np.array([-90,15])   # o copo ao alcance do braco dela
def ev(dur,tipo,**d):
    global t; EV.append((t,t+dur,tipo,d)); t+=dur
ult=None
for i,(v,fim) in enumerate([(.285,.47),(.355,.50)]):
    for j,(x,y) in enumerate(palavras(.13,fim)):
        alvo=nat(risco(v,x)); 
        if ult is not None: ev(.15 if j else .6,'pula',a=ult,b=alvo,al=.12 if j else .6)
        d=(y-x)*9.5; PAL.append((t,t+d,v,x,y)); ev(d,'risca',f=lambda u,v=v,x=x,y=y:nat(risco(v,x+(y-x)*u))); ult=nat(risco(v,y))
def coracao(u):
    a_=2*math.pi*u; c=nat(pag(.30,.60)); x,y=16*math.sin(a_)**3,13*math.cos(a_)-5*math.cos(2*a_)-2*math.cos(3*a_)-math.cos(4*a_); return c+np.array([.36*x*.95-.06*y,-.36*y*.80-.12*x])
def pinta(u):
    n=9; z=u*n; i=int(min(z,n-1)); q=z-i; h_=.80-.17*i; a0,a1=[coracao(r)*.80+coracao(.5)*.0+.20*nat(pag(.30,.60)) for r in((.03+.46*(i+.5)/n),(1-.03-.46*(i+.5)/n))]; p0,p1=(a0,a1) if i%2 else (a1,a0); return p0+(p1-p0)*q
T0=t; ev(.45,'sobe',a=ult); ev(1.5,'para',a=ult); tG=t; slot=lambda n:np.array(QT.LAPIS[n][2])+COPO; PEGA=16.; TAM={'marrom':1.,'vermelho':.80}
ev(.75,'leva',a=ult); ev(.35,'desce_no_copo'); ev(.16,'solta'); ev(.40,'vai_ao_vermelho'); ev(.18,'fecha'); ev(.40,'puxa'); C0=coracao(0); ev(.85,'volta',b=C0)
DES=[t]; ev(2.1,'risca',f=coracao); DES.append(t); P0_=pinta(0); ev(.25,'pula',a=C0,b=P0_,al=.12); DES.append(t); ev(2.0,'risca',f=pinta); DES.append(t); PF=pinta(1); T1=t; ev(.45,'sobe',a=PF); ev(2.6,'para',a=PF); T=round(t,2); N=int(T*FPS)
AR=(np.array([-5.,-13.]),.30)   # a mao no ar: sobe e vira no punho, e o lapis deita
def mao_em(ponto,p0,fi): return np.array(ponto)-onde(p0,np.zeros(2),fi)   # quanto andar para esse ponto da mao cair ali
def an_de(rumo,fi): return rumo-fi
def estado(t):
    """(posicao da mao, D, giro, altura, lapis na mao, lapis de cada lugar do copo que falta)"""
    x=next((r for r in EV if t<=r[1]),EV[-1]); a_,b_,tipo,d=x; u=float(np.clip((t-a_)/(b_-a_),0,1)); e=float(sm(0,1,u)); lp='marrom' if t<tG+1.3 else 'vermelho'
    def escreve(p,suave,al): D=mao_em(suave,TIP0,0.); g=onde(GRIP0,D,0.); r=np.array(g)-p; return 'pinca',D,0.,al,(lp,p[0],p[1],math.atan2(r[0],r[1]),TAM[lp])
    def no_ar(p,q): D0=mao_em(p,TIP0,0.); D=D0+AR[0]*q; fi=AR[1]*q; tp=onde(TIP0,D,fi); return D,fi,tp,an_de(RUMO,fi)
    pr=lambda n:(slot(n)+[0.,0.]); alvo_c=lambda n,sub:pr(n)+np.array([math.sin(QT.LAPIS[n][3]),math.cos(QT.LAPIS[n][3])])*(PEGA-0)-np.array([math.sin(QT.LAPIS[n][3]),math.cos(QT.LAPIS[n][3])])*sub
    def no_copo(n,sub,fi,pose,com):   # a pinca segura o lapis perto da ponta; sub = o quanto ele esta fora do copo
        g=alvo_c(n,sub); D=mao_em(g,GRIP0,fi); an=QT.LAPIS[n][3]; tp=g-np.array([math.sin(an),math.cos(an)])*PEGA; return pose,D,fi,1.1,((n,tp[0],tp[1],an,QT.NOC) if com else None)
    if t<EV[0][0]: p=EV[0][3]['f'](0); return escreve(p,p,0.)
    if tipo=='risca': p=d['f'](u); w=[d['f'](float(np.clip(u+z/(b_-a_),0,1))) for z in np.linspace(-.22,.22,9)]; return escreve(p,np.mean(w,0),0.)
    if tipo=='pula': p=d['a']+(d['b']-d['a'])*e+np.array([1.,-9.])*d['al']*math.sin(math.pi*e); return escreve(p,p,d['al']*math.sin(math.pi*e))
    if tipo in('sobe','para'): q=e if tipo=='sobe' else 1.+.02*math.sin(1.9*(t-a_)); D,fi,tp,an=no_ar(d['a'],q); return 'pinca',D,fi,q,(lp,tp[0],tp[1],an,TAM[lp])
    F2=.04
    if tipo in('leva','volta'):   # da pagina ao copo (ou do copo a pagina): a mao anda em arco e o lapis vira na pinca
        n='marrom' if tipo=='leva' else 'vermelho'; z=e if tipo=='leva' else 1-e
        if tipo=='leva': D1,f1,tp,an1=no_ar(d['a'],1.); al1=1.
        else: D1=mao_em(d['b'],TIP0,0.); f1=0.; an1=RUMO; al1=0.
        _,D2,f2,al2,l2=no_copo(n,40.,F2,'pinca',True); D=D1+(D2-D1)*z+np.array([0,-10.])*math.sin(math.pi*z); fi=f1+(f2-f1)*z; g=onde(GRIP0,D,fi); zz=float(sm(.12,.88,z)); an=an1+(l2[3]-an1)*zz; dist=np.linalg.norm(TIP0-GRIP0)+(PEGA-np.linalg.norm(TIP0-GRIP0))*zz; tp=g-np.array([math.sin(an),math.cos(an)])*dist; return 'pinca',D,fi,al1+(al2-al1)*z,(n,tp[0],tp[1],an,TAM[n]+(QT.NOC-TAM[n])*zz)
    if tipo=='desce_no_copo': return no_copo('marrom',40*(1-e),F2,'pinca',True)
    if tipo=='solta': return no_copo('marrom',2*e,F2,'pinca' if u<.35 else 'meia',False)
    if tipo=='vai_ao_vermelho': p,q=no_copo('marrom',4.,F2,'meia',False),no_copo('vermelho',0.,F2,'meia',False); return 'aberta' if .25<u<.7 else 'meia',p[1]+(q[1]-p[1])*e+np.array([4.,-13.])*math.sin(math.pi*e),F2,1.1,None
    if tipo=='fecha': return no_copo('vermelho',0.,F2,'meia' if u<.5 else 'pinca',False)
    return no_copo('vermelho',40*e,F2,'pinca',True)
eL,eV=[next(x for x in EV if x[2]==n) for n in('leva','volta')]; tM=next(x for x in EV if x[2]=='solta')[0]; tV=next(x for x in EV if x[2]=='puxa')[0]; OLHA=lambda t:float(max(sm(T0+.25,T0+1.1,t)*(1-sm(tG-.35,tG+.45,t)),sm(T1+.3,T1+1.2,t)))
def quadro(t):
    v=2*math.pi*t/T; no=[n for n in QT.LAPIS if not(n=='marrom' and t<tM) and not(n=='vermelho' and t>=tV)]; f=monta({'cadeira':(0,0,0),'lapis':(0,0,0),'copo':(*COPO,1.)},0.,v,no_copo=no)
    # 1) o que ela ja fez no caderno: nasce onde a ponta do lapis passou
    G=5; bx,by,bw,bh=832,630,140,95; tinta=np.zeros((bh*G,bw*G),np.uint8); cor_=np.zeros_like(tinta); L=lambda im,p,es:cv2.polylines(im,[np.int32((np.array(p)-[bx,by])*G*16)],False,255,es,cv2.LINE_AA,4)
    for t0,t1,lv,x,y in [(-2,-1,lv,x,y) for lv,p_ in FEITAS for x,y in p_]+PAL:
        if t<=t0: break
        e=min(1,(t-t0)/(t1-t0)); L(tinta,[nat(risco(lv,z)) for z in np.arange(x,x+(y-x)*e+.002,.003)],3)
    if t>DES[0]: L(cor_,[coracao(z) for z in np.linspace(0,min(1,(t-DES[0])/(DES[1]-DES[0])),70)],6)
    if t>DES[2]: L(cor_,[pinta(z) for z in np.linspace(0,min(1,(t-DES[2])/(DES[3]-DES[2])),200)],5)
    g=f[by:by+bh,bx:bx+bw]
    for im,c,fo in((tinta,(92,100,116),.5),(cor_,(62,58,205),.86)): q=cv2.resize(im,(bw,bh),interpolation=cv2.INTER_AREA).astype(f32)[...,None]/255*fo; g[:]=g*(1-q)+np.array(c,f32)*q
    poe_(f,P_['sentada'])
    # 2) a mao: o Flow pintou cada posicao; aqui so o movimento
    pose,D,fi,alto,lp=estado(t); dentro=eL[0]+.9*(eL[1]-eL[0])<t<eV[0]+.10*(eV[1]-eV[0]); poe_mao(f,pose,D,fi,alto,lp,COPO if dentro and lp else None); f=f[:900,2:1602]
    # 3) ela, por cima: respira, acompanha a escrita com a cabeca e, na pausa, levanta o rosto para o quadro. Atras dela esta o quarto de verdade
    r=math.sin(2*math.pi*t/3.9); r2=math.sin(2*math.pi*t/3.9-.7); olha=OLHA(t); vira=.050*olha; cx,cy=CAB_[min(N-1,int(t*FPS))]*S
    dY=-2.6*wt*r-.8*wp*r2+(X-430)*vira*wp+cy*wp; dX=-(Y-560)*vira*wp+wc*(1.7*np.sin(3*v-Y/170)+.8*np.sin(7*v-Y/95+1)-60*vira*.22)+cx*wp
    mv=lambda i:cv2.remap(i,(xx-dX).astype(f32),(yy-dY).astype(f32),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE); A2=np.clip(mv(A),0,1); C2=mv(C); z=f[Y0:Y0+h,X0:X0+w]
    As=cv2.resize(A2,(w,h),interpolation=cv2.INTER_AREA); z=z*(1-As[...,None])+cv2.resize(C2*A2[...,None],(w,h),interpolation=cv2.INTER_AREA)
    pivo=((262+757)/2-430,52-560); topo=(ox+430+pivo[0]-pivo[1]*vira+cx,oy+560+pivo[1]+pivo[0]*vira+cy-2.6*r-.8*r2-2.4*math.sin(2*math.pi*t/3.9-1.3))
    I.H,I.W=h,w; z=I.o_aro(z,As,np.float32([[1,0,0],[0,1,0]]),dict(cabeca=495/S,topo=(topo[0]/S,topo[1]/S)),-v); f=f.copy(); f[Y0:Y0+h,X0:X0+w]=z; Q.luz(f,v); return f.clip(0,255).astype(np.uint8)
CAB_=np.array([estado(i/FPS)[1] for i in range(N)]); CAB_=np.stack([.09*CAB_[:,0].clip(-60,40),.05*CAB_[:,1].clip(-40,30)],1); n_=cv2.getGaussianKernel(25,6)[:,0]; CAB_=np.stack([np.convolve(np.pad(CAB_[:,j],12,'edge'),n_,'valid') for j in(0,1)],1)   # a cabeca acompanha a mao, de leve
if __name__=='__main__': grava(quadro,T,sys.argv[1],FPS)
