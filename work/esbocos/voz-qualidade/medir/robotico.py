import glob,os,numpy as np,librosa,parselmouth,sys
from parselmouth.praat import call
def m(p):
    y,sr=librosa.load(p,sr=16000); y,_=librosa.effects.trim(y,top_db=35); s=parselmouth.Sound(y,sr)
    pi=s.to_pitch_ac(0.01,60,400); f=pi.selected_array['frequency']
    st=12*np.log2(np.where(f>0,f,np.nan)/100)
    d=np.diff(st); d=d[np.isfinite(d)]
    micro=np.nanstd(d[np.abs(d)<1])  # micro-variação do tom quadro a quadro (voz humana treme)
    hnr=call(s.to_harmonicity_cc(),"Get mean",0,0)
    S=np.abs(librosa.stft(y,n_fft=512,hop_length=160)); fr=librosa.fft_frequencies(sr=sr,n_fft=512)
    flat=np.median(librosa.feature.spectral_flatness(S=S[(fr>2000)&(fr<7000)]))
    flux=np.median(librosa.onset.onset_strength(S=librosa.amplitude_to_db(S),sr=sr))
    # modulacao: energia de envelope 2-8 Hz (silabas) vs total
    env=librosa.feature.rms(S=S,frame_length=512)[0]; E=np.abs(np.fft.rfft(env-env.mean())); fm=np.fft.rfftfreq(len(env),0.01)
    mod=E[(fm>2)&(fm<8)].sum()/E[fm>0.5].sum()
    mf=librosa.feature.mfcc(S=librosa.power_to_db(librosa.feature.melspectrogram(S=S**2,sr=sr)),n_mfcc=20)
    lis=np.mean(np.abs(np.diff(mf[1:],axis=1)))  # quanto o timbre muda quadro a quadro (robô = liso)
    return dict(micro_tom=micro,hnr=hnr,ruido_alto=flat*100,fluxo=flux,mod_silaba=mod,mudanca_timbre=lis)
fs=sorted(glob.glob("/tmp/nat/*.wav"))
print(f"{'arquivo':22s} micro_tom  hnr  ruido_alto  fluxo  mod_sil  mud_timbre")
for p in fs:
    r=m(p); print(f"{os.path.basename(p)[:-4]:22s} {r['micro_tom']:7.3f} {r['hnr']:6.1f} {r['ruido_alto']:9.2f} {r['fluxo']:6.2f} {r['mod_silaba']:7.2f} {r['mudanca_timbre']:9.2f}")
