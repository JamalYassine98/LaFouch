"""EXAME DE AUDIÇÃO (dono 06/12 16:24): o ouvido não aprende, só tem de OUVIR DIREITO. Cada ouvido de sons é testado em nativos de
sotaque conhecido (Common Voice) nos contrastes do neutro, com as formas de cada região do Wikcionário:
  S: s × ʃ no fim da sílaba (carioca chia; paulista/sul/neutro não)   R: r do fim da sílaba (paulista ɾ × carioca ʁ/χ/h)
  T: tʃ/dʒ × t/d antes de i (Brasil × Portugal)                       E: i × ɨ no fim (Brasil × Portugal)
Nota = AUC por PESSOA (1 = ouve perfeito, 0,5 = moeda)."""
import re,sys,json,gzip,random,collections,torch,librosa,numpy as np,warnings;warnings.filterwarnings("ignore")
torch.set_num_threads(2); random.seed(21)
from sklearn.metrics import roc_auc_score
W=collections.defaultdict(lambda:collections.defaultdict(list))
for l in open("/tmp/bib/pt_pronuncias.jsonl"):
    e=json.loads(l)
    for s in e["sons"]:
        if "ipa" in s and s["ipa"].startswith("/"):
            for t in s.get("tags",[]) or ["?"]: W[e["palavra"].lower()][t].append(s["ipa"].strip("/"))
def limpa(ipa): return re.sub(r"[ˈˌ.()‿]","",ipa.replace("t͡ʃ","tʃ").replace("d͡ʒ","dʒ").replace("ɾ̃","ɾ"))
def toks(ipa,V):
    s=limpa(ipa); out=[];i=0
    while i<len(s):
        for n in (3,2,1):
            if s[i:i+n] in V: out.append(s[i:i+n]); i+=n; break
        else: i+=1
    return out
def forma(w,tag): f=W.get(w,{}).get(tag); return f[0] if f else None
EX={"S":("Brazil","Rio-de-Janeiro",lambda a,b:"ʃ" in b and "ʃ" not in a),
    "R":("São-Paulo","Rio-de-Janeiro",lambda a,b:a!=b and ("ɾ" in a) and any(x in b for x in "ʁχh")),
    "T":("Brazil","Portugal",lambda a,b:("tʃ" in limpa(a) or "dʒ" in limpa(a)) and "tʃ" not in limpa(b) and "dʒ" not in limpa(b)),
    "E":("Brazil","Portugal",lambda a,b:limpa(a).endswith("i") and limpa(b).endswith("ɨ"))}
GRUPOS={"S":(r"Paulist|Sul|Gauch|catarin|neutro|Pouco sotaque",r"^Carioca"),"R":(r"Paulist",r"^Carioca"),
        "T":(r"Brasil|Paulist|Carioca|Mineir|Nordest|Sul",r"Portugal|Lisbo"),"E":(r"Brasil|Paulist|Carioca|Mineir|Nordest|Sul",r"Portugal|Lisbo")}
R=[l.rstrip("\n").split("\t") for l in open("/tmp/cv/acervo/pt.tsv")]
def lado(r,ex):
    a,b=GRUPOS[ex]; x=r[7] or r[8]
    if re.search(b,x,re.I) and not re.search(a,x,re.I): return 1
    if re.search(a,x,re.I) and not re.search(b,x,re.I): return 0
class Ouvido:
    def __init__(s,nome):
        from transformers import AutoProcessor, AutoModelForCTC
        s.pr=AutoProcessor.from_pretrained(nome); s.md=AutoModelForCTC.from_pretrained(nome).eval(); s.V=s.pr.tokenizer.get_vocab()
    def lp(s,y):
        with torch.no_grad(): return s.md(**s.pr(y,sampling_rate=16000,return_tensors="pt")).logits.log_softmax(-1)
    def ctc(s,lp,seq):
        ids=torch.tensor([[s.V[x] for x in seq]])
        return torch.nn.functional.ctc_loss(lp.transpose(0,1),ids,torch.tensor([lp.shape[1]]),torch.tensor([ids.shape[1]]),blank=s.pr.tokenizer.pad_token_id,reduction='sum',zero_infinity=True).item()
    def delta(s,y,texto,ex):
        A,B,ok=EX[ex]; lp=s.lp(y); pal=re.findall(r"[\wÀ-ÿ]+",texto.lower())
        base=[toks(forma(w,"Brazil") or forma(w,A) or "",s.V) for w in pal]; ds=[]
        for i,w in enumerate(pal):
            a,b=forma(w,A),forma(w,B)
            if not a or not b or not ok(a,b): continue
            ta,tb=toks(a,s.V),toks(b,s.V)
            if not ta or not tb or ta==tb: continue
            ctx=lambda t:[x for j,m in enumerate(base) for x in (t if j==i else m)]
            if not ctx(ta) or len(ctx(ta))>=lp.shape[1]: continue
            ds.append(s.ctc(lp,ctx(ta))-s.ctc(lp,ctx(tb)))   # >0: soa a forma B (Rio / Portugal)
        return ds
def exame(ouvido,nome,N=14,C=6):
    res={}
    for ex in EX:
        by=collections.defaultdict(list); g={}
        for r in R:
            x=lado(r,ex)
            if x is not None: by[r[0]].append(r); g[r[0]]=x
        P=[c for c in by if g[c]==0]; Q=[c for c in by if g[c]==1]; random.shuffle(P); random.shuffle(Q)
        notas=[];ys=[]
        for c in P[:N]+Q[:N]:
            d=[]
            for r in by[c][:C]:
                try: d+=ouvido.delta(librosa.load(f"/tmp/cv/acervo/pt/clips/{r[1]}",sr=16000)[0],r[2],ex)
                except Exception as e: pass
            if d: notas.append(np.mean(d)); ys.append(g[c])
        auc=roc_auc_score(ys,notas) if len(set(ys))==2 else float("nan")
        res[ex]=(round(auc,2),ys.count(0),ys.count(1)); print(nome,ex,res[ex],flush=True)
    return res
if __name__=="__main__":
    nome=sys.argv[1]; r=exame(Ouvido(nome),nome.split("/")[-1])
    json.dump(r,open(f"/tmp/medir/exame_{nome.split('/')[-1]}.json","w"))
