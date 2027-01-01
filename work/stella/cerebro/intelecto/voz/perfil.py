"""O PERFIL DE UMA FALA: tudo o que dá para medir, palavra por palavra e som por som. PARADO (o que mede o tom e o volume, aqui, o selo usa). Os mesmos ouvidos de sempre (ouvido/sons) e o Praat, que dá
o tom e o volume de centésimo em centésimo de segundo.
Pedido: {"estudo": {"audios": [{"arquivo": "…", "texto": "…", "lingua": "es"}]}}"""
import os
import numpy as np
import lugares


def pedido(p, saida, base):
    from pedido_de_voz import uma_a_uma
    import como_se_diz, librosa
    L = []

    def uma(it):
        arq, texto, lingua = os.path.join(base, it['arquivo']), it.get('texto', ''), it.get('lingua', 'pt'); e = estuda(arq, texto, lingua)
        e['alinhado'] = como_se_diz.alinha(librosa.load(arq, sr=16000)[0], texto, lingua)[1]; L.append(e)
    return {'estudo': L, 'falas': uma_a_uma(p['estudo']['audios'], lambda it: it['arquivo'], uma, 'não estudou')}


def curvas(arq):
    """→ (o som no Praat, as horas, o tom em cada hora, o volume em cada hora); sem tom, ou sem volume: nan"""
    s = lugares.praat().Sound(arq); p = s.to_pitch(time_step=0.01, pitch_floor=65, pitch_ceiling=450); it = s.to_intensity(time_step=0.01, minimum_pitch=65); T, F = p.xs(), p.selected_array['frequency']; F[F == 0] = np.nan
    return s, T, F, np.array([it.get_value(t) or np.nan for t in T])


def lufs(s):
    """→ (o volume, o pico)"""
    pyln = lugares.biblioteca('pyloudnorm', 'pyloudnorm'); y = s.values[0]; return round(float(pyln.Meter(int(s.sampling_frequency)).integrated_loudness(y)), 1), round(float(np.max(np.abs(y))), 2)


def estuda(arq, texto, lingua):
    """→ {fala: a fala inteira, palavras: cada uma, curvas: o tom e o volume, do começo ao fim}"""
    import librosa, ritmo, sons
    _, ouviu, seq = sons.ouvir(arq, lingua); ts = sons.horas(); s, T, F, I = curvas(arq); med = float(np.nanmedian(F)); st = 12 * np.log2(F / med); voz = T[~np.isnan(F)]
    ini, fim = (float(voz[0]), float(voz[-1])) if len(voz) else (0.0, s.duration); d = ritmo.medir(librosa.load(arq, sr=ritmo.SR)[0]) or {}; L, pico = lufs(s); cheio = lambda V, casas: [None if np.isnan(v) else round(float(v), casas) for v in V]
    return {'arquivo': os.path.basename(arq), 'texto': texto, 'ouviu': ouviu,
            'fala': {'duracao_s': round(s.duration, 2), 'silencio_comeco_ms': round(1000 * ini), 'silencio_fim_ms': round(1000 * (s.duration - fim)), 'silabas_por_s': round(d.get('sil_s', 0), 2), 'pausas_ms': d.get('pausas', []),
                     'tom_mediano_hz': round(med), 'faixa_st': round(float(np.nanpercentile(st, 95) - np.nanpercentile(st, 5)), 1), 'lufs': L, 'pico': pico},
            'palavras': [_a_palavra(w, a, b, seq, T, st, I) for w, a, b in ts], 'curvas': {'t': [round(float(t), 2) for t in T], 'tom_st': cheio(st, 2), 'volume_db': cheio(I, 1)}}


def _a_palavra(w, a, b, seq, T, st, I):
    """os sons dela, a vogal em que a voz pôs o acento (volume e duração), e o tom e o volume"""
    import dito
    sons = [{'som': c, 'ms': round(1000 * (z - x)), 'em': round(x, 2)} for c, x, z in seq if a - 0.02 <= x < b]; vogais = [q for q in sons if q['som'][0] in dito.VOGAIS]
    forte = max(range(len(vogais)), key=lambda k: _forca(vogais[k], T, I)) + 1 if vogais else None
    return {'palavra': w, 'ini': round(a, 2), 'fim': round(b, 2), 'ms': round(1000 * (b - a)), 'sons': sons, 'vogal_forte': forte, 'vogais': len(vogais), **_tom_e_volume(a, b, T, st, I)}


def _entre(V, T, a, b): x = V[(T >= a) & (T <= b)]; return x[~np.isnan(x)]


def _forca(q, T, I): v = _entre(I, T, q['em'], q['em'] + q['ms'] / 1000); return (float(np.mean(v)) if len(v) else 0) + 0.05 * q['ms']


def _tom_e_volume(a, b, T, st, I):
    x, v = _entre(st, T, a, b), _entre(I, T, a, b); n = max(1, len(x) // 4); um = lambda z: round(float(z), 1)
    return {'tom_med_st': um(np.mean(x)), 'tom_min_st': um(np.min(x)), 'tom_max_st': um(np.max(x)), 'tom_ini_st': um(np.mean(x[:n])), 'tom_fim_st': um(np.mean(x[-n:])), 'volume_db': um(np.mean(v)) if len(v) else None} if len(x) else {}
