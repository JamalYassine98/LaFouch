"""Régua BR×PT por palavra, versão 2: o lado BRASIL tem as formas REAIS (dono 06/12 15:21: 'is-tá', não 'e-s-t-a'),
o lado PORTUGAL as regras do livro. Para cada palavra: a melhor forma Brasil × a melhor forma Portugal, pelo ouvido de sons (CTC)."""
import re,sys,json,itertools,torch,librosa,numpy as np,warnings;warnings.filterwarnings("ignore")
import espeakng_loader
from phonemizer.backend.espeak.wrapper import EspeakWrapper
EspeakWrapper.set_library(espeakng_loader.get_library_path()); EspeakWrapper.set_data_path(espeakng_loader.get_data_path())
from phonemizer.backend import EspeakBackend
from phonemizer.separator import Separator
from transformers import AutoProcessor, AutoModelForCTC
M="facebook/wav2vec2-xlsr-53-espeak-cv-ft"; pr=AutoProcessor.from_pretrained(M); md=AutoModelForCTC.from_pretrained(M).eval()
V=pr.tokenizer.get_vocab(); ES=EspeakBackend("pt-br",with_stress=False)
CONS=set("p b t d k ɡ f v s z ʃ ʒ m n ɲ l ʎ ɾ r x h tʃ dʒ ŋ w".split())
VOG=set("a e i o u ɐ ɛ ɔ ə æ ɪ ʊ y eɪ aʊ".split())
def base(w): return [x for x in ES.phonemize([w],separator=Separator(phone=' ',word=''),strip=True)[0].split()]
def ok(f): return tuple(x for x in f if x in V)
def formas_br(b):
    F={tuple(b)}
    v=list(b)
    if v and v[0] in ('e','ɛ') and len(v)>2: F.add(tuple(['i']+v[1:]))           # está → istá
    if v and v[-1] in ('e','ɪ','y') : F.add(tuple(v[:-1]+['i']))                  # de, sobre → di, sobri
    if v and v[-1] in ('o','ʊ'): F.add(tuple(v[:-1]+['u']))                        # final o → u
    if 'eɪ' in v: F.add(tuple('e' if x=='eɪ' else x for x in v))                   # sei → sê
    if v and v[-1]=='s' and len(v)>1 and v[-2] in VOG: F.add(tuple(v[:-1]+['ɪ','s']))   # três → treis
    if v and v[-1] in ('æ',): F.add(tuple(v[:-1]+['a']))
    return {ok(f) for f in F}
def formas_pt(b):
    q=['t' if x=='tʃ' else 'd' if x=='dʒ' else x for x in b]
    for i,x in enumerate(q):
        if x in ('s','z') and (i==len(q)-1 or q[i+1] in CONS): q[i]='ʃ'
    if q and q[0] in ('e','i') and len(q)>2: q[0]='ɨ'
    if q and q[-1] in ('y','i','ɪ','e') and len(q)>1 and q[-2] in CONS: q[-1]='ɨ'
    if q and q[-1] in ('æ','a'): q[-1]='ɐ'
    F={tuple(q)}
    if 'eɪ' in q: F.add(tuple(x for y in q for x in (['ɐ','j'] if y=='eɪ' else [y])))
    if q and q[-1]=='ɨ': F.add(tuple(q[:-1]))                                     # Portugal engole a vogal final
    return {ok(f) for f in F}
def ctc(lp,seq):
    ids=torch.tensor([[V[x] for x in seq]])
    return torch.nn.functional.ctc_loss(lp.transpose(0,1),ids,torch.tensor([lp.shape[1]]),torch.tensor([ids.shape[1]]),blank=pr.tokenizer.pad_token_id,reduction='sum',zero_infinity=True).item()
def logp(audio):
    y,_=librosa.load(audio,sr=16000)
    with torch.no_grad(): return md(**pr(y,sampling_rate=16000,return_tensors="pt")).logits.log_softmax(-1)
def julga(audio,texto,lp=None):
    lp=logp(audio) if lp is None else lp
    pal=re.findall(r"[\wÀ-ÿ]+",texto.lower()); B=[base(w) for w in pal]; FB=[formas_br(b) for b in B]; FP=[formas_pt(b) for b in B]
    # contexto: cada outra palavra na sua melhor forma Brasil (escolhida uma vez, pela frase)
    melhor=[min(f,key=len) for f in FB]
    for i in range(len(pal)):
        if len(FB[i])>1:
            melhor[i]=min(FB[i],key=lambda f:ctc(lp,[x for j,m in enumerate(melhor) for x in (f if j==i else m)]))
    out=[]
    for i,w in enumerate(pal):
        if FP[i] <= FB[i]: continue
        sc=lambda f:ctc(lp,[x for j,m in enumerate(melhor) for x in (f if j==i else m)])
        b=min(sc(f) for f in FB[i]); p=min(sc(f) for f in FP[i] if f not in FB[i])
        out.append((w,round(b-p,2)))   # >0: Portugal explica melhor
    return out
if __name__=="__main__":
    for a,t in json.load(open(sys.argv[1])):
        r=julga(a,t); print(a.split('/')[-2:], "PORTUGAL:",[w for w,d in r if d>0], r)
