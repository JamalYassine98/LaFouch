"""OS NÚMEROS DO ROBÓTICO, palavra por palavra (como_se_diz.alinha diz onde cada som começa e acaba) e da fala inteira. Só mede: quem diz qual número separa o robótico do humano são as falas que o
dono julgou (o_que_o_dono_julgou) e gente de verdade.

  vibração   jitter · shimmer · hnr · fry (a parte da voz abaixo do piso da pessoa) · salto_tom_st (o maior salto do tom) · h1h2 (voz soprada)
  tubo       inclinacao (a queda dos graves para os agudos) · agudos_lisura (o quanto o som acima de 6 kHz é "listrado") · agudos_db · F1 e F2 das vogais
  movimento  sopro_tom (o quanto há de tom dentro de um s, f, z, x) · sopro_centro_hz · s_centro_hz (só o s e o z: o mais grave da palavra) · troca_max (o maior salto entre sons)
  música     micro_melodia (quanto o tom cai nas consoantes) · npvi (o ritmo das vogais) · declinacao_st_s · pausa_fundo_db (o que há dentro das pausas) · borda_zero (silêncio digital nas pontas)
  máquina    variancia_global (o quanto o timbre varia)
Pedido: {"medidas": {"audios": [{"arquivo", "texto", "lingua"}]}}"""
import json, os
import numpy as np
import lugares

SOPROS, VOGAIS = set('sfzθxʃh'), set('aeiouɛɔəɐɪʊ')


def pedido(p, saida, base):
    from pedido_de_voz import uma_a_uma
    R = []

    def uma(it):
        m = mede(it['arquivo'] if os.path.isabs(it['arquivo']) else os.path.join(base, it['arquivo']), it['texto'], it.get('lingua', 'es')); m['rotulo'] = {k: v for k, v in it.items() if k not in ('arquivo', 'texto', 'lingua')}; R.append(m)        # (o que mais o pedido disser dela)
    F = uma_a_uma(p['medidas']['audios'], lambda it: it['arquivo'], uma, 'não mediu', 160)
    for f in F: print(('OK  ' if f['ok'] else 'FALHA ') + str(f['arquivo']), flush=True)
    return {'medidas': R, 'falas': F}


def julga(r, arq, texto, lingua):
    """O JUIZ DO ROBÓTICO escreve na ficha da fala (r): cada palavra dentro dos limites de gente. O que o dono ensinou vence o do projeto; a língua sem limite nenhum não é julgada"""
    lim = next((f for d in (lugares.BANCO_PC, lugares.VERDADE) for f in [os.path.join(d, 'limites_humanos_%s.json' % lingua)] if os.path.exists(f)), None)
    if not lim: return
    LIM = {k: v for k, v in json.load(open(lim, encoding='utf-8')).items() if isinstance(v, list)}; r['palavras_medidas'] = mede(arq, texto, lingua)['palavras']
    for w in r['palavras_medidas']:
        for k, (lo, hi) in LIM.items():
            x = w.get(k)
            if isinstance(x, (int, float)) and not lo <= x <= hi: r['problemas'].append('robótico em "%s": %s %.2f %s do humano (%.2f a %.2f)' % (w['palavra'], k, x, 'acima' if x > hi else 'abaixo', lo, hi))


def mede(arq, texto, lingua):
    """→ {arquivo, texto, fala: os números da fala inteira, palavras: os de cada uma}"""
    import como_se_diz, librosa
    snd = lugares.praat().Sound(arq); sr = int(snd.sampling_frequency); y = snd.values[0].astype(np.float64); y32 = y.astype(np.float32)
    _, seg = como_se_diz.alinha(librosa.resample(y32, orig_sr=sr, target_sr=16000), texto, lingua)
    p = snd.to_pitch(time_step=0.01, pitch_floor=50, pitch_ceiling=400); F, T = p.selected_array['frequency'], p.xs(); voz = F[F > 0]
    piso = float(np.percentile(voz, 5)) * 0.8 if len(voz) else 60.0; med = float(np.median(voz)) if len(voz) else 100.0        # o piso da pessoa: os 5% mais graves dela, com folga
    M = librosa.feature.mfcc(y=y32, sr=sr, n_mfcc=20, hop_length=int(sr * 0.01), n_fft=int(sr * 0.025)); fluxo = np.r_[0, np.linalg.norm(np.diff(M[1:], axis=1), axis=0)]; P = {}
    for s in seg: P.setdefault(s['i'], []).append(dict(s, ini=s['ini_s'], fim=s['ini_s'] + s['ms'] / 1000))
    return {'arquivo': os.path.basename(arq), 'texto': texto, 'fala': _a_fala(y, y32, sr, seg, T, F, med, piso, M), 'palavras': [_a_palavra(snd, y, sr, S, T, F, med, piso, fluxo) for S in P.values()]}


def _a_palavra(snd, y, sr, S, T, F, med, piso, fluxo):
    """S = os sons dela, na ordem"""
    a, b = S[0]['ini'], max(s['fim'] for s in S); r = {'palavra': S[0]['palavra'], 'ini': round(a, 2), 'fim': round(b, 2)}; vz = [s for s in S if s['som'] in VOGAIS]
    if vz: r.update(vibracao(snd, min(s['ini'] for s in vz), max(s['fim'] for s in vz), piso))
    r.update(tubo(y, sr, a, b))
    if vz: fm = [formantes(snd, s['ini'], s['fim']) for s in vz]; r['F1'], r['F2'] = [x.get('F1') for x in fm], [x.get('F2') for x in fm]
    so = [x for x in (sopro(y, sr, s['ini'], s['fim']) for s in S if s['som'] in SOPROS) if x]; ss = [x['sopro_centro_hz'] for x in (sopro(y, sr, s['ini'], s['fim']) for s in S if s['som'] in ('s', 'z')) if x.get('sopro_centro_hz')]
    if so: r['sopro_tom'] = round(float(np.max([x.get('sopro_tom', 0) for x in so])), 3); r['sopro_centro_hz'] = round(float(np.mean([x['sopro_centro_hz'] for x in so])))
    if ss: r['s_centro_hz'] = round(float(min(ss)))
    trocas = [int(s['ini'] * 100) for s in S[1:]]
    if trocas: r['troca_max'] = round(float(max(fluxo[max(0, i - 2):i + 3].max() for i in trocas if i < len(fluxo))), 2)

    def tom(s): m = (T >= s['ini']) & (T <= s['fim']) & (F > 0); return float(np.median(12 * np.log2(F[m] / med))) if m.sum() else None
    dif = [tom(c) - tom(v) for c in S if c['som'] not in VOGAIS and c['som'] not in SOPROS for v in vz if tom(c) is not None and tom(v) is not None and abs(c['ini'] - v['ini']) < 0.15]        # o tom nas consoantes com voz, e nas vogais ao lado
    if dif: r['micro_melodia'] = round(float(np.mean(dif)), 2)
    return r


def _a_fala(y, y32, sr, seg, T, F, med, piso, M):
    import librosa
    num = lambda v, casas: round(float(v), casas) if v is not None else None
    vd = [s['ms'] for s in seg if s['som'] in VOGAIS]; npvi = 100 * np.mean([abs(a - b) / ((a + b) / 2) for a, b in zip(vd, vd[1:])]) if len(vd) > 2 else None; tv = T[F > 0]
    ini = seg[0]['ini_s'] if seg else 0; fim = seg[-1]['ini_s'] + seg[-1]['ms'] / 1000 if seg else len(y) / sr; bordas = np.r_[y[:max(1, int(ini * sr) - int(0.01 * sr))], y[int(fim * sr) + int(0.03 * sr):]]
    db = 20 * np.log10(librosa.feature.rms(y=y32, frame_length=int(sr * 0.02), hop_length=int(sr * 0.01))[0] + 1e-10); falando = db > (db.max() - 35); quietos, f = db[~falando], falando[:M.shape[1]]
    return {'npvi': num(npvi, 1), 'declinacao_st_s': num(np.polyfit(tv, 12 * np.log2(F[F > 0] / med), 1)[0] if len(tv) > 10 else None, 2), 'pausa_fundo_db': num(np.median(quietos) - db.max() if len(quietos) else None, 1),
            'borda_zero': num(np.mean(np.abs(bordas) < 1e-5) if len(bordas) else None, 3), 'variancia_global': round(float(np.mean(np.var(M[1:, f] if f.any() else M[1:], axis=1))), 2), 'tom_mediano_hz': round(med), 'piso_hz': round(piso)}


def vibracao(snd, a, b, piso):
    """as cordas: do começo da primeira vogal ao fim da última"""
    call = lugares.praat().praat.call
    try: s = snd.extract_part(from_time=a, to_time=b, preserve_times=True)
    except Exception: return {}
    if s.duration < 0.06: return {}
    pp = call(s, 'To PointProcess (periodic, cc)', 60, 400)
    r = {'jitter': _ou_nada(lambda: 100 * call(pp, 'Get jitter (local)', 0, 0, 0.0001, 0.02, 1.3)), 'shimmer': _ou_nada(lambda: 100 * call([s, pp], 'Get shimmer (local)', 0, 0, 0.0001, 0.02, 1.3, 1.6)),
         'hnr': _ou_nada(lambda: call(s.to_harmonicity_cc(0.01, 60, 0.1, 1.0), 'Get mean', 0, 0))}
    F = s.to_pitch(time_step=0.01, pitch_floor=50, pitch_ceiling=400).selected_array['frequency']; F = F[F > 0]
    if len(F) >= 3: r['fry'] = round(float(np.mean(F < piso)), 3); r['salto_tom_st'] = round(float(np.max(np.abs(np.diff(12 * np.log2(F / np.median(F)))))), 2)
    try:        # a força do primeiro harmônico ao lado da do segundo: maior = voz soprada
        f0 = float(np.median(F)); y = s.values[0]; X = 20 * np.log10(np.abs(np.fft.rfft(y * np.hanning(len(y)), 1 << 15)) + 1e-9); fr = np.fft.rfftfreq(1 << 15, 1 / s.sampling_frequency)
        h = lambda k: X[(fr > k * f0 * 0.9) & (fr < k * f0 * 1.1)].max(); r['h1h2'] = round(float(h(1) - h(2)), 2)
    except Exception: pass
    return r


def _ou_nada(f):
    try: v = f(); return None if v is None or (isinstance(v, float) and (np.isnan(v) or np.isinf(v))) else round(float(v), 3)
    except Exception: return None


def _espectro(seg, sr, n): return np.abs(np.fft.rfft(seg * np.hanning(len(seg)), n)) ** 2, np.fft.rfftfreq(n, 1 / sr)


def tubo(y, sr, a, b):
    """a boca: como a força cai dos graves para os agudos, e como são os agudos (1 = ruído liso; perto de 0 = listras)"""
    seg = y[int(a * sr):int(b * sr)]
    if len(seg) < sr * 0.04: return {}
    X, fr = _espectro(seg, sr, 1 << 14); m = (fr > 100) & (fr < 5000); hi = (fr > 6000) & (fr < min(11000, sr / 2 - 200)); r = {}
    if m.sum() > 10: r['inclinacao'] = round(float(np.polyfit(np.log2(fr[m]), 10 * np.log10(X[m] + 1e-12), 1)[0]), 2)
    if hi.sum() > 10: A = X[hi] + 1e-12; r['agudos_lisura'] = round(float(np.exp(np.mean(np.log(A))) / np.mean(A)), 3); r['agudos_db'] = round(float(10 * np.log10(A.sum() / (X[(fr > 100) & (fr < 4000)].sum() + 1e-12))), 1)
    return r


def formantes(snd, a, b):
    try:
        f = snd.extract_part(from_time=a, to_time=b, preserve_times=True).to_formant_burg(0.01, 5, 5000, 0.025, 50); F1, F2 = (f.get_value_at_time(k, (a + b) / 2) for k in (1, 2))
        return {'F1': round(F1) if F1 == F1 else None, 'F2': round(F2) if F2 == F2 else None}
    except Exception: return {}


def sopro(y, sr, a, b):
    """dentro de um s, f, z ou x: quanto há de tom (gente: quase só ruído), e a altura do sopro"""
    seg = y[int(a * sr):int(b * sr)]
    if len(seg) < sr * 0.03: return {}
    r = {}
    try: z = seg - seg.mean(); ac = np.correlate(z, z, 'full')[len(z) - 1:]; ac = ac / (ac[0] + 1e-12); r['sopro_tom'] = round(float(ac[int(sr / 400):int(sr / 60)].max()), 3)
    except Exception: pass
    X, fr = _espectro(seg, sr, 1 << 13); r['sopro_centro_hz'] = round(float((fr * X).sum() / (X.sum() + 1e-12))); return r
