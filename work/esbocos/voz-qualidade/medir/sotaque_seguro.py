# a régua que sabe quando NÃO sabe: só dá veredito quando está segura; o resto vira "dúvida" (vai ao ouvido do dono)
import numpy as np, random
exec(open(__import__('os').path.join(__import__('os').path.dirname(__file__), 'sotaque_ouvidos.py')).read().split("print('falas'")[0])
mix=np.concatenate([X['whisper'][:,3],X['ecapa'].reshape(len(ps),-1),X['xlsr'][:,1]],1)
probs=np.zeros(len(Y)); random.seed(1); sp=list(spk); random.shuffle(sp)
for f in [sp[i::5] for i in range(5)]:
    te=np.isin(P,f); tr=~te; w=np.where(Y[tr],(~Y[tr]).sum()/Y[tr].sum(),1.0)
    m=make_pipeline(StandardScaler(),LogisticRegression(C=0.01,max_iter=5000)).fit(mix[tr],Y[tr],logisticregression__sample_weight=w)
    probs[te]=m.predict_proba(mix[te])[:,1]
conf=np.abs(probs-0.5)*2; pred=probs>0.5
for c in (0,0.5,0.7,0.8,0.9,0.95):
    s=conf>=c; print('segurança ≥%.2f: responde %.0f%% das frases · acerto %.1f%%'%(c,100*s.mean(),100*(pred[s]==Y[s]).mean()))
