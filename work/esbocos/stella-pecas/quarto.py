"""O QUARTO MONTAVEL: cada movel e uma peca que se poe, se tira e se empurra, e a luz da janela tambem e peca.   python3 quarto.py saida.mp4"""
import cv2,numpy as np,math,sys
from comum import *
Z=np.load('desenhos/quarto/pecas.npz'); FUNDO=Z['fundo'].astype(f32); P={str(n):dict(x=int(Z[f'{n}.x']),y=int(Z[f'{n}.y']),cor=Z[f'{n}.cor'].astype(f32),a=Z[f'{n}.a'],s=Z[f'{n}.s'].astype(f32)) for n in Z['nomes']}; ALT,LAR=FUNDO.shape[:2]; NOITE=cv2.resize(Z['noite'].astype(f32),(LAR,ALT))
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
def de_cor(mat,sat,br=1.):   # os lapis de cor nascem do lapis pintado: mesmo traco, outra cor
    p=P['lapis']; g=p['cor'].max(2)/255; tinta=cv2.cvtColor(np.float32([[[mat,sat,1.]]]),cv2.COLOR_HSV2BGR)[0,0]; claro=sm(.62,.95,g)[...,None]*.35; c=g[...,None]*br*(tinta*(1-claro)+claro); e=sm(.20,.42,g)[...,None]; return dict(p,cor=(c*e+p['cor']/255*(1-e)).clip(0,1)*255)
CORES=[(de_cor(358,.68,1.15),(18,15)),(de_cor(112,.45,1.0),(27,30)),(de_cor(212,.58,1.15),(24,45)),(de_cor(334,.42,1.3),(9,-15))]
def monta(em={},luz=0.,v=0.,cores=()):
    """o quarto num instante: em[peca]=(dx,dy,opacidade); luz 0 = janela acesa, 1 = noite; cores = (dx,dy,opacidade) de cada lapis de cor"""
    f=FUNDO.copy()
    for n in ORDEM:
        dx,dy,op=em.get(n,(0.,0.,1.))
        if op<=0: continue
        p=P[n]; p=balanca(p,v,95,175,2.6) if n=='planta' else balanca(p,v+1,25,62,1.2) if n=='plantinha' else p; poe(f,p,dx,dy,op)
        if n=='lapis':
            for (c,_),(x,y,o) in zip(CORES,cores): poe(f,c,x,y,o) if o>0 else None
    return f*(1-luz+luz*NOITE) if luz>0 else f
if __name__=='__main__':
    T=21.; Q=Quarto(FUNDO.clip(0,255).astype(np.uint8)); est=[n for n in ORDEM if n.startswith(('livros','pilha','caixa'))]
    vai=lambda t,a,b,c,d:sm(a,b,t)*(1-sm(c,d,t))
    def quadro(t):
        v=2*math.pi*t/T; em={}
        for i,n in enumerate(ORDEM):
            u=(t-.9-.42*i)/.5; op=float(np.clip(u*1.6,0,1)); q=(1-min(max(u,0),1))**2; r=math.sin(min(max(u-1,0),1)*math.pi)*(1-min(max(u-1,0),1))*2.5; dx,dy=((-26*q,18*q) if n in est else (0,-46*q-r)); em[n]=(dx,dy,op)
        c=vai(t,8.2,9.4,12.,13.2); em['cadeira']=(46*c,27*c,em['cadeira'][2]); b=vai(t,9.2,10.2,11.6,12.6); em['caixa']=(-30*b+em['caixa'][0],21*b+em['caixa'][1],em['caixa'][2]); l=vai(t,9.8,10.6,11.2,12.); em['pilha-verde']=(-14*l,-24*l+em['pilha-verde'][1],em['pilha-verde'][2])
        co=[]
        for i,(_,(x,y)) in enumerate(CORES): u=float(np.clip((t-7.4-.45*i)/.75,0,1)); e=u*u*(3-2*u); co.append(((-22)*(1-e)+x*e,-62*(1-e)+y*e-34*math.sin(math.pi*e),min(1,u*5)))
        luz=vai(t,14,15.6,18,19.6); f=monta(em,.96*float(luz),v,co)[:900,2:1602]; g=f.copy(); Q.luz(g,v); return (f+(g-f)*(1-.75*luz)).clip(0,255).astype(np.uint8)
    if sys.argv[1]=='ve':
        cv2.imwrite('/tmp/s3/q/r.jpg',np.vstack([np.hstack([cv2.resize(quadro(t),(960,540),interpolation=cv2.INTER_AREA) for t in L]) for L in((3.2,6.),(8.5,10.8),(13.5,16.8))]))
    else: grava(quadro,T,sys.argv[1],24)
