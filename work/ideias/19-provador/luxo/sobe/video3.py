# IDEIAS 19 · navegação EDITORIAL (dono 30/11 01:38–01:45): a página atual se apaga e a nova acende no lugar em três tempos
# (foto subindo 8 px · nome e preço · o resto); voltar = o inverso, mesmo tempo e mesma curva → ../esboco-B2-navegacao-editorial.mp4
import os,subprocess; from PIL import Image, ImageDraw
AQ=os.path.dirname(os.path.abspath(__file__)); D='/tmp/edi'; os.makedirs(D,exist_ok=True)
for f in os.listdir(D): os.remove(os.path.join(D,f))
def bz(x1,y1,x2,y2):
  def f(x):
    lo,hi=0.,1.
    for _ in range(40):
      t=(lo+hi)/2; xt=3*(1-t)**2*t*x1+3*(1-t)*t*t*x2+t**3
      lo,hi=(t,hi) if xt<x else (lo,t)
    return 3*(1-t)**2*t*y1+3*(1-t)*t*t*y2+t**3
  return f
E=bz(.165,.84,.44,1); cl=lambda x:max(0.,min(1.,x))
PV=Image.open(AQ+'/provador.png').convert('RGB'); CP=Image.open(AQ+'/comparar.png').convert('RGB'); PC=Image.open(AQ+'/peca.png').convert('RGB')
W,H=PV.size; S=W/390
p=[float(x) for x in open(AQ+'/pos.txt').read().split()]; cmp=(p[0],p[1]); volc=(p[6],p[7])
vp=[float(x) for x in open(AQ+'/toque1.txt').read().split()]; vv=[float(x) for x in open(AQ+'/toque2.txt').read().split()]
PAPEL=PC.getpixel((10,int(H*.55)))
CORTES={'peca':[0,470,592,844],'comparar':[0,120,600,844]}   # foto · nome e preço · o resto (px de tela)
def troca(velha,nova,cortes,q):  # q 0 → só a velha · 1 → só a nova (tempos da ida, 0,7 s)
  T=q*0.7; fr=Image.new('RGB',(W,H),PAPEL)
  a=1-E(cl(T/0.3)); fr=Image.blend(fr,velha,a) if a>0 else fr
  for i,(t0,dur) in enumerate([(0.15,0.45),(0.3,0.35),(0.4,0.3)]):
    v=E(cl((T-t0)/dur))
    if v<=0: continue
    y0,y1=int(cortes[i]*S),int(cortes[i+1]*S); band=nova.crop((0,y0,W,y1)); dy=int((1-v)*8*S) if i==0 else int((1-v)*4*S)
    under=fr.crop((0,y0+dy,W,min(H,y1+dy))); band=band.crop((0,0,W,under.size[1]))
    fr.paste(Image.blend(under,band,v),(0,y0+dy))
  return fr
def volta(velha,nova,cortes,q):  # o inverso exato: o resto sai, depois o texto, depois a foto, e a anterior acende
  return troca(velha,nova,cortes,1-q)
def toque(fr,t,t0,pos):
  if t0<=t<t0+0.5:
    q=(t-t0)/0.5; r=(10+30*q)*S; d=ImageDraw.Draw(fr,'RGBA'); X,Y=pos[0]*S,pos[1]*S; d.ellipse((X-r,Y-r,X+r,Y+r),fill=(42,31,39,int(46*(1-q))))
  return fr
fps=30; dur=9.4
for k in range(int(dur*fps)):
  t=k/fps
  if t<1.0: fr=PV.copy()
  elif t<1.7: fr=troca(PV,PC,CORTES['peca'],(t-1.0)/0.7)
  elif t<3.3: fr=PC.copy()
  elif t<4.0: fr=volta(PV,PC,CORTES['peca'],(t-3.3)/0.7)
  elif t<5.2: fr=PV.copy()
  elif t<5.9: fr=troca(PV,CP,CORTES['comparar'],(t-5.2)/0.7)
  elif t<7.5: fr=CP.copy()
  elif t<8.2: fr=volta(PV,CP,CORTES['comparar'],(t-7.5)/0.7)
  else: fr=PV.copy()
  for t0,pos in [(0.75,vp),(3.05,vv),(4.95,cmp),(7.25,volc)]: fr=toque(fr,t,t0,pos)
  fr.save(D+'/%05d.png'%k)
out=os.path.join(AQ,'..','esboco-B2-navegacao-editorial.mp4')
subprocess.run(['ffmpeg','-y','-loglevel','error','-framerate',str(fps),'-i',D+'/%05d.png','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-movflags','+faststart',out],check=True); print(os.path.getsize(out))
