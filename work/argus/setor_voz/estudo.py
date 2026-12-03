"""ESTUDO DE UMA FRASE (dono 03/12 19:59: "primeiro estuda TODA a frase como a Mochi fala"): tudo o que dá para medir numa fala, para
virar o perfil que a régua cobra — o mesmo jeito que a voz da Mochi foi quantificada, agora palavra por palavra e som por som.
Mede, com os mesmos ouvidos da régua (sons.py: Whisper com o tempo de cada palavra + wav2vec2 fonético com o tempo de cada som) e o
Praat (tom e volume a cada 10 ms):
  · a fala inteira: duração, silêncio no começo e no fim, pausas, sílabas por segundo, tom mediano e faixa, volume (LUFS) e pico;
  · cada PALAVRA: começo, fim, duração, os sons ouvidos com a duração de cada um, o tom (médio, mínimo, máximo, do começo ao fim, em
    semitons da mediana da fala) e o volume; a vogal mais forte (onde a voz pôs o acento);
  · as curvas inteiras de tom e volume (para o desenho e para comparar com outra voz).
Pedido: {"setor": "voz", "id": "...", "estudo": {"audios": [{"arquivo": "...", "texto": "...", "lingua": "es"}]}}"""
import os, json, time
import numpy as np


def _parselmouth():
    import melodia; return melodia._parselmouth()


def curvas(arq):
    pm = _parselmouth()
    s = pm.Sound(arq)
    p = s.to_pitch(time_step=0.01, pitch_floor=65, pitch_ceiling=450)
    it = s.to_intensity(time_step=0.01, minimum_pitch=65)
    T = p.xs(); F = p.selected_array['frequency']; F[F == 0] = np.nan
    I = np.array([it.get_value(t) or np.nan for t in T])
    return s, T, F, I


def lufs(s):
    try:
        import pyloudnorm as pyln
    except ImportError:
        import subprocess, sys
        subprocess.run([sys.executable, '-m', 'pip', 'install', '-q', '--disable-pip-version-check', 'pyloudnorm'], check=True); import pyloudnorm as pyln
    y = s.values[0]; return round(float(pyln.Meter(int(s.sampling_frequency)).integrated_loudness(y)), 1), round(float(np.max(np.abs(y))), 2)


def estuda(arq, texto, lingua):
    import sons, ritmo, librosa
    y16, palavras, seq = sons.ouvir(arq, lingua)
    ts = sons._cache['ts']
    s, T, F, I = curvas(arq)
    med = float(np.nanmedian(F)); st = 12 * np.log2(F / med)
    vozT = T[~np.isnan(F)]
    fala_ini, fala_fim = (float(vozT[0]), float(vozT[-1])) if len(vozT) else (0.0, s.duration)
    d = ritmo.medir(librosa.load(arq, sr=ritmo.SR)[0]) or {}
    L, pico = lufs(s)
    def faixa(a, b):
        m = (T >= a) & (T <= b); x = st[m]; x = x[~np.isnan(x)]; v = I[m]; v = v[~np.isnan(v)]
        if not len(x): return None
        n = max(1, len(x) // 4)
        return {'tom_med_st': round(float(np.mean(x)), 1), 'tom_min_st': round(float(np.min(x)), 1), 'tom_max_st': round(float(np.max(x)), 1),
                'tom_ini_st': round(float(np.mean(x[:n])), 1), 'tom_fim_st': round(float(np.mean(x[-n:])), 1),
                'volume_db': round(float(np.mean(v)), 1) if len(v) else None}
    P = []
    for w, a, b in ts:
        so = [{'som': c, 'ms': round(1000 * (z - x)), 'em': round(x, 2)} for c, x, z in seq if a - 0.02 <= x < b]
        vog = [q for q in so if q['som'][0] in sons.VOGAIS]
        forte = None
        if vog:   # a vogal com mais volume × duração (onde a voz pôs o acento)
            def peso(q):
                m = (T >= q['em']) & (T <= q['em'] + q['ms'] / 1000); v = I[m]; v = v[~np.isnan(v)]
                return (float(np.mean(v)) if len(v) else 0) + 0.05 * q['ms']
            forte = max(range(len(vog)), key=lambda k: peso(vog[k]))
        P.append({'palavra': w, 'ini': round(a, 2), 'fim': round(b, 2), 'ms': round(1000 * (b - a)), 'sons': so,
                  'vogal_forte': (forte + 1) if forte is not None else None, 'vogais': len(vog), **(faixa(a, b) or {})})
    return {'arquivo': os.path.basename(arq), 'texto': texto, 'ouviu': palavras,
            'fala': {'duracao_s': round(s.duration, 2), 'silencio_comeco_ms': round(1000 * fala_ini), 'silencio_fim_ms': round(1000 * (s.duration - fala_fim)),
                     'silabas_por_s': round(d.get('sil_s', 0), 2), 'pausas_ms': d.get('pausas', []), 'tom_mediano_hz': round(med),
                     'faixa_st': round(float(np.nanpercentile(st, 95) - np.nanpercentile(st, 5)), 1), 'lufs': L, 'pico': pico},
            'palavras': P,
            'curvas': {'t': [round(float(t), 2) for t in T], 'tom_st': [None if np.isnan(v) else round(float(v), 2) for v in st],
                       'volume_db': [None if np.isnan(v) else round(float(v), 1) for v in I]}}


def alinha(y16, texto, lingua):
    """ALINHAMENTO FORÇADO (dono 03/12 20:05): o começo e o fim exatos de CADA som esperado da frase — o mesmo ouvido fonético da régua
    (wav2vec2, sons.py), mas obrigado a seguir os sons que a frase TEM (CTC forçado do torchaudio), em vez de adivinhar onde cada
    palavra começa. Os sons esperados vêm do dicionário da língua (fonemas.py: o eSpeak da língua + as correções do dono)."""
    import torch, torchaudio, sons, fonemas, re as _re
    o = sons.ouvidos(); voc = {v: k for k, v in o['v'].items()}
    pal = [p for p in fonemas.palavras(texto) if p not in '.,?!;:¿¡']
    corr = fonemas.dicionario(lingua); alvo, dono = [], []
    for i, p in enumerate(pal):
        ss, _ = sons.sons(fonemas.fonemas_ipa(p, corr, lingua))
        for x in ss:
            for c in ([x] if x in voc else [c for c in x if c in voc]):   # som que o ouvido não tem inteiro: as letras dele
                alvo.append(voc[c]); dono.append((i, c))
    with torch.no_grad():
        lg = o['m'](o['fe'](y16, sampling_rate=16000, return_tensors='pt').input_values).logits
    em = torch.log_softmax(lg, -1)
    al, _ = torchaudio.functional.forced_align(em, torch.tensor([alvo], dtype=torch.int32), blank=voc.get('<pad>', 0))
    al = al[0].tolist(); seg, k, ant = [], 0, None
    for t, a in enumerate(al):   # cada quadro de 20 ms: de que som é (o primeiro quadro de cada som marca o começo)
        if a != 0 and (a != ant or (seg and seg[-1]['fim'] < t)):
            if k < len(alvo) and a == alvo[k]: seg.append({'palavra': pal[dono[k][0]], 'som': dono[k][1], 'ini': t, 'fim': t + 1}); k += 1
        elif a != 0 and seg: seg[-1]['fim'] = t + 1
        ant = a
    for i, s_ in enumerate(seg):   # um som vai até o começo do próximo (o CTC marca só o pico)
        s_['fim'] = seg[i + 1]['ini'] if i + 1 < len(seg) else s_['fim']
        s_['ini_s'], s_['ms'] = round(s_['ini'] * 0.02, 2), round(20 * (s_['fim'] - s_['ini']))
    return pal, seg


def roda(pedido, saida, base='.'):
    os.makedirs(saida, exist_ok=True); t = time.time()
    res = {'setor': 'voz', 'estudo': [], 'falas': []}
    for it in pedido['estudo']['audios']:
        arq = os.path.join(base, it['arquivo'])
        try:
            e = estuda(arq, it.get('texto', ''), it.get('lingua', 'pt'))
            import librosa
            pal, seg = alinha(librosa.load(arq, sr=16000)[0], it.get('texto', ''), it.get('lingua', 'pt'))
            e['alinhado'] = [{k: v for k, v in x.items() if k in ('palavra', 'som', 'ini_s', 'ms')} for x in seg]
            res['estudo'].append(e)
            res['falas'].append({'arquivo': it['arquivo'], 'ok': True, 'problemas': []})
        except Exception as ex:
            res['falas'].append({'arquivo': it['arquivo'], 'ok': False, 'problemas': ['não estudou: %s: %s' % (type(ex).__name__, ex)]})
    res['selo'] = False; res['estado'] = 'TESTE'; res['minutos'] = round((time.time() - t) / 60, 1)
    json.dump(res, open(os.path.join(saida, 'resultado.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    return res
