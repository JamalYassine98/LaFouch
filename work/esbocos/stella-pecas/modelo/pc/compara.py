# lado a lado: a regua (Flow) e os desenhos do PC. uso: compara.py saida.jpg colunas "nome=arquivo" ...
import cv2,sys,numpy as np
L=640; o=[]
for a in sys.argv[3:]:
    n,f=a.split('=',1); i=cv2.imread(f); h=i.shape[0]
    if 'pescoco' in f: s=h/1444; i=i[int(60*s):int(1084*s),int(210*s):int(1234*s)]
    t=np.full((46,L,3),255,np.uint8); cv2.putText(t,n,(12,32),cv2.FONT_HERSHEY_DUPLEX,.8,(60,30,50),1,cv2.LINE_AA); o.append(np.vstack([t,cv2.resize(i,(L,L),interpolation=cv2.INTER_AREA)]))
c=int(sys.argv[2]); o+=[np.full_like(o[0],255)]*(-len(o)%c)
cv2.imwrite(sys.argv[1],np.vstack([np.hstack(o[k:k+c]) for k in range(0,len(o),c)]),[1,92])
