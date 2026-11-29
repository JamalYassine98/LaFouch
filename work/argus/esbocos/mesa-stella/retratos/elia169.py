# Elia 16:9 para o vídeo: a imagem inteira (sem cortar o corpo) no fundo da sala; o recorte da Mesa = ELIA_CROP abaixo
from PIL import Image
import numpy as np
from rembg import remove, new_session
im=Image.open('/mnt/user-data/uploads/0c685566-image.jpg').convert('RGB').resize((1290,720),Image.LANCZOS).crop((5,0,1285,720))
cut=remove(im,session=new_session('isnet-general-use'),post_process_mask=True)
A=np.asarray(im).astype(float);a1=np.asarray(cut)[...,3]/255.
bgc=np.median(np.concatenate([A[:12,:12].reshape(-1,3),A[:12,-12:].reshape(-1,3)]),0)
d=np.sqrt(((A-bgc)**2).sum(-1));a=np.maximum(a1,np.clip((d-10)/45,0,1))[...,None]
S=720;W=1280;P=600
y,x=np.mgrid[0:S,0:W];cy=(S-P)+P*0.38;r=np.clip(np.sqrt((x-W/2)**2+(y-cy)**2)/(P*0.75),0,1)
bg=(np.array([46,51,58])*(1-r[...,None])+np.array([16,18,21])*r[...,None])
out=A*a+bg*(1-a)
Image.fromarray(out.clip(0,255).astype('uint8')).save('elia169.jpg',quality=94)
print('ELIA_CROP', [int(455*0.9375-5),int(140*0.9375),int(1035*0.9375-5),int(720*0.9375)])
