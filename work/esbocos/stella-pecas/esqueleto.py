"""O ESQUELETO DELA (dono 22/12 04:03-04:06: "ter medidas exatas de cada coisa, permitindo ter precisao perfeita na hora de animar"; "analizar as articulacoes do
corpo dela"; "uma que ja esta no angulo perfeito a que olha para as estrelas"; "pega do google flow o esqueleto dela"). As juntas sao as que o Flow marcou por cima
da pintura original da janela (desenhos/corpo/esqueleto-na-janela.png), ate as que a roupa e o cabelo escondem; conferidas com a pintura. E a REGUA UNICA: toda
cena tira daqui o tamanho dos ossos e o quanto cada junta dobra.   python3 esqueleto.py saida.jpg  ->  o mapa"""
import numpy as np,math
# em pontos do quarto (1604x902); _e e _d = a esquerda e a direita DELA; o topo e o da pintura
JUNTAS={'topo':(1330.,259.5),'nuca':(1325.6,328.4),'pescoco':(1320.6,350.7),'cintura':(1313.,418.),'bacia':(1305.9,449.9),'ombro_e':(1291.3,355.),'cotovelo_e':(1277.3,409.),'punho_e':(1303.1,433.6),
 'ombro_d':(1353.7,364.8),'cotovelo_d':(1364.1,426.),'punho_d':(1391.7,462.8),'mao_d':(1414.7,463.7),'quadril_e':(1278.2,466.5),'joelho_e':(1269.5,559.2),'tornozelo_e':(1254.4,644.8),'pe_e':(1270.,651.9),
 'quadril_d':(1324.9,479.6),'joelho_d':(1298.1,572.),'tornozelo_d':(1277.1,662.4),'pe_d':(1299.3,665.7)}
CABECA=79.   # a largura do cabelo nesta pintura: por ela se acha o tamanho dela em qualquer cena
OSSOS={'cabeca':('topo','nuca'),'costas':('pescoco','bacia'),'ombros':('ombro_e','ombro_d'),'braco':('ombro_d','cotovelo_d'),'antebraco':('cotovelo_d','punho_d'),'coxa':('quadril_d','joelho_d'),'canela':('joelho_d','tornozelo_d')}
MAO=.41   # a mao aberta, medida na mao que o Flow pintou (na janela ela esta de lado, encurtada)
DOBRA={'pescoco':(-60,60),'ombro':(-60,170),'cotovelo':(0,145),'punho':(-65,65),'cintura':(-30,80),'quadril':(-20,120),'joelho':(0,140),'tornozelo':(-20,45)}   # graus que uma pessoa dobra
# a mao, junta por junta, na mao aberta que o Flow pintou e marcou (desenhos/mao/aberta.png e esqueleto-da-mao.jpg): da palma para a ponta
MAO_JUNTAS={'punho':[(796,547)],'polegar':[(589,622),(485,620),(422,611)],'indicador':[(528,493),(403,455),(331,439),(287,428)],'medio':[(559,434),(431,377),(346,353),(304,340)],'anelar':[(600,401),(484,341),(410,322),(368,312)],'minimo':[(637,384),(566,325),(521,304),(489,291)]}
osso=lambda n,cabeca=CABECA: (MAO*cabeca if n=='mao' else math.dist(*[JUNTAS[j] for j in OSSOS[n]])*cabeca/CABECA)   # o osso no tamanho da cena
LIGA=[('topo','nuca'),('nuca','pescoco'),('pescoco','cintura'),('cintura','bacia'),('pescoco','ombro_e'),('pescoco','ombro_d'),('bacia','quadril_e'),('bacia','quadril_d'),('punho_d','mao_d')]+[(x+s,y+s) for s in('_e','_d') for x,y in(('ombro','cotovelo'),('cotovelo','punho'),('quadril','joelho'),('joelho','tornozelo'),('tornozelo','pe'))]
def dobra(a,b,l1,l2,lado=1):
    """onde fica a junta do meio (o cotovelo, o joelho) entre a e b, sem esticar os ossos; longe demais, o membro fica reto"""
    a,b=np.array(a,float),np.array(b,float); r=np.hypot(*(b-a)); d=min(max(r,abs(l1-l2)+1e-3),l1+l2-1e-3); u=(b-a)/max(r,1e-6); x=(l1*l1-l2*l2+d*d)/(2*d); return a+u*x+np.array([-u[1],u[0]])*math.sqrt(max(l1*l1-x*x,0))*lado
def mapa(saida):
    import cv2
    from PIL import Image,ImageDraw,ImageFont
    x0,y0,x1,y1=1175,235,1455,695; E=3.2; a=cv2.imread('desenhos/original-sem-aro.png')[y0:y1,x0:x1]; b=cv2.resize(a,None,fx=E,fy=E,interpolation=cv2.INTER_CUBIC).astype(np.float32)*.72; mg=285; im=np.full((b.shape[0],b.shape[1]+2*mg,3),(38,28,22),np.uint8); im[:,mg:mg+b.shape[1]]=b
    P=lambda j:(int((JUNTAS[j][0]-x0)*E+mg),int((JUNTAS[j][1]-y0)*E)); tapa={'cotovelo_e','punho_e'}
    for x,y in LIGA: cv2.line(im,P(x),P(y),(20,20,20),9,cv2.LINE_AA); cv2.line(im,P(x),P(y),(255,225,120),4,cv2.LINE_AA)
    for j in JUNTAS: cv2.circle(im,P(j),12,(255,255,255),-1,cv2.LINE_AA); cv2.circle(im,P(j),9,(150,70,240),-1,cv2.LINE_AA)
    pi=Image.fromarray(im[...,::-1]); d=ImageDraw.Draw(pi); F=lambda s:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',s); R=mg+b.shape[1]
    for j,yy,t,s,dir_ in(('nuca',300,'Pescoço','vira 60° de cada lado',0),('ombro_e',395,'Ombro','levanta até 170°',0),('cotovelo_e',556,'Cotovelo','escondido na frente',0),('quadril_e',740,'Quadril','dobra até 120°',0),('joelho_e',1037,'Joelho','dobra até 140°',0),('tornozelo_e',1311,'Tornozelo','dobra até 45°',0),('cotovelo_d',611,'Cotovelo','dobra até 145°',1),('punho_d',729,'Punho','65° para cada lado',1)):
        x,y=P(j); X=mg-14 if not dir_ else R+14; d.line([(X+(4 if not dir_ else -4),yy),(x+(-14 if not dir_ else 14),y)],fill=(240,90,150),width=2); d.text((X,yy-14),t,font=F(24),fill=(255,255,255),anchor='rm' if not dir_ else 'lm'); d.text((X,yy+14),s,font=F(17),fill=(205,200,196),anchor='rm' if not dir_ else 'lm')
    y=880; d.text((R+14,y),'Medidas',font=F(24),fill=(255,255,255),anchor='lm'); d.text((R+14,y+30),'(1 = largura da cabeça)',font=F(17),fill=(205,200,196),anchor='lm')
    for i,(n,t) in enumerate((('costas','Costas'),('ombros','Ombros'),('braco','Braço'),('antebraco','Antebraço'),('mao','Mão'),('coxa','Coxa'),('canela','Canela'))): d.text((R+14,y+76+i*38),t,font=F(20),fill=(235,232,230),anchor='lm'); d.text((R+mg-24,y+76+i*38),f'{osso(n,1.):.2f}'.replace('.',','),font=F(20),fill=(255,170,205),anchor='rm')
    pi.save(saida,quality=93)
if __name__=='__main__':
    import sys; print({n:round(osso(n,1.),2) for n in(*OSSOS,'mao')},'| na mesa:',{n:round(osso(n,124.)) for n in('braco','antebraco','mao')}); mapa(sys.argv[1])
