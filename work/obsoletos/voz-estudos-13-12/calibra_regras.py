import re,json,random,collections,sys,torch,librosa,numpy as np,warnings;warnings.filterwarnings("ignore")
torch.set_num_threads(2); random.seed(5)
sys.path.insert(0,"/tmp/medir"); import brpt_juiz2 as J
CONS=J.CONS; VOG=J.VOG
def pares(b):
    """(regra, forma Brasil, forma Portugal) que se aplicam à palavra"""
    P=[]; v=list(b)
    for i,x in enumerate(v):
        if x in('s','z') and (i==len(v)-1 or v[i+1] in CONS): P.append(('s_fim_silaba', v, v[:i]+['ʃ']+v[i+1:]))
        if x=='tʃ': P.append(('tch', v, v[:i]+['t']+v[i+1:]))
        if x=='dʒ': P.append(('dj', v, v[:i]+['d']+v[i+1:]))
        if x=='eɪ': P.append(('ei', v, v[:i]+['ɐ','j']+v[i+1:]))
    if v and v[0] in('e','ɛ') and len(v)>2: P.append(('e_inicial', ['i']+v[1:], ['ɨ']+v[1:]))
    if v and v[-1] in('e','ɪ','y','i') and len(v)>1 and v[-2] in CONS: P.append(('e_final', v[:-1]+['i'], v[:-1]+['ɨ']))
    if v and v[-1] in('æ','a'): P.append(('a_final', v[:-1]+['a'], v[:-1]+['ɐ']))
    return [(r,J.ok(a),J.ok(p)) for r,a,p in P if J.ok(a)!=J.ok(p)]
R=[l.rstrip("\n").split("\t") for l in open("/tmp/cv/acervo/pt.tsv")]
def grupo(r):
    if "Portugal" in r[8] or re.search(r"Portugal|Lisbo|Minho|Galiza",r[7],re.I): return "PT"
    if "Brasil" in r[8] or re.search(r"Paulist|Carioca|Nordest|Mineir|Gauch|catarin|Brasil",r[7],re.I): return "BR"
by=collections.defaultdict(list); g={}
for r in R:
    x=grupo(r)
    if x and len(r[2].split())>=5: by[r[0]].append(r); g[r[0]]=x
pt=[c for c in by if g[c]=="PT"]; br=[c for c in by if g[c]=="BR"]; random.shuffle(br); br=br[:30]
D=collections.defaultdict(lambda:{"BR":[],"PT":[]})
for c in pt+br:
    for r in by[c][:6]:
        lp=J.logp(f"/tmp/cv/acervo/pt/clips/{r[1]}")
        pal=re.findall(r"[\wÀ-ÿ]+",r[2].lower()); B=[J.ok(J.base(w)) for w in pal]
        for i in range(len(pal)):
            for regra,a,p in pares(list(B[i])):
                ctx=lambda f:[x for j,m in enumerate(B) for x in (f if j==i else m)]
                D[regra][g[c]].append((c,J.ctc(lp,ctx(a))-J.ctc(lp,ctx(p))))
    print(g[c],c[:8],flush=True)
json.dump({k:v for k,v in D.items()},open("/tmp/medir/calibra_regras.json","w"))
from sklearn.metrics import roc_auc_score
for regra,v in D.items():
    yb=[d for _,d in v["BR"]]; yp=[d for _,d in v["PT"]]
    if len(yb)<5 or len(yp)<5: print(regra,"poucos",len(yb),len(yp)); continue
    auc=roc_auc_score([0]*len(yb)+[1]*len(yp),yb+yp)
    print(f"{regra:14s} BR mediana {np.median(yb):6.2f} (n={len(yb)})  PT mediana {np.median(yp):6.2f} (n={len(yp)})  separa(AUC)={auc:.2f}")
