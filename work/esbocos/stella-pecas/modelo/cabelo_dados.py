"""O CABELO POR MECHAS (dono 23/12 13:21: "a fisica do cabelo, que e diferente de pano"; 13:31: cabeca e cabelo ISOLADOS de verdade). Junta as pecas pintadas, alinhadas na mesma regua, para oficina/fios.js:
   cabeca SEM cabelo (16 lados), franja com a lua (16), cabelo de tras inteiro (8) e a mecha solta do lado do rosto. De frente: tras, cabeca, a beirada de fora do cabelo, orelha, franja. De costas: cabeca, franja, cabelo.
   Regua: 2480 pontos = 1 m, x=0 no eixo, y=0 no alto.      python3 cabelo_dados.py [previa.jpg]"""
import sys, json, pathlib, cv2, numpy as np
A = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(A)); from peca import solta
F_ = A.parent / 'desenhos/partes/flow'; O = A / 'oficina'; CW, CH, T0 = 760, 910, 30; E = 1.22
def cel(f,mn):
    o={}
    for x,y,q in solta(cv2.imread(str(F_ / f)),mn):
        c=(1 if y+q.shape[0]/2>720 else 0)*4+int((x+q.shape[1]/2)//640); o.setdefault(c,[]).append((x-(c%4)*640,y-(c//4)*720,q))
    return o
def inter(a,b): return [x for p in zip(a,b) for x in p]
c8,cm=cel('careca-8.jpg',15000),cel('careca-meio.jpg',15000); f8,fm=cel('franja-8.jpg',700),cel('franja-meio.jpg',700)
H=inter([c8[i][0] for i in range(8)],[cm[i][0] for i in range(8)]); F=inter([f8.get(i,[]) for i in range(8)],[fm.get(i,[]) for i in range(8)])
T=[cel('cabelo-tras-limpo.jpg',15000)[i][0][2] for i in range(8)]
T=[cv2.resize(q,None,fx=E,fy=E,interpolation=cv2.INTER_CUBIC) for q in T]
def fx(q,a,b): m=(q[...,3]>128); y0=np.where(m.any(1))[0][0]; x=np.where(m[y0+a:y0+b].any(0))[0]; return x.min(),x.max(),y0
def casa(q,x,y): p=q.astype(np.float32); p[...,:3]*=p[...,3:]/255; return cv2.warpAffine(p,np.float32([[1,0,x],[0,1,y]]),(CW,CH))
EAR={1:(435,497,358,462),2:(418,488,352,464),3:(368,438,347,458),4:(316,388,342,455),12:(252,324,321,434),13:(252,320,324,434),14:(147,218,334,442),15:(149,222,334,442)}
def orelha(i,ox,oy):
    if i not in EAR: return None
    a,b,c,d=EAR[i]; x,y,q=H[i]; g=q.copy(); m=np.zeros(q.shape[:2],np.uint8); s_=np.s_[c-y:d-y,a-x:b-x]; e=(q[s_][...,:3].max(2)<150).astype(np.uint8); n,l,st,_=cv2.connectedComponentsWithStats(e); k=1+np.argmax(st[1:,4]); p=np.argwhere(l==k)[:,::-1]; h=cv2.convexHull(p.astype(np.int32)); mm=np.zeros(e.shape,np.uint8); cv2.fillConvexPoly(mm,h,1); m[s_]=mm; g[...,3]=(cv2.GaussianBlur(m.astype(np.float32),(0,0),.8)*g[...,3]).astype(np.uint8); return casa(g,x+ox,y+oy)
def faixa_fora(t,k):   # a parte de fora do cabelo de tras, do lado perto: vai na frente do cranio
    h,w=t.shape[:2]; f=t[...,:3].astype(np.float32); hsv=cv2.cvtColor(t[...,:3],cv2.COLOR_BGR2HSV); dentro=((f.max(2)<185)&(f[...,2]-f[...,1]>8)&(t[...,3]>200)).astype(np.uint8); dentro=cv2.morphologyEx(dentro,cv2.MORPH_OPEN,np.ones((9,9))); n,l,st,_=cv2.connectedComponentsWithStats(dentro); j=1+np.argmax(st[1:,4]); mi=cv2.morphologyEx((l==j).astype(np.uint8),cv2.MORPH_CLOSE,np.ones((41,41))); lim=np.full(h,np.nan)
    for y in range(h):
        x=np.where(mi[y])[0]
        if len(x): lim[y]=x.max() if k==1 else x.min()
    ys=np.where(~np.isnan(lim))[0]; lim=np.interp(np.arange(h),ys,lim[ys]); lim=cv2.GaussianBlur(lim[None].astype(np.float32),(0,0),6)[0]; X=np.arange(w)[None]; m=np.clip((X-lim[:,None]-2 if k==1 else lim[:,None]-2-X),0,1)*np.clip((470-np.arange(h)[:,None])/60.,0,1); o=t.copy(); o[...,3]=(t[...,3]*m).astype(np.uint8); return o
P=[];s=lambda a:28*np.sin(np.radians(a))
for i in range(16):
    x,y,q=H[i]; a,b,y0=fx(q,80,190); ox=CW/2-(a+b)/2-x-s(22.5*i); oy=T0+12-(y+y0)   # a careca comeca 12 abaixo do alto do cabelo
    cab=casa(q,x+ox,y+oy); j={6:5,10:11}.get(i,i); xj,yj,qj=H[j]; aj,bj,y0j=fx(qj,80,190); oxj=CW/2-(aj+bj)/2-xj-s(22.5*i); fr=[casa(z[2],z[0]+oxj,z[1]+T0+12-(yj+y0j)) for z in F[j]]; ore=orelha(i,ox,oy)
    ang=i*22.5; k=[0,1,1,2,2,3,3,4,4,4,5,5,6,6,7,7][i]; t=T[k]; c0,c1,ty=fx(t,100,210); L=a+x+ox; Rr=b+x+ox
    tx={0:(L+Rr)/2-(c0+c1)/2,1:(L+Rr)/2-(c0+c1)/2,7:(L+Rr)/2-(c0+c1)/2,4:(L+Rr)/2-(c0+c1)/2}.get(k, Rr+16-c1 if k in(2,3) else L-16-c0)
    ty -= 0 if k in (3, 4, 5) else 9; tr=casa(t,tx,T0-8-ty); X_ = np.arange(CW)[None, :, None]; Y_ = 95 * np.clip((230 - np.arange(CH)[:, None, None] + T0) / 90., 0, 1); fora=casa(faixa_fora(t,k),tx,T0-8-ty) * np.clip((X_ - 455 + Y_ if k == 1 else 305 + Y_ - X_) / 4., 0, 1) if k in(1,7) else None;   # nunca passa na frente do olho
    P.append((cab,fr,tr,k,fora,ore))
def comp(b, p): return b * (1 - p[..., 3:] / 255) + p[..., :3]
def pilha(ps):
    o = np.zeros((CH, CW, 4), np.float32)
    for p in ps: o = o * (1 - p[..., 3:] / 255) + p
    return o
def cobre(q): return q[..., 3] > 128
def recorta(q): m = cobre(q); ys, xs = np.where(m); return q[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
cabeca, frente = [], []
for cab, fr, tr, k, fora, ore in P:
    tras_ = k in (3, 4, 5); cabeca.append(pilha([cab] + fr) if tras_ else cab); frente.append(pilha([] if tras_ else ([ore] if ore is not None else []) + fr))
y = np.arange(CH)[:, None, None] - T0; c = [P[2 * k][2] for k in range(8)]
for k in (0, 1, 7): c[k] = c[k] * np.clip((y - 40) / 80., 0, 1)
fora = [P[2][4], P[14][4]]
if len(sys.argv) > 1:
    o = []
    for i, (cab, fr, tr, k, fo, ore) in enumerate(P): b = np.full((CH, CW, 3), 205, np.float32); [b := comp(b, p) for p in ([cabeca[i], c[k]] if k in (3, 4, 5) else [c[k], cabeca[i]] + ([fo] if fo is not None else []) + [frente[i]] if k in (0, 1, 7) else [cabeca[i], c[k], frente[i]])]; o.append(cv2.resize(b.clip(0, 255).astype(np.uint8), None, fx=.6, fy=.6, interpolation=cv2.INTER_AREA))
    cv2.imwrite(sys.argv[1], np.vstack([np.hstack(o[j:j + 4]) for j in range(0, 16, 4)]))
tira = lambda p: np.dstack([np.where(p[..., 3:] > 0, p[..., :3] * 255 / np.maximum(p[..., 3:], 1), p[..., :3]), p[..., 3]]).clip(0, 255).astype(np.uint8); grava = lambda n, c, col: cv2.imwrite(str(O / n), np.vstack([np.hstack(c[j:j + col]) for j in range(0, len(c), col)]), [cv2.IMWRITE_WEBP_QUALITY, 88])
vazio = np.zeros((CH, CW, 4), np.uint8); grava('cabelo.webp', [tira(p) for p in c + fora] + [vazio] * 2, 4); HW, HH = 580, 640; corta = lambda p: tira(p)[T0 - 10:T0 - 10 + HH, (CW - HW) // 2:(CW + HW) // 2]; grava('cabecas.webp', [corta(p) for p in cabeca], 4); grava('frente.webp', [corta(p) for p in frente], 4)
LW, LH, k_ = 220, 540, .8; m = []
for q in [recorta(p[2]) for p in solta(cv2.imread(str(F_ / 'mecha.jpg')), 8000)]: q[..., 3] = cv2.GaussianBlur(cv2.erode(q[..., 3], np.ones((3, 3)), iterations=2), (0, 0), .8); q = cv2.resize(q, None, fx=k_, fy=k_, interpolation=cv2.INTER_AREA); xs = np.where(cobre(q)[int(190 * k_):int(330 * k_)].any(0))[0]; p = casa(q, LW / 2 - (xs.min() + xs.max()) / 2, 10)[:LH, :LW]; m.append(tira(p * np.clip((np.arange(LH)[:, None, None] - 245) / 80., 0, 1)))   # a raiz some dentro da mecha curta da franja
grava('mecha.webp', m, 8); hs = list(range(150, 811, 20)); lar = lambda p, h: (lambda x: (x.min() - CW / 2, x.max() - CW / 2) if len(x) else (0, 0))(np.where(p[T0 + h - 8:T0 + h + 8, :, 3].max(0) > 128)[0])
S = lambda v: [round(float(x), 1) for x in cv2.GaussianBlur(np.maximum.accumulate(np.float32(v))[None], (0, 0), 1.6)[0]]; la = [(lar(c[4], h)[1] - lar(c[4], h)[0]) / 2 for h in hs]; tr = [lar(c[2], h)[1] for h in hs]
json.dump(dict(CW=CW, CH=CH, T0=T0, HW=HW, HH=HH, HT=10, LW=LW, LH=LH, hs=hs, lado=S(la), tras=S(tr)), open(O / 'cabelo.json', 'w')); print('lado', S(la)[::5], 'tras', S(tr)[::5]); print({n: (O / n).stat().st_size for n in ('cabelo.webp', 'cabecas.webp', 'frente.webp', 'mecha.webp')})
