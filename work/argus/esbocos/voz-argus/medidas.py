"""Régua de ritmo e de 's' — mede pausas, velocidade de fala e o som de 's'.
Mesma medida para a voz nativa (espelho: Rádio Câmara, CC BY) e para as vozes do robô.
Uso: python3 medidas.py arquivo.wav [...]   |   python3 medidas.py --espelho pasta/"""
import sys, glob, numpy as np, librosa, json
SR = 16000; HOP = 160  # 10 ms

def base(y):
    S = np.abs(librosa.stft(y, n_fft=400, hop_length=HOP)) ** 2
    f = librosa.fft_frequencies(sr=SR, n_fft=400)
    tot = S.sum(0) + 1e-12
    db = 10 * np.log10(tot)
    hi = S[f >= 4000].sum(0) / tot
    return S, f, db, hi

def medir(y, voz_masc=False):
    S, f, db, hi = base(y)
    lim = np.percentile(db, 95) - 35
    fala = db > lim
    # pausas internas (>= 80 ms), por tamanho
    idx = np.where(fala)[0]
    if len(idx) < 50: return None
    seg = fala[idx[0]:idx[-1] + 1]
    pausas, c = [], 0
    for v in seg:
        if not v: c += 1
        else:
            if c >= 8: pausas.append(c * 10)
            c = 0
    # 's': quadros de fala com >55% da energia acima de 4 kHz
    sib = (hi > 0.55) & fala
    segs, c = [], 0
    for v in sib:
        if v: c += 1
        else:
            if c >= 3: segs.append(c * 10)
            c = 0
    Ps = S[:, sib].mean(1) if sib.any() else np.zeros(len(f))
    cen = float((f * Ps).sum() / (Ps.sum() + 1e-12))
    vog = fala & (hi < 0.2)
    s_rel = float(db[sib].mean() - db[vog].mean()) if sib.any() and vog.any() else 0
    # sílabas por segundo de fala (picos de energia de vogal, método de De Jong simplificado)
    env = np.where(vog, db, lim)
    env = np.convolve(env, np.ones(5) / 5, 'same')
    pk = librosa.util.peak_pick(env, pre_max=6, post_max=6, pre_avg=10, post_avg=10, delta=2.5, wait=9)
    t_fala = (len(seg) - sum(pausas) / 10) / 100
    return dict(sil_s=len(pk) / t_fala if t_fala else 0, pausas=pausas, s_ms=segs, s_centro=cen, s_vs_vogal=s_rel)

def resumo(L):
    P = [p for d in L for p in d['pausas']]; Sm = [s for d in L for s in d['s_ms']]
    q = lambda a, p: float(np.percentile(a, p)) if a else 0
    return dict(silabas_por_s=round(np.median([d['sil_s'] for d in L]), 2),
                pausa_curta_ms=round(q([p for p in P if p < 250], 50)),  # vírgula / respiro
                pausa_longa_ms=round(q([p for p in P if p >= 250], 50)),  # fim de frase
                pausa_longa_p90=round(q([p for p in P if p >= 250], 90)),
                s_duracao_ms=round(q(Sm, 50)), s_duracao_p90=round(q(Sm, 90)),
                s_centro_hz=round(np.median([d['s_centro'] for d in L])),
                s_vs_vogal_db=round(np.median([d['s_vs_vogal'] for d in L]), 1))

if __name__ == '__main__':
    if sys.argv[1] == '--espelho':
        L = []
        for fn in glob.glob(sys.argv[2] + '/*.wav'):
            y, _ = librosa.load(fn, sr=SR)
            for i in range(0, len(y) - 6 * SR, 6 * SR):  # janelas de 6 s, só voz masculina sem música
                w = y[i:i + 6 * SR]
                f0 = librosa.yin(w, fmin=70, fmax=300, sr=SR, hop_length=320)
                rms = librosa.feature.rms(y=w, hop_length=320)[0][:len(f0)]
                vz = f0[rms > np.percentile(rms, 60)]
                if len(vz) < 20 or not (85 <= np.median(vz) <= 150) or np.std(vz) > 45: continue
                d = medir(w)
                if d: L.append(d)
        r = resumo(L); r['janelas'] = len(L); print(json.dumps(r, ensure_ascii=False))
    else:
        for fn in sys.argv[1:]:
            y, _ = librosa.load(fn, sr=SR); d = medir(y)
            r = resumo([d]); r['pausas'] = d['pausas']; print(fn.split('/')[-1], json.dumps(r, ensure_ascii=False))
