"""O QUARTO MONTAVEL: cada movel e uma peca que se poe, se tira e se empurra, e a luz da janela tambem e peca.   python3 quarto.py saida.mp4"""
import cv2,numpy as np,math,sys
from comum import *
Z=np.load('desenhos/quarto/pecas.npz'); FUNDO=Z['fundo'].astype(f32); P={str(n):dict(x=int(Z[f'{n}.x']),y=int(Z[f'{n}.y']),cor=Z[f'{n}.cor'].astype(f32),a=Z[f'{n}.a'],s=Z[f'{n}.s'].astype(f32)) for n in Z['nomes']}; ALT,LAR=FUNDO.shape[:2]; NOITE=cv2.resize(Z['noite'].astype(f32),(LAR,ALT))
# 'sentada' (a saia, as pernas e a cadeira dela) so entra quando ela esta na mesa
ORDEM=['cama','planta','livros-esquerda','pilha-vermelha','livros-direita','caixa','livros-de-pe','pilha-verde','plantinha','mesa','caderno','cadeira','copo','lapis']   # de tras para a frente
def poe(f,p,dx=0.,dy=0.,op=1.):
    """a peca no lugar dela, empurrada (dx,dy); a sombra vai junto"""
    x,y=p['x']+int(math.floor(dx)),p['y']+int(math.floor(dy)); fx,fy=dx-math.floor(dx),dy-math.floor(dy); c,a,s=p['cor'],p['a'],p['s']
    if fx or fy:
        M=np.float32([[1,0,fx],[0,1,fy]]); t=(a.shape[1],a.shape[0]); c=cv2.warpAffine(c,M,t,borderMode=cv2.BORDER_REPLICATE); a=cv2.warpAffine(a,M,t,borderMode=cv2.BORDER_REPLICATE); s=cv2.warpAffine(s,M,t,borderMode=cv2.BORDER_REPLICATE)
    h,w=a.shape; x0,y0,x1,y1=max(x,0),max(y,0),min(x+w,LAR),min(y+h,ALT)
    if x1<=x0 or y1<=y0: return
    r=(slice(y0-y,y1-y),slice(x0-x,x1-x)); v=f[y0:y1,x0:x1]; q=a[r][...,None]*op; v[:]=v*(1+(s[r]-1)*op)*(1-q)+c[r]*q
def balanca(p,v,topo,base,forca):   # as folhas: quanto mais alto, mais o vento leva
    h,w=p['a'].shape; gy,gx=np.mgrid[0:h,0:w].astype(f32); al=(1-sm(topo,base,gy)); dx=al*forca*(np.sin(3*v+gx/45+gy/70)+.45*np.sin(7*v+gx/18)); dy=al*forca*.35*np.sin(4*v+gx/25)
    m=lambda i:cv2.remap(i,(gx-dx).astype(f32),(gy-dy).astype(f32),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE); return dict(p,cor=m(p['cor']),a=m(p['a']).clip(0,1))
# --- OS LAPIS DE COR (dono 22/12 03:28: "pegar os lapis que estao no vaso"; 03:30: "usa o google flow"): o Flow pintou o copo vazio e os lapis deitados na
# mesa; cada lapis e uma peca inteira, a mesma que fica em pe no copo, sobe, deita e volta.  ponta e fim de cada um na pintura / ponta e rumo no copo
_lp=cv2.imread('desenhos/quarto/lapis-na-mesa.png').astype(f32); COMP=80; NOC=.76
_onde={'vermelho':((940,653.3),(1002.4,702.3),(180,182),(302,570)),'laranja':((952.5,648.7),(1014.6,697),(290,178),(367,585)),'verde':((973.7,639.6),(1037.4,687),(376,72),(398,580)),'amarelo':((962.9,644.2),(1025.8,691.5),(487,138),(447,590)),'turquesa':((984.2,634.8),(1049,682),(606,120),(515,580)),'roxo':((995.7,629.8),(1060.4,676),(740,192),(577,575))}
def _corta(t,b,tc,bc):
    """a peca em pe, 6x, com a ponta em cima"""
    t,b=np.float32(t),np.float32(b); L=np.linalg.norm(b-t); e=(b-t)/L; q=np.array([-e[1],e[0]]); gy,gx=np.mgrid[0:COMP*6+24,0:72].astype(f32); c=gy/6-1; l=6-gx/6; cor=cv2.remap(_lp,(t[0]+e[0]*c+q[0]*l).astype(f32),(t[1]+e[1]*c+q[1]*l).astype(f32),cv2.INTER_CUBIC)
    larg=np.where(c<13,.55+3.5*np.clip(c,0,13)/13,4.05); fim=L-4+np.sqrt(np.clip(1-(l/4.2)**2,0,1))*4; al=np.clip((larg-np.abs(l))*2+.5,0,1)*np.clip(c*3+.5,0,1)*np.clip((fim-c)*2+.5,0,1); d=np.array(bc,float)-tc
    return cor.clip(0,255),al.astype(f32),(915+tc[0]/12,545+tc[1]/12),math.atan2(d[0],d[1]),tuple(t),math.atan2(e[0],e[1])
LAPIS={n:_corta(*v) for n,v in _onde.items()}
_c=P['copo']; _yy,_xx=np.mgrid[0:_c['a'].shape[0],0:_c['a'].shape[1]].astype(f32); _dx=_xx+_c['x']-951.7; _fr=_c['a']*np.clip((_yy+_c['y']-(586.3+8.6*np.sqrt(np.clip(1-(_dx/18.6)**2,0,1))))*1.5+.5,0,1)
def poe_lapis(f,n,tx,ty,ang,esc=1.,op=1.):
    cor,al=LAPIS[n][:2]; k_=esc/6; c_,s_=math.cos(ang)*k_,math.sin(ang)*k_; x0,y0,W,H=int(tx)-90,int(ty)-90,180,180; M=np.float32([[c_,s_,tx-x0-(36*c_+6*s_)],[-s_,c_,ty-y0-(-36*s_+6*c_)]])*4
    a=cv2.resize(cv2.warpAffine(al,M,(W*4,H*4),flags=cv2.INTER_LINEAR),(W,H),interpolation=cv2.INTER_AREA)[...,None]*op; c=cv2.resize(cv2.warpAffine(cor,M,(W*4,H*4),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE),(W,H),interpolation=cv2.INTER_AREA); f[y0:y0+H,x0:x0+W]=f[y0:y0+H,x0:x0+W]*(1-a)+c*a; return a,(x0,y0,W,H)
def copo(f,dx=0.,dy=0.,op=1.,fora={},no_copo=None):
    """o copo e os seis lapis; fora[lapis]=0 (no copo) ate 1 (deitado na mesa)"""
    if op<=0: return
    dx,dy=int(round(dx)),int(round(dy)); x,y=_c['x']+dx,_c['y']+dy; h,w=_c['a'].shape; v=f[y:y+h,x:x+w]; antes=f.copy() if op<1 else None; a=_c['a'][...,None]; v[:]=v*_c['s']*(1-a)+_c['cor']*a; soltos=[]
    for n,(_,_,t,an,g,ag) in LAPIS.items():
        if no_copo is not None and n not in no_copo: continue   # esta na mao dela
        u=fora.get(n,0.); s1=float(sm(0,.38,u)); s2=float(sm(.34,1,u)); tx,ty=t[0]+dx-math.sin(an)*36*s1,t[1]+dy-math.cos(an)*36*s1
        if u<=.36: poe_lapis(f,n,tx,ty,an,NOC)
        else: soltos.append((n,tx+(g[0]-tx)*s2,ty+(g[1]-ty)*s2-14*math.sin(math.pi*s2),an+(ag-an)*s2,s2,NOC+(1-NOC)*s2))
    frente_do_copo(f,dx,dy)
    for n,tx,ty,an,s2,e in soltos: poe_som(f,n,tx-.8+5*(1-s2),ty+2.6+16*(1-s2),an,.42*s2,e); poe_lapis(f,n,tx,ty,an,e)
    if op<1: f[:]=antes*(1-op)+f*op
def frente_do_copo(f,dx,dy):   # o que esta dentro do copo fica atras dela
    x,y=_c['x']+int(dx),_c['y']+int(dy); h,w=_c['a'].shape; v=f[y:y+h,x:x+w]; m=_fr[...,None]; v[:]=v*(1-m)+_c['cor']*m
def poe_som(f,n,tx,ty,an,fo,e):   # a sombra de um lapis no tampo
    g=np.zeros((200,200,3),f32); a,_=poe_lapis(g,n,100.,100.,an,e); z=np.zeros((200,200),f32); z[10:190,10:190]=a[...,0]; x0,y0=int(round(tx))-100,int(round(ty))-100; f[y0:y0+200,x0:x0+200]*=1-bl(z,1.5)[...,None]*fo
def monta(em={},luz=0.,v=0.,fora={},no_copo=None):
    """o quarto num instante: em[peca]=(dx,dy,opacidade); luz 0 = janela acesa, 1 = noite; fora[lapis de cor] = 0 no copo, 1 na mesa"""
    f=FUNDO.copy()
    for n in ORDEM:
        dx,dy,op=em.get(n,(0.,0.,1.))
        if op<=0: continue
        p=P[n]; p=balanca(p,v,95,175,2.6) if n=='planta' else balanca(p,v+1,25,62,1.2) if n=='plantinha' else p; poe(f,p,dx,dy,op) if n!='copo' else None
    copo(f,*em.get('copo',(0.,0.,1.)),fora,no_copo)
    return f*(1-luz+luz*NOITE) if luz>0 else f
if __name__=='__main__':
    T=22.; Q=Quarto(FUNDO.clip(0,255).astype(np.uint8)); est=[n for n in ORDEM if n.startswith(('livros','pilha','caixa'))]
    vai=lambda t,a,b,c,d:sm(a,b,t)*(1-sm(c,d,t))
    def quadro(t):
        v=2*math.pi*t/T; em={}
        for i,n in enumerate(ORDEM):
            u=(t-.9-.42*i)/.5; op=float(np.clip(u*1.6,0,1)); q=(1-min(max(u,0),1))**2; r=math.sin(min(max(u-1,0),1)*math.pi)*(1-min(max(u-1,0),1))*2.5; dx,dy=((-26*q,18*q) if n in est else (0,-46*q-r)); em[n]=(dx,dy,op)
        c=vai(t,8.2,9.4,12.,13.2); em['cadeira']=(46*c,27*c,em['cadeira'][2]); b=vai(t,9.2,10.2,11.6,12.6); em['caixa']=(-30*b+em['caixa'][0],21*b+em['caixa'][1],em['caixa'][2]); l=vai(t,9.8,10.6,11.2,12.); em['pilha-verde']=(-14*l,-24*l+em['pilha-verde'][1],em['pilha-verde'][2])
        fora={n:float(vai(t,7.2+.38*i,8.5+.38*i,12.2+.25*i,13.4+.25*i)) for i,n in enumerate(('vermelho','laranja','amarelo','verde','turquesa','roxo'))}
        luz=vai(t,15.2,16.8,19,20.6); f=monta(em,.96*float(luz),v,fora)[:900,2:1602]; g=f.copy(); Q.luz(g,v); return (f+(g-f)*(1-.75*luz)).clip(0,255).astype(np.uint8)
    if sys.argv[1]=='ve':
        cv2.imwrite('/tmp/s3/q/r.jpg',np.vstack([np.hstack([cv2.resize(quadro(t),(960,540),interpolation=cv2.INTER_AREA) for t in L]) for L in((3.2,6.),(8.1,9.),(11.,16.8))]))
    else: grava(quadro,T,sys.argv[1],24)
