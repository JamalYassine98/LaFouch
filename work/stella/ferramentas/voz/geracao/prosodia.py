"""PROSÓDIA PELA REFERÊNCIA (dono 03/12 20:09, depois do estudo da frase): quando existe uma fala APROVADA da mesma frase (a Mochi),
o Argus segue os TEMPOS dela, som por som, e o DESENHO do tom dela em semitons — o desenho, não a altura: a voz da Mochi é de mulher
(267 Hz) e o Argus fica no tom dele. Quem diz onde cada som começa e acaba, nas duas falas, é o alinhamento forçado (estudo.alinha).
  1. tempos: cada som do Argus é esticado ou encolhido até a duração do mesmo som na Mochi (escala pelo total, para não mudar o ritmo);
  2. tom: o contorno da Mochi (semitons da mediana dela), levado ao relógio do Argus som por som, sobre a mediana do Argus;
  3. acabamento: as pontas como as da Mochi (silêncio no começo e no fim), o volume e o pico do perfil (sem estouro).
Fonemas e timbre não mudam aqui (os fonemas vêm do fonemas.py; o timbre, depois, do troca.py).
Pedido: {"setor": "voz", "id": "...", "prosodia": {"fonte": "argus.wav", "referencia": "mochi.wav", "texto": "...", "lingua": "es"}}"""
import os, json, time
import numpy as np
import sys; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); import lugares

PONTAS_MS = (35, 75)        # silêncio no começo e no fim (o perfil da Mochi: 30–40 e 60–210 ms)
LUFS, PICO = -19.0, 0.5     # volume e pico do perfil (Mochi: −18,5 ±0,5 LUFS, pico 0,40–0,55)


def _som_tempo(arq, texto, lingua):
    import librosa, estudo
    y = librosa.load(arq, sr=16000)[0]
    pal, seg = estudo.alinha(y, texto, lingua)
    # o fim do último som = onde a VOZ acaba (a última vibração das cordas, pelo tom do Praat), não onde o barulho acaba: o sopro sem voz
    # depois do "o" final entrava no último som e a subida da pergunta caía em cima dele, onde não há tom (es-6, 03/12 20:12)
    import melodia; pm = melodia._parselmouth()
    p = pm.Sound(arq).to_pitch(time_step=0.01, pitch_floor=65, pitch_ceiling=450); F = p.selected_array['frequency']; T = p.xs()
    fim_fala = float(T[F > 0][-1]) + 0.02 if (F > 0).any() else len(y) / 16000
    # as fronteiras: o começo de cada som e, no fim, onde a voz acaba (o CTC só marca o pico do último som)
    b = [s['ini_s'] for s in seg] + [max(fim_fala, seg[-1]['ini_s'] + 0.04)]
    return seg, np.array(b)


def ajusta(fonte, referencia, saida, texto, lingua, espelho=None):
    import melodia; pm = melodia._parselmouth(); from parselmouth.praat import call
    sa, ba = _som_tempo(fonte, texto, lingua); sr_, br = _som_tempo(referencia, texto, lingua)
    if [s['som'] for s in sa] != [s['som'] for s in sr_]: raise SystemExit('as duas falas não têm os mesmos sons')
    da, dr = np.diff(ba), np.diff(br)
    escala = da.sum() / dr.sum()                     # sem espelho: o ritmo total do Argus fica; cada som toma a proporção da referência
    E = json.load(open(os.path.join(lugares.VERDADE, espelho), encoding='utf-8')) if espelho else None
    if E:   # com o ESPELHO de gente de verdade (dono 03/12 21:06: os paraguaios): a velocidade é a do meio deles (p50)
        import ritmo, librosa
        vel = ritmo.medir(librosa.load(fonte, sr=ritmo.SR)[0])['sil_s']
        escala *= vel / E['silabas_por_s'][1]
    alvo = dr * escala
    s = pm.Sound(fonte); man = call(s, 'To Manipulation', 0.01, 65, 450)
    # 1. TEMPOS: um ponto de duração por som (a razão alvo/atual vale dentro do som)
    dur = call(man, 'Extract duration tier'); call(dur, 'Remove points between', 0, s.duration)
    for a, d, t in zip(ba[:-1], da, alvo):
        r = float(np.clip(t / max(d, 0.01), 0.4, 2.5))
        call(dur, 'Add point', float(a + 0.001), r); call(dur, 'Add point', float(a + d - 0.001), r)
    call([dur, man], 'Replace duration tier')
    # 2. TOM: o contorno da Mochi em semitons, levado ao relógio do Argus (cada instante da Mochi → o mesmo ponto do mesmo som no Argus)
    ref = pm.Sound(referencia).to_pitch(time_step=0.01, pitch_floor=65, pitch_ceiling=450)
    Tr = ref.xs(); Fr = ref.selected_array['frequency']; ok = Fr > 0
    st = 12 * np.log2(Fr[ok] / np.median(Fr[ok])); Tr = Tr[ok]
    Ta = np.interp(Tr, br, ba)                       # o tempo da Mochi → o tempo do Argus (antes dos tempos novos: o Praat move junto)
    pa = s.to_pitch(time_step=0.01, pitch_floor=65, pitch_ceiling=300); Fa = pa.selected_array['frequency']
    med = float(np.median(Fa[Fa > 0]))
    tier = call(man, 'Extract pitch tier'); call(tier, 'Remove points between', 0, s.duration)
    for t, v in zip(Ta, st): call(tier, 'Add point', float(t), float(med * 2 ** (v / 12)))
    call([tier, man], 'Replace pitch tier')
    novo = call(man, 'Get resynthesis (overlap-add)')
    novo.save(saida, 'WAV')
    if E: virgulas(saida, texto, sa, alvo, ba[0], E['pausa_curta_ms'][1])   # o respiro da vírgula do espelho
    acabamento(saida)
    return {'sons': len(sa), 'escala': round(float(escala), 2), 'mediana_argus_hz': round(med)}


def virgulas(arq, texto, seg, alvo, ini, ms):
    """o RESPIRO DA VÍRGULA (homens paraguaios: p50 = 120 ms): silêncio entre a palavra com vírgula e a seguinte, no relógio NOVO
    (o começo de cada som depois dos tempos novos = o começo da fala + a soma das durações-alvo)"""
    import soundfile as sf, fonemas
    pal = [p for p in fonemas.palavras(texto) if p not in '.,?!;:¿¡']; toks = fonemas.palavras(texto)
    depois = set(); i = -1
    for tk in toks:
        if tk in '.,?!;:¿¡':
            if tk == ',' and i >= 0: depois.add(i)
        else: i += 1
    if not depois: return
    y, sr = sf.read(arq); comeco = np.concatenate([[ini], ini + np.cumsum(alvo)])
    cortes = []
    for k, s_ in enumerate(seg[:-1]):   # o último som de cada palavra com vírgula: o corte vai no começo do som seguinte
        w = pal.index(s_['palavra']) if s_['palavra'] in pal else -1
        if w in depois and seg[k + 1]['palavra'] != s_['palavra']: cortes.append(int(comeco[k + 1] * sr))
    for c in sorted(cortes, reverse=True): y = np.concatenate([y[:c], np.zeros(int(sr * ms / 1000)), y[c:]])
    sf.write(arq, y.astype(np.float32), sr)


def acabamento(arq):
    """as pontas, o volume e o pico do perfil (o es-5 tinha 235/255 ms de silêncio e pico 1,11 = estouro). A receita aprovada da Mochi
    (docs/MOCHI-VOZ.md §2): aparar as pontas, compressor + volume + limitador — o volume sobe até −19 LUFS SEM o pico passar de 0,5
    (antes: o volume certo e depois o pico baixado por escala = −23 LUFS, quieto demais)."""
    import soundfile as sf, subprocess, sys
    y, sr = sf.read(arq)
    if y.ndim > 1: y = y.mean(1)
    fala = np.where(np.abs(y) > 0.02 * np.max(np.abs(y)))[0]
    if len(fala): y = y[max(0, fala[0] - int(sr * PONTAS_MS[0] / 1000)):fala[-1] + int(sr * PONTAS_MS[1] / 1000)]
    sf.write(arq, y.astype(np.float32), sr)
    sys.path.insert(0, os.path.join(lugares.ARGUS, 'motor'))
    try: import imageio_ffmpeg  # noqa: F401  (o ffmpeg que o python das vozes não tem: instala uma vez, como o do plantão)
    except ImportError: subprocess.run([sys.executable, '-m', 'pip', 'install', '-q', '--disable-pip-version-check', 'imageio-ffmpeg'], check=False)
    try:
        import mundo; ff = mundo.ffmpeg()
    except Exception: ff = 'ffmpeg'
    tmp = arq[:-4] + '_ac.wav'
    # CAUSA do estouro (escolhe-3/4, dono 03/12 22:20 "no PC estoura no meu headset"): o alimiter do ffmpeg, sem level=0, AUMENTA a saída
    # de volta até 0 dBFS (auto level) — o pico 0,5 virava 1,0 e o volume −13 LUFS. Jeito natural (a receita da Mochi): compressor + volume
    # + limitador SEM auto level; o volume é o que leva a fala a −19 LUFS depois do limitador (mede e acerta; converge em 2–3 voltas).
    ganho = 0.0
    for _ in range(4):
        filtro = 'acompressor=threshold=-24dB:ratio=3:attack=5:release=80,volume=%.2fdB,alimiter=limit=%.2f:level=0' % (ganho, PICO)
        r = subprocess.run([ff, '-loglevel', 'error', '-y', '-i', arq, '-af', filtro, '-ar', str(sr), tmp], capture_output=True)
        # erro não se esconde (escolhe-3: o acabamento parecia feito e não estava)
        if r.returncode != 0: raise RuntimeError('acabamento (ffmpeg %s) falhou: %s' % (ff, r.stderr.decode('utf-8', 'replace')[-400:]))
        m = subprocess.run([ff, '-i', tmp, '-af', 'ebur128=framelog=quiet', '-f', 'null', '-'], capture_output=True)
        L = float(m.stderr.decode('utf-8', 'replace').rsplit('I:', 1)[1].split('LUFS')[0])
        if abs(L - LUFS) < 0.3: break
        ganho += LUFS - L
    os.replace(tmp, arq)

def roda(pedido, saida, base='.'):
    d = pedido['prosodia']; os.makedirs(saida, exist_ok=True); t = time.time()
    res = {'setor': 'voz', 'prosodia': d, 'falas': []}
    arq = 'prosodia-' + os.path.basename(d['fonte'])
    try:
        info = ajusta(os.path.join(base, d['fonte']), os.path.join(base, d['referencia']), os.path.join(saida, arq), d['texto'], d.get('lingua', 'pt'), d.get('espelho'))
        res['falas'].append({'arquivo': arq, 'ok': True, 'problemas': [], **info})
    except Exception as e:
        res['falas'].append({'arquivo': arq, 'ok': False, 'problemas': ['não ajustou: %s: %s' % (type(e).__name__, e)]})
    res['selo'] = False; res['estado'] = 'TESTE'; res['minutos'] = round((time.time() - t) / 60, 1)
    json.dump(res, open(os.path.join(saida, 'resultado.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    return res
