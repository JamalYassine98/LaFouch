import sys,re,json,librosa,numpy as np
sys.path.insert(0,"/tmp/medir"); import exame_ouvido as X
o=X.Ouvido("facebook/wav2vec2-xlsr-53-espeak-cv-ft")
def julga(audio,texto):
    y=librosa.load(audio,sr=16000)[0]; lp=o.lp(y); pal=re.findall(r"[\wÀ-ÿ]+",texto.lower())
    base=[X.toks(X.forma(w,"Brazil") or "",o.V) for w in pal]; out=[]
    for i,w in enumerate(pal):
        tb=base[i]
        if not tb: continue
        ctx=lambda t:[x for j,m in enumerate(base) for x in (t if j==i else m)]
        lb=o.ctc(lp,ctx(tb)); pior=None
        for tag in ("Rio-de-Janeiro","Portugal","Southern","Caipira"):
            for f in X.W.get(w,{}).get(tag,[]):
                t=X.toks(f,o.V)
                if t and t!=tb:
                    d=lb-o.ctc(lp,ctx(t))
                    if pior is None or d>pior[1]: pior=(tag,round(d,1))
        if pior and pior[1]>0: out.append((w,)+pior)
    return out
F=["Bom dia, senhor. Conferi o caixa de ontem, e está tudo em ordem.","Senhor, a venda não salvou. Já sei a causa, e posso corrigir agora.","Com licença, senhor. Três clientes aguardam o retorno sobre as armações."]
B="/mnt/user-data/uploads/Stella/central/resultados/"
for i,(a,d) in enumerate([("esboco-br1-argus-1/tomada-01","esboco-grafia-1/tomada-01"),("esboco-br1-argus-2/tomada-02","esboco-grafia-2/tomada-01"),("esboco-br1-argus-3/tomada-01","esboco-grafia-3/tomada-03")]):
    ra=julga(B+a+".wav",F[i]); rd=julga(B+d+".wav",F[i])
    print(f"frase {i+1}: ANTES {len(ra)} palavras fora do neutro {ra}\n         DEPOIS {len(rd)} palavras fora do neutro {rd}")
