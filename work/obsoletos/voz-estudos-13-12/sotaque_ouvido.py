# Ouvido de sotaque calibrado: fonemas ouvidos (wav2vec2) / fonemas esperados (eSpeak) por pessoa → classificador por região.
import os,sys,re,json,random,collections,numpy as np,torch,librosa,warnings;warnings.filterwarnings("ignore")
torch.set_num_threads(2); random.seed(7)
import espeakng_loader
from phonemizer.backend.espeak.wrapper import EspeakWrapper
EspeakWrapper.set_library(espeakng_loader.get_library_path()); EspeakWrapper.set_data_path(espeakng_loader.get_data_path())
from phonemizer.backend import EspeakBackend
from transformers import AutoProcessor, AutoModelForCTC
M="facebook/wav2vec2-xlsr-53-espeak-cv-ft";pr=AutoProcessor.from_pretrained(M);md=AutoModelForCTC.from_pretrained(M).eval()
L=sys.argv[1]; A="/tmp/cv/acervo"
GR={"pt":{"Portugal":r"Portugal|Lisbo|Galiza|Porto|Minho","Carioca":r"^Carioca","Paulista":r"Paulist|São Paulo|Interior of São Paulo","Sul":r"Sul|Gauch|Gaúch|catarin|Paran|Rio Grande","Nordeste":r"Nordest|Cearense|Baian|Pernamb","Mineiro":r"Mineir"},
    "es":{"España-Centro":r"^España: Centro","España-Norte":r"^España: Norte","Andalucía":r"^España: Sur","Rioplatense":r"^Rioplatense","México":r"^México$","Andino":r"^Andino","Caribe":r"^Caribe","Chileno":r"^Chileno"}}[L]
ESP={"pt":"pt-br","es":"es-419"}[L]
eb=EspeakBackend(ESP,with_stress=False,preserve_punctuation=False)
rows=[l.rstrip("\n").split("\t") for l in open(f"{A}/{L}.tsv")]
pess=collections.defaultdict(list); grupo={}
for r in rows:
    acc=r[7] or ("Portugal" if "Portugal" in r[8] else "")
    for g,pat in GR.items():
        if acc and re.search(pat,acc,re.I) and not any(re.search(p2,acc,re.I) for g2,p2 in GR.items() if g2!=g):
            pess[r[0]].append(r); grupo[r[0]]=g
NP=int(sys.argv[2]) if len(sys.argv)>2 else 18; NC=5
por_g=collections.defaultdict(list)
for c,g in grupo.items():
    if len(pess[c])>=3: por_g[g].append(c)
SIMB=None
def ouve(y):
    with torch.no_grad(): lg=md(**pr(y,sampling_rate=16000,return_tensors="pt")).logits
    return pr.batch_decode(lg.argmax(-1))[0].split()
def esperado(t): return eb.phonemize([t],strip=True)[0].replace(" ","")
def conta(seq):
    c=collections.Counter()
    for s in seq: c[s]+=1
    return c
def toks_esp(s):
    # separa a string do eSpeak em símbolos parecidos com os do reconhecedor
    return [x for x in re.findall(r"tʃ|dʒ|.[̃]?",s) if x.strip() and x not in "ˈˌː"]
out={}
for g,cs in por_g.items():
    random.shuffle(cs)
    for c in cs[:NP]:
        H=collections.Counter(); E=collections.Counter(); n=0
        for r in pess[c][:NC]:
            try: y,_=librosa.load(f"{A}/{L}/clips/{r[1]}",sr=16000)
            except Exception: continue
            H.update(ouve(y)); E.update(toks_esp(esperado(r[2]))); n+=1
        if n: out[c]={"g":g,"H":H,"E":E,"n":n}
    print(g,len(cs),"pessoas, usadas",min(len(cs),NP),flush=True)
json.dump({c:{"g":v["g"],"H":v["H"],"E":v["E"]} for c,v in out.items()},open(f"/tmp/medir/sotaque_{L}.json","w"),ensure_ascii=False)
