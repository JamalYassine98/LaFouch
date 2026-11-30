import pandas as pd, numpy as np, io, soundfile as sf, librosa, json, itertools, torch, re
from transformers import Wav2Vec2ForCTC, Wav2Vec2FeatureExtractor
from huggingface_hub import hf_hub_download
torch.set_num_threads(2)
F="facebook/wav2vec2-xlsr-53-espeak-cv-ft"
fe=Wav2Vec2FeatureExtractor.from_pretrained(F); m=Wav2Vec2ForCTC.from_pretrained(F).eval()
V={v:k for k,v in json.load(open(hf_hub_download(F,"vocab.json"))).items()}
d=pd.concat([pd.read_parquet(f'/tmp/mls/{f}') for f in ('pt-dev.parquet','pt-test.parquet','pt-train0.parquet')])
d['speaker_id']=d['speaker_id'].astype(str)
res=[]
for spk,g in d.groupby('speaker_id'):
    g=g.sample(min(4,len(g)),random_state=1)
    seq=[]; txt=[]
    for _,r in g.iterrows():
        y,sr=sf.read(io.BytesIO(r['audio']['bytes'])); y=y.astype(np.float32)
        with torch.no_grad(): ids=m(fe(y,sampling_rate=16000,return_tensors="pt").input_values).logits.argmax(-1)[0].tolist()
        seq+= [V[k] for k,_ in itertools.groupby(ids) if V[k] not in ("<pad>","<s>","</s>","<unk>")]
        txt.append(r['transcript'])
    s=" ".join(seq)
    # chances de "ti/di" no texto ~ quantas vezes aparece t/d antes de i/e final
    alvo=sum(len(re.findall(r"(t|d)(i|e\b|es\b)", t)) for t in txt)
    br=s.count("tʃ")+s.count("dʒ"); pt=s.count("ɨ")
    res.append((spk, br, pt, alvo, round(br/max(1,alvo),2)))
for r in sorted(res,key=lambda x:-(x[1]-2*x[2])): print(r)
json.dump(res,open('/tmp/mls/sotaque.json','w'))
