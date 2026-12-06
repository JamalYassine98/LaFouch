"""Régua BR×PT por palavra (protótipo): para cada palavra, duas hipóteses de pronúncia — Brasil (eSpeak pt-br) e Portugal
(regras do 'livro' aplicadas: s no fim da sílaba→ʃ, e inicial átono→ɨ, ei→ɐj, tʃ/dʒ→t/d, i/y final átono→ɨ) — e o ouvido de sons
(wav2vec2 CTC) diz qual das duas explica melhor o áudio. Δ>0 = soa Portugal."""
import re,sys,json,torch,librosa,numpy as np,warnings;warnings.filterwarnings("ignore")
import espeakng_loader
from phonemizer.backend.espeak.wrapper import EspeakWrapper
EspeakWrapper.set_library(espeakng_loader.get_library_path()); EspeakWrapper.set_data_path(espeakng_loader.get_data_path())
from phonemizer.backend import EspeakBackend
from phonemizer.separator import Separator
from transformers import AutoProcessor, AutoModelForCTC
M="facebook/wav2vec2-xlsr-53-espeak-cv-ft"; pr=AutoProcessor.from_pretrained(M); md=AutoModelForCTC.from_pretrained(M).eval()
V=pr.tokenizer.get_vocab(); BR=EspeakBackend("pt-br",with_stress=False)
CONS=set("p b t d k ɡ f v s z ʃ ʒ m n ɲ l ʎ ɾ r x h tʃ dʒ ŋ w".split())
def br(w): return BR.phonemize([w],separator=Separator(phone=' ',word=''),strip=True)[0].split()
def pt(ph):
    q=list(ph)
    q=['t' if x=='tʃ' else 'd' if x=='dʒ' else x for x in q]
    for i,x in enumerate(q):
        if x=='s' and (i==len(q)-1 or q[i+1] in CONS): q[i]='ʃ'
        if x=='z' and i==len(q)-1: q[i]='ʃ'
    if q and q[0]=='e' and len(q)>2: q[0]='ɨ'
    if q and q[-1] in ('y','i','ɪ') and len(q)>2 and q[-2] in CONS: q[-1]='ɨ'
    q=[('ɐ' if x=='eɪ' else x) for x in q]  # ei → ɐ(j)
    return [x for x in q if x in V]
def ctc(lp,seq):
    ids=torch.tensor([[V[x] for x in seq]])
    return torch.nn.functional.ctc_loss(lp.transpose(0,1),ids,torch.tensor([lp.shape[1]]),torch.tensor([ids.shape[1]]),blank=pr.tokenizer.pad_token_id,reduction='sum',zero_infinity=True).item()
def julga(audio,texto):
    y,_=librosa.load(audio,sr=16000)
    with torch.no_grad(): lp=md(**pr(y,sampling_rate=16000,return_tensors="pt")).logits.log_softmax(-1)
    pal=re.findall(r"[\wÀ-ÿ]+",texto); B=[[x for x in br(w) if x in V] for w in pal]; P=[pt(b) for b in B]
    base=ctc(lp,[x for b in B for x in b]); out=[]
    for i,w in enumerate(pal):
        if P[i]==B[i]: continue
        seq=[x for j,b in enumerate(B) for x in (P[j] if j==i else b)]
        out.append((w,round(base-ctc(lp,seq),2)))   # >0: a versão Portugal explica melhor
    return out
if __name__=="__main__":
    for a,t in json.load(open(sys.argv[1])): print(a.split('/')[-2:],julga(a,t))
