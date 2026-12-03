# Negando: retempo com curva de pendulo + quadros intermediarios por fluxo optico (DIS)
import cv2, numpy as np, math, subprocess, sys
def load(f):
    c=cv2.VideoCapture(f);L=[]
    while True:
        ok,x=c.read()
        if not ok: break
        L.append(x)
    return L
A1=load('A1-esquerda.mp4')[10:]; A2=load('pesar-A2-direita.mp4'); B=load('pesar-B-volta.mp4')
def seam(a,b,n=3):  # emenda: ultimos n de a se misturam com primeiros n de b
    out=a[:-n]
    for i in range(n):
        w=(i+1)/(n+1); out.append(cv2.addWeighted(a[len(a)-n+i],1-w,b[i],w,0))
    return out+b[n:]
S=seam(seam(A1,A2),B)
iL=len(A1)-2            # extremo esquerdo
iR=iL+len(A2)-3         # pico (olhos fechados)
iBo=iR+30               # olhos abertos, rosto relaxando
iEnd=len(S)-1
FPS=30
ease=lambda u:0.5-0.5*math.cos(math.pi*u)   # pendulo
segs=[(0,iL,0.65,ease),(iL,iR,1.35,ease),(iR,iBo,1.25,lambda u:u),(iBo,iEnd,1.9,ease)]
dis=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM)
G=[cv2.cvtColor(x,cv2.COLOR_BGR2GRAY) for x in S]
h,w=S[0].shape[:2]; gx,gy=np.meshgrid(np.arange(w,dtype=np.float32),np.arange(h,dtype=np.float32))
cache={}
def flow(i):
    if i not in cache: cache[i]=(dis.calc(G[i],G[i+1],None),dis.calc(G[i+1],G[i],None))
    return cache[i]
def frame_at(s):
    i=int(math.floor(s)); f=s-i
    if i>=len(S)-1: return S[-1]
    if f<1e-3: return S[i]
    fw,bw=flow(i)
    a=cv2.remap(S[i],gx-fw[...,0]*f,gy-fw[...,1]*f,cv2.INTER_LINEAR)
    b=cv2.remap(S[i+1],gx-bw[...,0]*(1-f),gy-bw[...,1]*(1-f),cv2.INTER_LINEAR)
    return cv2.addWeighted(a,1-f,b,f,0)
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{w}x{h}','-r',str(FPS),'-i','-','-c:v','libx264','-crf','16','-preset','veryfast','-pix_fmt','yuv420p','negando-pesar-suave.mp4'],stdin=subprocess.PIPE)
n=0
for (s0,s1,dur,cv) in segs:
    N=round(dur*FPS)
    for k in range(N):
        p.stdin.write(frame_at(s0+(s1-s0)*cv(k/N)).tobytes()); n+=1
p.stdin.write(S[-1].tobytes()); p.stdin.close(); p.wait()
print('quadros',n+1,'segundos',round((n+1)/FPS,2),'iL',iL,'iR',iR,'fim',iEnd)
