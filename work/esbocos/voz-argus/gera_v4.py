# Voz do Argus v4: cada FRASE com o seu ponto (o que manteve o sotaque na A0 e na v1), a vírgula dentro da frase,
# o silêncio que o Kokoro põe na borda cortado e a pausa EXATA do locutor nativo entre as frases.
from kokoro_onnx import Kokoro
import soundfile as sf, numpy as np
k=Kokoro('kokoro.onnx','voices.bin'); SR=24000
FRASES=[("Conferido.",300),("Selo dado.",280),("Doze telas, zero diferenças.",0)]
def trim(a):
    e=np.convolve(np.abs(a),np.ones(240)/240,'same');i=np.where(e>e.max()*0.02)[0];return a[max(0,i[0]-48):i[-1]+96]
base=k.get_voice_style('pm_santa')
for nome,(o,w) in {'V4-santa':(None,0),'V4-santa-george40':('bm_george',.4),'V4-santa-lewis40':('bm_lewis',.4),'V4-santa-nicola40':('im_nicola',.4)}.items():
    est=base if o is None else base*(1-w)+k.get_voice_style(o)*w; out=[]
    for t,p in FRASES:
        a,_=k.create(t,voice=est,speed=0.92,lang='pt-br'); out+=[trim(a),np.zeros(int(SR*p/1000),dtype=a.dtype)]
    sf.write(nome+'.wav',np.concatenate(out),SR)
