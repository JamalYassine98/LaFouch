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
G={k:dict(np.load(A+'/impressoes-%s.npz'%k,allow_pickle=True)) for k in ('xlsr','whisper','ecapa')}
rows=[l.rstrip('\n').split('\t') for l in open(A+'/pt.tsv',encoding='utf-8')]
pess=collections.defaultdict(list); quem={}
for r in rows:
    g=lado(r[7],r[8]); p=os.path.join(A,'pt','clips',r[1])
    if g and all(p in G[k] for k in G): pess[r[0]].append(p); quem[r[0]]=g
ps=[p for c in pess for p in pess[c]]; Y=np.array([quem[c]=='PT' for c in pess for p in pess[c]]); P=np.array([c for c in pess for p in pess[c]])
spk=sorted(set(P))
def cv(F,C=0.1,k=5,seed=1):
    random.seed(seed); sp=list(spk); random.shuffle(sp); acc=[]
    for f in [sp[i::k] for i in range(k)]:
        te=np.isin(P,f); tr=~te; w=np.where(Y[tr],(~Y[tr]).sum()/Y[tr].sum(),1.0)
        m=make_pipeline(StandardScaler(),LogisticRegression(C=C,max_iter=5000)).fit(F[tr],Y[tr],logisticregression__sample_weight=w)
        pr=m.predict(F[te]); acc.append(((pr==Y[te])[Y[te]].mean()+(pr==Y[te])[~Y[te]].mean())/2)
    return round(float(np.mean(acc)),4)
X={k:np.array([G[k][p] for p in ps]) for k in G}
print('falas',len(ps),'PT',Y.sum(),'pessoas',len(spk))
for i,L in enumerate((4,6,8,10,12)):
    print('whisper camada',L,[cv(X['whisper'][:,i],C) for C in (0.01,0.1)],flush=True)
print('ecapa',[cv(X['ecapa'].reshape(len(ps),-1),C) for C in (0.01,0.1,1)],flush=True)
mix=np.concatenate([X['whisper'][:,3],X['ecapa'].reshape(len(ps),-1),X['xlsr'][:,1]],1)
print('juntos (whisper10+ecapa+xlsr9)',[cv(mix,C) for C in (0.01,0.1)],flush=True)
