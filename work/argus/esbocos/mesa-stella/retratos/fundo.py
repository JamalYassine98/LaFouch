from PIL import Image, ImageDraw, ImageFilter
from rembg import remove, new_session
import numpy as np
U='/mnt/user-data/uploads/'
src={
 'argus':('/tmp/argus_mix_full.jpg',(408,25,968,585)),
 'titan':(U+'8853fd3a-image.jpg',(10,0,395,385)),
 'semp':(U+'7172e02f-image.jpg',(495,0,880,385)),
 'elia':(U+'0bd75cf2-image.jpg',(250,0,1018,768)),
 'lulinet':(U+'8d5f2f2d-image.jpg',(120,10,650,540)),
 'laulinet':(U+'8d5f2f2d-image.jpg',(770,10,1300,540)),
}
S=512
def fundo():
    y,x=np.mgrid[0:S,0:S]; r=np.sqrt((x-S*0.5)**2+(y-S*0.38)**2)/(S*0.75); r=np.clip(r,0,1)
    c0=np.array([46,51,58]); c1=np.array([16,18,21])
    a=(c0*(1-r[...,None])+c1*r[...,None]).astype('uint8'); return Image.fromarray(a)
ses=new_session('isnet-general-use')
for k,(p,b) in src.items():
    im=Image.open(p).convert('RGB').crop(b).resize((S,S),Image.LANCZOS)
    cut=remove(im,session=ses,post_process_mask=True)
    cut.save(k+'_cut.png')
    bg=fundo(); bg.paste(cut,(0,0),cut); bg.save(k+'.jpg',quality=93)
    print(k)
