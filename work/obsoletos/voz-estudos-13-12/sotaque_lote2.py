import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo (a escola: casa.pc_escola)
import numpy as np, re, collections, random, os
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
A=casa.pc_escola('acervo')
PT=r'Portugal|Lisbo|Porto|Minho|Alentej|Algarve|Açores|Madeira|europeu|European'
BR=r'Brasil|Brazil|Carioca|Paulist|São Paulo|Sul|Gauch|Gaúch|catarin|Paran|Rio Grande|Nordest|Baian|Mineir|Minas|Nortist|Ceará|Pernambuc|Bras[ií]lia|Goi'
def lado(a,v):
    t='%s %s'%(a,v); p,b=bool(re.search(PT,t,re.I)),bool(re.search(BR,t,re.I)); return 'PT' if p and not b else 'BR' if b and not p else None
W=dict(np.load(A+'/impressoes-whisper-todas.npz',allow_pickle=True)); E=dict(np.load(A+'/impressoes-ecapa-todas.npz',allow_pickle=True))
X=[];Y=[];P=[]
for l in open(A+'/pt.tsv',encoding='utf-8'):
    r=l.rstrip('\n').split('\t'); p=os.path.join(A,'pt','clips',r[1]); g=lado(r[7],r[8])
    if g and p in W and p in E: X.append(np.concatenate([W[p][2],W[p][3],E[p].reshape(-1)])); Y.append(g=='PT'); P.append(r[0])
X=np.array(X);Y=np.array(Y);P=np.array(P); spk=sorted(set(P)); print('falas',len(X),'PT',Y.sum(),'pessoas',len(spk))
for C in (0.003,0.01,0.03):
    probs=np.zeros(len(Y)); random.seed(1); sp=list(spk); random.shuffle(sp)
    for f in [sp[i::5] for i in range(5)]:
        te=np.isin(P,f); tr=~te; w=np.where(Y[tr],(~Y[tr]).sum()/Y[tr].sum(),1.0)
        m=make_pipeline(StandardScaler(),LogisticRegression(C=C,max_iter=6000)).fit(X[tr],Y[tr],logisticregression__sample_weight=w); probs[te]=m.predict_proba(X[te])[:,1]
    pred=probs>0.5; bal=((pred==Y)[Y].mean()+(pred==Y)[~Y].mean())/2; conf=np.abs(probs-0.5)*2
    linha=['C=%g tudo %.1f%%'%(C,100*bal)]
    for c in (0.8,0.9):
        s=conf>=c; linha.append('seg≥%.1f: responde %.0f%% acerta %.1f%%'%(c,100*s.mean(),100*(pred[s]==Y[s]).mean()))
    print(' · '.join(linha),flush=True)
