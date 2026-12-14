import json,torch,librosa,numpy as np,warnings,sys,re;warnings.filterwarnings("ignore")
torch.set_num_threads(2)
import espeakng_loader
from phonemizer.backend.espeak.wrapper import EspeakWrapper
EspeakWrapper.set_library(espeakng_loader.get_library_path()); EspeakWrapper.set_data_path(espeakng_loader.get_data_path())
from phonemizer import phonemize
from transformers import AutoProcessor, AutoModelForCTC
M="facebook/wav2vec2-xlsr-53-espeak-cv-ft"
pr=AutoProcessor.from_pretrained(M); md=AutoModelForCTC.from_pretrained(M).eval()
def ouve(p):
    y,_=librosa.load(p,sr=16000)
    with torch.no_grad(): lg=md(**pr(y,sampling_rate=16000,return_tensors="pt")).logits
    return pr.batch_decode(lg.argmax(-1))[0]
def toks(s): # separa fonemas simples (tira acentos de tom/comprimento e espaços)
    s=re.sub(r"[ˈˌː\s]","",s); return list(s)
import editdistance as ed
def dist(a,b): return ed.eval(toks(a),toks(b))/max(1,len(toks(b)))
U="/mnt/user-data/uploads/Stella/ferramentas/voz/aprendizado/espelho-claude"
d=json.load(open("/tmp/medir/brutos.json"))
out={}
itens=[(k,d[k]["texto"]) for k in d if k.startswith("pt")]
extra=[("NOVA%d"%i,"/tmp/vozargus/argus-pt-NOVA-tomada%d.mp3"%i) for i in (1,2,3)]+[("antiga%d"%i,"/tmp/vozargus/argus-pt-tomada%d.mp3"%i) for i in (1,2,3)]
for k,t in itens:
    br=phonemize(t,language="pt-br",backend="espeak",strip=True); es=phonemize(t,language="es-419",backend="espeak",strip=True)
    r=dict(texto=t,ref_br=br,ref_es=es)
    for q,p in [("claude",f"{U}/frases/claude-{k}.wav"),("argus",f"{U}/argus/argus-{k}-t1.wav")]:
        h=ouve(p); r[q]=dict(ouviu=h,d_br=dist(h,br),d_es=dist(h,es))
    out[k]=r; print(k,round(r["claude"]["d_br"],2),round(r["argus"]["d_br"],2),round(r["argus"]["d_es"],2),flush=True)
t="Senhor, a venda não salvou. Já sei a causa."
br=phonemize(t,language="pt-br",backend="espeak",strip=True); es=phonemize(t,language="es-419",backend="espeak",strip=True)
for n,p in extra:
    h=ouve(p); out[n]=dict(texto=t,ref_br=br,ref_es=es,argus=dict(ouviu=h,d_br=dist(h,br),d_es=dist(h,es))); print(n,h,flush=True)
json.dump(out,open("/tmp/medir/fonemas.json","w"),ensure_ascii=False)
