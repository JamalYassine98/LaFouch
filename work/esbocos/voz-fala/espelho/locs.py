import glob, numpy as np, librosa, pickle
from resemblyzer import VoiceEncoder
enc = VoiceEncoder("cpu")
W = 6*16000
itens = []
for f in sorted(glob.glob("/tmp/camara/ch/*.wav")):
    y, sr = librosa.load(f, sr=16000)
    for s in range(0, len(y)-W, W//2):
        seg = y[s:s+W]
        e = librosa.feature.rms(y=seg, frame_length=1024, hop_length=320)[0]
        if np.mean(e > 0.02) < 0.6: continue                 # pouca fala
        f0 = librosa.yin(seg, fmin=60, fmax=300, sr=sr, frame_length=1024, hop_length=320)
        voz = f0[(e[:len(f0)] > 0.02)]
        med = np.median(voz)
        if not (85 < med < 150) or np.std(voz) > 45: continue  # homem, sem música
        snr = 20*np.log10(np.percentile(e,95)/max(np.percentile(e,10),1e-5))
        emb = enc.embed_utterance(seg)
        itens.append((f, s, med, snr, emb))
print("janelas masculinas:", len(itens))
pickle.dump(itens, open("/tmp/camara/itens.pkl","wb"))
