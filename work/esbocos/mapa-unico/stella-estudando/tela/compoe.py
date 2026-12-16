# Monta as imagens Hoje × Proposta e o filme do esboço "A Stella agora" a partir das fotos do filma.py
import cv2, numpy as np, subprocess, os
from PIL import Image, ImageDraw, ImageFont
fn='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
F=ImageFont.truetype(fn,26); f2=ImageFont.truetype(fn.replace('-Bold',''),20)
def faixa(w,t,sub=''):
    im=Image.new('RGB',(w,64),(17,20,26)); d=ImageDraw.Draw(im); d.text((16,8),t,font=F,fill=(235,235,240))
    if sub: d.text((16+(d.textlength(t,font=F)+14 if t else 0),14),sub,font=f2,fill=(150,156,170))
    return cv2.cvtColor(np.array(im),cv2.COLOR_RGB2BGR)
def col(img,t,sub=''): return np.vstack([faixa(img.shape[1],t,sub),img])
sep=lambda h:np.full((h,12,3),(26,20,17),np.uint8)
r=lambda p:cv2.imread(p)
hoje=r('f_hoje/hoje-central-pendencias.jpg'); H=hoje.shape[0]+64
cv2.imwrite('central-stella-hoje-x-proposta.jpg',np.hstack([col(hoje,'Hoje','abre em Pendências'),sep(H),col(r('f_hoje/hoje-central-maquinas.jpg'),'Hoje','a parte Máquinas'),sep(H),col(r('f_foto/aula-certo.jpg'),'Proposta','tela única'),sep(H),col(r('f_foto/aula-certo-baixo.jpg'),'Proposta','rolando para baixo')]),[cv2.IMWRITE_JPEG_QUALITY,88])
cv2.imwrite('central-stella-momentos.jpg',np.hstack([col(r('f_foto/aula-pergunta.jpg'),'Proposta','a pergunta chegou'),sep(H),col(r('f_foto/aula-correcao.jpg'),'','ela errou: o certo em verde'),sep(H),col(r('f_foto/livre-rezando.jpg'),'','tempo livre'),sep(H),col(r('f_foto/dormindo.jpg'),'','PC desligado')]),[cv2.IMWRITE_JPEG_QUALITY,88])
esq=col(hoje,'Hoje','abre em Pendências'); fa=faixa(hoje.shape[1],'Proposta','tela única da Stella')
W=esq.shape[1]*2+12; W+=W%2; Hh=H+H%2
p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s','%dx%d'%(W,Hh),'-r','24','-i','-','-c:v','libx264','-crf','21','-preset','veryfast','-pix_fmt','yuv420p','-movflags','+faststart','central-stella-hoje-x-proposta.mp4'],stdin=subprocess.PIPE)
n=len(os.listdir('f_film'))
for k in range(n):
    fr=np.hstack([esq,sep(H),np.vstack([fa,r('f_film/q%04d.jpg'%k)])])
    out=np.zeros((Hh,W,3),np.uint8); out[:fr.shape[0],:fr.shape[1]]=fr; p.stdin.write(out.tobytes())
p.stdin.close(); p.wait(); print(n,W,Hh)
