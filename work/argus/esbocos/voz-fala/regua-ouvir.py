import sys, torch, librosa
from transformers import pipeline, Wav2Vec2ForCTC, Wav2Vec2FeatureExtractor
import json, itertools
from huggingface_hub import hf_hub_download
torch.set_num_threads(2)
asr = pipeline("automatic-speech-recognition", model="openai/whisper-small", device=-1)
P = Wav2Vec2FeatureExtractor.from_pretrained("facebook/wav2vec2-xlsr-53-espeak-cv-ft")
V = {v:k for k,v in json.load(open(hf_hub_download("facebook/wav2vec2-xlsr-53-espeak-cv-ft","vocab.json"))).items()}
M = Wav2Vec2ForCTC.from_pretrained("facebook/wav2vec2-xlsr-53-espeak-cv-ft").eval()
lang = "portuguese"
for f in sys.argv[1:]:
    if f in ("pt","es"): lang = {"pt":"portuguese","es":"spanish"}[f]; continue
    y,_ = librosa.load(f, sr=16000)
    t = asr(y.copy(), generate_kwargs={"language":lang,"task":"transcribe"})["text"].strip()
    with torch.no_grad():
        ids = M(P(y, sampling_rate=16000, return_tensors="pt").input_values).logits.argmax(-1)
    seq=[k for k,_ in itertools.groupby(ids[0].tolist())]
    p = " ".join(V[i] for i in seq if V[i] not in ("<pad>","<s>","</s>","<unk>"))
    print("==", f.split("/")[-1]); print("  palavras:", t); print("  sons:", p)
