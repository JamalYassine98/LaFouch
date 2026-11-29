from PIL import Image
import numpy as np
from rembg import remove, new_session
src=open('fundo.py').read()
exec(src[src.index('S=512'):src.index('ses=')])
im=Image.open('/mnt/user-data/uploads/0c685566-image.jpg').convert('RGB')
sq=im.crop((455,140,1035,720)).resize((S,S),Image.LANCZOS)
cut=remove(sq,session=new_session('isnet-general-use'),post_process_mask=True)
A=np.asarray(sq).astype(float);a1=np.asarray(cut)[...,3]/255.
bgc=np.median(np.concatenate([A[:12,:12].reshape(-1,3),A[:12,-12:].reshape(-1,3)]),0)
d=np.sqrt(((A-bgc)**2).sum(-1));a=np.maximum(a1,np.clip((d-10)/45,0,1))[...,None]
out=A*a+np.asarray(fundo()).astype(float)*(1-a)
Image.fromarray(out.clip(0,255).astype('uint8')).save('elia.jpg',quality=93)
