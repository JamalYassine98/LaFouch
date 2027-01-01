"""COPIA O JEITO DE UMA FALA APROVADA da mesma frase. PARADO. A fala do robô toma os tempos da outra, som por som, e o desenho do tom dela: o desenho, e não a altura. Onde cada som
começa e acaba, nas duas, diz-se em como_se_diz.alinha. Os sons e o timbre não mudam.
Pedido: {"prosodia": {"fonte": "robo.wav", "referencia": "aprovada.wav", "texto": "…", "lingua": "es"}}; com "espelho": "x.json" (um de verdade/), a velocidade e o respiro da vírgula são os
de gente de verdade"""
import json, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); import lugares
from pedido_de_voz import uma_a_uma


def pedido(p, saida, base):
    d = p['prosodia']; arq = 'prosodia-' + os.path.basename(d['fonte']); na = lambda f: os.path.join(base, f)
    return {'prosodia': d, 'falas': uma_a_uma([d], lambda _: arq, lambda _: ajusta(na(d['fonte']), na(d['referencia']), os.path.join(saida, arq), d['texto'], d.get('lingua', 'pt'), d.get('espelho')), 'não ajustou')}


def ajusta(fonte, referencia, saida, texto, lingua, espelho=None):
    import estudio
    pm = lugares.praat(); call = pm.praat.call
    sa, ba = _onde_cada_som(fonte, texto, lingua); sr_, br = _onde_cada_som(referencia, texto, lingua)
    if [s['som'] for s in sa] != [s['som'] for s in sr_]: raise SystemExit('as duas falas não têm os mesmos sons')
    da, dr = np.diff(ba), np.diff(br); escala = da.sum() / dr.sum()                          # o ritmo do robô fica: cada som toma só a proporção da outra
    E = json.load(open(os.path.join(lugares.VERDADE, espelho), encoding='utf-8')) if espelho else None
    if E: import librosa, ritmo; escala *= ritmo.medir(librosa.load(fonte, sr=ritmo.SR)[0])['sil_s'] / E['silabas_por_s'][1]        # a velocidade do meio de gente de verdade
    alvo = dr * escala; s = pm.Sound(fonte); man = call(s, 'To Manipulation', 0.01, 65, 450)
    _tempos(call, s, man, ba, da, alvo); med = _tom(call, pm, s, man, referencia, ba, br)
    call(man, 'Get resynthesis (overlap-add)').save(saida, 'WAV')
    if E: _respira_na_virgula(saida, texto, sa, alvo, ba[0], E['pausa_curta_ms'][1])
    estudio.acabamento(saida); return {'sons': len(sa), 'escala': round(float(escala), 2), 'mediana_argus_hz': round(med)}


def _onde_cada_som(arq, texto, lingua):
    """→ (os sons da frase, onde cada um começa e, no fim, onde a VOZ acaba: o sopro que vem depois não conta)"""
    import como_se_diz, librosa
    y = librosa.load(arq, sr=16000)[0]; _, seg = como_se_diz.alinha(y, texto, lingua)
    p = lugares.praat().Sound(arq).to_pitch(time_step=0.01, pitch_floor=65, pitch_ceiling=450); F = p.selected_array['frequency']
    fim = float(p.xs()[F > 0][-1]) + 0.02 if (F > 0).any() else len(y) / 16000
    return seg, np.array([s['ini_s'] for s in seg] + [max(fim, seg[-1]['ini_s'] + 0.04)])


def _tempos(call, s, man, ba, da, alvo):
    """cada som é esticado ou encolhido até a duração que ele tem na outra"""
    dur = call(man, 'Extract duration tier'); call(dur, 'Remove points between', 0, s.duration)
    for a, d, t in zip(ba[:-1], da, alvo):
        r = float(np.clip(t / max(d, 0.01), 0.4, 2.5)); call(dur, 'Add point', float(a + 0.001), r); call(dur, 'Add point', float(a + d - 0.001), r)
    call([dur, man], 'Replace duration tier')


def _tom(call, pm, s, man, referencia, ba, br):
    """o desenho do tom da outra, no relógio do robô e em volta do tom dele → o tom do meio dele"""
    ref = pm.Sound(referencia).to_pitch(time_step=0.01, pitch_floor=65, pitch_ceiling=450); F = ref.selected_array['frequency']; ok = F > 0
    st = 12 * np.log2(F[ok] / np.median(F[ok])); T = np.interp(ref.xs()[ok], br, ba)
    Fa = s.to_pitch(time_step=0.01, pitch_floor=65, pitch_ceiling=300).selected_array['frequency']; med = float(np.median(Fa[Fa > 0]))
    tier = call(man, 'Extract pitch tier'); call(tier, 'Remove points between', 0, s.duration)
    for t, v in zip(T, st): call(tier, 'Add point', float(t), float(med * 2 ** (v / 12)))
    call([tier, man], 'Replace pitch tier'); return med


def _respira_na_virgula(arq, texto, seg, alvo, ini, ms):
    """um silêncio entre a palavra com vírgula e a seguinte, no relógio novo (o começo da fala, e a soma das durações)"""
    import como_se_diz, soundfile as sf
    com_virgula, i = set(), -1
    for p in como_se_diz.pedacos(texto):
        if p not in como_se_diz.PONTOS: i += 1
        elif p == ',' and i >= 0: com_virgula.add(i)
    if not com_virgula: return
    pal = como_se_diz.palavras(texto); y, sr = sf.read(arq); comeco = np.concatenate([[ini], ini + np.cumsum(alvo)]); cortes = []
    for k, s in enumerate(seg[:-1]):
        if (pal.index(s['palavra']) if s['palavra'] in pal else -1) in com_virgula and seg[k + 1]['palavra'] != s['palavra']: cortes.append(int(comeco[k + 1] * sr))
    for c in sorted(cortes, reverse=True): y = np.concatenate([y[:c], np.zeros(int(sr * ms / 1000)), y[c:]])
    sf.write(arq, y.astype(np.float32), sr)
