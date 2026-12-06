import json,os,sys,numpy as np,torch,torchaudio,warnings,re,unicodedata
warnings.filterwarnings("ignore")
torch.set_num_threads(2)
U="/mnt/user-data/uploads/Stella/ferramentas/voz/aprendizado/espelho-claude"
d=json.load(open("/tmp/medir/brutos.json"))
from speechbrain.inference.classifiers import EncoderClassifier
from speechbrain.inference.speaker import EncoderClassifier as SPK
lid=EncoderClassifier.from_hparams("speechbrain/lang-id-voxlingua107-ecapa",savedir="/tmp/m/lid")
spk=SPK.from_hparams("speechbrain/spkrec-ecapa-voxceleb",savedir="/tmp/m/spk")
from faster_whisper import WhisperModel
wm=WhisperModel("small",device="cpu",compute_type="int8",download_root="/tmp/m/wh")
import jiwer
labs=lid.hparams.label_encoder
def ipt(l): return labs.lab2ind[[k for k in labs.lab2ind if k.startswith(l+":")][0]]
def norm(t):
    t=unicodedata.normalize("NFC",t.lower()); return re.sub(r"[^\w\s]"," ",t).split()
def load(p):
    import librosa
    y,_=librosa.load(p,sr=16000); return torch.tensor(y).unsqueeze(0)
out={}
for k,e in d.items():
    L=k[:2]; r={}
    for q,p in [("claude",U+"/frases/claude-"+k+".wav"),("argus",U+"/argus/argus-"+k+"-t1.wav")]:
        w=load(p)
        lp=lid.classify_batch(w)[0][0].exp()  # log-probs
        pr=torch.softmax(lid.classify_batch(w)[0][0],0)
        emb=spk.encode_batch(w)[0,0]
        segs,info=wm.transcribe(w[0].numpy(),language=None,beam_size=1)
        txt=" ".join(s.text for s in segs)
        wer=jiwer.wer(" ".join(norm(e["texto"])), " ".join(norm(txt)) or "x")
        segs2,info2=wm.transcribe(w[0].numpy(),language=L,beam_size=1)
        r[q]=dict(p_lingua=float(pr[ipt(L)]),p_pt=float(pr[ipt("pt")]),p_es=float(pr[ipt("es")]),
                  whisper_lang=info.language,whisper_p=float(info.language_probability if info.language==L else 0),
                  wer=wer,ouviu=txt.strip(),emb=emb.tolist())
    out[k]=r; print(k,round(r["claude"]["p_lingua"],2),round(r["argus"]["p_lingua"],2),round(r["argus"]["wer"],2),flush=True)
json.dump(out,open("/tmp/medir/ouvido.json","w"))
