import json,glob,os,re,numpy as np,parselmouth,librosa
from parselmouth.praat import call
U="/mnt/user-data/uploads/Stella/ferramentas/voz/aprendizado/espelho-claude"
idx={os.path.basename(e["arquivo"])[:-4].replace("claude-",""):e for e in json.load(open(U+"/indice.json")) if e.get("arquivo")}
def sil(t,l):
    t=t.lower()
    return len(re.findall(r"[aeiouáéíóúâêôãõàü]+",t))
def feats(p,texto):
    y,sr=librosa.load(p,sr=16000)
    y,_=librosa.effects.trim(y,top_db=35)
    dur=len(y)/sr
    snd=parselmouth.Sound(y,sr)
    pi=snd.to_pitch_ac(time_step=0.01,pitch_floor=60,pitch_ceiling=400)
    f=pi.selected_array['frequency']; v=f[f>0]
    st=12*np.log2(v/100) if len(v) else np.array([0])
    # pausas
    rms=librosa.feature.rms(y=y,frame_length=400,hop_length=160)[0]; db=20*np.log10(rms+1e-9)
    fala=db>db.max()-35
    pausa=(~fala).mean()
    # pausas >150ms
    n=0;run=0
    for x in fala:
        if not x: run+=1
        else:
            if run>=15:n+=1
            run=0
    pp=snd.to_point_process_cc(pi) if False else call(snd,"To PointProcess (periodic, cc)",60,400)
    jit=call(pp,"Get jitter (local)",0,0,0.0001,0.02,1.3)*100
    shi=call([snd,pp],"Get shimmer (local)",0,0,0.0001,0.02,1.3,1.6)*100
    hnr=call(snd.to_harmonicity_cc(),"Get mean",0,0)
    S=np.abs(librosa.stft(y,n_fft=1024,hop_length=160))**2; fr=librosa.fft_frequencies(sr=sr,n_fft=1024)
    Sf=S[:,fala[:S.shape[1]]] if fala[:S.shape[1]].any() else S
    tot=Sf.sum()
    sib=Sf[(fr>=4000)].sum()/tot*100
    alpha=10*np.log10(Sf[(fr>=1000)&(fr<5000)].sum()/Sf[(fr>=50)&(fr<1000)].sum())
    cent=librosa.feature.spectral_centroid(S=np.sqrt(Sf),freq=fr).mean()
    fo=snd.to_formant_burg(0.01,5,5000,0.025,50)
    ts=pi.xs()[f>0]
    F1=np.nanmedian([fo.get_value_at_time(1,t) for t in ts]) if len(ts) else 0
    F2=np.nanmedian([fo.get_value_at_time(2,t) for t in ts]) if len(ts) else 0
    # descida final: ultimos 400ms de pitch vozeado
    tv=pi.xs()[f>0]; fin=st[tv>tv.max()-0.4] if len(tv) else st
    queda=fin[-1]-np.median(st) if len(fin) else 0
    ns=sil(texto,"")
    return dict(dur=dur,f0=float(np.median(v)) if len(v) else 0,f0_faixa_st=float(np.percentile(st,90)-np.percentile(st,10)),
        f0_var_st=float(np.std(st)),silabas_s=ns/(dur*(1-pausa)),pausa_pct=pausa*100,pausas=n,
        jitter=jit,shimmer=shi,hnr=hnr,sibilo_pct=sib,brilho_db=alpha,centroide=cent,F1=F1,F2=F2,queda_final_st=queda,
        _st=st.tolist(),_mf=librosa.feature.mfcc(y=y,sr=sr,n_mfcc=13,hop_length=160).tolist(),_f=f.tolist())
out={}
for k,e in sorted(idx.items()):
    c=U+"/frases/claude-"+k+".wav"; a=U+"/argus/argus-"+k+"-t1.wav"
    if not(os.path.exists(c) and os.path.exists(a)): continue
    out[k]=dict(texto=e["frase"],claude=feats(c,e["frase"]),argus=feats(a,e["frase"]))
    print(k,flush=True)
json.dump(out,open("/tmp/medir/brutos.json","w"),default=float)
