import pickle, numpy as np, librosa, soundfile as sf, json
from sklearn.cluster import AgglomerativeClustering
from kokoro import KPipeline
it = pickle.load(open("/tmp/camara/itens.pkl","rb"))
X = np.array([i[4] for i in it])
lab = AgglomerativeClustering(n_clusters=None, metric="cosine", linkage="average", distance_threshold=0.25).fit(X).labels_
grupos = {}
for i,l in enumerate(lab): grupos.setdefault(l,[]).append(i)
esc = [g for g in grupos.values() if len(g) >= 2]
esc.sort(key=lambda g: -len(g))
p = KPipeline(lang_code="p", repo_id="hexgrad/Kokoro-82M")
NUM = ["um","dois","três","quatro","cinco","seis","sete","oito","nove","dez","onze","doze","treze","catorze","quinze","dezesseis","dezessete","dezoito","dezenove","vinte","vinte e um","vinte e dois","vinte e três","vinte e quatro","vinte e cinco","vinte e seis","vinte e sete","vinte e oito","vinte e nove","trinta","trinta e um","trinta e dois","trinta e três","trinta e quatro","trinta e cinco","trinta e seis"]
saida, mapa = [], {}
sil = np.zeros(int(24000*0.6))
for n, g in enumerate(esc[:36], 1):
    melhor = max(g, key=lambda i: it[i][3])
    f, s = it[melhor][0], it[melhor][1]
    y, _ = librosa.load(f, sr=24000, offset=s/16000, duration=6.0)
    y = y / (np.abs(y).max() + 1e-6) * 0.7
    fala = np.concatenate([np.asarray(r.audio) for r in p(f"Número {NUM[n-1]}.", voice="pf_dora", speed=1.0)])
    saida += [fala*0.6, sil, y, sil, sil]
    mapa[n] = {"janelas": [(it[i][0], it[i][1]) for i in g], "tom": float(it[melhor][2])}
sf.write("/mnt/user-data/outputs/semp-teste/neutro/rodada-locutores.wav", np.concatenate(saida), 24000)
json.dump(mapa, open("/tmp/camara/mapa.json","w"))
print("locutores:", len(mapa), "duração min:", round(len(np.concatenate(saida))/24000/60,1))
