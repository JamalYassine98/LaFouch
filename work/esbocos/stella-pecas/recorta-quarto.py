"""O QUARTO DA STELLA EM PECAS (dono 22/12 03:16: "fazer primeiro o ambiente inteiro montavel, por que assim ela mesma nao deforma"). O Flow pintou o
mesmo quarto tirando uns moveis de cada vez; a peca e o que mudou entre duas pinturas, e atras dela fica pintura de verdade.
python3 recorta-quarto.py  ->  desenhos/quarto/pecas.npz"""
import cv2,numpy as np
from comum import *
D='desenhos/quarto/'; le=lambda n:cv2.imread(n).astype(f32)
O=le('desenhos/quarto-inteiro.png'); SM,SD,SC,NO=[le(D+n+'.png') for n in('sem-moveis','sem-mesa','sem-cadeira','noite')]; H,W=O.shape[:2]; yy,xx=np.mgrid[0:H,0:W]
def pol(*P):
    m=np.zeros((H,W),np.uint8)
    for p in P: cv2.fillPoly(m,[np.int32(p)],1)
    return m
cx=lambda a,b,c,d:pol([(a,b),(c,b),(c,d),(a,d)])
dif=lambda a,b:bl(np.abs(a-b),.7).max(2)
def cheia(m,n=3): return cv2.morphologyEx(cv2.morphologyEx(m.astype(np.uint8),cv2.MORPH_CLOSE,k(n)),cv2.MORPH_OPEN,k(1))
def tampa(m):   # sem buracos
    c,_=cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); return cv2.drawContours(np.zeros_like(m),[q for q in c if cv2.contourArea(q)>25],-1,1,-1)
def borda(img,p,b=4):   # o contorno a mao, acertado pela cor numa faixa estreita
    de,fo=cv2.erode(p,k(b)),cv2.dilate(p,k(2)); m=np.full(p.shape,cv2.GC_BGD,np.uint8); m[fo>0]=cv2.GC_PR_BGD; m[p>0]=cv2.GC_PR_FGD; m[de>0]=cv2.GC_FGD
    x,y,w,h=cv2.boundingRect(fo); s=(slice(max(0,y-12),y+h+12),slice(max(0,x-12),x+w+12)); q=m[s].copy(); cv2.grabCut(img[s].clip(0,255).astype(np.uint8),q,None,np.zeros((1,65)),np.zeros((1,65)),4,cv2.GC_INIT_WITH_MASK); r=np.zeros_like(p); r[s]=((q==1)|(q==3)); return np.maximum(cv2.morphologyEx(r,cv2.MORPH_OPEN,k(1)),de)
PEC={}
def peca(n,com,sem,m,sombra=None):
    """guarda a cor, o recorte e a sombra que ela faz (quanto escurece o que esta em volta)"""
    a=bl(m.astype(f32),.7); s=np.ones((H,W,3),f32)
    if sombra is not None:
        q=((com+6)/(sem+6)).clip(.12,1.25); d=cv2.dilate(m,k(3)); w=(d==0).astype(f32); q=bl(q*w[...,None],3)/np.maximum(bl(w,3),1e-3)[...,None]; q[bl(w,3)<.02]=.6; s=1+(q-1)*bl(sombra.astype(f32),7)[...,None]
    t=np.maximum(a>.004,np.abs(s-1).max(2)>.02).astype(np.uint8); x,y,w,h=cv2.boundingRect(t); c=(slice(y,y+h),slice(x,x+w)); PEC[n]=dict(x=x,y=y,cor=com[c].clip(0,255).astype(np.uint8),a=a[c],s=s[c].astype(np.float16))
# --- o fundo: sem nenhum movel solto
dm=dif(O,SM); zona=bl(cx(560,560,1180,902).astype(f32),9)[...,None]*(1-bl(cx(0,560,600,902).astype(f32),9)[...,None]); FUNDO=SM*(1-zona)+SD*zona
# --- a cama, as plantas e o que mora na estante
cama=borda(O,pol([(126,657),(144,655),(165,715),(246,712),(250,690),(300,677),(362,648),(484,628),(481,600),(497,597),(578,686),(585,794),(570,797),(562,778),(190,901),(160,901),(133,792),(131,776),(140,770)])); peca('cama',O,SM,cama,cx(120,560,640,902))
hs=cv2.cvtColor(O.clip(0,255).astype(np.uint8),cv2.COLOR_BGR2HSV); vd=(hs[...,0]>28)&(hs[...,0]<92)&(hs[...,1]>55)&(dm>9)
folhas=cheia(vd&(cx(1016,294,1182,486)>0),2); vaso=pol([(1058,470),(1066,461),(1092,457),(1120,460),(1129,472),(1124,515),(1112,533),(1092,538),(1072,532),(1062,512)]); pl=tampa(cv2.dilate(np.maximum(folhas,((dm>12)&(cx(1066,360,1124,470)>0)).astype(np.uint8)),k(1))); peca('planta',O,SM,np.maximum(pl,vaso),cx(1010,290,1215,600))
fina=cheia((dm>11)&(cx(1134,404,1520,716)>0),2)
G={'livros-de-pe':[(1176,470),(1192,428),(1222,406),(1300,436),(1300,490),(1310,506),(1283,520)],'pilha-verde':[(1350,556),(1354,543),(1378,512),(1434,532),(1438,545),(1436,560),(1412,580)],'caixa':[(1371,660),(1372,630),(1390,610),(1452,640),(1446,668),(1440,708)],'pilha-vermelha':[(1220,602),(1230,560),(1250,546),(1315,574),(1312,604),(1288,626)],
 'livros-direita':[(1293,630),(1318,574),(1338,572),(1408,602),(1396,628),(1372,632),(1371,664)],'livros-esquerda':[(1150,560),(1155,490),(1200,500),(1252,524),(1250,552),(1230,562),(1222,602)]}
for n,p in G.items(): peca(n,O,SM,tampa(cheia((dm>10)&(pol(p)>0),4)),None)
peca('plantinha',O,SM,tampa(cv2.dilate(cheia((dm>13)&(pol([(1436,556),(1434,530),(1460,506),(1482,510),(1498,540),(1488,592),(1462,599),(1444,590)])>0),3),k(1))),cx(1425,500,1545,625))
# --- a mesa, a cadeira e o que fica em cima dela
mesa=borda(SC,pol([(706,690),(714,681),(957,592),(972,594),(1094,674),(1099,684),(1098,702),(1090,712),(1088,732),(840,838),(822,822),(712,712)],[(708,700),(721,712),(733,892),(748,902),(722,902),(715,890)],[(820,812),(841,812),(839,902),(821,902)],[(1075,722),(1092,712),(1078,878),(1068,883),(953,790),(956,780),(972,782),(1064,866)]),3); mesa=cv2.dilate(mesa,k(1)); mesa[848:,745:818]=0
S1=SC.copy(); cad=pol([(770,699),(768,692),(840,667),(893,643),(900,644),(964,690),(960,697),(905,717),(840,758),(828,754)]); cad=cv2.dilate(borda(SC,cad,3),k(2))
tm=pol([(716,690),(960,598),(1090,684),(826,802)]); z=(cv2.dilate(cad,k(15))>0)&(cv2.erode(tm,k(3))>0); q=(tm>0)&~z; A_=np.stack([np.ones(q.sum()),xx[q]/900,yy[q]/700,(xx[q]/900)**2,(yy[q]/700)**2,xx[q]*yy[q]/630000.],1); A2=np.stack([np.ones(z.sum()),xx[z]/900,yy[z]/700,(xx[z]/900)**2,(yy[z]/700)**2,xx[z]*yy[z]/630000.],1)
u8=S1.clip(0,255).astype(np.uint8); sem=cv2.inpaint(u8,z.astype(np.uint8),9,cv2.INPAINT_TELEA).astype(f32); cf=np.linalg.lstsq(A_,S1[q],rcond=None)[0]; plano=sem.copy(); plano[z]=A2@cf; w=np.clip(cv2.distanceTransform(z.astype(np.uint8),cv2.DIST_L2,5)/9,0,1)[...,None]; w=bl(w.repeat(3,2),3)*(z[...,None]); ruido=np.random.RandomState(1).normal(0,1.6,(H,W,1)).astype(f32); S1=np.where(z[...,None],bl(sem,3)*(1-w)+plano*w+bl(ruido,.6)[...,None],S1)   # o tampo embaixo do caderno
peca('mesa',S1,SD,mesa,cx(600,560,1180,902)); peca('caderno',SC,S1,cad,(cv2.dilate(cad,k(9))>0))
cadeira=borda(O,pol([(1000,796),(1016,768),(1118,713),(1128,717),(1126,735),(1100,856),(1084,872),(1000,902),(984,902),(886,858),(884,846),(892,836),(985,790)],[(886,858),(902,866),(894,902),(882,902)],[(1074,872),(1090,866),(1097,902),(1083,902)]),3); peca('cadeira',O,SC,cadeira,cx(860,700,1190,902))
LC,CV=le(D+'lapis-na-mesa.png'),le(D+'copo-vazio.png'); dl=dif(LC,SC); peca('lapis',LC,SC,tampa(cheia((dl>14)&(cx(872,706,970,762)>0),2)),cx(868,704,974,766)); dc=dif(CV,O); peca('copo',CV,O,tampa(cheia((dc>14)&(cx(924,570,980,636)>0),3))&pol([(929.6,587),(933,579),(945,574.6),(958,574.6),(970,579),(973.6,587),(973.6,612),(968,624.5),(957,632),(946,632),(935,624.5),(929.6,612)]),cx(890,600,990,650))
# --- ela sentada: a saia, as pernas e a cadeira que ficam paradas; o caderno com a pagina da direita ainda limpa
E=le('desenhos/anotando-sem-mao.png'); de=dif(E,SC); par=cheia((de>13)&(pol([(860,822),(905,766),(1010,752),(1010,902),(860,902)])>0),4); par=tampa(np.maximum(par,cadeira)); par[900:]=np.maximum(par[899],par[900:]); peca('sentada',E,SC,par,cx(850,690,1190,902))
pg=bl(cv2.erode(pol([(841,669),(893,644),(957,690),(903,716)]),k(2)).astype(f32)*(cv2.dilate((de>30).astype(np.uint8),k(3))==0),1.)[...,None]; q=PEC['caderno']; c=(slice(q['y'],q['y']+q['a'].shape[0]),slice(q['x'],q['x']+q['a'].shape[1])); q['cor']=(q['cor']*(1-pg[c])+E[c]*pg[c]).clip(0,255).astype(np.uint8)
r=((NO+4)/(O+4)).clip(.1,2.5); NOITE=cv2.resize(bl(r,1.5),(W//2,H//2),interpolation=cv2.INTER_AREA).astype(np.float16)   # a luz tambem e peca: o quanto cada ponto muda sem a janela
np.savez_compressed(D+'pecas.npz',fundo=FUNDO.clip(0,255).astype(np.uint8),noite=NOITE,nomes=list(PEC),**{f'{n}.{c}':v for n,p in PEC.items() for c,v in p.items()}); print({n:(p['x'],p['y'],p['a'].shape,round(float(p['a'].sum()))) for n,p in PEC.items()})
