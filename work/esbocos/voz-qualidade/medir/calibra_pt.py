import pyarrow.parquet as pq,io,soundfile as sf,librosa,torch,re,json,numpy as np,warnings;warnings.filterwarnings("ignore")
torch.set_num_threads(2)
from transformers import AutoProcessor, AutoModelForCTC
M="facebook/wav2vec2-xlsr-53-espeak-cv-ft";pr=AutoProcessor.from_pretrained(M);md=AutoModelForCTC.from_pretrained(M).eval()
def ouve(y):
    with torch.no_grad(): lg=md(**pr(y,sampling_rate=16000,return_tensors="pt")).logits
    return pr.batch_decode(lg.argmax(-1))[0].replace(" ","")
def marcas(h,texto):
    h2=re.sub(r"t[ɨi]?ʃ","Ч",h); h2=re.sub(r"d[ɨi]?ʒ","Џ",h2)
    pal=len(texto.split())
    return dict(tch=len(re.findall("[ЧЏ]",h2)),i_bar=h2.count("ɨ"),nasal=len(re.findall(r"̃",h2)),
                z=h2.count("z"),sh=len(re.findall("[ʃʒ]",h2)),silaba=pal)
quem={"Portugal-12114":("pt-test","12114"),"Brasil-5739":("pt-test","5739"),"Brasil-10107":("pt-train0","10107"),"Brasil-12249":("pt-train0","12249")}
res={}
for nome,(f,s) in quem.items():
    t=pq.read_table(f"/tmp/mls/{f}.parquet",filters=[("speaker_id","=",s)]).slice(0,12).to_pylist()
    tot=dict(tch=0,i_bar=0,nasal=0,z=0,sh=0,silaba=0)
    for r in t:
        y,sr=sf.read(io.BytesIO(r["audio"]["bytes"])); y=librosa.resample(y.astype(np.float32),orig_sr=sr,target_sr=16000) if sr!=16000 else y.astype(np.float32)
        m=marcas(ouve(y),r["transcript"])
        for k in tot: tot[k]+=m[k]
    p=tot.pop("silaba"); res[nome]={k:round(v/p*100,1) for k,v in tot.items()}; print(nome,res[nome],flush=True)
# Claude e Argus nas 31 frases PT
o=json.load(open("/tmp/medir/fonemas.json"))
for q in ["claude","argus"]:
    tot=dict(tch=0,i_bar=0,nasal=0,z=0,sh=0,silaba=0)
    for k in o:
        if not k.startswith("pt"): continue
        m=marcas(o[k][q]["ouviu"].replace(" ",""),o[k]["texto"])
        for kk in tot: tot[kk]+=m[kk]
    p=tot.pop("silaba"); res[q]={k:round(v/p*100,1) for k,v in tot.items()}; print(q,res[q])
tot=dict(tch=0,i_bar=0,nasal=0,z=0,sh=0,silaba=0)
for k in ["NOVA1","NOVA2","NOVA3"]:
    m=marcas(o[k]["argus"]["ouviu"].replace(" ",""),o[k]["texto"])
    for kk in tot: tot[kk]+=m[kk]
p=tot.pop("silaba"); res["NOVA"]={k:round(v/p*100,1) for k,v in tot.items()}; print("NOVA",res["NOVA"])
json.dump(res,open("/tmp/medir/calibra_pt.json","w"))
