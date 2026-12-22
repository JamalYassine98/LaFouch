"""O CORPO DE CADA COISA DO QUARTO (dono 22/12 06:35: "pegue todos os elementos que o ambiente dela tem, e tudo precisa ter hitbox").
UM lugar so: quem precisa saber se algo encosta pergunta aqui. As medidas sao pontos do quarto (1600 x 900), tiradas da pintura.
   python3 corpos.py saida.jpg      desenha o mapa por cima do quarto
tipo: 'plano' (chao, parede, tapete: recebe, nao empurra) - 'caixa' (o de cima e o de baixo) - 'roda' (vaso, copo) - 'mole' (cede: cobertor, folhas, cabelo)
pisa: o pedaco de chao que a coisa ocupa; por ali ela nao anda"""
import numpy as np,cv2,math
COPO=np.array([-98,30]); BOCA=np.array([951.7,586.3])+COPO   # o copo dentro da mesa, e a boca dele
CHAO=[(215,765),(1060,483),(1600,706),(1600,900),(150,900)]
CORPOS={   # nome: (tipo, contorno a vista, o que segura, pisa)
 'chão':('plano',CHAO,None,None),
 'parede do quadro':('plano',[(85,0),(1050,0),(1060,483),(215,765)],None,None), 'parede da janela':('plano',[(1050,0),(1600,0),(1600,706),(1060,483)],None,None), 'parede da cama':('plano',[(0,0),(85,0),(215,765),(150,900),(0,900)],None,None),
 'quadro':('plano',[(235,150),(945,67),(935,410),(312,584)],'parede do quadro',None), 'janela':('plano',[(1385,0),(1540,0),(1562,90),(1480,503),(1270,412),(1320,60)],'parede da janela',None),
 'tapete':('plano',[(512,872),(840,722),(1120,745),(1318,884),(1306,900),(520,900)],'chão',None),
 'cama':('caixa',[(125,660),(143,655),(165,712),(482,628),(482,602),(496,600),(574,686),(583,790),(566,795),(556,768),(200,878),(212,900),(160,900)],'chão',[(170,790),(505,690),(582,795),(190,915)]),
 'travesseiro':('mole',[(159,716),(246,712),(262,762),(272,801),(205,820),(170,817)],'cama',None),
 'cobertor':('mole',[(245,698),(295,678),(400,645),(478,628),(500,640),(563,752),(470,800),(371,830),(362,846),(322,852),(300,790)],'cama',None),
 'mesa':('caixa',[(706,692),(995,579),(1099,684),(1099,706),(832,836),(834,900),(816,900),(816,832),(727,745),(738,900),(718,900),(709,712)],'chão',[(735,900),(1000,772),(1090,872),(830,1010)]),
 'cadeira':('caixa',[(1022,765),(1118,714),(1127,720),(1100,852),(1090,900),(988,900)],'chão',[(890,905),(985,850),(1088,900),(990,960)]),
 'estante':('caixa',[(1146,466),(1172,450),(1530,594),(1512,692),(1443,734),(1133,560)],'chão',[(1133,560),(1168,540),(1515,690),(1443,734)]),
 'caderno':('caixa',[(770,701),(838,662),(900,642),(968,691),(836,756)],'mesa',None),
 'copo':('roda',(*BOCA,18.6,8.6,BOCA[1]+34,17.),'mesa',None),
 'vaso':('roda',(1091,473,35,14,526,25.),'chão',[(1064,527),(1093,514),(1122,527),(1093,541)]),
}
DA_PINTURA={'planta':('folhas','mole','vaso'),'livros-esquerda':('livros','caixa','estante'),'pilha-vermelha':('livros','caixa','estante'),'livros-direita':('livros','caixa','estante'),'caixa':('caixa','caixa','estante'),'livros-de-pe':('livros','caixa','estante'),'pilha-verde':('livros','caixa','estante'),'plantinha':('plantinha','mole','estante')}   # o contorno e o da propria peca do quarto
# ela: cada parte e uma capsula entre duas juntas (x,y,x,y,raio); as que tem osso andam com ele
ELA={'cabeça':(984,588,984,600,58),'tronco':(985,700,1002,775,44),'braço esquerdo':(962,700,905,748,22),'antebraço esquerdo':(905,748,918,700,15),'braço direito':(960,690,938,674,11),'mão direita':(928,668,896,658,10),'saia':(945,835,985,850,38)}
def de_pintura(n):
    import quarto as QT
    p=QT.P[n]; m=(p['a']>.5).astype(np.uint8); m=m if n!='planta' else np.where(np.arange(m.shape[0])[:,None]+p['y']<468,m,0).astype(np.uint8); L=[c for c in cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)[0] if cv2.contourArea(c)>60]
    return [cv2.approxPolyDP(c,1.6,True)[:,0]+[p['x']-2,p['y']] for c in L]
OCUPA=[np.float32(c[3]) for c in CORPOS.values() if c[3]]
def pode_pisar(x,y,raio=20.):   # o pe dela cabe aqui? (dentro do chao e longe de tudo o que esta no chao; longe da camera, menor)
    r=raio*(.55+.45*(y-483)/417); return cv2.pointPolygonTest(np.float32(CHAO),(float(x),float(y)),True)>=r*.6 and all(cv2.pointPolygonTest(o,(float(x),float(y)),True)<=-r for o in OCUPA)
COR={'plano':(200,170,90),'caixa':(70,170,255),'roda':(90,220,120),'mole':(210,130,240),'ela':(120,120,255)}
if __name__=='__main__':
    import sys; from PIL import Image,ImageDraw,ImageFont
    f=cv2.imread('/tmp/s3/m/sala.png').astype(np.float32); K=2; f=cv2.resize(f,None,fx=K,fy=K,interpolation=cv2.INTER_CUBIC); ROT=[]; limpo=f.copy(); visto=np.zeros(f.shape[:2],np.uint8)
    def pinta(P,cor,a=.26,g=2,tapa=True):   # o que esta na frente tapa a linha do que esta atras
        m=np.zeros(f.shape[:2],np.uint8); P=[np.int32(np.array(q)*K) for q in P]; cv2.fillPoly(m,P,255)
        if tapa: f[m>0]=limpo[m>0]; visto[m>0]=255
        q=(m/255.*a)[...,None]; f[:]=f*(1-q)+np.array(cor)*q; cv2.polylines(f,P,True,cor,g*K//2+1,cv2.LINE_AA)
    chao=f.copy()
    for n,(tp,c,_,_) in CORPOS.items():
        if tp=='roda': x,y,rx,ry,yb,rb=c; e=lambda y,rx,ry,a,b:[(x+rx*math.cos(q),y+ry*math.sin(q)) for q in np.linspace(a,b,24)]; P=e(y,rx,ry,math.pi,2*math.pi)+e(yb,rb,ry*rb/rx,0,math.pi); pinta([P],COR[tp]); pinta([e(y,rx,ry,0,2*math.pi)],COR[tp],.12,tapa=False)
        else: P=c; pinta([P],COR[tp],.10 if tp=='plano' else .24,tapa=tp!='plano')
        ROT.append((n,np.mean(P,0),COR[tp]))
    for n,(r,tp,_) in DA_PINTURA.items():
        P=de_pintura(n); pinta(P,COR[tp],.24)
        ROT.append((r,np.concatenate(P).mean(0),COR[tp]))
    for n,(x0,y0,x1,y1,r) in ELA.items():
        an=math.atan2(y1-y0,x1-x0); P=[(x1+r*math.cos(q),y1+r*math.sin(q)) for q in np.linspace(an-math.pi/2,an+math.pi/2,16)]+[(x0+r*math.cos(q),y0+r*math.sin(q)) for q in np.linspace(an+math.pi/2,an+1.5*math.pi,16)]; pinta([P],COR['ela'],.22)
    ROT.append(('Stella',(985,640),COR['ela']))
    fixo={'chão':(640,730),'parede do quadro':(640,30),'parede da janela':(1190,150),'parede da cama':(72,420),'quadro':(600,330),'janela':(1420,250),'tapete':(610,850),'cama':(545,820),'cobertor':(430,730),'travesseiro':(214,765),'mesa':(770,735),'cadeira':(1050,825),'estante':(1300,690),'caderno':(835,705),'copo':(853,640),'vaso':(1092,505)}
    im=Image.fromarray(f.clip(0,255).astype(np.uint8)[...,::-1]); d=ImageDraw.Draw(im); F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',13*K)
    for n,p,c in ROT:
        x,y=fixo.get(n,p); d.text((x*K,y*K),n,font=F,anchor='mm',fill='white',stroke_width=3*K//2,stroke_fill=(10,14,26))
    im.save(sys.argv[1],quality=92)
    g=np.zeros((900,1600),np.uint8); ela_=np.zeros_like(visto); [cv2.fillPoly(ela_,[np.int32(np.array(q)*K)],255) for q in([(925,600),(945,545),(985,527),(1030,545),(1048,600),(1078,680),(1060,745),(1020,900),(880,900),(865,825),(935,790),(876,760),(925,690)],)]
    for y in range(480,900,4):
        for x in range(0,1600,4):
            if pode_pisar(x,y): g[y:y+4,x:x+4]=255
    q=cv2.resize(cv2.GaussianBlur(g,(0,0),3),None,fx=K,fy=K)[...,None]/255.*.42*(1-cv2.GaussianBlur(np.maximum(visto,ela_),(0,0),1.2)[...,None]/255.); cv2.imwrite(sys.argv[1].replace('.jpg','-chao.jpg'),(chao*(1-q)+np.array((110,230,130))*q).clip(0,255).astype(np.uint8))
