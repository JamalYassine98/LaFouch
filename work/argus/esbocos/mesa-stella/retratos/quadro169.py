# Põe o retrato (512) num quadro 16:9 com o mesmo fundo, com folga em cima, para o vídeo do Flow não cortar.
import sys
from PIL import Image
import numpy as np
k=sys.argv[1];S=720;W=1280;P=600
y,x=np.mgrid[0:S,0:W];cy=(S-P)+P*0.38;r=np.clip(np.sqrt((x-W/2)**2+(y-cy)**2)/(P*0.75),0,1)
c0=np.array([46,51,58]);c1=np.array([16,18,21])
bg=Image.fromarray((c0*(1-r[...,None])+c1*r[...,None]).astype('uint8'))
sq=Image.open('work/argus/esbocos/mesa-stella/retratos/512/%s.jpg'%k).resize((P,P),Image.LANCZOS)
bg.paste(sq,((W-P)//2,S-P));bg.save('work/argus/esbocos/mesa-stella/retratos/169/%s.jpg'%k,quality=94)
