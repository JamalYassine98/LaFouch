import json,numpy as np,librosa
d=json.load(open("/tmp/medir/brutos.json"))
K=["dur","f0","f0_faixa_st","f0_var_st","silabas_s","pausa_pct","pausas","jitter","shimmer","hnr","sibilo_pct","brilho_db","centroide","F1","F2","queda_final_st"]
res={}
for L in ["pt","es"]:
    ks=[k for k in d if k.startswith(L)]
    print(f"\n== {L.upper()} ({len(ks)} frases) ==   Claude | Argus | dif | Argus>Claude em")
    for m in K:
        c=np.array([d[k]["claude"][m] for k in ks]); a=np.array([d[k]["argus"][m] for k in ks])
        print(f"{m:15s} {np.median(c):8.2f} {np.median(a):8.2f} {np.median(a)-np.median(c):+8.2f}  {np.mean(a>c)*100:4.0f}%")
    # contorno melodico alinhado
    cors=[];
    for k in ks:
        C=d[k]["claude"];A=d[k]["argus"]
        mc=np.array(C["_mf"]);ma=np.array(A["_mf"])
        D,wp=librosa.sequence.dtw(X=mc,Y=ma,metric="cosine")
        fc=np.array(C["_f"]);fa=np.array(A["_f"])
        pc=[];pa=[]
        for i,j in wp[::-1]:
            if i<len(fc) and j<len(fa) and fc[i]>0 and fa[j]>0: pc.append(12*np.log2(fc[i]));pa.append(12*np.log2(fa[j]))
        if len(pc)>20: cors.append(np.corrcoef(pc,pa)[0,1])
    print(f"forma da melodia (correl. Claude×Argus, mesma frase): mediana {np.median(cors):.2f}  (1=idêntica, 0=nada a ver)")
    # razão de duração
    r=[d[k]["argus"]["dur"]/d[k]["claude"]["dur"] for k in ks]
    print(f"duração Argus/Claude: {np.median(r):.2f}")
