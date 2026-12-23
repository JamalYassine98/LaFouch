"""O CABELO E A CABECA DELA, NA VOLTA INTEIRA (dono 23/12: 14:04 "se a montagem esta correta ele nao precisaria de correcao"; 14:08 HITBOX no encaixe, "e CABELO nao pano"; 15:15 "voce precisa aproveitar tudo, e dali, voce faz a fisica").
   TODAS as fotos dos dois videos aprovados: 192 do cabelo (volta-cabelo-detalhe.mp4) e 120 da cabeca (volta-cabeca.mp4), cada uma no seu angulo; nada e inventado entre elas.
   A PERUCA E UM CORPO SO, SOLIDO, EM 3D, vestido na cabeca (15:23 "faz a CABECA com hitbox e dali coloca a peruca solida"; 15:26 "renderizar ele em 3D do mesmo jeito que fez o Aro do argus"): a forma dela
   (abertura do rosto, mechas, janela da orelha, dentes da franja) e UMA, medida nas 192 fotos juntas; a regua 3D gira esse corpo e diz o que esta do lado de ca da cabeca. Nenhuma foto e recortada: a pintura vai inteira.
   Saida em oficina/: cabelo-NN.webp (16 fotos cada), cabeca-N.webp (60 cada), peruca.webp (a forma aberta, angulo x altura), cabelo.json (o corpo e o angulo de cada foto).
   Regua: 2480 pontos = 1 m, x=0 no eixo, y=0 no alto do cabelo.      python3 cabelo_dados.py [previa.jpg]"""
import sys, json, pathlib, cv2, numpy as np
A = pathlib.Path(__file__).resolve().parent; F_, O = A.parent / 'desenhos/partes/flow', A / 'oficina'; CW, CH, T0, ALTO, EIXO = 700, 900, 12, 202, 360
def quadros(f):
    v, o = cv2.VideoCapture(str(F_ / f)), []
    while 1:
        ok, q = v.read()
        if not ok: return o
        o.append(q)
# em que angulo esta cada quadro: medido pelas orelhas e pelo nariz da cabeca (as orelhas dos dois videos caem no mesmo lugar)
QA = [0, 7, 11, 15, 19, 23, 27, 30, 34, 38, 42, 46, 49, 53, 57, 61, 65, 69, 72, 76, 80, 84, 88, 92, 95, 99, 103, 107, 111, 115, 119]; AN = [0, 3, 8, 16, 26, 34, 42, 49, 57, 67, 77, 85, 93, 102, 113, 127, 144, 165, 175, 185, 201, 223, 240, 254, 264, 282, 298, 314, 331, 346, 359]
ang = cv2.GaussianBlur(np.interp(range(120), QA, AN)[None].astype(np.float32), (0, 0), 1.5)[0]
# o cabelo tem o seu proprio passo (192 quadros): ate as costas, pela lua; dali em diante, pelo quanto a pintura andou (conferido com o espelho do primeiro lado)
QL = [0, 18, 24, 30, 36, 42, 48, 54, 60, 66, 72, 78, 84, 90, 96, 102, 108, 118, 124, 132, 138, 144, 150, 156, 162, 168, 172, 176, 180, 184, 188, 191]; AL = [0, 1, 8, 22, 35, 48, 60, 73, 86, 99, 112, 125, 138, 149, 157, 165, 172, 181, 187, 199, 209, 219, 230, 243, 258, 277, 291, 307, 322, 338, 352, 360]
AW = cv2.GaussianBlur(np.interp(range(192), QL, AL)[None].astype(np.float32), (0, 0), 1.5)[0]
def verde(q):   # beirada = traco x fundo: quanto e traco, e a cor dele limpa; onde o risco e fino, a cor e a do cabelo ao lado, nunca a do fundo
    q=q.astype(np.float32);bg=q[20,20];d=q[...,1]-np.maximum(q[...,0],q[...,2]);a=np.where(d>150,0,1-np.clip((d-8)/205,0,1));mx=np.maximum(q[...,0],q[...,2]);me=(q[...,0]+q[...,2])/2;s=(a>.93)&(q[...,1]<=np.where(mx<150,me+1,me+14));c=((q-(1-a[...,None])*bg)/np.maximum(a[...,None],.08)).clip(0,255);A=np.zeros_like(c);w=np.zeros(a.shape,np.float32)
    for g in (3,7,17): n=cv2.blur(s.astype(np.float32),(g,g));f=cv2.blur(q*s[...,None],(g,g))/np.maximum(n,1e-3)[...,None];u=(1-w)*(n>.04);A+=f*u[...,None];w+=u
    lum=np.minimum(c.max(2),A.max(2)+10)/np.maximum(A.max(2),1);c=np.where((~s&(w>0))[...,None],A*np.minimum(lum,1)[...,None],c);beira=cv2.dilate((a<.93).astype(np.uint8),np.ones((9,9),np.uint8))>0;M_=(c[...,0]+c[...,2])/2;c[...,1]=np.where(beira,np.minimum(c[...,1],np.where(np.maximum(c[...,0],c[...,2])<150,M_-1,M_+9)),c[...,1]);return c,np.clip((a-.12)/.8,0,1)
S_ = .965; VESTE = np.float32([[S_, 0, 360 * (1 - S_)], [0, S_, 210 - 214 * S_]])   # a cabeca no tamanho em que a orelha dela cai na orelha da peruca
Y0, X0 = ALTO - T0, EIXO - CW // 2; corta = lambda p: p[Y0:Y0 + CH, X0:X0 + CW]; junta = lambda c, a: np.dstack([c * a[..., None], 255 * a]).clip(0, 255).astype(np.uint8); hq, wq = quadros('volta-cabeca.mp4'), quadros('volta-cabelo-detalhe.mp4'); NC, NW = len(hq), len(wq)
CA = [corta(cv2.warpAffine(junta(*verde(q)), VESTE, (720, 1280))) for q in hq]; CB = [corta(junta(*verde(q))) for q in wq]
H, W = CH // 2, CW // 2; r = [cv2.resize(corta(q), (W, H), interpolation=cv2.INTER_AREA) for q in wq]; al = [cv2.resize(p[..., 3], (W, H), interpolation=cv2.INTER_AREA).astype(np.float32) / 255 for p in CB]; yy = np.arange(H) * 2. - T0
def movimento():   # para MEDIR a forma: quem anda para a esquerda esta do lado de ca (+1), quem anda para a direita, do lado de la (-1)
    g = [cv2.cvtColor(q, cv2.COLOR_BGR2GRAY) for q in r]; d = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); gy, gx = np.mgrid[:H, :W].astype(np.float32); G = np.dstack([gx, gy])
    traco = lambda q: np.clip(cv2.blur(np.hypot(cv2.Sobel(q, cv2.CV_32F, 1, 0), cv2.Sobel(q, cv2.CV_32F, 0, 1)), (5, 5)) / 45 - .12, .01, 1)   # onde a pintura e lisa nao da para ver o movimento: ali ele vale pouco
    vai = [d.calc(g[i], g[(i + 1) % NW], None) for i in range(NW)]; vem = [d.calc(g[(i + 1) % NW], g[i], None) for i in range(NW)]; ev, pe = [], []
    for i in range(NW): u = (vai[i][..., 0] - vem[i - 1][..., 0]) / 2; e = np.tanh(-u / .8) * (al[i] > .5); t = np.minimum(1, np.abs(u) / 1.2) * (al[i] > .5) * traco(g[i]); ev.append(e * t); pe.append(t)
    L, P = [e.copy() for e in ev], [p.copy() for p in pe]; anda = lambda q, f: cv2.remap(q, G + f, None, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    for volta in range(60):   # cada pedacinho pergunta a ele mesmo, na foto de antes e na de depois
        L2, P2 = [], []
        for i in range(NW): L2.append(.12 * ev[i] + .44 * (anda(L[(i + 1) % NW], vai[i]) + anda(L[i - 1], vem[i - 1]))); P2.append(.12 * pe[i] + .44 * (anda(P[(i + 1) % NW], vai[i]) + anda(P[i - 1], vem[i - 1])))
        L, P = L2, P2
    M = [L[i] / np.maximum(P[i], 1e-4) for i in range(NW)]; F_ = [np.minimum(1, P[i] / .12) for i in range(NW)]; hb = np.clip(np.arange(H)[:, None] * 9 // H, 0, 8) * np.ones((1, W), int)
    def casa(i): q = cv2.cvtColor(r[i], cv2.COLOR_BGR2LAB).astype(int); return hb, q[..., 0] // 12, np.clip((q[..., 1] - 112) // 4, 0, 15), np.clip((q[..., 2] - 104) // 4, 0, 15)
    T = np.zeros((2, 9, 22, 16, 16), np.float32)   # as 192 fotos juntas ensinam de que cor e cada lado, em cada altura; a cor decide onde o movimento nao se ve
    for i in range(NW):
        c = casa(i); w = np.abs(M[i]) * F_[i] * (al[i] > .9)
        for n, s_ in ((0, M[i] > .5), (1, M[i] < -.5)): np.add.at(T[n], tuple(x[s_] for x in c), w[s_])
    for n in (0, 1):
        for e in (1, 2, 3): T[n] = (np.roll(T[n], 1, e) + 2 * T[n] + np.roll(T[n], -1, e)) / 4
        T[n] /= T[n].sum((1, 2, 3), keepdims=True) + 1
    cor = np.clip(np.log((T[0] + 1e-5) / (T[1] + 1e-5)), -2, 2) / 2; sc = [np.clip(1.6 * M[i] * F_[i] + 1.1 * cor[casa(i)], -1, 1) * (al[i] > .3) for i in range(NW)]
    for volta in range(3): sc = [.5 * sc[i] + .25 * (anda(sc[(i + 1) % NW], vai[i]) + anda(sc[i - 1], vem[i - 1])) for i in range(NW)]
    return [cv2.ximgproc.guidedFilter(r[i], sc[i].astype(np.float32), 5, 40.) for i in range(NW)]
LA = np.stack(movimento()); r = np.stack(r); al = np.stack(al)
def cor_():   # o lado de dentro do cabelo e roxo: aprendido onde nao ha duvida (de frente, no meio = dentro; de costas = fora)
    lab = np.stack([cv2.cvtColor(q, cv2.COLOR_BGR2LAB) for q in r]).astype(int); lon = np.minimum(AW, 360 - AW)[:, None, None]; hb = np.clip(np.arange(H) * 12 // H, 0, 11)[None, :, None] * np.ones((NW, 1, W), int); c = (hb, lab[..., 0] // 10, np.clip((lab[..., 1] - 116) // 2, 0, 23), np.clip((lab[..., 2] - 108) // 2, 0, 23)); T = np.zeros((2, 12, 26, 24, 24), np.float32); x = np.abs(np.arange(W) - W / 2)[None, None]; ok = al > .94; y = yy[None, :, None]
    for n, m in ((0, ok & (lon > 135)), (1, ok & (lon < 35) & (((x < 22) & (y > 420)) | ((x < 45) & (y > 275) & (y <= 420) & (LA < -.3))))): np.add.at(T[n], tuple(v[m] for v in c), 1.)
    for k in range(5): T[1, k] = T[1, max(3, k):6].sum(0) if T[1, max(3, k)].sum() < 50 else T[1, k]
    for n in (0, 1):
        for e in (1, 2, 3): T[n] = (np.roll(T[n], 1, e) + 2 * T[n] + np.roll(T[n], -1, e)) / 4
        T[n] /= T[n].sum((1, 2, 3), keepdims=True) + 1e-6
    return (np.clip(np.log((T[0] + 2e-5) / (T[1] + 2e-5)), -3, 3)[c] / 3).astype(np.float32)
C_ = cor_(); wc = np.interp(yy, [480, 560], [1, 0])[None, :, None]; E = (np.clip(1.4 * C_ + .35 * LA * (1 - np.abs(C_)), -1, 1) * wc + LA * (1 - wc)).astype(np.float32)   # +1 = cabelo do lado de ca; -1 = nao ha cabelo do lado de ca
# O CORPO: os 3 contornos de cada lado (rosto, costas da mecha, cabelo de tras) como pontos 3D; na foto, x = X cos t - Z sen t. As 192 fotos acertam juntas os pontos e o angulo de cada foto.
hs=np.arange(300,521,20);js=(hs+T0)//2
Es=np.stack([[cv2.GaussianBlur(E[i,j-3:j+4],(0,0),sigmaX=1.5,sigmaY=2)[3] for j in js] for i in range(NW)])   # NW,nh,W
# contornos: rosto (abertura->mecha, 52), costas da mecha (mecha->janela, 72), cabelo de tras (janela->cabelo, 98)
nome=['rosto','mecha','tras'];fi0=[50,72,96];R0=[82,84,95];sg=[1,-1,1]   # sinal: indo para tras, E sobe / desce / sobe
P=np.zeros((2,3,len(hs),2));
for s in (0,1):
    for c in range(3): a=np.radians(fi0[c])*(1 if s==0 else -1);P[s,c,:,0]=R0[c]*np.sin(a);P[s,c,:,1]=R0[c]*np.cos(a)
t=np.radians(AW.copy());obs=None
def x_(P,t):return P[...,0]*np.cos(t)-P[...,1]*np.sin(t)
def z_(P,t):return P[...,0]*np.sin(t)+P[...,1]*np.cos(t)
for it,raio in enumerate([14,12,10,8,7,6,6,6]):
    ob=[]
    for i in range(18,NW):
        X=x_(P,t[i])+(W/2);Z=z_(P,t[i])
        for s in (0,1):
            for c in range(3):
                for q in range(len(hs)):
                    if Z[s,c,q]<18: continue
                    x0=X[s,c,q];a=int(max(2,x0-raio));b=int(min(W-3,x0+raio))
                    if b-a<4: continue
                    e=Es[i,q];d=(e[a+2:b+2]-e[a-2:b-2])*sg[c]*(1 if s==0 else -1);w=d-.0025*(np.arange(a,b)-x0)**2;k=int(np.argmax(w))
                    if d[k]>.55: ob.append((i,s,c,q,a+k-(W/2),d[k]))
    ob=np.array(ob);I,S,C,Q=ob[:,:4].astype(int).T;xo,w=ob[:,4],ob[:,5]
    for _ in range(4):
        r=xo-x_(P[S,C,Q],t[I]);hw=w/np.maximum(1,np.abs(r)/2.5)
        for s in (0,1):
            for c in range(3):
                for q in range(len(hs)):
                    m=(S==s)&(C==c)&(np.abs(Q-q)<=1);
                    if m.sum()<12: continue
                    A=np.c_[np.cos(t[I[m]]),-np.sin(t[I[m]])];ww=hw[m]*(1+(Q[m]==q));lam=np.eye(2)*3;P[s,c,q]=np.linalg.solve(A.T@(A*ww[:,None])+lam,A.T@(ww*xo[m])+lam@P[s,c,q])
        # simetrica
        for c in range(3): m_=(P[0,c]*[1,1]+P[1,c]*[-1,1])/2;P[0,c]=.5*P[0,c]+.5*m_;P[1,c]=.5*P[1,c]+.5*m_*[-1,1]
        n=t.copy()
        for i in range(19,NW-1):
            m=I==i
            if m.sum()<6: n[i]=np.nan;continue
            g=t[i]+np.radians(np.arange(-6,6.1,.5));p=P[S[m],C[m],Q[m]];co=[(hw[m]*np.minimum(np.abs(xo[m]-x_(p,v)),8)).sum()+.02*hw[m].sum()*abs(np.degrees(v-t[i])) for v in g];n[i]=g[int(np.argmin(co))]
        ok=~np.isnan(n);d=np.interp(np.arange(NW),np.arange(NW)[ok],(n-np.radians(AW))[ok]);d[:19]=0;d[-1]=0;t=np.radians(AW)+cv2.GaussianBlur(np.r_[d[-9:],d,d[:9]][None].astype(np.float32),(0,0),2)[0][9:-9]
    r=xo-x_(P[S,C,Q],t[I]);print(it,len(ob),'erro mediano %.1f px, 90%% %.1f'%(np.median(np.abs(r))*2,np.percentile(np.abs(r),90)*2))
print('giro corrigido',np.round(np.degrees(t)-AW,1)[::12])
for c in range(3): print(nome[c],'raio',np.round(np.hypot(*P[0,c].T)*2).astype(int),'ang',np.round(np.degrees(np.arctan2(*P[0,c].T))).astype(int),'| esq',np.round(np.degrees(np.arctan2(*P[1,c].T))).astype(int))
# quanto a pintura sai do corpo, mecha por mecha, liso de foto em foto
def suave(D,K_,sg):
    f=lambda q:cv2.GaussianBlur(np.vstack([q[-20:],q,q[:20]]).astype(np.float32),(0,0),sigmaX=sg[1],sigmaY=sg[0],borderType=cv2.BORDER_REPLICATE)[20:-20]
    return f(D*K_)/(f(K_)+.12)
G=np.zeros((2,3,NW,len(hs)),np.float32)
for s in (0,1):
    for c in range(3):
        D=np.zeros((NW,len(hs)));K_=D.copy();m=(S==s)&(C==c)&(np.abs(r)<14);D[I[m],Q[m]]=r[m];K_[I[m],Q[m]]=w[m];D[:18]=D[18];K_[:18]=K_[18]*3;K_[18]*=3;G[s,c]=suave(D,K_,(1.6,1.6))
r2=r-G[S,C,I,Q];print('depois de encostar: mediano %.1f px, 90%% %.1f'%(np.median(np.abs(r2))*2,np.percentile(np.abs(r2),90)*2)); print('de frente',np.round(G[:,:,18].mean(-1)*2,1).tolist())
tg=np.degrees(t)
FI=np.arange(-180,180,1.);NF=360
rad=np.hypot(P[...,0],P[...,1]);an=np.degrees(np.arctan2(P[0,...,0],P[0,...,1]))
i90=int(np.abs(tg-90).argmin());tr=np.array([np.where(al[i90,j]>.5)[0].max()-W/2 if (al[i90,j]>.5).any() else 20 for j in range(H)]);tr=cv2.GaussianBlur(tr[None].astype(np.float32),(0,0),8)[0]
cr=lambda v:np.interp(yy,np.r_[-12,40,120,220,hs,700],np.r_[.25,.62,.88,1,np.ones(len(hs)),1.])*np.interp(yy,np.r_[hs,700],np.r_[v,v[-1]*1.12])
R=np.stack([np.interp(np.abs(FI),[0,48,76,93,115,180],[a0*1.02,a0,a1,a2,max(a2,min(r_*.98,a2*1.25)),max(20,r_)]) for a0,a1,a2,r_ in zip(cr(rad[0,0]),cr(rad[0,1]),cr(rad[0,2]),tr)]).astype(np.float32)   # H,NF
R=cv2.GaussianBlur(np.hstack([R[:,-20:],R,R[:,:20]]),(0,0),sigmaX=4,sigmaY=3)[:,20:-20]
fr=np.radians(FI);pf=np.interp(yy,[200,246,275],[82,82,78.5])[:,None];el=pf*86/np.sqrt((86*np.cos(fr))[None]**2+(pf*np.sin(fr)[None])**2);pe=(np.interp(yy,[190,215,286,330],[0,1,1,0])[:,None]*np.interp(np.abs(FI),[52,70],[1,0])[None]);R=(R*(1-pe)+el*pe).astype(np.float32)   # a franja: medida nas fotos
S=np.zeros((H,NF),np.float32);Q=S.copy();Y=np.repeat(np.arange(H,dtype=np.float32)[:,None],NF,1)
def encosta(i):
    k=np.array([-125,-94,-76,-49,0,49,76,94,125.]);v=np.zeros((H,9));ps=np.clip((yy-235)/45,0,1)
    for a,(s_,c_) in {1:(1,2),2:(1,1),3:(1,0),5:(0,0),6:(0,1),7:(0,2)}.items(): v[:,a]=np.interp(yy,hs,G[s_,c_,i])*ps
    return np.stack([np.interp(FI,k,v[j]) for j in range(H)]).astype(np.float32)
for i in range(17,NW):
    d=np.radians(FI-tg[i]);w=np.clip(np.cos(d)-.2,0,1)**1.5*(8 if i<19 else 1);X=(W/2-.5+R*np.sin(d)+encosta(i)).astype(np.float32);w=w*cv2.remap(al[i],X,Y,1);S+=cv2.remap(E[i],X,Y,1)*w;Q+=w
S/=np.maximum(Q,.2);S[yy>290]=((S+np.roll(S[:,::-1],1,1))/2)[yy>290]
S[:, np.abs(FI)>112]=1;S=cv2.GaussianBlur(S,(0,0),sigmaX=.7,sigmaY=2.2)

# a ponta da mecha que passa por tras do ombro acaba em bico: do queixo para baixo a janela do ombro abre aos poucos
q_ = np.clip((np.abs(FI)[None] - 76) / 3, 0, 1) * np.clip((90 + (np.arange(len(S)) - T0 - 620)[:, None] * .13 - np.abs(FI)[None]) / 3, 0, 1); S = np.where(q_ > 0, S * (1 - q_) - q_, S).astype(np.float32)

# GRAVA
ESC = .62; HW, HH, LIN = 420, 620, 46; mon = np.maximum.accumulate(tg); u8 = lambda q: q.clip(0, 255).astype(np.uint8)
def limpa(p):   # nas pontas o cabelo e so rosa e linha escura: o que o verde do fundo tingiu volta para a cor da ponta, com a mesma claridade
    p = p.astype(np.float32).copy(); r = p[620:]; a = np.maximum(r[..., 3], 1); c = r[..., :3] * 255 / a[..., None]; m = np.clip((c[..., 1] - c[..., 2] * .80 - 4) / 10, 0, 1) * np.clip((np.arange(len(r)) - 30) / 60, 0, 1)[:, None] * np.clip((150 - c[..., 1]) / 20, 0, 1); l = c @ np.float32([.11, .59, .3]); k = np.clip(l / 150, 0, 1)[..., None]; rosa = np.float32([48, 44, 72]) * (1 - k) + np.float32([150, 138, 222]) * k; r[..., :3] += (rosa * a[..., None] / 255 - r[..., :3]) * m[..., None]; return p
def folha(ps, col, esc): q = [cv2.resize(p.astype(np.float32), None, fx=esc, fy=esc, interpolation=cv2.INTER_AREA) for p in ps]; q += [np.zeros_like(q[0])] * (-len(q) % col); return np.vstack([np.hstack(q[j:j + col]) for j in range(0, len(q), col)])
def grava(n, ps, col, esc): q = folha(ps, col, esc); cv2.imwrite(str(O / n), u8(np.dstack([np.where(q[..., 3:] > 1, q[..., :3] * 255 / np.maximum(q[..., 3:], 1), 0), q[..., 3]])), [cv2.IMWRITE_WEBP_QUALITY, 84])
for q in range(12): grava(f'cabelo-{q:02d}.webp', [limpa(p) for p in CB[16 * q:16 * q + 16]], 4, ESC)
for q in range(2): grava(f'cabeca-{q}.webp', [p[:HH, (CW - HW) // 2:(CW + HW) // 2] for p in CA[60 * q:60 * q + 60]], 10, ESC)
SF = S * 127.5 + 127.5; cv2.imwrite(str(O / 'peruca.webp'), u8(np.hstack([SF[:, -120:], SF, SF[:, :120]])), [cv2.IMWRITE_WEBP_QUALITY, 100])   # de -300 a 300 graus; mais que o meio = cabelo
# O PASSO DO ROSTO COM O CABELO, perto da frente (dono 15:50: "o rosto dela e o cabelo meio que nao acompanham corretamente somente ali"): os olhos, o nariz e a boca de um lado, a franja do outro, seguidos de foto em foto com a mesma regua
def segue(fr, caixa, ordem, R):
    g = [cv2.cvtColor(fr[k], cv2.COLOR_BGR2GRAY) for k in ordem]; m = np.zeros_like(g[0]); x0, y0, x1, y1 = caixa; m[y0:y1, x0:x1] = 255; p = cv2.goodFeaturesToTrack(g[0], 60, .02, 9, mask=m); Q = [p[:, 0]]
    for u, v in zip(g, g[1:]): p = cv2.calcOpticalFlowPyrLK(u, v, p, None, winSize=(31, 31), maxLevel=4)[0]; Q.append(p[:, 0])
    Q = np.stack(Q); Q = Q[:, (np.abs(Q[..., 1] - Q[0, :, 1]) < 9).all(0), 0] - EIXO; f0 = np.arcsin(np.clip(Q[0] / R, -.95, .95)); return dict(zip(ordem, np.median(np.degrees(f0 - np.arcsin(np.clip(Q / R, -.98, .98))), 1)))
ROS, FRA = (225, 430, 500, 640), (280, 330, 440, 490); mc = {**segue(hq, ROS, list(range(22)), 158), **{k: v for k, v in segue(hq, ROS, [0] + list(range(NC - 1, 103, -1)), 158).items() if k}}; mw = {**segue(wq, FRA, list(range(17, 40)), 166), **segue(wq, FRA, list(range(NW - 1, 174, -1)), 166)}
dobra = lambda v: (v + 180) % 360 - 180; mede = lambda velho, m: np.array([(lambda o: o if k not in m else m[k] + (o - m[k]) * np.clip((abs(m[k]) - 18) / 20, 0, 1))(float(dobra(o_))) for k, o_ in enumerate(velho)])   # medido ate 18 graus; dali ate 38 volta aos poucos ao que ja estava aprovado
cab = mede(ang, mc); cab[NC - 1] = 999; pel = mede(mon, {**{k: 0. for k in range(17)}, **mw}); par = np.array([int(np.abs(np.where(cab > 500, 999, dobra(cab - v))).argmin()) for v in pel]); cab[NC - 1] = cab[NC - 2]
des = np.array([float(dobra(pel[k] - cab[par[k]])) for k in range(NW)]) * np.clip((38 - np.abs(pel)) / 14, 0, 1)   # o que falta entre duas fotos da cabeca (ate 2 graus)
print('rosto x cabelo, sobra em graus:', np.round(np.abs(des).max(), 2))
lin = np.linspace(0, H - 1, LIN).round().astype(int); J = lambda q, n=1: [round(float(v), n) for v in np.ravel(q)]
json.dump(dict(CW=CW, CH=CH, T0=T0, HW=HW, HH=HH, LIN=LIN, ang=J(mon, 2), par=[int(v) for v in par], des=J(des, 2), raio=J(R[lin][:, ::5] * 2), encosta=J(np.stack([np.stack([np.interp(yy[lin], hs, G[s_, c_, i]) * np.clip((yy[lin] - 235) / 45, 0, 1) * 2 for i in range(NW)]) for s_, c_ in ((1, 2), (1, 1), (1, 0), (0, 0), (0, 1), (0, 2))]))), open(O / 'cabelo.json', 'w'), separators=(',', ':'))
print({p.name: p.stat().st_size // 1024 for p in sorted(O.glob('*')) if p.name[:4] in ('cabe', 'peru')})
