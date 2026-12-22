# o som: o lápis e a caneta no papel, a página que vira, o visto — feito aqui, sem música
import numpy as np, json, wave
R=44100; F=json.load(open('/tmp/vid/falas2.json')); N=int(48*R); o=np.zeros(N); g=np.random.default_rng(7)
def banda(n,a,b):
    X=np.fft.rfft(g.standard_normal(n)); f=np.fft.rfftfreq(n,1/R); X[(f<a)|(f>b)]=0; x=np.fft.irfft(X,n); return x/np.abs(x).max()
def poe(t,x):
    i=int(t*R); x=x[:max(0,N-i)]; o[i:i+len(x)]+=x
for t,d,k in F:
    n=int(d*R)
    if n<10: continue
    u=np.arange(n)/R
    if k in 'lt':
        tr=np.clip(np.sin(2*np.pi*(7.5 if k=='l' else 5.5)*u+1.3*np.sin(2*np.pi*1.7*u)),0,1)**.6*(.6+.4*np.sin(2*np.pi*2.3*u+1)); e=np.minimum(1,np.minimum(u/.03,(d-u)/.05)).clip(0)
        poe(t,banda(n,2200,7800 if k=='l' else 5200)*tr*e*(.10 if k=='l' else .13))
    if k in 'rv': poe(t,banda(n,1400,5200)*np.sin(np.pi*u/d)*.28)
    if k=='p': poe(t,banda(n,500,6500)*np.sin(np.pi*u/d)**2*.26)
    if k in 'vf':
        L=int(1.5*R); w=np.arange(L)/R
        for j,h in enumerate((880,1318.5) if k=='v' else (659.3,880,1318.5,1760)): poe(t+.12+j*.09,np.sin(2*np.pi*h*w)*np.exp(-w*4.2)*.075)
o=np.tanh(o*1.4); w=wave.open('/tmp/vid/som2.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(R); w.writeframes((o*32767*.9).astype('<i2').tobytes())
