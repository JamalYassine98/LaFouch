"""MEDIDAS DO ROBÓTICO (dono 03/12 22:38–22:46; esbocos/voz-fonemas/ESTUDO-ROBOTICO.md): os números de cada camada da voz, PALAVRA POR
PALAVRA (o alinhamento forçado diz onde cada som começa e termina) e da fala inteira. Só mede — quem descobre QUAL número separa o robótico
do humano são os dados: o BANCO DE ERROS (regua/erros/, o que o ouvido do dono julgou) e a verdade humana (os paraguaios).
Os números (o nº entre parênteses é o item do estudo):
  vibração: jitter (1,3) · shimmer (2) · hnr (4) · fry = parte da voz abaixo do piso da pessoa (5) · salto_tom_st = maior salto de tom em 10 ms (3)
            · h1h2 (6, sopro)
  tubo:     inclinacao = queda dos graves para os agudos, dB/oitava (9) · agudos_lisura = quão "listrado" é o som acima de 6 kHz (12)
            · F1/F2 das vogais (10)
  movimento: sopro_tom = periodicidade dentro de s/f/z/θ/x (13) · sopro_centro_hz (14) · troca_max = maior salto do espectro entre sons (15)
  música:   micro_melodia = o quanto o tom cai nas consoantes (22) · npvi = ritmo das vogais (24) · declinacao_st_s (21)
            · pausa_fundo_db = o que há dentro das pausas (27) · borda_zero = silêncio digital nas pontas (32)
  máquina:  variancia_global = o quanto o timbre varia na fala (29)
Pedido: {"setor": "voz", "id": "...", "medidas": {"audios": [{"arquivo", "texto", "lingua"}]}}"""
import os, json, time
import numpy as np

SOPROS = set('sfzθxʃh')
VOG = set('aeiouɛɔəɐɪʊ')


def _pm():
    import melodia; return melodia._parselmouth()


def _safe(f, *a):
    try:
        v = f(*a); return None if v is None or (isinstance(v, float) and (np.isnan(v) or np.isinf(v))) else round(float(v), 3)
    except Exception: return None


def vibracao(snd, a, b, piso):
    pm = _pm(); call = pm.praat.call
    try: s = snd.extract_part(from_time=a, to_time=b, preserve_times=True)
    except Exception: return {}
    if s.duration < 0.06: return {}
    pp = call(s, 'To PointProcess (periodic, cc)', 60, 400)
    r = {'jitter': _safe(lambda: 100 * call(pp, 'Get jitter (local)', 0, 0, 0.0001, 0.02, 1.3)),
         'shimmer': _safe(lambda: 100 * call([s, pp], 'Get shimmer (local)', 0, 0, 0.0001, 0.02, 1.3, 1.6)),
         'hnr': _safe(lambda: call(s.to_harmonicity_cc(0.01, 60, 0.1, 1.0), 'Get mean', 0, 0))}
    p = s.to_pitch(time_step=0.01, pitch_floor=50, pitch_ceiling=400); F = p.selected_array['frequency']; F = F[F > 0]
    if len(F) >= 3:
        st = 12 * np.log2(F / np.median(F))
        r['fry'] = round(float(np.mean(F < piso)), 3)
        r['salto_tom_st'] = round(float(np.max(np.abs(np.diff(st)))), 2)
    # H1–H2 no meio da parte com voz: força do 1º harmônico × o 2º (voz soprosa = maior)
    try:
        f0 = float(np.median(F)); y = s.values[0]; sr = s.sampling_frequency
        X = 20 * np.log10(np.abs(np.fft.rfft(y * np.hanning(len(y)), 1 << 15)) + 1e-9); fr = np.fft.rfftfreq(1 << 15, 1 / sr)
        h = lambda k: X[(fr > k * f0 * 0.9) & (fr < k * f0 * 1.1)].max()
        r['h1h2'] = round(float(h(1) - h(2)), 2)
    except Exception: pass
    return r


def tubo(y, sr, a, b):
    seg = y[int(a * sr):int(b * sr)]
    if len(seg) < sr * 0.04: return {}
    X = np.abs(np.fft.rfft(seg * np.hanning(len(seg)), 1 << 14)) ** 2; fr = np.fft.rfftfreq(1 << 14, 1 / sr)
    m = (fr > 100) & (fr < 5000); r = {}
    if m.sum() > 10:
        r['inclinacao'] = round(float(np.polyfit(np.log2(fr[m]), 10 * np.log10(X[m] + 1e-12), 1)[0]), 2)
    hi = (fr > 6000) & (fr < min(11000, sr / 2 - 200))
    if hi.sum() > 10:   # lisura espectral (1 = ruído liso, perto de 0 = listras/tons) e quanto dos agudos existe
        P = X[hi] + 1e-12; r['agudos_lisura'] = round(float(np.exp(np.mean(np.log(P))) / np.mean(P)), 3)
        r['agudos_db'] = round(float(10 * np.log10(P.sum() / (X[(fr > 100) & (fr < 4000)].sum() + 1e-12))), 1)
    return r


def formantes(snd, a, b):
    try:
        f = snd.extract_part(from_time=a, to_time=b, preserve_times=True).to_formant_burg(0.01, 5, 5000, 0.025, 50)
        t = (a + b) / 2; F1, F2 = f.get_value_at_time(1, t), f.get_value_at_time(2, t)
        return {'F1': round(F1) if F1 == F1 else None, 'F2': round(F2) if F2 == F2 else None}
    except Exception: return {}


def sopro(snd, y, sr, a, b):
    seg = y[int(a * sr):int(b * sr)]
    if len(seg) < sr * 0.03: return {}
    r = {}
    try:   # periodicidade: o maior pico da autocorrelação normalizada entre 2,5 e 16 ms (humano ≈ ruído = baixo)
        z = seg - seg.mean(); ac = np.correlate(z, z, 'full')[len(z) - 1:]; ac = ac / (ac[0] + 1e-12)
        r['sopro_tom'] = round(float(ac[int(sr / 400):int(sr / 60)].max()), 3)
    except Exception: pass
    X = np.abs(np.fft.rfft(seg * np.hanning(len(seg)), 1 << 13)) ** 2; fr = np.fft.rfftfreq(1 << 13, 1 / sr)
    r['sopro_centro_hz'] = round(float((fr * X).sum() / (X.sum() + 1e-12)))
    return r


def mede(arq, texto, lingua):
    import librosa, estudo
    pm = _pm(); snd = pm.Sound(arq); sr0 = int(snd.sampling_frequency)
    y = snd.values[0].astype(np.float64); y16 = librosa.resample(y.astype(np.float32), orig_sr=sr0, target_sr=16000)
    pal, seg = estudo.alinha(y16, texto, lingua)
    p = snd.to_pitch(time_step=0.01, pitch_floor=50, pitch_ceiling=400); F = p.selected_array['frequency']; T = p.xs()
    Fv = F[F > 0]; piso = float(np.percentile(Fv, 5)) * 0.8 if len(Fv) else 60.0   # o piso DA PESSOA (5% mais grave, com folga)
    med = float(np.median(Fv)) if len(Fv) else 100.0
    # MFCC uma vez (troca entre sons, variância global)
    M = librosa.feature.mfcc(y=y.astype(np.float32), sr=sr0, n_mfcc=20, hop_length=int(sr0 * 0.01), n_fft=int(sr0 * 0.025))
    fluxo = np.r_[0, np.linalg.norm(np.diff(M[1:], axis=1), axis=0)]
    P = {}
    for sg in seg:   # os sons de cada palavra, pela ordem dela na frase (sg['i'] = qual palavra)
        a = sg['ini_s']; b = a + sg['ms'] / 1000
        d = P.setdefault(sg.get('i', sg['palavra']), {'palavra': sg['palavra'], 'sons': [], 'ini': a, 'fim': b})
        d['fim'] = max(d['fim'], b); d['sons'].append({'som': sg['som'], 'ini': a, 'fim': b, 'certeza': sg['certeza']})
    palavras = []
    for d in P.values():
        a, b = d['ini'], d['fim']; r = {'palavra': d['palavra'], 'ini': round(a, 2), 'fim': round(b, 2)}
        vz = [s for s in d['sons'] if s['som'] in VOG]
        if vz: r.update(vibracao(snd, min(s['ini'] for s in vz), max(s['fim'] for s in vz), piso))
        r.update(tubo(y, sr0, a, b))
        if vz:
            fm = [formantes(snd, s['ini'], s['fim']) for s in vz]; r['F1'] = [x.get('F1') for x in fm]; r['F2'] = [x.get('F2') for x in fm]
        so = [sopro(snd, y, sr0, s['ini'], s['fim']) for s in d['sons'] if s['som'] in SOPROS]
        so = [x for x in so if x]
        if so:
            r['sopro_tom'] = round(float(np.max([x.get('sopro_tom', 0) for x in so])), 3)
            r['sopro_centro_hz'] = round(float(np.mean([x['sopro_centro_hz'] for x in so])))
        # o "S" sozinho (dono 03/12 23:39: "esfuerXo, fraXe" — o s soando como x/ch): o centro de cada s/z da palavra, SEM misturar com o f
        # (o s humano é agudo; o "x"/ch é mais grave) — vale o mais grave da palavra
        ss = [sopro(snd, y, sr0, x['ini'], x['fim']) for x in d['sons'] if x['som'] in ('s', 'z')]
        ss = [x['sopro_centro_hz'] for x in ss if x.get('sopro_centro_hz')]
        if ss: r['s_centro_hz'] = round(float(min(ss)))
        bs = [int(s['ini'] * 100) for s in d['sons'][1:]]   # quadros de 10 ms nas trocas de som
        if bs: r['troca_max'] = round(float(max(fluxo[max(0, i - 2):i + 3].max() for i in bs if i < len(fluxo))), 2)
        # micro-melodia: tom nas consoantes com voz × nas vogais vizinhas (st)
        cs = [s for s in d['sons'] if s['som'] not in VOG and s['som'] not in SOPROS]
        def tom(s0, s1):
            m = (T >= s0) & (T <= s1) & (F > 0); return float(np.median(12 * np.log2(F[m] / med))) if m.sum() else None
        dif = [tom(c['ini'], c['fim']) - tom(v['ini'], v['fim']) for c in cs for v in vz if tom(c['ini'], c['fim']) is not None and tom(v['ini'], v['fim']) is not None and abs(c['ini'] - v['ini']) < 0.15]
        if dif: r['micro_melodia'] = round(float(np.mean(dif)), 2)
        palavras.append(r)
    # a fala inteira
    vd = [s['ms'] for s in seg if s['som'] in VOG]
    npvi = 100 * np.mean([abs(vd[i] - vd[i + 1]) / ((vd[i] + vd[i + 1]) / 2) for i in range(len(vd) - 1)]) if len(vd) > 2 else None
    tv = T[F > 0]; sv = 12 * np.log2(F[F > 0] / med)
    decl = float(np.polyfit(tv, sv, 1)[0]) if len(tv) > 10 else None
    ini = seg[0]['ini_s'] if seg else 0; fim = (seg[-1]['ini_s'] + seg[-1]['ms'] / 1000) if seg else snd.duration
    bordas = np.r_[y[:max(1, int(ini * sr0) - int(0.01 * sr0))], y[int(fim * sr0) + int(0.03 * sr0):]]
    rms = librosa.feature.rms(y=y.astype(np.float32), frame_length=int(sr0 * 0.02), hop_length=int(sr0 * 0.01))[0]
    db = 20 * np.log10(rms + 1e-10); falando = db > (db.max() - 35)
    quietos = db[~falando]
    fala = {'npvi': round(float(npvi), 1) if npvi is not None else None, 'declinacao_st_s': round(decl, 2) if decl is not None else None,
            'pausa_fundo_db': round(float(np.median(quietos) - db.max()), 1) if len(quietos) else None,
            'borda_zero': round(float(np.mean(np.abs(bordas) < 1e-5)), 3) if len(bordas) else None,
            'variancia_global': round(float(np.mean(np.var(M[1:, falando[:M.shape[1]]] if falando[:M.shape[1]].any() else M[1:], axis=1))), 2),
            'tom_mediano_hz': round(med), 'piso_hz': round(piso)}
    return {'arquivo': os.path.basename(arq), 'texto': texto, 'fala': fala, 'palavras': palavras}


def roda(pedido, saida, base='.'):
    os.makedirs(saida, exist_ok=True); t = time.time(); res = {'setor': 'voz', 'medidas': [], 'falas': []}
    for it in pedido['medidas']['audios']:
        arq = it['arquivo'] if os.path.isabs(it['arquivo']) else os.path.join(base, it['arquivo'])
        try:
            m = mede(arq, it['texto'], it.get('lingua', 'es')); m['rotulo'] = {k: v for k, v in it.items() if k not in ('arquivo', 'texto', 'lingua')}   # o veredito do dono etc. (não pisa nas medidas)
            res['medidas'].append(m); res['falas'].append({'arquivo': it['arquivo'], 'ok': True, 'problemas': []})
        except Exception as e:
            res['falas'].append({'arquivo': it['arquivo'], 'ok': False, 'problemas': ['não mediu: %s: %s' % (type(e).__name__, str(e)[:160])]})
        print(('OK  ' if res['falas'][-1]['ok'] else 'FALHA ') + str(it['arquivo']), flush=True)
    res['selo'] = False; res['estado'] = 'TESTE'; res['minutos'] = round((time.time() - t) / 60, 1)
    json.dump(res, open(os.path.join(saida, 'resultado.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    return res
