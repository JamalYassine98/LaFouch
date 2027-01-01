"""O RITMO E A MELODIA de uma fala: a velocidade, as pausas, o "s", e quanto o tom sobe e cai no fim. A mesma medida serve para gente de verdade (os espelhos) e para o robô; e os dois juízes, que
põem uma ao lado da outra.

    python3 ritmo.py <som.wav> […]        os números de cada um
    python3 ritmo.py --espelho <pasta>    o resumo de gente de verdade: só voz de homem, sem música, em janelas de 6 segundos"""
import glob, json, re, sys
import librosa, numpy as np
SR = 16000; HOP = 160        # 10 milésimos de segundo por quadro


def julga(r, y, texto, F):
    """O JUIZ DO RITMO escreve na ficha da fala (r) os números e os problemas. F = o que gente de verdade faz (como_soou.faixa)"""
    d = medir(y); longas = [p for p in d['pausas'] if p >= 250]; P = r['problemas']
    r['ritmo'] = {'silabas_por_s': round(d['sil_s'], 2), 'pausas_ms': d['pausas'], 's_ms': d['s_ms'], 's_centro_hz': round(d['s_centro'])}
    lo, hi = F['silabas_por_s']
    if not lo <= d['sil_s'] <= hi: P.append('velocidade %.2f sílabas/s (nativo %.2f–%.2f)' % (d['sil_s'], lo, hi))
    P += ['pausa de %d ms (nativo até %d)' % (p, F['pausa_longa_ms'][1]) for p in longas if p > F['pausa_longa_ms'][1]]
    pontos = len(re.findall(r'[.!?…]\s+\S', texto))
    if pontos and len(longas) < pontos: P.append('sem pausa no fim de frase (%d de %d)' % (len(longas), pontos))
    P += ['"s" esticado: %d ms (nativo até %d)' % (s, F['s_ms_max']) for s in d['s_ms'] if s > F['s_ms_max']]


def julga_melodia(r, y, texto, F):
    """O JUIZ DA MELODIA: a pergunta sobe na última sílaba forte, e não despenca no fim"""
    m = r['melodia'] = melodia(y); Q, P = F.get('pergunta'), r['problemas']
    if not Q or not texto.strip().endswith('?'): return
    if not m: P.append('melodia: não deu para medir o tom'); return
    if m['sobe_st'] < Q['sobe_st'][0]: P.append('melodia de afirmação: a pergunta sobe %.1f semitons (referência %.1f–%.1f)' % (m['sobe_st'], Q['sobe_st'][0], Q['sobe_st'][2]))
    if m['cai_st'] > Q['cai_st'][2]: P.append('fim de afirmação: a pergunta cai %.1f semitons no fim (referência até %.1f)' % (m['cai_st'], Q['cai_st'][2]))


def medir(y):
    """→ {sil_s: sílabas por segundo, pausas e s_ms: a duração de cada uma, s_centro: a altura do "s", s_vs_vogal}, ou None: curta demais para medir"""
    S = np.abs(librosa.stft(y, n_fft=400, hop_length=HOP)) ** 2; f = librosa.fft_frequencies(sr=SR, n_fft=400); tot = S.sum(0) + 1e-12; db = 10 * np.log10(tot); agudo = S[f >= 4000].sum(0) / tot
    lim = np.percentile(db, 95) - 35; fala = db > lim; idx = np.where(fala)[0]
    if len(idx) < 50: return None
    seg = fala[idx[0]:idx[-1] + 1]; pausas = [n * 10 for n in _seguidos(~seg) if n >= 8]; sib = (agudo > 0.55) & fala; vog = fala & (agudo < 0.2)        # o "s": mais da metade da força acima de 4 kHz
    Ps = S[:, sib].mean(1) if sib.any() else np.zeros(len(f)); env = np.convolve(np.where(vog, db, lim), np.ones(5) / 5, 'same'); t_fala = (len(seg) - sum(pausas) / 10) / 100
    silabas = librosa.util.peak_pick(env, pre_max=6, post_max=6, pre_avg=10, post_avg=10, delta=2.5, wait=9)        # cada sílaba é um pico de força das vogais
    return dict(sil_s=len(silabas) / t_fala if t_fala else 0, pausas=pausas, s_ms=[n * 10 for n in _seguidos(sib) if n >= 3], s_centro=float((f * Ps).sum() / (Ps.sum() + 1e-12)),
                s_vs_vogal=float(db[sib].mean() - db[vog].mean()) if sib.any() and vog.any() else 0)


def _seguidos(V):
    """quantos seguidos há em cada trecho (o que ainda não acabou no fim não conta)"""
    R, n = [], 0
    for v in V:
        if v: n += 1
        elif n: R.append(n); n = 0
    return R


def melodia(y, sr=SR):
    """em semitons, em volta do tom do meio da própria fala → {sobe_st: do meio ao pico do fim, cai_st: do pico ao último som, faixa_st}, ou None"""
    f0, vz, _ = librosa.pyin(y, fmin=65, fmax=450, sr=sr, hop_length=160)
    st = 12 * np.log2(f0[vz] / np.nanmedian(f0[vz])) if vz.sum() > 10 else None
    if st is None or len(st) < 20: return None
    n = len(st); pico = float(np.max(st[int(n * .6):])); ult = float(np.median(st[-max(3, n // 20):]))
    return {'sobe_st': round(pico - float(np.median(st[int(n * .3):int(n * .6)])), 1), 'cai_st': round(pico - ult, 1), 'faixa_st': round(float(np.percentile(st, 95) - np.percentile(st, 5)), 1)}


def resumo(L):
    """as medidas de várias falas → o meio de cada uma"""
    P = [p for d in L for p in d['pausas']]; curtas, longas, Sm = [p for p in P if p < 250], [p for p in P if p >= 250], [s for d in L for s in d['s_ms']]; q = lambda a, p: float(np.percentile(a, p)) if a else 0
    return dict(silabas_por_s=round(np.median([d['sil_s'] for d in L]), 2), pausa_curta_ms=round(q(curtas, 50)), pausa_longa_ms=round(q(longas, 50)), pausa_longa_p90=round(q(longas, 90)), s_duracao_ms=round(q(Sm, 50)),
                s_duracao_p90=round(q(Sm, 90)), s_centro_hz=round(np.median([d['s_centro'] for d in L])), s_vs_vogal_db=round(np.median([d['s_vs_vogal'] for d in L]), 1))


def _de_homem_sem_musica(w):
    f0 = librosa.yin(w, fmin=70, fmax=300, sr=SR, hop_length=320); rms = librosa.feature.rms(y=w, hop_length=320)[0][:len(f0)]; vz = f0[rms > np.percentile(rms, 60)]
    return len(vz) >= 20 and 85 <= np.median(vz) <= 150 and np.std(vz) <= 45


if __name__ == '__main__':
    le = lambda f: librosa.load(f, sr=SR)[0]
    if sys.argv[1] == '--espelho':
        L = [medir(w) for f in glob.glob(sys.argv[2] + '/*.wav') for y in [le(f)] for i in range(0, len(y) - 6 * SR, 6 * SR) for w in [y[i:i + 6 * SR]] if _de_homem_sem_musica(w)]; L = [d for d in L if d]
        print(json.dumps(dict(resumo(L), janelas=len(L)), ensure_ascii=False))
    else:
        for f in sys.argv[1:]: d = medir(le(f)); print(f.split('/')[-1], json.dumps(dict(resumo([d]), pausas=d['pausas']), ensure_ascii=False))
