from PIL import Image
import numpy as np
exec(open('fundo.py').read().split('ses=')[0])
for k,(p,b) in src.items():
    im=np.asarray(Image.open(p).convert('RGB').crop(b).resize((S,S),Image.LANCZOS)).astype(float)
    a1=np.asarray(Image.open(k+'_cut.png'))[...,3]/255.
    cs=np.concatenate([im[:12,:12].reshape(-1,3),im[:12,-12:].reshape(-1,3)])
    bgc=np.median(cs,0)
    d=np.sqrt(((im-bgc)**2).sum(-1))
    a2=np.clip((d-10)/45,0,1)
    a=np.maximum(a1,a2)[...,None]
    bg=np.asarray(fundo()).astype(float)
    out=im*a+bg*(1-a)
    Image.fromarray(out.clip(0,255).astype('uint8')).save(k+'.jpg',quality=93)
    print(k,bgc)
